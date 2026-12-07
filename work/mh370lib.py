"""Shared geodesy / Inmarsat-geometry helpers for the MH370 analyses in findings/.

All functions are numpy-vectorised where practical. Units: degrees, metres, seconds
unless stated otherwise.
"""
import csv
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = 299792458.0                       # m/s
A_WGS = 6378137.0
F_WGS = 1 / 298.257223563
E2 = F_WGS * (2 - F_WGS)
R_MEAN = 6371008.8

# Perth GES (from the V16.1 workbook "Constants" sheet)
GES_LAT, GES_LON, GES_H = -31.80463889, 115.8874444, 150.91864 * 0.3048
# KLIA gate C1 (ATSB / Inmarsat ground calibration position)
GATE_LAT, GATE_LON = 2.7459, 101.7134
# CTBTO HA01 Cape Leeuwin W triad (EarthScope station metadata, AU/IM network)
HA01 = {
    "W1": (-34.892899, 114.153900, -1063.0),
    "W2": (-34.897079, 114.134033, -1046.0),
    "W3": (-34.880932, 114.139977, -1056.0),
}
HA01_C = (np.mean([v[0] for v in HA01.values()]), np.mean([v[1] for v in HA01.values()]))


def geodetic_to_ecef(lat, lon, h=0.0):
    lat = np.radians(lat)
    lon = np.radians(lon)
    s = np.sin(lat)
    n = A_WGS / np.sqrt(1 - E2 * s * s)
    x = (n + h) * np.cos(lat) * np.cos(lon)
    y = (n + h) * np.cos(lat) * np.sin(lon)
    z = (n * (1 - E2) + h) * s
    return np.stack(np.broadcast_arrays(x, y, z), axis=-1)


# ---------------------------------------------------------------- spherical helpers
def gc_dist(lat1, lon1, lat2, lon2, r=R_MEAN):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dl = np.radians(np.asarray(lon2) - np.asarray(lon1))
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def gc_bearing(lat1, lon1, lat2, lon2):
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dl = np.radians(np.asarray(lon2) - np.asarray(lon1))
    y = np.sin(dl) * np.cos(p2)
    x = np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl)
    return (np.degrees(np.arctan2(y, x)) + 360) % 360


def gc_dest(lat, lon, brg, dist, r=R_MEAN):
    p1, l1, b = np.radians(lat), np.radians(lon), np.radians(brg)
    d = np.asarray(dist) / r
    p2 = np.arcsin(np.sin(p1) * np.cos(d) + np.cos(p1) * np.sin(d) * np.cos(b))
    l2 = l1 + np.arctan2(np.sin(b) * np.sin(d) * np.cos(p1), np.cos(d) - np.sin(p1) * np.sin(p2))
    return np.degrees(p2), (np.degrees(l2) + 540) % 360 - 180


def gc_points(lat1, lon1, lat2, lon2, step_m):
    """Points along the great circle from 1 to 2 every ~step_m (inclusive)."""
    d = float(gc_dist(lat1, lon1, lat2, lon2))
    n = max(2, int(np.ceil(d / step_m)) + 1)
    b = float(gc_bearing(lat1, lon1, lat2, lon2))
    s = np.linspace(0, d, n)
    la, lo = gc_dest(lat1, lon1, b, s)
    return la, lo, s


# ---------------------------------------------------------------- Vincenty (WGS84)
def vincenty_inverse(lat1, lon1, lat2, lon2, iters=200):
    a, f = A_WGS, F_WGS
    b = a * (1 - f)
    L = np.radians(lon2 - lon1)
    U1 = np.arctan((1 - f) * np.tan(np.radians(lat1)))
    U2 = np.arctan((1 - f) * np.tan(np.radians(lat2)))
    sU1, cU1, sU2, cU2 = np.sin(U1), np.cos(U1), np.sin(U2), np.cos(U2)
    lam = L
    for _ in range(iters):
        sl, cl = np.sin(lam), np.cos(lam)
        ss = np.sqrt((cU2 * sl) ** 2 + (cU1 * sU2 - sU1 * cU2 * cl) ** 2)
        cs = sU1 * sU2 + cU1 * cU2 * cl
        sig = np.arctan2(ss, cs)
        sa = cU1 * cU2 * sl / ss
        c2a = 1 - sa ** 2
        c2sm = cs - 2 * sU1 * sU2 / c2a
        Cc = f / 16 * c2a * (4 + f * (4 - 3 * c2a))
        lp = lam
        lam = L + (1 - Cc) * f * sa * (sig + Cc * ss * (c2sm + Cc * cs * (-1 + 2 * c2sm ** 2)))
        if abs(lam - lp) < 1e-12:
            break
    u2 = c2a * (a * a - b * b) / (b * b)
    A = 1 + u2 / 16384 * (4096 + u2 * (-768 + u2 * (320 - 175 * u2)))
    B = u2 / 1024 * (256 + u2 * (-128 + u2 * (74 - 47 * u2)))
    ds = B * ss * (c2sm + B / 4 * (cs * (-1 + 2 * c2sm ** 2) - B / 6 * c2sm * (-3 + 4 * ss ** 2) * (-3 + 4 * c2sm ** 2)))
    s = b * A * (sig - ds)
    az1 = np.degrees(np.arctan2(cU2 * np.sin(lam), cU1 * sU2 - sU1 * cU2 * np.cos(lam))) % 360
    return s, az1


