"""HA01 (Cape Leeuwin) geometry vs the 7th arc.

1. For arc points (sea level, 00:19:29 BTO) every 0.1 deg latitude: bearing and
   geodesic distance from the HA01 triad centroid, bathymetric profile statistics
   along the great circle (ETOPO1 sampled at 3'), and HA01 arrival-time windows for an
   impact between 00:19:37 and 00:21:30 for several SOFAR group speeds.
2. Each published HA01 candidate (time, bearing) is intersected with the arc and the
   impact time it implies is computed, then compared with the physically allowed
   impact window.
"""
import json
import numpy as np
import mh370lib as L

E = np.load("etopo_3min.npz")
ELAT, ELON, EZ = E["lat"], E["lon"], E["z"]


def depth(lat, lon):
    i = np.clip(np.round((lat - ELAT[0]) / 0.05).astype(int), 0, len(ELAT) - 1)
    j = np.clip(np.round((lon - ELON[0]) / 0.05).astype(int), 0, len(ELON) - 1)
    return EZ[i, j]


T0 = 86400 + 19 * 60 + 37.443     # last transmission (00:19:37)
T_LATE = 86400 + 21 * 60 + 30.0   # generous latest impact (no IFE log-on by ~00:21)
SPEEDS = [1.466, 1.476, 1.484, 1.490]  # km/s: LANL array phase speed .. WOA SOFAR estimates


def arc_points(lat_from=-42.0, lat_to=-18.0, step=0.1):
    t7, b7 = L.T_ARC["00:19"]
    lats = np.round(np.arange(lat_from, lat_to + 1e-9, step), 3)
    lons = L.arc_lon(t7, b7, lats, 0.0)
    return lats, lons


def path_stats(lat, lon, rec=L.HA01_C):
    la, lo, s = L.gc_points(lat, lon, rec[0], rec[1], 5e3)
    z = depth(la, lo)
    keep = (s > 10e3) & (s < s[-1] - 80e3)   # ignore source area and the HA01 slope
    zk = z[keep]
    return {
        "min_depth_m": float(-zk.max()) if keep.any() else None,
        "frac_shallower_2000": float(np.mean(zk > -2000)) if keep.any() else None,
        "frac_shallower_3000": float(np.mean(zk > -3000)) if keep.any() else None,
        "frac_shallower_1500": float(np.mean(zk > -1500)) if keep.any() else None,
    }


def hms(t):
    return L.hms(t)


