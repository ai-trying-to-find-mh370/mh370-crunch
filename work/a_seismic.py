"""Amsterdam Island (G.AIS) and Kerguelen (G.PAF) records around the MH370 end of flight.

Tests whether a single impact on the 7th arc near 40.5S could explain both the LANL
HA01 candidate (00:51:58, 246.9 deg) and the dispersed arrival Stead (LA-UR-14-24972)
saw at AIS at ~00:26:25 and dismissed as a local island source.

Outputs (work/seis_out/): band envelopes, detections, polarisation table, figures.
"""
import datetime as dt
import json
import os
import numpy as np
import mseed

OUT = "seis_out"
os.makedirs(OUT, exist_ok=True)
D0 = dt.datetime(2014, 3, 8, tzinfo=dt.timezone.utc).timestamp()   # 8 Mar 00:00 UTC (POSIX)
ORIENT = {"AIS": {"BHN": 5.6, "BHE": 95.6}, "PAF": {"BHN": 0.0, "BHE": 90.0}}


def load(sta):
    trs = {t["cha"]: t for t in mseed.read(f"seis/G.{sta}.00.BH?.night.mseed")}
    t0 = max(t["t0"] for t in trs.values())
    t1 = min(t["t0"] + len(t["data"]) / t["fs"] for t in trs.values())
    fs = trs["BHZ"]["fs"]
    n = int((t1 - t0) * fs)
    out = {}
    for c, t in trs.items():
        i0 = int(round((t0 - t["t0"]) * fs))
        out[c] = t["data"][i0:i0 + n].astype(float)
        out[c] -= out[c].mean()
    # rotate horizontals to geographic N/E
    aN, aE = np.radians(ORIENT[sta]["BHN"]), np.radians(ORIENT[sta]["BHE"])
    n_, e_ = out["BHN"], out["BHE"]
    N = n_ * np.cos(aN) + e_ * np.cos(aE)
    E = n_ * np.sin(aN) + e_ * np.sin(aE)
    return {"t0": t0 - D0, "fs": fs, "Z": out["BHZ"], "N": N, "E": E}


def bandpass(x, fs, f1, f2):
    """Zero-phase FFT band-pass with linear ramps 0.25*fc wide at each corner."""
    n = len(x)
    nfft = 1 << int(np.ceil(np.log2(n)))
    X = np.fft.rfft(x, nfft)
    f = np.fft.rfftfreq(nfft, 1 / fs)
    t1, t2 = 0.25 * f1, 0.25 * f2
    w = np.clip((f - (f1 - t1)) / (2 * t1), 0, 1) * np.clip(((f2 + t2) - f) / (2 * t2), 0, 1)
    return np.fft.irfft(X * w, nfft)[:n]


