# 14 — Every avenue examined: status and reason

The task said "do not stop until every possibility is explored". This chapter lists every line of investigation considered, what was done, the result, and why it was kept, downgraded or rejected. Status key: **KEEP** (in the final plan), **TEST** (decided by a proposed test), **WEAK** (kept at low weight), **REJECT**, **BLOCKED** (data not accessible).

## Satellite data and flight path

| Avenue | What was done | Result | Status |
|---|---|---|---|
| Independent BTO/BFO model | Built, calibrated and validated ([ch. 2](02-satellite-model-reproduction.md)) | Matches Inmarsat/DSTG/V16.1 within noise | KEEP (tool) |
| Northern families 155–172.5° (BitW and the wind-free scan) | Re-derived; BFO level/shape split ([ch. 3](03-flight-path-families-and-bfo.md)) | Best BFO shape; need a −8 to −10 Hz offset | TEST (T1); currently disfavoured |
| Constant post-reboot bias step (OCXO auto-calibration) | ATSB calibration rules applied | Impossible within 26 h of the 16:00:28 step | REJECT (mechanism) |
| Oscillator retrace after ~1 h off / cold soak | Literature and IG estimates | Expected 1.6–4 Hz; never measured in flight | TEST (T1) |
| Linear post-reboot BFO drift (detrended SD) | BitW detrended statistic | Allows 20–21.6°S families; MH16 drift 0.33 Hz/h argues against | WEAK (C3) |
| Loiter / hold before the southern leg | Prior art (open-search-map: holds 11–52 min → 28.5–36.7°S) | Searched latitudes | REJECT as a new lead |
| 18:40 call read as NW descent | Computed ([ch. 3](03-flight-path-families-and-bfo.md) §4) | Fits at −1,700 to −2,300 fpm; needed by the northern families | TEST (via T1) |
| 23:14 call BFO | Computed for every family | Consistent with the family's offset; not discriminating on its own | KEEP (consistency check) |
| Eclipse-correction error as cause of BFO slope | Considered | The eclipse term applies mainly at 20:41–21:41. A mis-modelled +10 Hz eclipse term would shift the slope; Inmarsat's model is proprietary | BLOCKED (needs Inmarsat) |
| Fuel / PDA limits | From BitW and the PDA paper | FL290 northern paths likely infeasible; LNAV LRC FL350 feasible | KEEP (filter) |
| Raw Inmarsat telemetry (C/N₀, BER, frequency trims) | IAI Ep. 5 request | Not public | BLOCKED |

## End of flight and search width

| Avenue | Result | Status |
|---|---|---|
| Spiral dive, ±15–25 NM | Basis of all searches; P(nobody flying) ≈ 0.96 (open-search-map) | KEEP |
| Glide after a recovered dive (28–56 NM) | Uncovered off-arc everywhere; low prior | WEAK (activated by T3) |
| Powered ditching after 00:19 / glide from cruise height | Contradicts fuel and BFOs | REJECT |
| Flaperon/flap damage as decisive evidence | Contested (ATSB, CAPTIO, Kenyon, Vance) | WEAK |

## Search coverage

