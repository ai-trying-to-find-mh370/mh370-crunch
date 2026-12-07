"""Figures for findings/ (system python3: numpy + matplotlib only)."""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly
import mh370lib as L

OUT = "../findings/figures"
os.makedirs(OUT, exist_ok=True)
T7, B7 = L.T_ARC["00:19"]



def hms_to_s(s):
    h, m, x = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)

def arc_line(lat0=-42, lat1=-15, step=0.25):
    la = np.arange(lat0, lat1 + 1e-9, step)
    lo = np.array([L.arc_lon(T7, B7, [x], 0.0)[0] for x in la])
    return la, lo


def gj(name):
    return json.load(open(f"osm_layers/{name}.geojson"))["features"]


def _rings(c):
    if isinstance(c[0], (int, float)):
        return []
    if isinstance(c[0][0], (int, float)):
        return [c]
    out = []
    for x in c:
        out += _rings(x)
    return out


def draw_poly(ax, geom, **kw):
    # exterior and holes are both drawn filled; acceptable at this map scale
    for ring in _rings(geom["coordinates"]):
        if len(ring) >= 3:
            ax.add_patch(MPoly(np.array([p[:2] for p in ring], float), closed=True, **kw))


def fig_map():
    E = np.load("etopo_3min.npz")
    lat, lon, z = E["lat"], E["lon"], E["z"]
    sl = (lat >= -43) & (lat <= -15)
    so = (lon >= 78) & (lon <= 110)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.contourf(lon[so], lat[sl], z[np.ix_(sl, so)], levels=[-7000, -5000, -4000, -3000, -2000, -1000, 0],
                cmap="Blues_r", alpha=0.6)
    ax.contourf(lon[so], lat[sl], z[np.ix_(sl, so)], levels=[0, 9000], colors=["#c8b88a"])
    for f in gj("atsb-2014-2017-all-coverage"):
        draw_poly(ax, f["geometry"], fc="#7f7f7f", ec="none", alpha=0.55)
    for f in gj("oi-2018-coverage-traced"):
        draw_poly(ax, f["geometry"], fc="#9467bd", ec="none", alpha=0.45)
    for f in gj("oi-2025-ship"):
        draw_poly(ax, f["geometry"], fc="#d62728", ec="none", alpha=0.5)
    la, lo = arc_line()
    ax.plot(lo, la, "k-", lw=1.5, label="7th arc (this work, sea level)")
    # corridors proposed here
    for (a, b, c, lab) in [(-26.5, -24.0, "#2ca02c", "C1 north end 24.0-26.5S"),
                           (-40.8, -39.45, "#ff7f0e", "C2 SW terminus 39.45-40.8S"),
                           (-21.6, -20.2, "#17becf", "C3 20.2-21.6S (drift/BFO-drift case)")]:
        m = (la >= a) & (la <= b)
        ax.plot(lo[m], la[m], "-", color=c, lw=9, alpha=0.7, label=lab, solid_capstyle="butt")
    pts = {"V16.1 (Godfrey)": (-38.1866, 88.0366), "UGIB 2020": (-34.2342, 93.7875), "CSIRO": (-35.6, 92.8),
           "LANL": (-40.4, 83.0), "WSPR 2023": (-29.128, 99.934), "BitW ROI2": (-28.9, 99.2),
           "Bennett": (-37.57, 88.99), "Data Alignment": (-34.86, 93.107)}
    for k, (y, x) in pts.items():
        ax.plot(x, y, "k^", ms=6)
        ax.annotate(k, (x, y), xytext=(4, 3), textcoords="offset points", fontsize=7)
    runs = json.load(open("bitw_analysis.json"))
    bl = [(r["arc7_lon_0ft"], r["arc7_lat_0ft"]) for r in runs if r.get("arc7_lat_0ft")]
    ax.scatter(*zip(*bl), s=10, c="m", zorder=5, label="BitW run 7th-arc crossings (re-derived)")
    ax.plot(83.11, -40.42, "r*", ms=14, label="HA01 E1 gate locus (weak)")
    ax.add_patch(plt.Rectangle((0, 0), 0, 0, fc="#7f7f7f", alpha=0.55, label="ATSB/GA 2014-17 sonar"))
    ax.add_patch(plt.Rectangle((0, 0), 0, 0, fc="#9467bd", alpha=0.45, label="OI 2018 (traced)"))
    ax.add_patch(plt.Rectangle((0, 0), 0, 0, fc="#d62728", alpha=0.5, label="OI 2025-26 (AIS footprint)"))
    ax.set_xlim(78, 110)
    ax.set_ylim(-43, -15)
    ax.set_aspect(1 / np.cos(np.radians(30)))
    ax.set_xlabel("Longitude (E)")
    ax.set_ylabel("Latitude")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.5)
    ax.set_title("7th arc, searched seabed, published end points and corridors proposed here")
    fig.savefig(f"{OUT}/map_overview.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


def fig_path_scan():
    ps = json.load(open("path_scan.json"))
    trk = [r["trk0"] for r in ps]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(trk, [r["bfo_mean"] for r in ps], "o-", label="BFO residual mean (bias level)")
    ax.plot(trk, [r["bfo_sd"] for r in ps], "s-", label="BFO residual SD (shape)")
    ax.plot(trk, [r["bfo_slope_hz_per_h"] for r in ps], "^-", label="BFO residual slope (Hz/h)")
    ax.plot(trk, [r["rms_bto"] / 10 for r in ps], "k:", label="RMS BTO residual / 10 (us)")
    ax.axhline(0, color="grey", lw=0.8)
    ax.axhspan(-4.3, 4.3, color="grey", alpha=0.12, label="+/-4.3 Hz (DSTG 20-flight BFO SD)")
    ax.set_xlabel("Initial great-circle track at 19:41 (deg T)")
    ax.set_ylabel("Hz")
    sec = ax.secondary_xaxis("top")
    sec.set_xticks(trk[::2])
    sec.set_xticklabels([f"{r['arc7_lat']:.1f}" for r in ps[::2]], fontsize=7)
    sec.set_xlabel("7th-arc crossing latitude")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    ax.set_title("Wind-free great-circle families fitted to 5 BTOs: BFO level vs shape")
    fig.savefig(f"{OUT}/path_scan_bfo.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


def fig_bitw():
    runs = [r for r in json.load(open("bitw_analysis.json")) if r.get("arc7_lat_0ft") and r["sd_bfor"] < 100
            and r["rms_btor"] < 500 and r.get("sd_bfor_detrended") is not None]
    fig, axs = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    for ax, key, lab in [(axs[0], "sd_bfor", "BFO SD (raw)"), (axs[1], "sd_bfor_detrended", "BFO SD after linear detrend")]:
        sc = ax.scatter([r["arc7_lat_0ft"] for r in runs], [r["rms_btor"] for r in runs],
                        c=[r[key] for r in runs], cmap="viridis_r", vmin=1.5, vmax=9, s=28)
        ax.axhline(29.6, color="r", ls="--", lw=1, label="BTO noise 29.6 us")
        ax.set_xlabel("7th-arc crossing latitude")
        ax.grid(alpha=0.3)
        ax.set_title(lab)
        ax.set_ylim(0, 200)
        plt.colorbar(sc, ax=ax, label="Hz")
    axs[0].set_ylabel("RMS BTO residual (us)")
    axs[0].legend(fontsize=8)
    fig.suptitle("'Blowing in the Wind' 114 runs re-derived: fit quality vs end latitude")
    fig.savefig(f"{OUT}/bitw_fit_vs_lat.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


def fig_acoustic():
    geo = json.load(open("acoustic_arc_geometry.json"))
    gate = json.load(open("acoustic_gate.json"))
    fig, ax = plt.subplots(figsize=(10, 6))
    b = np.array([g["bearing_from_HA01"] for g in geo])
    d = np.array([g["dist_km"] for g in geo])
    for c, col in [(1.476, "#1f77b4"), (1.490, "#2ca02c")]:
        # arrival window = impact core window (00:20:15-00:21:10) + travel time
        t0 = hms_to_s("00:20:15") + d / c
        t1 = hms_to_s("00:21:10") + d / c
        ax.fill_betweenx(b, t0 / 60, t1 / 60, alpha=0.25, color=col, label=f"arc impact core window, c={c} km/s")
    for g in gate:
        t = hms_to_s(g["arrival"]) / 60
        ok = bool(g["1sig_core"])
        ax.errorbar(t, g["bearing"], yerr=g["sigma"], fmt="o" if ok else "x", color="r" if ok else "k", ms=6)
        ax.annotate(g["name"][:28], (t, g["bearing"]), xytext=(4, 2), textcoords="offset points", fontsize=6.5)
    lat = np.array([g["lat"] for g in geo])
    for la in (-20, -25, -30, -35, -40):
        k = int(np.argmin(np.abs(lat - la)))
        ax.axhline(b[k], color="grey", lw=0.5)
        ax.text(21, b[k], f"{la}S", fontsize=7, va="bottom")
    ax.set_xlabel("Arrival time at HA01 (minutes after 00:00 UTC, 8 Mar 2014)")
    ax.set_ylabel("Back-azimuth from HA01 (deg)")
    ax.set_xlim(20, 60)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(0.12, 1.0))
    ax.set_title("Published HA01 candidate events vs 7th-arc impact gate (red = passes core gate)")
    fig.savefig(f"{OUT}/acoustic_gate.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


def fig_synthesis():
    s = json.load(open("synthesis.json"))
    bands = np.array(s["bands"])
    cov = s["coverage"]
    fig, axs = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    ax = axs[0]
    w = 0.45
    ax.bar(bands, [c["frac_ATSB"] for c in cov], w, label="ATSB/GA 2014-17", color="#7f7f7f")
    ax.bar(bands, [c["frac_OI18"] for c in cov], w, bottom=[c["frac_ATSB"] for c in cov], label="OI 2018", color="#9467bd")
    ax.bar(bands, [c["frac_OI25"] for c in cov], w,
           bottom=[c["frac_ATSB"] + c["frac_OI18"] for c in cov], label="OI 2025-26 (AIS)", color="#d62728")
    ax.plot(bands, [1 - c["p_missed_by_sonar"] for c in cov], "k.-", label="effective P(detect | here)")
    ax.set_ylabel("fraction of +/-15 NM band")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    ax.set_title("Near-arc seabed coverage and residual probability by 7th-arc latitude")
    ax = axs[1]
    for k in ["S1 sat x driftOSM x aerial", "S2 sat x driftCSIRO x aerial", "S4 sat only",
              "S5 sat(drift-allowed BFO) only", "S6 driftOSM x aerial only", "S8 sat x BFO-level(5 Hz) x driftOSM x aerial"]:
        ax.plot(bands, s["scenarios"][k]["posterior"], ".-", label=k)
    ax.set_xlabel("7th-arc latitude band centre")
    ax.set_ylabel("residual posterior")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    fig.savefig(f"{OUT}/coverage_and_residual.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


def fig_shadow():
    d = np.load("shadow_map.npz")
    lats, lons, obs, names = d["lats"], d["lons"], d["obs"], list(d["names"])
    op = [k for k, n in enumerate(names) if "lost" not in n]
    k = names.index("HA01")
    nopen = np.sum(obs[op] < 20, axis=0).astype(float)
    nopen[np.isnan(obs[k])] = np.nan
    fig, axs = plt.subplots(1, 2, figsize=(13, 6), sharey=True)
    im = axs[0].pcolormesh(lons, lats, np.where(np.isnan(obs[k]), np.nan, obs[k]), cmap="magma_r", vmin=0, vmax=150, shading="auto")
    plt.colorbar(im, ax=axs[0], label="km of path shallower than 1500 m")
    axs[0].set_title("Obstruction of path to HA01 (Cape Leeuwin)")
    im = axs[1].pcolormesh(lons, lats, nopen, cmap="viridis", vmin=0, vmax=6, shading="auto")
    plt.colorbar(im, ax=axs[1], label="operating receivers with clear path (of 6)")
    axs[1].set_title("HA01 + 5 OHASISBIO sites: clear paths")
    la, lo = arc_line(-42, -20)
    for ax in axs:
        ax.plot(lo, la, "w-", lw=1.5)
        ax.set_xlabel("Longitude (E)")
        ax.grid(alpha=0.3)
    axs[0].set_ylabel("Latitude")
    fig.savefig(f"{OUT}/acoustic_shadow.png", dpi=130, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_map()
    fig_path_scan()
    fig_bitw()
    fig_acoustic()
    fig_synthesis()
    fig_shadow()
    print("ok")