# ---------------------------------------------------------------- satellite ephemeris
_EPH = None


def ephemeris():
    """I-3F1 ECEF state vectors at 1 s from the V16.1 workbook (km, km/s) -> metres."""
    global _EPH
    if _EPH is None:
        path = os.path.join(HERE, "xlsx", "MH370_Flight_Path_Model_V16.1__Satellite_Data.csv")
        t, xyz, v = [], [], []
        with open(path) as fh:
            r = csv.reader(fh)
            next(r)
            for row in r:
                if not row or not row[1]:
                    continue
                t.append(float(row[1]))
                xyz.append([float(row[2]), float(row[3]), float(row[4])])
                v.append([float(row[5]), float(row[6]), float(row[7])])
        _EPH = (np.array(t), np.array(xyz) * 1e3, np.array(v) * 1e3)
    return _EPH


def sat_state(tsec):
    """Interpolated satellite ECEF position/velocity at UTC seconds-of-day (7 Mar base;
    values past midnight are 86400+)."""
    t, xyz, v = ephemeris()
    tsec = np.atleast_1d(np.asarray(tsec, dtype=float))
    pos = np.stack([np.interp(tsec, t, xyz[:, i]) for i in range(3)], axis=-1)
    vel = np.stack([np.interp(tsec, t, v[:, i]) for i in range(3)], axis=-1)
    return pos, vel


def ranges(tsec, lat, lon, h=0.0):
    sp, _ = sat_state(tsec)
    ac = geodetic_to_ecef(lat, lon, h)
    ges = geodetic_to_ecef(GES_LAT, GES_LON, GES_H)
    r_ac = np.linalg.norm(sp - ac, axis=-1)
    r_ges = np.linalg.norm(sp - ges, axis=-1)
    return r_ac, r_ges


def bto_model(tsec, lat, lon, h, bias_us):
    r_ac, r_ges = ranges(tsec, lat, lon, h)
    return 2 * (r_ac + r_ges) / C * 1e6 + bias_us


# ---------------------------------------------------------------- Inmarsat log
def inmarsat_log():
    path = os.path.join(HERE, "xlsx", "MH370_Flight_Path_Model_V16.1__MH370_Data_Communication_Logs.csv")
    out = []
    with open(path) as fh:
        r = csv.reader(fh)
        next(r)
        for row in r:
            if not row or not row[3]:
                continue
            t = float(row[3])
            date = row[0]
            if date.startswith("8/03"):
                t += 86400 if t < 86400 else 0
            out.append({
                "t": t, "chan": row[4], "type": row[8], "su": row[9],
                "bfo": float(row[10]) if row[10] else None,
                "bto": float(row[11]) if row[11] else None,
            })
    return out


def hms(t):
    t = t % 86400
    return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


BTO_BIAS_R1200 = -495679.9   # µs, calibrated here from 48 R1200 bursts at KLIA gate (sd 29.6 µs)
R600_LOGON_OFFSET = 4600.0   # µs, ATSB offset for R600 log-on request bursts (00:19:29, 18:25:27)
T_ARC = {  # seconds since 7 Mar 00:00 UTC, BTO µs (R1200-equivalent)
    "18:25:27": (18 * 3600 + 25 * 60 + 27.421, 17120 - R600_LOGON_OFFSET),
    "18:28:15": (18 * 3600 + 28 * 60 + 14.904, 12480),
    "19:41": (19 * 3600 + 41 * 60 + 2.906, 11500),
    "20:41": (20 * 3600 + 41 * 60 + 4.904, 11740),
    "21:41": (21 * 3600 + 41 * 60 + 26.905, 12780),
    "22:41": (22 * 3600 + 41 * 60 + 21.906, 14540),
    "00:11": (86400 + 10 * 60 + 59.928, 18040),
    "00:19": (86400 + 19 * 60 + 29.416, 23000 - R600_LOGON_OFFSET),
}


