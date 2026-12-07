"""Near-arc evidence synthesis by 7th-arc latitude band (0.5 deg), with explicit,
switchable evidence lines, followed by the seabed-search null.

Evidence lines
  SAT   satellite-path likelihood from the 114 'Blowing in the Wind' runs (this work's
        re-analysis, work/bitw_analysis.json): chi2 = 5 (RMS_BTO/29.6)^2 + 5 (SD_BFO/4.3)^2,
        marginalised over runs whose 7th-arc crossing falls in the band (max over runs,
        i.e. a profile likelihood). Variant SAT_DRIFT uses the BFO SD after removing a
        linear trend (post-reboot oscillator drift allowed).
  DRIFT_OSM   open-search-map drift ensemble posterior (OSCAR/BRAN/HYCOM x MERRA2/CCMP).
  DRIFT_CSIRO Gaussian centred 35.6S, sd 1.5 deg (Griffin & Oke 2017 point estimate).
  AERIAL      probability the 2014 aerial search missed the debris field (POD 0.5),
              open-search-map traced charts.
  SEARCH      fraction of the +/-15 NM near-arc band covered by sonar (2014-17 ATSB/GA,
              OI 2018 traced, OI 2025-26 AIS proxy) x POD (0.95 / 0.85 / 0.85); OI's
              undocumented 2018 work at 24.9-26.3S is counted at half coverage.
"""
import json
import numpy as np
from shapely.geometry import shape, LineString
from shapely.ops import unary_union
import mh370lib as L

BANDS = np.arange(-41.5, -17.49, 0.5)   # band centres


def load(f):
    g = json.load(open("osm_layers/" + f))
    return unary_union([shape(ft["geometry"]) for ft in g["features"] if ft.get("geometry")])


def near_arc_band(lat_c, half_nm=15.0):
    t7, b7 = L.T_ARC["00:19"]
    lats = np.linspace(lat_c - 0.25, lat_c + 0.25, 11)
    lons = L.arc_lon(t7, b7, lats, 0.0)
    line = LineString(list(zip(lons, lats)))
    # degrees buffer: convert NM to deg of latitude, scale lon by cos(lat)
    d = half_nm * 1852 / 111195.0
    # anisotropic buffer approximation: scale x by 1/cos(lat)
    k = 1 / np.cos(np.radians(lat_c))
    from shapely import affinity
    line_s = affinity.scale(line, xfact=1 / k, yfact=1.0, origin=(lons.mean(), lats.mean()))
    poly = affinity.scale(line_s.buffer(d), xfact=k, yfact=1.0, origin=(lons.mean(), lats.mean()))
    return poly


def coverage_table():
    cov = {"ATSB": (load("atsb-2014-2017-all-coverage.geojson"), 0.95),
           "OI18": (load("oi-2018-coverage-traced.geojson"), 0.85),
           "OI25": (load("oi-2025-ship.geojson"), 0.85)}
    rows = []
    for lc in BANDS:
        poly = near_arc_band(lc)
        miss = 1.0
        fr = {}
        for k, (g, pod) in cov.items():
            f = poly.intersection(g).area / poly.area
            fr[k] = f
            miss *= (1 - pod * f)
        if -26.3 <= lc <= -24.9 and fr["OI18"] < 0.5:  # undocumented OI 2018 lines (AIS)
            miss *= (1 - 0.85 * 0.5)
        rows.append({"lat": float(lc), **{f"frac_{k}": round(v, 3) for k, v in fr.items()},
                     "p_missed_by_sonar": round(miss, 3)})
    return rows


def sat_likelihood(use_detrended=False, sig_bto=29.6, sig_bfo=4.3):
    runs = json.load(open("bitw_analysis.json"))
    L_band = np.full(len(BANDS), 1e-300)
    for r in runs:
        lat = r.get("arc7_lat_0ft")
        if lat is None or r["rms_btor"] is None or r["sd_bfor"] is None:
            continue
        sd = r.get("sd_bfor_detrended") if use_detrended and r.get("sd_bfor_detrended") is not None else r["sd_bfor"]
        chi2 = 5 * (r["rms_btor"] / sig_bto) ** 2 + 5 * (sd / sig_bfo) ** 2
        k = int(np.argmin(np.abs(BANDS - lat)))
        L_band[k] = max(L_band[k], np.exp(-0.5 * chi2))
    # smooth by neighbouring bands (runs are sparse in latitude)
    s = np.convolve(L_band, [0.25, 0.5, 0.25], mode="same")
    return s / s.sum()