def hilbert(x):
    n = len(x)
    X = np.fft.fft(x)
    h = np.zeros(n)
    h[0] = 1
    if n % 2 == 0:
        h[n // 2] = 1
        h[1:n // 2] = 2
    else:
        h[1:(n + 1) // 2] = 2
    return np.fft.ifft(X * h)


def envelope(x):
    return np.abs(hilbert(x))


def smooth(x, n):
    k = np.ones(n) / n
    return np.convolve(x, k, mode="same")


def stalta_detect(env, fs, sta=2.0, lta=60.0, thr=3.0, dead=20.0):
    s = smooth(env, int(sta * fs))
    l = smooth(env, int(lta * fs))
    # LTA lagged so it represents the preceding background
    lag = int(lta * fs / 2)
    l = np.concatenate([np.full(lag, l[:lag].mean()), l[:-lag]])
    r = s / np.maximum(l, 1e-9)
    on = np.where((r[1:] >= thr) & (r[:-1] < thr))[0]
    picks = []
    last = -1e9
    for i in on:
        if (i - last) / fs > dead:
            j = i + int(np.argmax(r[i:i + int(dead * fs)]))
            picks.append((i / fs, float(r[j])))
            last = i
    return picks, r


def polarisation(Z, N, E, i0, i1):
    """Back-azimuth estimates for window [i0,i1): (a) horizontal principal axis (180 deg
    ambiguous), (b) Rayleigh-type retrograde test using the Hilbert transform of Z."""
    z, n, e = Z[i0:i1], N[i0:i1], E[i0:i1]
    C = np.cov(np.vstack([n, e]))
    w, v = np.linalg.eigh(C)
    vn, ve = v[:, -1]
    axis = (np.degrees(np.arctan2(ve, vn)) + 360) % 180
    lin = 1 - w[0] / w[1]
    hz = np.imag(hilbert(z))
    # radial motion that is 90 deg out of phase with vertical (elliptical) -> direction
    cn, ce = np.sum(n * hz), np.sum(e * hz)
    az_ell = (np.degrees(np.arctan2(ce, cn)) + 360) % 360
    ell_strength = np.hypot(cn, ce) / np.sqrt(np.sum(hz ** 2) * (np.sum(n ** 2) + np.sum(e ** 2)))
    # in-phase (P/SV-like rectilinear) direction
    pn, pe = np.sum(n * z), np.sum(e * z)
    az_lin = (np.degrees(np.arctan2(pe, pn)) + 360) % 360
    lin_strength = np.hypot(pn, pe) / np.sqrt(np.sum(z ** 2) * (np.sum(n ** 2) + np.sum(e ** 2)))
    return {"axis_deg_mod180": round(float(axis), 1), "horiz_linearity": round(float(lin), 3),
            "az_hilbertZ_corr": round(float(az_ell), 1), "ellipticity_coherence": round(float(ell_strength), 3),
            "az_Z_inphase": round(float(az_lin), 1), "inphase_coherence": round(float(lin_strength), 3),
            "HV_ratio": round(float(np.sqrt((np.sum(n ** 2) + np.sum(e ** 2)) / np.sum(z ** 2))), 3)}


def hms(sec_after_d0):
    s = sec_after_d0
    sign = "-" if s < 0 else ""
    s = abs(s)
    if sign:
        s = 86400 - s
    return f"{int(s // 3600) % 24:02d}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def main():
    res = {}
    for sta in ("AIS", "PAF"):
        d = load(sta)
        fs, t0 = d["fs"], d["t0"]
        t = t0 + np.arange(len(d["Z"])) / fs
        bands = {"1-2": (1, 2), "2-4": (2, 4), "4-8": (4, 8), "5-9.5": (5, 9.5)}
        envs = {}
        for name, (f1, f2) in bands.items():
            envs[name] = envelope(bandpass(d["Z"], fs, f1, f2))
        picks, ratio = stalta_detect(envs["2-4"], fs)
        picks = [(t0 + p, r) for p, r in picks]
        # detection statistics in the full 5 h record (exclude 30 min at edges)
        good = [p for p in picks if t[0] + 1800 < p[0] < t[-1] - 1800]
        span_h = (t[-1] - t[0] - 3600) / 3600
        rate_per_h = len(good) / span_h
        sta_res = {"t_start": hms(t[0]), "t_end": hms(t[-1]), "fs": fs, "n_picks": len(good),
                   "pick_rate_per_hour": round(rate_per_h, 2)}
        # picks between 00:15 and 00:45
        win = [(hms(p), round(r, 2)) for p, r in picks if 15 * 60 <= p <= 45 * 60]
        sta_res["picks_0015_0045"] = win
        # polarisation for every pick in 00:15-00:45 (first 8 s after onset), 2-6 Hz
        Zb, Nb, Eb = (bandpass(d[c], fs, 2, 6) for c in ("Z", "N", "E"))
        pol = []
        for p, r in picks:
            if 15 * 60 <= p <= 45 * 60:
                i0 = int((p - t0) * fs)
                pol.append({"pick": hms(p), "ratio": round(r, 2), **polarisation(Zb, Nb, Eb, i0, i0 + int(8 * fs))})
        sta_res["polarisation"] = pol
        # store compact envelopes 00:10-00:50 for plotting
        sel = (t >= 10 * 60) & (t <= 50 * 60)
        np.savez_compressed(f"{OUT}/{sta}_env.npz", t=t[sel], **{k: v[sel] for k, v in envs.items()},
                            ratio=ratio[sel], Z=d["Z"][sel], N=d["N"][sel], E=d["E"][sel])
        # background polarisation of all picks in full record (for comparison)
        allpol = []
        for p, r in good:
            i0 = int((p - t0) * fs)
            allpol.append(polarisation(Zb, Nb, Eb, i0, i0 + int(8 * fs))["az_hilbertZ_corr"])
        sta_res["all_pick_az_hilbertZ"] = allpol
        res[sta] = sta_res
    json.dump(res, open(f"{OUT}/seismic_summary.json", "w"), indent=1)
    for sta, r in res.items():
        print(sta, {k: v for k, v in r.items() if k not in ("polarisation", "all_pick_az_hilbertZ", "picks_0015_0045")})
        print("  picks 00:15-00:45:", r["picks_0015_0045"])
        for p in r["polarisation"]:
            print("   ", p)


if __name__ == "__main__":
    main()