def main():
    lats, lons = arc_points()
    rows = []
    for la, lo in zip(lats, lons):
        if np.isnan(lo):
            continue
        d_m, az_src_to_rec = L.vincenty_inverse(la, lo, *L.HA01_C)
        _, brg = L.vincenty_inverse(L.HA01_C[0], L.HA01_C[1], la, lo)
        st = path_stats(la, lo)
        r = {"lat": float(la), "lon": float(lo), "dist_km": float(d_m / 1e3), "bearing_from_HA01": float(brg)}
        r.update(st)
        for c in SPEEDS:
            tt = d_m / 1e3 / c
            r[f"arr_early_{c}"] = T0 + tt
            r[f"arr_late_{c}"] = T_LATE + tt
        rows.append(r)
    json.dump(rows, open("acoustic_arc_geometry.json", "w"), indent=1)

    print("lat    lon     dist_km  brg_HA01  minDepth  f<3000  f<2000  arrival window @1.484 km/s")
    for r in rows:
        if abs(r["lat"] * 10 % 10) < 1e-6 or abs(r["lat"] * 10 % 5) < 1e-6:
            print(f"{r['lat']:6.1f} {r['lon']:7.2f} {r['dist_km']:8.0f} {r['bearing_from_HA01']:8.2f} "
                  f"{r['min_depth_m']:8.0f} {r['frac_shallower_3000']:6.2f} {r['frac_shallower_2000']:6.2f}  "
                  f"{hms(r['arr_early_1.484'])}-{hms(r['arr_late_1.484'])}")

    # published candidates: (label, arrival s since 7 Mar 00:00, bearing, bearing sigma)
    cands = [
        ("LANL/Stead E1 (HA01 00:51:58, 246.9)", 86400 + 51 * 60 + 58, 246.9, 1.0),
        ("Kadri 2024 (00:39:02, 268.24)", 86400 + 39 * 60 + 2, 268.24, 0.4),
        ("Godfrey Group A / LANL c3 (00:39:39, 275.5)", 86400 + 39 * 60 + 39, 275.5, 0.75),
        ("Anderson Group A comp. (00:39:44.5, 267.2)", 86400 + 39 * 60 + 44.5, 267.2, 0.75),
        ("Anderson Group A comp. (00:39:40, 280.69)", 86400 + 39 * 60 + 40, 280.69, 0.75),
        ("Kadri 2024 (00:54:30, 306.18)", 86400 + 54 * 60 + 30, 306.18, 0.4),
        ("Kadri 2024 (00:52:50, 274.84)", 86400 + 52 * 60 + 50, 274.84, 0.4),
        ("Kadri 2024 (00:42:02, 253.66)", 86400 + 42 * 60 + 2, 253.66, 0.4),
        ("Kadri 2024 (00:49:58, 260.41)", 86400 + 49 * 60 + 58, 260.41, 0.4),
        ("Kadri 2024 (00:40:34, 303.28)", 86400 + 40 * 60 + 34, 303.28, 0.4),
        ("Kadri 2024 (00:48:55, 291.13)", 86400 + 48 * 60 + 55, 291.13, 0.4),
        ("Kadri 2024 (00:53:31, 257.58)", 86400 + 53 * 60 + 31, 257.58, 0.4),
        ("Kadri 2024 (00:38:29, 261.24)", 86400 + 38 * 60 + 29, 261.24, 0.4),
        ("Kadri 2024 (00:39:53, 256.77)", 86400 + 39 * 60 + 53, 256.77, 0.4),
    ]
    brgs = np.array([r["bearing_from_HA01"] for r in rows])
    out = []
    print("\nCandidate -> arc intersection and implied impact time (00:19:37 .. ~00:21:30 allowed)")
    for name, ta, b, sb in cands:
        k = int(np.argmin(np.abs(brgs - b)))
        if abs(brgs[k] - b) > 0.5:
            print(f"  {name}: bearing does not intersect arc 18-42S (closest {brgs[k]:.1f} at {rows[k]['lat']}S)")
            out.append({"name": name, "intersects": False})
            continue
        r = rows[k]
        # bearing uncertainty -> latitude span along arc
        span = [rows[j]["lat"] for j in range(len(rows)) if abs(brgs[j] - b) <= sb]
        res = {"name": name, "intersects": True, "arc_lat": r["lat"], "arc_lon": r["lon"], "dist_km": r["dist_km"],
               "lat_span": [min(span), max(span)] if span else None}
        txt = []
        for c in SPEEDS:
            ti = ta - r["dist_km"] / c
            res[f"impact_{c}"] = ti
            txt.append(f"{c}:{hms(ti)}")
        ok = [c for c in SPEEDS if T0 - 1 <= res[f"impact_{c}"] <= T_LATE]
        res["consistent_speeds"] = ok
        # speed needed for impact exactly in window
        res["speed_needed_kms"] = [r["dist_km"] / (ta - T_LATE), r["dist_km"] / (ta - T0)]
        out.append(res)
        print(f"  {name}: arc {r['lat']:.2f}S {r['lon']:.2f}E (span {res['lat_span']}), {r['dist_km']:.0f} km; impact "
              + ", ".join(txt) + f"; needs c in [{res['speed_needed_kms'][0]:.3f},{res['speed_needed_kms'][1]:.3f}] km/s")
    json.dump(out, open("acoustic_candidates.json", "w"), indent=1)


if __name__ == "__main__":
    main()
