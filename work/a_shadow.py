"""Joint bathymetric acoustic-shadow map for the hydrophones that were recording on
8 March 2014 (HA01 Cape Leeuwin; OHASISBIO SSEIR, SWAMS, NCRO, WKER, MAD - NEAMS was
lost on recovery; HA08S was masked by airgun noise).

For each grid source point we test the great-circle path to every receiver: a path is
counted as obstructed when >= OBS_KM of it (excluding the first 10 km and the last
80 km near the receiver slope) is shallower than Z_BLOCK (SOFAR-axis proxy).
Outputs work/shadow_map.npz and a summary along the 7th arc.
"""
import json
import numpy as np
import mh370lib as L

E = np.load("etopo_3min.npz")
ELAT, ELON, EZ = E["lat"], E["lon"], E["z"]
REC = {
    "HA01": L.HA01_C,
    "SSEIR": (-(33 + 30.98 / 60), 70 + 52.57 / 60),
    "SWAMS": (-(42 + 58.53 / 60), 74 + 31.49 / 60),
    "NCRO": (-(41 + 14.93 / 60), 53 + 5.05 / 60),
    "WKER": (-(46 + 37.07 / 60), 60 + 34.20 / 60),
    "MAD": (-(26 + 4.99 / 60), 58 + 8.40 / 60),
    "NEAMS (lost)": (-(31 + 34.12 / 60), 83 + 11.36 / 60),
}
Z_BLOCK = -1500.0
OBS_KM = 20.0


def depth(lat, lon):
    i = np.clip(np.round((lat - ELAT[0]) / 0.05).astype(int), 0, len(ELAT) - 1)
    j = np.clip(np.round((lon - ELON[0]) / 0.05).astype(int), 0, len(ELON) - 1)
    return EZ[i, j]


def obstructed(lat, lon, rec, step=5e3):
    la, lo, s = L.gc_points(lat, lon, rec[0], rec[1], step)
    keep = (s > 10e3) & (s < s[-1] - 80e3)
    # outside the ETOPO subset (west of 60E) -> treated as deep (conservative: not obstructed)
    inside = (lo >= ELON[0]) & (lo <= ELON[-1]) & (la >= ELAT[0]) & (la <= ELAT[-1])
    z = np.where(inside, depth(la, lo), -5000.0)
    shallow = (z > Z_BLOCK) & keep
    return float(shallow.sum() * step / 1e3)


def main():
    lats = np.arange(-42.0, -19.95, 0.25)
    lons = np.arange(80.0, 106.01, 0.25)
    names = list(REC)
    obs = np.zeros((len(names), len(lats), len(lons)))
    for k, n in enumerate(names):
        for i, la in enumerate(lats):
            for j, lo in enumerate(lons):
                if depth(np.array([la]), np.array([lo]))[0] > -1000:
                    obs[k, i, j] = np.nan
                    continue
                obs[k, i, j] = obstructed(la, lo, REC[n])
    np.savez_compressed("shadow_map.npz", lats=lats, lons=lons, obs=obs, names=np.array(names))
    operating = [k for k, n in enumerate(names) if n != "NEAMS (lost)"]
    blocked = obs[operating] >= OBS_KM
    n_open = np.sum(~blocked, axis=0)
    # along the arc
    t7, b7 = L.T_ARC["00:19"]
    rows = []
    for la in np.arange(-41.5, -20.0, 0.5):
        lo = L.arc_lon(t7, b7, [la], 0.0)[0]
        st = {n: obstructed(la, lo, REC[n]) for n in names}
        rows.append({"lat": float(la), "lon": float(lo), **{f"obs_km_{n}": v for n, v in st.items()},
                     "n_open_operating": int(sum(1 for n in names if n != "NEAMS (lost)" and st[n] < OBS_KM))})
    json.dump(rows, open("shadow_arc.json", "w"), indent=1)
    print("lat     lon     " + "  ".join(f"{n[:6]:>6s}" for n in names) + "  open(operating)")
    for r in rows:
        print(f"{r['lat']:6.1f} {r['lon']:7.2f} " + "  ".join(f"{r['obs_km_'+n]:6.0f}" for n in names) + f"   {r['n_open_operating']}")


if __name__ == "__main__":
    main()
