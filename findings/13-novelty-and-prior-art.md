# 13 — What is new here, and what is not

The task asked for something "no one tried or discovered before". The prior art on MH370 is very dense: ATSB, DSTG, CSIRO, Inmarsat, the Independent Group (IG), Godfrey/Coetzee/Maskell, LANL, Curtin, Kadri, Ed Anderson, Royer, and the 2026 open-search-map project, which tried nearly every analysis independently. Each element of this work was checked against those sources. **Each element's novelty is stated explicitly. Anything not verified as new is labelled as reproduction or extension.**

## 1. Elements claimed as new (to the best of this search)

| # | Element | Where | Closest prior art | Why it is different |
|---|---|---|---|---|
| N1 | **BFO "level vs shape" decomposition across path families, and the offset → latitude transfer function** (required post-18:25 bias offset for each 7th-arc latitude, from a validated open BTO+BFO model) | [ch. 3](03-flight-path-families-and-bfo.md) §2; [ch. 12](12-new-method-and-lead.md) T1 | DSTG marginalised the bias (25 Hz prior). The IG debated post-power-cycle bias in 2019 and used SD rather than mean (Godfrey/BitW, DrB). Tas showed that a ±4 Hz late offset moves the end ±3.3° | Nobody published the full family-by-family relation between required constant offset (and drift) and 7th-arc latitude, or used it as a decision table for a hardware measurement |
| N2 | Use of **ATSB's automatic-calibration rules** (≥ 1 h after power-on, ≥ 26 h between ±16 Hz steps) to exclude a calibration step after 18:25, and identification of the V16.1 per-CU "171 vs 154 Hz" offsets as that step | [ch. 2](02-satellite-model-reproduction.md) §4; [ch. 3](03-flight-path-families-and-bfo.md) §3 | The ATSB statement (quoted 2019) and IG retrace discussion | Prior discussions did not apply the 26 h rule explicitly to the 18:25 power-up as a falsification of the step mechanism [INFERENCE: not found in the threads reviewed] |
| N3 | **Physical gating of all 14 published HA01 candidates** with one impact window, a sound-speed range, bearing σ, a ±25 NM arc band and seabed coverage, plus a false-alarm rate (≈ 6–7 % per event) | [ch. 6](06-hydroacoustics.md) §4 | LANL noise-source statistics; open-search-map hydro reconciliation (rejected E1 on its central bearing); Kadri 2024 | No prior study applied one gate to all published candidates. E1 is admissible at ±1σ and maps to 0 %-searched seabed. The Kadri "Δt = 0" event implies impact before the final log-on |
| N4 | **Joint HA01 + OHASISBIO bathymetric shadow map** along and around the arc | [ch. 6](06-hydroacoustics.md) §6 | open-search-map HA01 ray model; Royer (2016) remarks on Broken Ridge shading | Combines all receivers operating that night. Shows bathymetry explains the null only at 31.5–32°S |
| N5 | **Seismic sensitivity calibration of Amsterdam Island and Kerguelen** with a known M4.8 ridge earthquake (21 Feb 2014), showing they could not detect a southern-arc impact | [ch. 7](07-seismic-calibration.md) | LANL (Stead 2014) on the AIS 00:26 arrival; open-search-map and Anderson reviewed COCO/XMIS/DGAR/NWAO | No prior calibration of AIS/PAF sensitivity found |
| N6 | **Same-night source-of-opportunity calibration** (iceberg event A, Royer event B) to set HA01 detection thresholds per corridor before any ship time | [ch. 12](12-new-method-and-lead.md) T3 | Kadri & Duncan (2024) proposed calibration explosions | A zero-ship-time first step not in their proposal [INFERENCE] |
| N7 | **Clumped-isotope (Δ47) and sealed-cavity micro-plankton/eDNA assays** on recovered debris as latitude discriminators, with OISST-based thresholds and the "oldest settlement date" test | [ch. 5](05-debris-drift-and-biology.md); [ch. 12](12-new-method-and-lead.md) T2 | Al-Qattan/Herbert 2023 (δ¹⁸O sclerochronology; recommended the largest barnacles); De Deckker (Mg/Ca); open-search-map (barnacles cannot weigh latitude) | These assays are not proposed in the reviewed literature [INFERENCE] |
| N8 | **Integrated "test first, then search" protocol**: three mutually exclusive corridors, each tied to the test that separates it, with numerical decision rules and box coordinates | [ch. 12](12-new-method-and-lead.md) | Open-search-map recommendations (A, B, SW terminus, north end); Maskell/Bayesian search theory; Kadri's call for experiments | Prior recommendations rank search areas. This one ranks *tests* that decide between areas |

## 2. Reproduced or extended, not new

| Element | Prior art |
|---|---|
| BTO bias (−495,680 µs) and arc construction | Inmarsat (Ashton 2015), DSTG 2016, IG |
| BFO model | Inmarsat, DSTG, Godfrey V16.1, Holland 2017 |
| BitW 114-run table | Godfrey/Coetzee/Maskell 2019. The detrended-SD statistic and the arc projection are additions |
| Search-coverage intersection | ATSB, OI, open-search-map layers (reused) |
| Drift synthesis | CSIRO, Godfrey, Eichhorn, Nesterov, open-search-map ensemble (reused as input) |
| North-end (24–26.5°S) residual | Open-search-map identified 25.5–26.3°S as a candidate. Godfrey 2018 drift favoured 20.5–21°S. The north end being unsearched is common knowledge |
| SW terminus (39.45–41°S) | LANL 2014 (40.4°S 83.0°E); open-search-map "SW terminus" |
| Calibration explosions | Kadri & Duncan 2024; the ARA San Juan precedent |
| Largest-barnacle analysis | Herbert / Al-Qattan 2023 |
| Post-power-cycle OCXO bias debate | IG on radiantphysics.com, 2019 |

## 3. Negative results worth recording

- The AIS 00:26:25 "event" is background noise, and the station is deaf to the relevant sources ([ch. 7](07-seismic-calibration.md)).
- All Kadri 2024 events fail the 7th-arc physical gate ([ch. 6](06-hydroacoustics.md)).
- Royer event B (35.2°S 99.9°E, 00:21:30) cannot be the aircraft: it is 440–580 km from the 7th arc ([ch. 6](06-hydroacoustics.md)).
- WSPR carries no evidential weight. Two pre-registered blind tests give AUC ≈ 0.50 ([ch. 8](08-wspr-assessment.md), summarising external tests).
- No large in-flight BFO bias step is possible under ATSB's calibration rules ([ch. 2](02-satellite-model-reproduction.md)).

## 4. Limits of the novelty check

- The searches covered the `data/` folder, the open-search-map repository and notes, ATSB/DSTG/Inmarsat publications, radiantphysics.com threads (sampled, not exhaustive), 370location.org, Kadri's papers and interviews, Royer 2016, and general web search.
- Forum comments (radiantphysics.com runs to tens of thousands of comments; Duncan Steel's site; Twitter/X) were not reviewed exhaustively. Elements N2, N6 and N7 may have been mentioned informally somewhere. They are labelled [INFERENCE] where that risk exists.