def arc_lon(tsec, bto, lat, h=0.0, lon_min=75.0, lon_max=125.0, bias=BTO_BIAS_R1200):
    """Longitude (east branch) where the modelled BTO equals `bto` on parallel `lat`."""
    lats = np.atleast_1d(lat).astype(float)
    out = np.full(lats.shape, np.nan)
    for k, la in enumerate(lats):
        lo, hi = lon_min, lon_max
        f = lambda x: float(bto_model(tsec, la, x, h, bias)[0] - bto)
        flo, fhi = f(lo), f(hi)
        if np.sign(flo) == np.sign(fhi):
            continue
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            fm = f(mid)
            if np.sign(fm) == np.sign(flo):
                lo, flo = mid, fm
            else:
                hi = mid
        out[k] = 0.5 * (lo + hi)
    return out


# ---------------------------------------------------------------- BFO model
F_UP_R = 1646.6525e6       # Hz, R-channel L-band uplink (CU4, channel 14061) used at handshakes
F_DOWN_R = 3615.1525e6     # Hz, C-band downlink to Perth
SAT_NOMINAL = (0.0, 64.5, 35786000.0)  # AES Doppler-compensation reference (lat, lon, alt m)
# EAFC (+eclipse) terms tabulated in the V16.1 workbook ("EAFC Effect", "Eclipse Effect"), Hz
_EAFC_T = np.array([57613.4, 59279.4, 60103, 61603, 66327.4, 66494.9, 67195.4, 67256.4, 70862.9,
                    74464.9, 78086.9, 81681.9, 83640.9, 87059.9, 87569.4, 87577.4])
_EAFC_V = np.array([32.31, 29.18, 27.48, 24.11, 11.85, 11.38, 9.40, 9.23, -1.252, -11.632, -21.263,
                    -29.366, -32.967, -37.607, -38.104, -38.112])
_ECLIPSE_T = np.array([70862.9, 74464.9, 78086.9, 81681.9])
_ECLIPSE_V = np.array([0.04, 10.32, 3.3, 0.0])
BFO_OFFSET_CU4 = 149.831652


def enu_basis(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    e = np.array([-np.sin(lo), np.cos(lo), 0.0])
    n = np.array([-np.sin(la) * np.cos(lo), -np.sin(la) * np.sin(lo), np.cos(la)])
    u = np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])
    return e, n, u


def bfo_model(tsec, lat, lon, h, track_deg, gs_mps, roc_mps=0.0, offset=BFO_OFFSET_CU4,
              eclipse=True, f_up=F_UP_R, f_down=F_DOWN_R):
    """Burst frequency offset (Hz) following Ashton et al. (2015) / the V16.1 workbook:
    BFO = dF_up(aircraft->sat) + compensation + dF_down(sat->Perth) + EAFC (+eclipse) + offset."""
    sp, sv = sat_state(tsec)
    sp, sv = sp[0], sv[0]
    ac = geodetic_to_ecef(lat, lon, h)
    e, n, u = enu_basis(lat, lon)
    tr = np.radians(track_deg)
    v_ac = gs_mps * (np.sin(tr) * e + np.cos(tr) * n) + roc_mps * u
    v_h = gs_mps * (np.sin(tr) * e + np.cos(tr) * n)
    los = sp - ac
    r = np.linalg.norm(los)
    rr = np.dot(sv - v_ac, los) / r                       # range rate (m/s), + receding
    up = -f_up * rr / C
    nom = geodetic_to_ecef(*SAT_NOMINAL)
    los_n = (nom - ac) / np.linalg.norm(nom - ac)
    comp = -f_up * np.dot(v_h, los_n) / C                   # AES pre-compensation (horizontal only)
    ges = geodetic_to_ecef(GES_LAT, GES_LON, GES_H)
    lg = sp - ges
    down = -f_down * np.dot(sv, lg / np.linalg.norm(lg)) / C
    eafc = float(np.interp(tsec, _EAFC_T, _EAFC_V))
    ecl = float(np.interp(tsec, _ECLIPSE_T, _ECLIPSE_V, left=0.0, right=0.0)) if eclipse else 0.0
    return float(up + comp + down + eafc + ecl + offset), {"up": up, "comp": comp, "down": down, "eafc": eafc, "eclipse": ecl}
