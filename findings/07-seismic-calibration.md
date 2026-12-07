# 07 — Island seismometers: re-examination and a calibration that shows they cannot test the arc

> **Key points**
> - Downloaded and decoded the GEOSCOPE broadband records from **Amsterdam Island (G.AIS)** and **Kerguelen (G.PAF)**: 7 Mar 22:00 to 8 Mar 03:00 UTC, 20 Hz, all three components. Source: RESIF FDSN; decoded with this report's own Steim-1/2 miniSEED reader `work/mseed.py`.
> - The AIS arrival at **00:26:25** that LANL (Stead 2014) noted, and that later analysts revisited, is **one of many wave-noise bursts that recur every ~10–20 s**. It is not a distinct phase. AIS STA/LTA picks over 5 h: 6 (1.5 per hour), none between 00:15 and 00:45. PAF: none.
> - **New calibration test.** The M4.8 earthquake on the Southeast Indian Ridge on **21 Feb 2014 17:16:30.7 UTC (41.75°S 88.28°E)** is 1,014 km from AIS and 1,635 km from PAF. It is close to the southern 7th arc (38–40.4°S lies 558–931 km from AIS) and produced **no identifiable T-phase** above background at either station.
> - **Consequence:** the island stations could not have registered an aircraft impact on the southern arc. That impact would be far weaker than an M4.8 T-phase source. Their silence carries **no information**, and claims based on them in either direction should be dropped. Open-search-map's seismic review used COCO, XMIS, DGAR and NWAO and did not test AIS/PAF sensitivity. This calibration is new as far as we can establish.

## 1. Data

| Station | Location | Distance to arc 38°S / 40.4°S | Records used |
|---|---|---|---|
| G.AIS (Amsterdam Island) | 37.80°S 77.57°E | 931 / 558 km | BHZ/BHN/BHE, 7 Mar 21:59 – 8 Mar 03:00; 21 Feb 16:28–18:30 |
| G.PAF (Port-aux-Français, Kerguelen) | 49.35°S 70.21°E | 1,910 / 1,418 km | same windows |

Files: `work/seis/G.AIS.00.BH?.night.mseed`, `work/seis/G.PAF.00.BH?.night.mseed`, `...cal0221.mseed`. Processing (`work/a_seismic.py`):

- Butterworth band-passes (2–4, 3–6, 4–8, 5–9.5 Hz) and Hilbert envelopes normalised by the running median.
- STA/LTA (1 s / 30 s) triggers.
- Particle-motion azimuth from Hilbert-transformed Z against the horizontals, with AIS sensor orientation BHN 5.6°, BHE 95.6°.

Output: `work/seis_out/seismic_summary.json`.

## 2. The 00:26:25 AIS arrival

![AIS zoom 00:26](figures/ais_zoom.png)

- Between 00:26:05 and 00:27:05 the 4–8 Hz and 5–10 Hz traces show bursts at ~7, 25, 39 and 58 s. They are of similar amplitude and do not stand out from the ±25 min background (figure below, third panel).
- The envelope peaks at 00:13–00:17 and 00:35–00:37 are as large as anything near 00:26.
- The polarisation azimuths of the six STA/LTA picks over the night are scattered (332°, 7°, 295°, 101°, 21°, 31°). There is no consistent direction toward the arc (~65–120° from AIS for 30–40.4°S).

**Verdict:** not an event. This matches Stead's original assessment ("local island source").

## 3. Calibration with a known T-phase source

![Calibration](figures/calibration_vs_mh370.png)

- The M4.8 Southeast Indian Ridge earthquake of 21 Feb 2014 (USGS/ISC) is a mid-ocean ridge event. It should be an efficient T-phase generator, at a range comparable to the southern arc.
- Predicted T arrival at 1.48 km/s: AIS ≈ 17:27:56, PAF ≈ 17:34:55.
- At AIS the 2–9.5 Hz envelopes near the predicted time stay within 1–3× the median, the same as the background bursts. Nothing stands out within ±25 min. PAF is flat.
- Panel 4 shows the PAF window that E1 would predict (00:34–00:36 on 8 Mar): also flat.

**Interpretation.**

- Both stations sit on volcanic islands. Their T-phase coupling at 2–10 Hz is poor, and their microseism and surf noise is high.
- If an M4.8 ridge earthquake 1,000 km away is not visible, then a ~10⁹–10¹⁰ J aircraft impact at 560–930 km is not detectable either. Only a few per cent of such an impact's energy couples into the water column.
- [INFERENCE] the energy comparison uses the Gutenberg–Richter energy relation, log₁₀E = 1.5M + 4.8, which gives M4.8 ≈ 10¹² J radiated. It is not a measured source level for an aircraft impact.

## 4. What this removes from the evidence

| Claim | Status after calibration |
|---|---|
| AIS 00:26:25 arrival = MH370 impact signal (various online analyses) | **reject**: noise burst; and the station is demonstrably insensitive |
| "Island seismometers show nothing, so no impact on southern arc" | **reject**: absence is uninformative |
| E1 (40.4°S) should have been recorded at AIS/PAF | **uninformative** for the same reason |

## 5. Not done

- **COCO, XMIS, DGAR, NWAO** (closer to the northern arc) were reviewed by open-search-map and Ed Anderson. A calibration of those stations with known Wharton Basin earthquakes is possible with the same code. Not repeated here.
- **Infrasound (I06 Cocos, I52 Diego Garcia)**: IMS data are restricted.

## Sources

- RESIF FDSN dataselect (GEOSCOPE network G; doi:10.18715/GEOSCOPE.G) — https://ws.resif.fr/fdsnws/dataselect/1/
- USGS ComCat / ISC event bulletin: 2014-02-21 17:16:30.7 M4.8 Southeast Indian Ridge
- `data/LANL Richard Stead Seismic and hydroacoustic analysis relevant to MH370 03072014 LA-UR-14-24972.pdf`
- open-search-map seismic notes (`work/osm/*.md`); Ed Anderson (370location.org)
- Scripts: `work/mseed.py`, `work/a_seismic.py`
