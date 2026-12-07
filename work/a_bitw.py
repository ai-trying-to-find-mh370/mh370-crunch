"""Re-analysis of the 'Blowing in the Wind' (Godfrey/Ulich/Iannello 2019) run tables.

For every run: clean OCR, project the 00:11 position along its final track to the
7th arc (00:19:29 BTO, sea level and 20 kft), and compute the BFO residual scatter
that would remain if a linear-in-time BFO bias drift were allowed (SD*sqrt(1-CC^2)),
plus the drift rate that this implies.
"""
import csv
import json
import numpy as np
import mh370lib as L

T_HS = np.array([19 * 3600 + 41 * 60 + 3, 20 * 3600 + 41 * 60 + 5, 21 * 3600 + 41 * 60 + 27,
                 22 * 3600 + 41 * 60 + 22, 86400 + 11 * 60]) / 3600.0
SD_T = np.std(T_HS)  # population SD of the 5 handshake times (h)


def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v


def clean_sd(v):
    # OCR dropped decimal points in a few cells (e.g. 5999 for 5.999)
    if v is None:
        return None
    while v > 60:
        v /= 10.0
    return v


def arc_crossing(lat, lon, trk, tsec, bto, h=0.0):
    s = np.linspace(-150e3, 250e3, 801)
    la, lo = L.gc_dest(lat, lon, trk, s)
    d = L.bto_model(np.full(s.shape, tsec), la, lo, h, L.BTO_BIAS_R1200) - bto
    idx = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
    if len(idx) == 0:
        return None
    i = idx[0]
    f = d[i] / (d[i] - d[i + 1])
    return float(la[i] + f * (la[i + 1] - la[i])), float(lo[i] + f * (lo[i + 1] - lo[i])), float(s[i] + f * (s[i + 1] - s[i]))


def main():
    rows = list(csv.DictReader(open("bitw_runs.csv")))
    t7, b7 = L.T_ARC["00:19"]
    out = []
    for r in rows:
        name = r["file"].replace("MH370 Flight Path Model V19.2 RG ", "")
        lat11, lon11, trk11 = num(r["00:11:00 UTC Latitude"]), num(r["00:11:00 UTC Longitude"]), num(r["00:11:00 UTC Track"])
        if None in (lat11, lon11, trk11):
            continue
        sdb = clean_sd(num(r["STDEV BFOR"]))
        cc = num(r["CC BFOR vs Time"])
        rms_bto = num(r["RMS BTOR"])
        if rms_bto is not None and rms_bto > 2000:
            rms_bto /= 100.0  # OCR lost a decimal point
        x0 = arc_crossing(lat11, lon11, trk11, t7, b7, 0.0)
        x20 = arc_crossing(lat11, lon11, trk11, t7, b7, 20000 * 0.3048)
        rec = {
            "run": name, "mode": r["Lateral Navigation Mode"], "speed": r["Air Speed Mode"],
            "FL": num(r["Flight Level"]), "bearing": num(r["Initial Bearing (degT)"]) or num(r["Initial Bearing (degM)"]),
            "start_lat": num(r["Start Latitude"]), "start_lon": num(r["Start Longitude"]),
            "lat1941": num(r["19:41:03 UTC Latitude"]), "lon1941": num(r["19:41:03 UTC Longitude"]),
            "lat0011": lat11, "lon0011": lon11, "trk0011": trk11,
            "rms_btor": rms_bto, "sd_bfor": sdb, "cc_bfor_t": cc, "rms_gse": num(r["RMS GSE"]),
            "arc7_lat_0ft": x0[0] if x0 else None, "arc7_lon_0ft": x0[1] if x0 else None,
            "arc7_lat_20k": x20[0] if x20 else None, "arc7_lon_20k": x20[1] if x20 else None,
        }
        if sdb is not None and cc is not None:
            rec["sd_bfor_detrended"] = sdb * np.sqrt(max(0.0, 1 - cc * cc))
            rec["implied_drift_hz_per_h"] = cc * sdb / SD_T
        out.append(rec)
    json.dump(out, open("bitw_analysis.json", "w"), indent=1)
    print(f"{len(out)} runs; SD of handshake times = {SD_T:.3f} h")
    hdr = f"{'run':38s} {'RMS_BTO':>7s} {'SD_BFO':>6s} {'CC':>6s} {'SDdet':>6s} {'drift':>6s} {'arc7lat':>8s} {'arc7lon':>8s} {'start':>14s}"
    print(hdr)
    for rec in sorted(out, key=lambda z: (z["rms_btor"] or 1e9)):
        print(f"{rec['run'][:38]:38s} {rec['rms_btor'] or float('nan'):7.1f} {rec['sd_bfor'] or float('nan'):6.2f} "
              f"{rec['cc_bfor_t'] if rec['cc_bfor_t'] is not None else float('nan'):6.2f} "
              f"{rec.get('sd_bfor_detrended', float('nan')):6.2f} {rec.get('implied_drift_hz_per_h', float('nan')):6.2f} "
              f"{rec['arc7_lat_0ft'] or float('nan'):8.2f} {rec['arc7_lon_0ft'] or float('nan'):8.2f} "
              f"{rec['start_lat'] or float('nan'):6.2f},{rec['start_lon'] or float('nan'):6.2f}")


if __name__ == "__main__":
    main()
