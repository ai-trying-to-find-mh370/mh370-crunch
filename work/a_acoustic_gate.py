"""Physical gating of published HA01 candidate arrivals.

A candidate (arrival time t_a, bearing b +/- sb at HA01) is physically consistent with
the end of MH370 if there is a source point P such that
  * P is within `max_off` NM of the 7th arc (sea-level arc, 00:19:29 BTO),
  * the HA01->P azimuth is within the bearing tolerance,
  * the impact time t_a - dist(P)/c lies inside the impact window for some group
    speed c in [C_LO, C_HI].
The impact window is derived from the end-of-flight data (see findings/06):
  core      00:20:15 - 00:21:10   (BFO descent kinematics, no IFE log-on)
  extended  00:19:50 - 00:22:05   (any descent profile consistent with the final BFOs)
For every candidate we report the feasible region and whether it lies inside any sonar
coverage (2014-17 ATSB/GA, 2018 OI traced, 2025-26 OI AIS proxy).
"""
import json
import numpy as np
from shapely.geometry import shape, Point, MultiPoint
from shapely.ops import unary_union
import mh370lib as L

C_LO, C_HI = 1.476, 1.490
D0 = 86400
WIN_CORE = (D0 + 20 * 60 + 15, D0 + 21 * 60 + 10)
WIN_EXT = (D0 + 19 * 60 + 50, D0 + 22 * 60 + 5)


def load(f):
    g = json.load(open("osm_layers/" + f))
    return unary_union([shape(ft["geometry"]) for ft in g["features"] if ft.get("geometry")])


COV = {
    "ATSB 2014-17": load("atsb-2014-2017-all-coverage.geojson"),
    "OI 2018": load("oi-2018-coverage-traced.geojson"),
    "OI 2025-26 (AIS proxy)": load("oi-2025-ship.geojson"),
}


def arc_grid(lat_lo, lat_hi, max_off_nm, d_lat=0.02, d_off_nm=2.0):
    t7, b7 = L.T_ARC["00:19"]
    lats = np.arange(lat_lo, lat_hi + 1e-9, d_lat)
    lons = L.arc_lon(t7, b7, lats, 0.0)
    pts = []
    for i, (la, lo) in enumerate(zip(lats, lons)):
        if np.isnan(lo):
            continue
        j = min(i + 1, len(lats) - 1)
        k = max(i - 1, 0)
        tb = float(L.gc_bearing(lats[k], lons[k], lats[j], lons[j]))
        for off in np.arange(-max_off_nm, max_off_nm + 1e-9, d_off_nm):
            pla, plo = L.gc_dest(la, lo, tb + 90.0, off * 1852.0)   # +off = east/outside of arc
            pts.append((float(la), float(off), float(pla), float(plo)))
    return pts


CANDS = [
    # name, arrival (s since 7 Mar 00:00), bearing, sigma (deg), source
    ("LANL E1 (Stead 2014)", D0 + 51 * 60 + 58.0, 246.9, 1.0, "LA-UR-14-24972 / LA-UR-14-25015"),
    ("LANL cluster 3 / Godfrey Group A", D0 + 39 * 60 + 39.0, 275.5, 0.75, "LA-UR-14-28179; Godfrey 2016"),
    ("Anderson Group A 280.69", D0 + 39 * 60 + 40.0, 280.69, 0.75, "Godfrey 2016 quoting E. Anderson"),
    ("Anderson Group A 267.2", D0 + 39 * 60 + 44.5, 267.2, 0.75, "Godfrey 2016 quoting E. Anderson"),
    ("Kadri 00:39:02 268.24", D0 + 39 * 60 + 2.0, 268.24, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:38:29 261.24", D0 + 38 * 60 + 29.0, 261.24, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:39:53 256.77", D0 + 39 * 60 + 53.0, 256.77, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:40:34 303.28", D0 + 40 * 60 + 34.0, 303.28, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:42:02 253.66", D0 + 42 * 60 + 2.0, 253.66, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:48:55 291.13", D0 + 48 * 60 + 55.0, 291.13, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:49:58 260.41", D0 + 49 * 60 + 58.0, 260.41, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:52:50 274.84", D0 + 52 * 60 + 50.0, 274.84, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:53:31 257.58", D0 + 53 * 60 + 31.0, 257.58, 0.4, "Kadri 2024 Table 1"),
    ("Kadri 00:54:30 306.18", D0 + 54 * 60 + 30.0, 306.18, 0.4, "Kadri 2024 Table 1"),
]


def main(max_off=25.0):
    grid = arc_grid(-42.5, -18.0, max_off)
    P = np.array([(g[2], g[3]) for g in grid])
    dist_km = np.array([L.vincenty_inverse(L.HA01_C[0], L.HA01_C[1], la, lo)[0] for la, lo in P]) / 1e3
    brg = np.array([L.vincenty_inverse(L.HA01_C[0], L.HA01_C[1], la, lo)[1] for la, lo in P])
    results = []
    for name, ta, b, sb, src in CANDS:
        rec = {"name": name, "arrival": L.hms(ta), "bearing": b, "sigma": sb, "source": src}
        for tag, nsig in (("1sig", 1.0), ("1.5sig", 1.5)):
            for wtag, win in (("core", WIN_CORE), ("ext", WIN_EXT)):
                t_imp_lo = ta - dist_km / C_LO      # slowest sound -> earliest impact
                t_imp_hi = ta - dist_km / C_HI
                ok = (np.abs((brg - b + 180) % 360 - 180) <= nsig * sb) & (t_imp_hi >= win[0]) & (t_imp_lo <= win[1])
                sel = [grid[i] for i in np.where(ok)[0]]
                key = f"{tag}_{wtag}"
                if not sel:
                    rec[key] = None
                    continue
                lats = [s[0] for s in sel]
                offs = [s[1] for s in sel]
                pts = MultiPoint([Point(s[3], s[2]) for s in sel])
                hull = pts.convex_hull.buffer(0.02)
                inside = {k: float(hull.intersection(v).area / hull.area) for k, v in COV.items()}
                frac_any = float(hull.intersection(unary_union(list(COV.values()))).area / hull.area)
                rec[key] = {
                    "arc_lat_range": [round(min(lats), 2), round(max(lats), 2)],
                    "offset_nm_range": [min(offs), max(offs)],
                    "n_cells": len(sel),
                    "centroid": [round(hull.centroid.y, 3), round(hull.centroid.x, 3)],
                    "fraction_inside_coverage": inside,
                    "fraction_inside_any": round(frac_any, 3),
                    "hull_wkt": hull.simplify(0.01).wkt,
                }
        results.append(rec)
    json.dump(results, open("acoustic_gate.json", "w"), indent=1)
    print(f"impact window core {L.hms(WIN_CORE[0])}-{L.hms(WIN_CORE[1])}, ext {L.hms(WIN_EXT[0])}-{L.hms(WIN_EXT[1])}; c={C_LO}-{C_HI} km/s; arc +/-{max_off} NM")
    for r in results:
        line = f"{r['name']:34s} {r['arrival']} {r['bearing']:7.2f}+/-{r['sigma']:<4} "
        for key in ("1sig_core", "1sig_ext", "1.5sig_ext"):
            v = r[key]
            line += f"| {key}: " + ("none" if v is None else f"{v['arc_lat_range'][0]:.2f}..{v['arc_lat_range'][1]:.2f}S off {v['offset_nm_range'][0]:+.0f}..{v['offset_nm_range'][1]:+.0f}NM searched {v['fraction_inside_any']:.2f} ")
        print(line)


if __name__ == "__main__":
    main()