def osm_series(key):
    if key == "drift":
        d = json.load(open("osm/j_drift-ensemble.json"))["ensemble"]
        lat, p = np.array(d["lat"]), np.array(d["posterior"])
    elif key == "aerial":
        d = json.load(open("osm/j_aerial-2014.json"))["rows"]
        lat = np.array([r["lat"] for r in d])
        p = np.array([r["missed_pod_0.5"] for r in d])
    v = np.interp(BANDS, lat[::-1] if lat[0] > lat[-1] else lat, p[::-1] if lat[0] > lat[-1] else p)
    return v


def main():
    cov = coverage_table()
    miss = np.array([c["p_missed_by_sonar"] for c in cov])
    sat = sat_likelihood(False)
    sat_d = sat_likelihood(True)
    drift_osm = osm_series("drift") + 1e-4
    drift_osm /= drift_osm.sum()
    drift_csiro = np.exp(-0.5 * ((BANDS + 35.6) / 1.5) ** 2)
    drift_csiro /= drift_csiro.sum()
    aerial = osm_series("aerial")
    # BFO *level* penalty: the BitW SAT term uses only the BFO SD (bias free). The mean BFO
    # residual vs 7th-arc latitude comes from this work's wind-free path scan
    # (work/path_scan.json); sigma_b = size of post-18:25 bias shift considered plausible.
    ps = sorted(json.load(open("path_scan.json")), key=lambda r: r["arc7_lat"])
    mean_at = np.interp(BANDS, [r["arc7_lat"] for r in ps], [r["bfo_mean"] for r in ps])
    lvl5 = np.exp(-0.5 * (mean_at / 5.0) ** 2)
    lvl10 = np.exp(-0.5 * (mean_at / 10.0) ** 2)
    scen = {
        "S1 sat x driftOSM x aerial": sat * drift_osm * aerial,
        "S2 sat x driftCSIRO x aerial": sat * drift_csiro * aerial,
        "S3 sat(drift-allowed BFO) x driftOSM x aerial": sat_d * drift_osm * aerial,
        "S4 sat only": sat.copy(),
        "S5 sat(drift-allowed BFO) only": sat_d.copy(),
        "S6 driftOSM x aerial only": drift_osm * aerial,
        "S7 sat x BFO-level(5 Hz)": sat * lvl5,
        "S8 sat x BFO-level(5 Hz) x driftOSM x aerial": sat * lvl5 * drift_osm * aerial,
        "S9 sat x BFO-level(10 Hz) x driftOSM x aerial": sat * lvl10 * drift_osm * aerial,
    }
    out = {"bands": BANDS.tolist(), "coverage": cov, "sat": sat.tolist(), "sat_drift_allowed": sat_d.tolist(),
           "drift_osm": drift_osm.tolist(), "drift_csiro": drift_csiro.tolist(), "aerial_missed": aerial.tolist(),
           "scenarios": {}}
    print("lat    sonar_miss  sat    satD   drOSM  drCSI  aerial")
    for i, b in enumerate(BANDS):
        print(f"{b:6.1f}  {miss[i]:6.3f}  {sat[i]:.3f}  {sat_d[i]:.3f}  {drift_osm[i]:.3f}  {drift_csiro[i]:.3f}  {aerial[i]:.2f}")
    for name, prior in scen.items():
        prior = prior / prior.sum()
        post = prior * miss
        p_missed_total = post.sum()
        post /= post.sum()
        order = np.argsort(post)[::-1]
        top = [(float(BANDS[k]), round(float(post[k]), 3)) for k in order[:6]]
        out["scenarios"][name] = {"prior": prior.tolist(), "posterior": post.tolist(),
                                  "p_search_missed_overall": float(p_missed_total), "top_bands": top}
        print(f"\n{name}: P(all searches missed | prior) = {p_missed_total:.3f}; top residual bands {top}")
    json.dump(out, open("synthesis.json", "w"), indent=1)


if __name__ == "__main__":
    main()
