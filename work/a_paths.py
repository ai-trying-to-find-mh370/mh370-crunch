"""Wind-free great-circle path family scan after 19:41 (this work's BTO+BFO model).

For each initial ground track at 19:41 (great-circle / LNAV-like ground path) we fit
  lat0 (position on the 19:41 BTO ring), ground speed GS(t) = g0 + g1 (t - 19:41)
to the five R1200 BTOs (19:41, 20:41, 21:41, 22:41, 00:11), then evaluate the BFO
residuals with the validated BFO model (mh370lib.bfo_model) at those times and at the
23:14 call (C-channel). The path is continued along its final track to the 7th arc.

Reported per track: end latitude, RMS BTO residual, BFO mean / SD / slope, i.e. how
well each family fits the BFO *shape* if the post-18:25 BFO bias were allowed to differ
from the pre-flight calibration by a constant (mean) and/or a linear drift (slope).
"""
import json
import numpy as np
import mh370lib as L

KT = 0.514444
H = 35000 * 0.3048
HS = ["19:41", "20:41", "21:41", "22:41", "00:11"]
T_HS = np.array([L.T_ARC[k][0] for k in HS])
B_HS = np.array([L.T_ARC[k][1] for k in HS])
BFO_HS = np.array([111.0, 141.0, 168.0, 204.0, 252.0])
T_CALL = 83641.5            # 23:14 call (C-channel, CU6 offset 143.2372 Hz)
BFO_CALL = 217.2            # mean of the 23:14 call BFOs
SIG_BTO = 29.6


def path_state(lat0, lon0, trk0, g0, g1, t):
    """Great-circle ground path from (lat0,lon0) with initial course trk0; distance from
    integrating GS(t)=g0+g1*dt. Returns lat, lon, local track, GS (m/s)."""
    dt = t - T_HS[0]
    s = g0 * dt + 0.5 * g1 * dt * dt
    la, lo = L.gc_dest(lat0, lon0, trk0, s)
    la2, lo2 = L.gc_dest(lat0, lon0, trk0, s + 1000.0)
    trk = L.gc_bearing(la, lo, la2, lo2)
    return la, lo, trk, g0 + g1 * dt


def ring_point(lat0):
    lon = L.arc_lon(T_HS[0], B_HS[0], [lat0], H, lon_min=85, lon_max=100)[0]
    return lon


def fit_track(trk0):
    best = None
    for lat0 in np.arange(-6.0, 17.01, 0.25):
        lon0 = ring_point(lat0)
        if np.isnan(lon0):
            continue
        for g0 in np.arange(380, 541, 10) * KT:
            for g1 in (np.arange(-30, 31, 10) * KT / (4.5 * 3600)):
                res = []
                for t, b in zip(T_HS, B_HS):
                    la, lo, _, _ = path_state(lat0, lon0, trk0, g0, g1, t)
                    res.append(L.bto_model(t, la, lo, H, L.BTO_BIAS_R1200)[0] - b)
                rms = float(np.sqrt(np.mean(np.square(res))))
                if best is None or rms < best[0]:
                    best = (rms, lat0, lon0, g0, g1, res)
    # local refinement
    rms, lat0, lon0, g0, g1, res = best
    for _ in range(3):
        for dl in np.linspace(-0.25, 0.25, 11):
            la0 = lat0 + dl
            lo0 = ring_point(la0)
            if np.isnan(lo0):
                continue
            for dg in np.linspace(-10, 10, 11) * KT:
                for dg1 in np.linspace(-10, 10, 5) * KT / (4.5 * 3600):
                    r = []
                    for t, b in zip(T_HS, B_HS):
                        la, lo, _, _ = path_state(la0, lo0, trk0, g0 + dg, g1 + dg1, t)
                        r.append(L.bto_model(t, la, lo, H, L.BTO_BIAS_R1200)[0] - b)
                    rr = float(np.sqrt(np.mean(np.square(r))))
                    if rr < rms:
                        rms, lat0, lon0, g0n, g1n, res = rr, la0, lo0, g0 + dg, g1 + dg1, r
                        g0, g1 = g0n, g1n
    return rms, lat0, lon0, g0, g1, res


def arc7_crossing(lat0, lon0, trk0, g0, g1):
    t7, b7 = L.T_ARC["00:19"]
    la, lo, trk, gs = path_state(lat0, lon0, trk0, g0, g1, T_HS[-1])
    s = np.linspace(0, 250e3, 501)
    pla, plo = L.gc_dest(la, lo, trk, s)
    d = L.bto_model(np.full(s.shape, t7), pla, plo, 0.0, L.BTO_BIAS_R1200) - b7
    idx = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
    if len(idx) == 0:
        return None, None, float(trk)
    i = idx[0]
    return float(pla[i]), float(plo[i]), float(trk)


def main():
    out = []
    print("trk0  lat1941  lon1941  GS0kt dGSkt  RMS_BTO  BFOmean  BFOsd  BFOslope(Hz/h)  call23:14  arc7lat  arc7lon")
    for trk0 in np.arange(150, 196, 2.5):
        rms, lat0, lon0, g0, g1, res = fit_track(trk0)
        bfo_res = []
        for t, meas in zip(T_HS, BFO_HS):
            la, lo, trk, gs = path_state(lat0, lon0, trk0, g0, g1, t)
            bfo_res.append(L.bfo_model(t, la, lo, H, trk, gs)[0] - meas)
        la, lo, trk, gs = path_state(lat0, lon0, trk0, g0, g1, T_CALL)
        call_res = L.bfo_model(T_CALL, la, lo, H, trk, gs, offset=143.2372,
                               f_up=1621.74e6, f_down=3590.24e6)[0] - BFO_CALL
        bfo_res = np.array(bfo_res)
        th = (T_HS - T_HS[0]) / 3600
        slope = float(np.polyfit(th, bfo_res, 1)[0])
        a7 = arc7_crossing(lat0, lon0, trk0, g0, g1)
        rec = {"trk0": float(trk0), "lat1941": float(lat0), "lon1941": float(lon0), "gs0_kt": g0 / KT,
               "dgs_kt_over_4.5h": g1 * 4.5 * 3600 / KT, "rms_bto": rms, "bto_res": [float(x) for x in res],
               "bfo_res": bfo_res.tolist(), "bfo_mean": float(bfo_res.mean()), "bfo_sd": float(bfo_res.std(ddof=0)),
               "bfo_sd_detrended": float(np.std(bfo_res - np.polyval(np.polyfit(th, bfo_res, 1), th))),
               "bfo_slope_hz_per_h": slope, "call_2314_res": float(call_res),
               "arc7_lat": a7[0], "arc7_lon": a7[1]}
        out.append(rec)
        print(f"{trk0:5.1f} {lat0:7.2f} {lon0:8.2f} {g0/KT:6.0f} {g1*4.5*3600/KT:5.0f} {rms:8.1f} {rec['bfo_mean']:8.2f} {rec['bfo_sd']:6.2f} {slope:8.2f} {call_res:10.2f} "
              f"{(a7[0] if a7[0] is not None else float('nan')):8.2f} {(a7[1] if a7[1] is not None else float('nan')):8.2f}")
    json.dump(out, open("path_scan.json", "w"), indent=1)


if __name__ == "__main__":
    main()