| Avenue | Result | Status |
|---|---|---|
| Near-arc coverage by latitude | Continuous 26.5–39.45°S; none north of 24.9°S or south of 39.45°S | KEEP |
| OI 2018 north-end documentation (24.9–26.3°S) | AIS shows work; no coverage map published | TEST (ask OI for coverage files: zero-cost check before C1) |
| Re-review of sonar contacts in searched areas (open-search-map: 9 unexplained, e.g. #33 at 34.357°S 93.317°E) | Not repeated here | KEEP (recommended if all tests point to the central band) |
| Multibeam backscatter re-analysis for wreck signatures | ATSB: too coarse for detection | REJECT |

## Debris, drift, biology

| Avenue | Result | Status |
|---|---|---|
| Drift ensembles (open-search-map, Godfrey, Eichhorn, CSIRO) | Disagree: north 20–31°S vs CSIRO 35.6°S | KEEP (main uncertainty) |
| WA-coast absence | Weaker than first thought ([ch. 5](05-debris-drift-and-biology.md)) | WEAK |
| Existing barnacle studies | Cannot weigh latitudes | REJECT as currently done |
| Largest barnacles (δ¹⁸O, **Δ47**), settlement timing, sealed-cavity plankton/eDNA | Never done | TEST (T2) |
| Replica leeway tests | Done by CSIRO (flaperon replica); prior art | REJECT as new |
| Late finds (2020 spoiler, 2025 "NO STEP 2") imaging and biology | Under-documented | KEEP (part of T2) |

## Acoustics and seismics

| Avenue | Result | Status |
|---|---|---|
| LANL E1 (246.9°, 00:51:58) | Passes the gate; maps 40.18–40.66°S, unsearched; contested (Royer: ice; Anderson: no energy) | WEAK (inside C2; T3 shot) |
| LANL cluster 3 / Godfrey Group A; Anderson 280.69° | Pass the gate; searched (OI 2018) | REJECT as lead |
| Kadri 2024 events (10) | All fail the gate | REJECT |
| Royer events B, C, D | Too far from the arc or wrong time | REJECT |
| Implosion signals (Anderson, 370location) | Not reproducible from published data; HA01 waveforms restricted | BLOCKED |
| Diego Garcia H08 | Northern array dead; southern array masked by airguns (Duncan) | REJECT (no information) |
| Island seismometers AIS/PAF | Calibrated as deaf ([ch. 7](07-seismic-calibration.md)) | REJECT (uninformative) |
| COCO, XMIS, DGAR, NWAO seismometers | Reviewed by others; calibration with Wharton Basin quakes possible | WEAK (not repeated) |
| Infrasound I06/I52 | IMS restricted | BLOCKED |
| Calibration shots (Kadri/Duncan) + same-night source of opportunity | — | TEST (T3) |

## Remote sensing and other

| Avenue | Result | Status |
|---|---|---|
| WSPR passive radar (GDTAAA) | Zero weight; blind tests AUC ≈ 0.50 ([ch. 8](08-wspr-assessment.md)) | REJECT |
| 2014 satellite imagery: Pléiades 23 Mar 2014 (Geoscience Australia 2017: a dozen "probably man-made" objects; CSIRO back-tracked them to ~35.6°S) and other 2014 sightings (Chinese, Thai, Tomnod) | None confirmed as debris. The Pléiades objects already feed the CSIRO drift estimate (scenario S2), which near-arc searches have largely tested | WEAK (inside S2) |
| Archived optical imagery of C1 / C2 for floating debris | Landsat-8 (30 m) and MODIS cannot resolve 777 debris. Sentinel-1 launched 3 Apr 2014, after the window. Commercial VHR tasking of the open ocean in March 2014 was sparse and is not public | REJECT (resolution / availability) |
| Fuel slick / ocean colour | Fuel exhausted at impact | REJECT |
| Contrail/cloud-trail claims (Ulich, Kristensen, Lyne 2024) | Not reproducible / contested | REJECT |
| 2014 pinger detections (Haixun 01, Ocean Shield) | False; Ocean Shield site seabed-searched | REJECT (Haixun site falls inside C1 anyway) |
| Ships of opportunity (XUE LONG, ORYONG NO801) passing the CSIRO debris field | Logs unexploited (open-search-map) | KEEP (cheap archival check; tests S2) |
| Military radar (Indonesian, Indian, Australian JORN), SIGINT | Not released | BLOCKED (FOI lead) |
| Ionospheric (GNSS-TEC) or magnetic signatures of an impact | Physically negligible for a ~10⁹–10¹⁰ J surface event | REJECT |
| Underwater locator beacons / acoustic re-detection | Batteries exhausted since 2014 | REJECT |
| Space-based ADS-B | Did not exist in 2014; useful only for T1 calibration data | KEEP (tool for T1) |

## Net outcome

- Nothing in the public data pins a point. Three corridors survive (C1, C2, C3), plus the off-arc and detection gaps in the central band.
- What separates them is three untested physical assumptions, which is why the final proposal is a test-first protocol ([chapter 12](12-new-method-and-lead.md)) rather than another point estimate.
