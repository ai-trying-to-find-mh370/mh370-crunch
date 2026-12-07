# 10 — Other evidence: radar, path reconstructions, calibration flights, fuel, surface search, pingers

> **Key points**
> - Nothing in this chapter independently locates the wreck. Its items either **constrain the start of the southern flight** (radar, the 18:22 point, Anderson's speed), **calibrate the satellite model** (MH371, MH16, Exner L-band, PDA), or **remove probability from parts of the arc** (2014 aerial search, satellite imagery, pinger searches).
> - Nearly every single-path reconstruction in `data/` (Godfrey waypoint/hybrid/YWKS/McMurdo paths, Tas, Bennett, IG 2014, Blowin' in the Wind) ends **within ~10 NM of the arc at 26.9–37.6°S**. Those places were later sonar-searched without result. They are refuted as point predictions under a near-arc end. Two exceptions fall on never-searched arc: **Godfrey's Cocos "diversion airport" path (23.5°S 102.7°E)** and **LANL's 193° path (40.4°S 83.0°E)**. Both rest on weak assumptions.
> - Calibration lesson: the BFO bias is **not portable between flights**. MH371 needed ~170–175 Hz against ~150 Hz for MH370, after a ground recalibration at KL. Within a flight the bias drifts **~0.33 Hz/h** (MH16). Over MH370's 7.6 h that is ~2.5 Hz. In Tas's straight-path method, ±4 Hz of late-flight BFO offset moves the 00:19 latitude ±3.3°. Mean-BFO arguments cannot separate latitudes finer than ~2°.
> - The 2014 aerial search strongly disfavours **30–33°S** (open-search-map: debris field missed with probability only 9–34 %). It says almost nothing about **35–37°S**. Its coverage of **20–26°S** in April 2014 is under-documented, which matters for the parent synthesis's 24–26.5°S residual.
> - The 2014 pinger detections (Haixun 01 at 25.98°S 101.46°E; Ocean Shield near 21°S 104°E) are **false**. The Ocean Shield area was **seabed-searched by Bluefin-21 (~860 km²)**, so the arc near 21°S is not entirely unsearched. Two ships of opportunity (XUE LONG, ORYONG NO801) passed through the modelled debris field at 34.8–36°S within a week of the crash. Their logs are an unexploited, cheap lead.

Scope: every `data/` item not handled by the satellite-model (02), drift, acoustic, seismic, WSPR and end-of-flight ([09](09-end-of-flight-dynamics.md)) chapters. Each item gets: claim → evidence quality → implication for location → status (corroborated / contested / refuted, and by whom) → **weight** (none / low / moderate / high).

Reference: 7th arc (sea level) at 20°S 104.48°E, 25°S 101.84°E, 30°S 98.13°E, 33°S 95.18°E, 35°S 92.77°E, 38°S 88.18°E, 40°S 84.08°E. Distances "from arc" below are computed against the 0 ft arc in `data/All ARCs/ARCs_1-7_2015-04-06.kmz` [computed here].

## 1. Master table

| # | Item | `data/` source | Location implication | Status | Weight |
|---|---|---|---|---|---|
| 1 | Malaysian military radar track to 18:22:12 | IAI Ep. 1; `work/osm/sources_radar-traced.md` | Start of southern leg near N571, ~10 NM past MEKAR | Corroborated in shape (DSTG Fig. 4.1); altitudes unreliable; raw data never released | **High** for the start point, **none** for the end |
| 2 | SANOB turn to avoid Singapore AEW | IAI Ep. 2 | Early turn → southern latitudes | Speculative; no evidence the aircraft was airborne/radiating | Low |
| 3 | JORN could have seen MH370 | IAI Ep. 3 | None without data | RAAF: not operating | None (FOI lead only) |
| 4 | SIGINT intercept capability | IAI Ep. 4 | None without data | Capability argument only | None |
| 5 | Withheld-data inventory | IAI Ep. 5 | Raw Inmarsat telemetry could narrow arcs | Data request, not evidence | None (lead) |
| 6 | Collision-risk / TCAS / altitude-offset ("Russian Roulette") | `How to play Russian Roulette and Win.md` | Supports high FL (FL385–405), i.e. "high and fast" | Speculative intent analysis | Low |
| 7 | Anderson tangent-point speed 494 kn | `Brian Anderson Deducing the Speed of MH370 Mid-Flight.md` | High speed → southern end (~36–39°S, searched) | Sensitive to tangent time and to a synthetic 19:01 point; in tension with fuel | Low–moderate |
| 8 | Waypoint comparisons (30S90E etc.) | `articles/Comparison of MH370 Flight Paths Based on Waypoints.md` | ~37°S | Searched (ATSB) | Low; refuted as point |
| 9 | Hybrid TF/MV path | `articles/An Investigation of a MH370 Hybrid Flight Path.md` | 37.34°S 89.48°E | Searched (ATSB) | Low; refuted as point |
| 10 | Long hunt for a diversion airport (Cocos) | `articles/The long hunt for a diversion airport.md` | **23.5°S 102.7°E**, on unsearched arc | Overfit (active pilot at every handshake) | Low, but unrefuted |
| 11 | McMurdo (NZPG) path from simulator | `2016-08-25 MH370 Path Towards McMurdo Station.md` | 26.9°S 100.57°E | BFO errors to 11.75 Hz; OI 2018 north end | Low |
| 12 | Captain's home simulator points | `work/osm/sources_simulator.md` | 45°S 104°E end point | Not consistent with satellite tracks (ATSB); intent evidence only | None for location |
| 13 | End Point of MH370 (waypoint geometry) | `The End Point of MH370.md` | 28.5–32°S (YWKS ~29.7–30°S) | Searched (OI 2018) | Low |
| 14 | Reconstructed Flight Paths (~700 paths) | `Reconstructed Flight Paths.md` | ~30°S (but BFO favours 34–37°S) | Searched | Low |
| 15 | Putting the Pieces | `Putting the Pieces of the MH370 Puzzle Together.md` | 30.5°S ±10 NM | Searched (OI 2018) | Low |
| 16 | MH370 Story (IG 2014) | `MH370-Story-21FEB2015.md` | 36–38°S (37.71°S 88.75°E) | Searched (ATSB) | Low (historical) |
| 17 | Niels Tas interpolation + Python V2 | `Niels Tas - Summary ….md`; `Niels Flight Path Python Implementation V2.md` | 34.5°S (32.5–36.1°S) | Searched (ATSB, OI 2018, OI 2025–26 vicinity) | Moderate as method, refuted as point |
| 18 | Sid Bennett | `Sid Bennett - The Whereabouts of MH370  12May 2020.md` | 37.57°S 88.99°E | Searched (ATSB) | Low; refuted as point |
| 19 | LANL 193° great circle | `LANL The Mathematical Search for MH370 LA-UR-14-25015.md` | **40.4°S 83.0°E**, unsearched | Zero-wind constant GS, fuel inconsistent | Low, but unrefuted |
| 20 | Eichhorn debris backtracking | `MH370_Report_Mike_Eichhorn.md` | 20–28°S if on arc; else off-arc | Leeway-dominated; off-arc sites contradict BTO | Low (see drift chapter) |
| 21 | Steve Kent MH371 calibration | `Steve Kent MH371 BTO BFO Calculation.md` | Error model: BFO bias ≠ 150 Hz on other flights; BTO ~40 µs drift | Independent; author asks for checking | **Moderate–high** (method) |
| 22 | MH16 BFO analysis | `MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.md` | Drift 0.33 Hz/h; use SD of BFO residuals, not mean | Digitised figures | Moderate (method) |
| 23 | Exner L-band propagation note | `All ARCs/Deriving Net L band Propagation Delay.pdf` | None (method) | Superseded by chapter 02 calibration | Low |
| 24 | PDA / fuel performance factor | `Performance Degradation Allowance and the Fuel Performance Factor.md` | Right engine out first; PF ~1.4–1.5 % | Corroborates SIR | Moderate (fuel model input) |
| 25 | Data Alignment Model | `MH370 Data Alignment Model.xlsx`; `articles/MH370 Data Alignment Model.md` | 18:22 point consistent with 18:25–18:28 BTO | Corroborative | Moderate |
| 26 | Aerial search 2014 | `Putting the Pieces …`; `work/osm/j_aerial-2014.json` | Disfavours 30–33°S; silent at 35–37°S | Corroborated by CSIRO | **Moderate–high** |
| 27 | Satellite imagery 2014 | `work/osm/sources_sightings.md`, `sources_catalogue-2014.md` | French objects → 34.5–36.5°S if real; 43–45°S objects not MH370 | Objects never identified | Low–moderate |
| 28 | Contrails | `work/osm/sources_satellite-tests.md` | None | No contrail from any aircraft that night | None |
| 29 | Eyewitnesses (Kate Tee, Maldives, etc.) | `work/osm/sources_witness-sightings.md`; `Putting the Pieces …` | Kate Tee possible by timing only | Account changed over time; Maldives ruled out | None–low |
| 30 | Pinger detections 2014 | `work/osm/sources_pings-2014.md`; Tas | ~21°S and ~26°S | **Refuted** (ATSB 29 May 2014; faulty TPL cable) | None (but Bluefin-21 coverage counts as search) |
| 31 | Ships of opportunity | `work/osm/sources_ships-2014.md` | 34.75–35°S and ~35.75°S if a crew saw debris | Not asked | None yet; **cheap lead** |

## 2. Before the southern leg: radar and surveillance

### 2.1 Malaysian military radar (IAI Episode 1; SIR)
- **Claim.** Military primary radar tracked the aircraft across the peninsula, past Penang (17:52) and Pulau Perak (18:01:59, "heading 022°, 492 kt, 4,800 ft"). The track disappeared at 18:03:09 and reappeared 18:15:25–18:22:12, "about 195 nm from Butterworth, heading 285°, 516 kt, 29,500 ft" (SIR as quoted in `data/text/Paper-IAI-Episode-1-MAS370-9M-MRO-Diversion-from-Flight-Plan.md`).
- **Quality.** The raw data was never released. "This military radar data is not independently verified" (same file). DSTG used the continuous track only to 18:01:49 (*Bayesian Methods*, cited there). The altitudes are physically implausible: 4,800 ft at 492 kt, then 29,500 ft 20 minutes later. Civilian radar altitude estimates in `data/text/How to play Russian Roulette and Win.md` range FL375–FL450. open-search-map traced DSTG Fig. 4.1 to ~2–3 km accuracy (`work/osm/sources_radar-traced.md`). The traced line ends 1.2 km from the "10 NM past MEKAR" point and supports that reading over the SIR's "195 NM from Butterworth" (the line end is ~250 NM away). The SIR also says "no evidence of rapid altitude and/or speed changes" (`work/osm/sources_radars.md`).
- **Implication.** The track fixes where the unobserved 18:22–19:41 manoeuvre starts. The 18:25–18:28 BTOs agree with an extrapolation from 18:22 (`data/text/articles/MH370 Data Alignment Model.md`, two-source location A). The track has no bearing on the end point beyond the early-vs-late FMT range bound: early FMT at max range → 36.2°S 91.2°E, late FMT at 19:41 → 24.1°S 102.45°E (`data/text/Putting the Pieces of the MH370 Puzzle Together.md`).
- **Weight:** high as a start constraint (already used in chapter 02); none for location.

### 2.2 IAI Episodes 2–5 (Godfrey, 2026)
| Episode | Claim | Assessment |
|---|---|---|
| 2, *Unforeseen Destination* (`Script-IAI-Episode-2-….md`) | The turn south came near SANOB, because an RSAF G550 AEW radar (nominal 200 NM) would have seen a northern or western track. The ATSB's 19:12 NW point was "chosen for clearance from known radar sources". Boeing Table 4 endurance from Arc 1 (33,525 kg) is reproduced | Fuel numbers match SIR App. 1.6E (`work/osm/sources_fuel-check.md`). The AEW motive is unevidenced: there is no record that the aircraft was airborne. Internal inconsistency in the Arc-1 range (3,520.7 vs 3,502.7 km). **Low** |
| 3, *Military Surveillance* (`Script-IAI-Episode-3-….md`) | JORN geometry (sites listed) could have detected MH370 at ~21:00 or after DETRESFA (22:32) | The script itself quotes that JORN "was not operational at the time", and no data exist. Coverage of the southern arc is not demonstrated. **None**; an FOI request is the only action |
| 4, *Signals Intelligence* (`Script-IAI-Episode-4-….md`) | Pine Gap or Diego Garcia could have intercepted the L/C-band SATCOM independently of Perth | Capability only. The aircraft's only emissions were the Inmarsat bursts, which are already public. **None** |
| 5, *Withheld Data* (`Script-IAI-Episode-5-….md`) | 41 data categories with disclosure status. Withheld items with location value: military PSR raw returns, radar fusion picture, raw Inmarsat telemetry beyond BTO/BFO (C/N0, burst metadata) | Concrete request list. Raw Inmarsat telemetry (e.g. C/N0 at 00:19) is the only item that could bear on the end of flight. **None as evidence; useful lead** |

Episode 6 (acoustics) is in the acoustic chapter. Episode 7 (WSPR hypothesis and ditching) is in the WSPR chapter and chapter 09.

### 2.3 "How to play Russian Roulette and Win" (Godfrey 2019)
- **Claim.** The diversion avoided collisions by flying FL385–405 (500 ft off standard levels) with a lateral offset on N571. The 18:25 SDU reboot may have come from re-powering a bus to restore TCAS. Two leads are named but never pursued: ask crews of flights on N571/P627 around 18:30–19:30 whether TCAS showed an unidentified intruder, and obtain the raw Banda Aceh (WITT) ADS-B archive.
- **Quality.** Traffic reconstruction from FlightAware is sound. The intent argument is conjecture, and its altitudes rely on civilian radar estimates the author calls inaccurate.
- **Weight:** low. The WITT ADS-B lead would only test whether the transponder was briefly re-enabled. It would not locate the end.

### 2.4 Witnesses, simulator, contrails
- **Kate Tee** (yacht, 6.63°N 94.44°E, ~19:00–19:35). Satellite timing allows MH370 near her boat at ~19:06. Her account changed (height 10,000–20,000 ft → 2,000–4,000 ft; "on fire" → no flames). The timing comes from a 2021 reconstruction (`work/osm/sources_witness-sightings.md`). Godfrey flags it as unreliable in `Putting the Pieces`. **Weight: none–low.** If true, it would favour a later FMT near the Andamans and hence more northerly end latitudes.
- **Maldives (Kudahuvadhoo)** sightings at 01:15–03:00 UTC came after fuel exhaustion and are ruled out. Eichhorn's Maldives drift option uses them (`MH370_Report_Mike_Eichhorn.md`), which undermines that option.
- **Captain's simulator** (`work/osm/sources_simulator.md`): six recovered points ending 45°S 104°E. The ATSB found the simulated flight "not consistent with the aircraft tracks modelled using the MH370 satellite communications metadata". **None** for location. It is the premise of the McMurdo path (item 11).
- **Contrails** (`work/osm/sources_satellite-tests.md`). A matched-filter search of VIIRS and MODIS night infrared at 18:54–19:15 UTC found no contrail from MH370 or from **any other aircraft** on the busy airways (p 0.20–0.93). The method was validated on 14 control nights, so the null result is uninformative. Lyne's 2024 claim of a 300 km "cloud anomaly trail" on the final track (J. Navigation, see chapter 09) is unreplicated. **None.**

## 3. Speed and single-path reconstructions

### 3.1 Brian Anderson: mid-flight speed (2014)
`data/text/Brian Anderson Deducing the Speed of MH370 Mid-Flight.md`; `data/text/articles/Deducing the Mid-Flight Speed of MH370.md`.
- **Method.** The aircraft is assumed to pass the point of closest approach to the sub-satellite point between 19:41 and 20:41. A cubic fit to the LOS delay puts the minimum 11.20 min after 19:41. The ring radii are 1,757.25 and 1,796.56 NM. Solving the spherical right triangles gives **GS 494 kn**, which is TAS ~484 kn with wind 065°/21 kn on track 186°. A planar first cut gave 476 kn. A tangent at exactly 19:41 gives 392 kn.
- **Quality.** The cubic fit includes a **synthetic 19:01 point**, and R² = 1 on so few points is meaningless. The result assumes a straight track at constant speed in that hour. Any turn or speed change between 19:41 and 20:41 breaks it. Godfrey's own later reconstructions fit M0.74 at 19:41 and M0.85 at 20:41 (`Reconstructed Flight Paths.md`).
- **Implication.** 494 kn sustained to fuel exhaustion is too fast for the fuel budget. Godfrey notes 494 kn ≈ M0.83–0.84 "inconsistent with ATSB endurance to 00:17:30" (`Putting the Pieces`). open-search-map finds M0.82–0.84 runs dry 15–44 min early (`work/osm/sources_fuel-check.md`). Taken alone it points to the southern searched band (36–39°S). **Weight: low–moderate**, now subsumed by full path fits.

### 3.2 Waypoint, hybrid and destination paths (Godfrey and co-authors, 2016–2017)
| Paper | End point | From arc | Searched? | Main weakness |
|---|---|---|---|---|
| Comparison of paths based on waypoints (2016-02) | late FMT, best single waypoint 30S90E (RMS BTO ~12.4 km); triplet NISOK→ISBIX→30S90E RMS BFO 1.7 Hz | ~37°S | ATSB 2014–17 | Many degrees of freedom; overfits the BFO |
| Hybrid TF + MV leg via 30S090E (Thompson & Godfrey 2016) | 37.34°S 89.48°E, RMS BTO 3.4 km / BFO 1.0 Hz excluding 19:41 | ~7 NM | ATSB (Fugro AUV nearby) | Waypoint chosen because earlier fits pass near it (circular) |
| *Where is MH370?* (2016-02), M0.81 CTT | 37.27°S 89.26°E | — | ATSB | Constant Mach |
| v16 / v16.1 model (2015-12) | 38.4°S 87.7°E / 38.2°S 88.0°E | — | ATSB | — |
| *The End Point of MH370* (2017-03), 494 kn GC from waypoints | 22.1–36.9°S, narrowed to 28.5–32°S (BFO residual cut), ~30°S (YWKS) | — | OI 2018 (28.5–32°S) | Single GS through a wind reversal; absolute BFO cut |
| McMurdo / NZPG (Iannello & Godfrey 2016-08) | 26.90°S 100.57°E at M0.798 FL350 after a ~43 min hold near Car Nicobar | ~3 NM | OI 2018 coverage at its north end (to ~26.3°S, documented) or just north of it | BFO errors up to **11.75 Hz** (authors' later 4.3–4.8 Hz criteria reject it); arbitrary hold; fuel unchecked |
| Long hunt for a diversion airport (2016-10) | WMKC → WMKP → VOCX → YPCC (Cocos) then SE 169.4°T; **23.5°S 102.7°E** | ~2 NM | **Never** (arc north of ~25°S) | "Zero" BTO/BFO error obtained by letting an active pilot change heading and Mach at each handshake. Godfrey's own GDP buoy 101655 from 21.7°S reached the Mascarene Plateau in 4.6 months, faster than the flaperon timeline, which is not discussed |
| Reconstructed Flight Paths (c. 2017–18, ~700 paths) | ~30°S (LNAV 173° to 40S100E). The table's BFO errors favour 180–185° → 34.3–37.2°S | — | Searched | 30°S pick carries 7.75 Hz BFO error; 4 free Machs for 5 BTOs |
| Putting the Pieces (2017-08) | **30.5°S ±1°, ±10 NM** (drift-driven); variants 24.1–37.4°S | — | OI 2018 | End latitude rests mainly on drift; ±10 NM width assumes a dive |

**Pattern [INFERENCE].** Godfrey's preferred end point moved as follows:

| Date | End point | Source |
|---|---|---|
| Feb 2016 | 37.3°S | *Where is MH370?* |
| May 2016 | 34°S | WA-debris article |
| Jun 2016 | 30°S | nine-finds article |
| Oct 2016 | 23.5°S | diversion airport |
| Aug 2017 | 30.5°S | *Putting the Pieces* |
| Jul 2018 | 20–25°S | `articles/Godfrey- Drift Model Says MH370 Might Have Crashed Further North on Arc.md` |
| Jun 2019 | 34.4°S | *Blowin' in the Wind* |

The moves track drift arguments and the areas already searched more than any new satellite evidence. The BFO acceptance threshold also tightened from ~20 Hz (McMurdo) to 4.3 Hz (Blowin' in the Wind), which by itself removes the ~30°S paths with 7–9 Hz errors. These papers are valuable as a **catalogue of autopilot-mode/waypoint hypotheses**, not as independent location evidence. **Weight: low.** Only the Cocos path lands on never-searched seabed, and it is the most overfit.

### 3.3 Niels Tas: BTO/BFO interpolation (2017–2019) and Python V2 (2021)
- **Claim.** Fit smooth cubic polynomials to BTO-range r(t) and to compensated Doppler D(t) after 19:41. Integrate level flight, and choose the start latitude that makes the path straightest. All variants give a near-180° path to **~34.5°S** (Case A 32.85°S, B 34.75°S, C 33.67°S; LRC + BTO-only FL350 34.54°S 93.52°E). Python V2 brute-force (~50k paths, 7 thrust modes, D_O ±4 Hz) gives **32.5–36.1°S**.
- **Key sensitivity (Tas's own Table 3).** The 00:19 latitude depends almost only on the late-flight BFO offset m. **m = ±4 Hz moves it ±3.3°** (31.2–38.4°S).
- **Quality.** Each cubic is fitted to 5–6 points. "Straightness" is a heuristic, not a likelihood. The author gives no error bars. The 19:41 BTO residual of −103 µs shows the straight-path assumption fails before ~20:41.
- **Status.** The 34.5°S end point lies ~6.5 NM from the arc and inside the ATSB/OI searched strips. OI ships worked 34.0–35.5°S 93.6–95.0°E in Jan 2026 (`work/osm/sources_suggestion.md`). It is refuted as a point under a near-arc end. Tas explicitly recommends re-checking towed-sonar coverage and metadata near 34.5°S 93.5°E, which no one has published. Tas also notes his earlier curved paths to the "S21 acoustic ping area" were dropped because of drift results.
- **Weight:** moderate as an assumption-light method; low as a location.

### 3.4 Sid Bennett (2020) and LANL (2014)
- **Bennett** (`Sid Bennett - The Whereabouts of MH370  12May 2020.md`). The path runs offset from N571, with the FMT completed at 18:39:30 near IGOGU, then 186.0°T through ISBIX at LRC FL390–410. It ends at the 6th arc 36.58°S 89.17°E and the 7th arc **37.57°S 88.99°E**, with total cost 1.71 against a noise floor of 1.41. The azimuth "FWHM 0.3°" is an artefact of fixing path length via the fuel model: between versions the azimuth moved 185.9 → 186.6°, more than the claimed width. The end point was searched by the ATSB. The author concedes "jury is still out" and that the failed search is unexplained. **Low; refuted as a point.**
- **LANL** (`LANL The Mathematical Search for MH370 LA-UR-14-25015.md`). Constant-GS (492 kn, **zero wind**) great circle on an integer 193° heading from ~6.2°N 95.7°E, ending **40.41°S 83.04°E** (~5 NM from the arc). It is supported by a possible HA01 arrival at 00:51:58 (bearing 246.9°), which the acoustic chapter treats. The model's own fuel burn runs dry at 00:13, against 00:19 needed. Start latitudes 2–10°N fit equally well. The 18:25–18:28 BFOs are discarded while the BTOs are kept. **Low**, but notable. It is one of few published points on the **never-searched arc south of 39.45°S**, the same stretch where open-search-map's evidence-based end model puts its best unsearched windows (39.6–40.2°S, chapter 09 §6). The two are not independent of satellite-only southern fits.

### 3.5 Blowin' in the Wind, IG 2014, Eichhorn
- **Blowin' in the Wind** (Godfrey, Ulich, Iannello 2019) is reproduced in chapter 02 and the satellite-model chapters. Its recommendation (~34.4°S, LNAV 180°) is searched. Its key admission: every one of 1,372 end points was already searched within ±25 NM (partly ±40 NM), "so either the wreck was missed, or the aircraft recovered … and glided". See chapter 09.
- **MH370 Story** (`MH370-Story-21FEB2015.md`). IG 2014 estimates 36.02°S 88.57°E (Jun) and 37.71°S 88.75°E (Sep). Hyman & Martin box 36.25–38.75°S 86.75–90.25°E. Iannello LRC path ends 37.39°S 89.70°E. All are searched. It is historically useful because it documents that the BTO bias was calibrated from 17 of 497 samples in early ATSB work, and gives the Exner eclipse effect on BFO of ~+8 Hz.
- **Eichhorn** (`MH370_Report_Mike_Eichhorn.md`; IEEE 2016 paper). The backward drift result is dominated by the leeway α. At α ≤ 0.4 % it gives sites off the 7th arc (Maldives, off Sumatra), which contradicts the BTO data. At α 1.2 % it gives 20.5°S 107.6°E. Forward runs favour 32°S 96.3°E and "20–28°S". Covered in the drift chapter. **Low here**: the off-arc solutions are refuted by the satellite data.

## 4. Calibration flights and fuel

### 4.1 Steve Kent: MH371 BTO/BFO (2018)
`data/text/Steve Kent MH371 BTO BFO Calculation.md`. MH371 is the previous flight of the same aircraft and SDU (Beijing→KL, 7 Mar 2014), with its path known from ACARS.
- **BFO bias:** IOR **170 Hz**; POR fixed bias **175 Hz**, "compared with 149.5 for the followon MH370 flight. It has been noted elsewhere that the OCXO likely went through a recalibration before MH370". Godfrey gives MH371 171.64 Hz, "re-calibrated on the ground in Kuala Lumpur before the MH370 flight to 150 Hz" (`MH16 … BFO Analysis.md`).
- **BFO noise:** IOR residual RMS 2.0–2.4 Hz after channel offsets, the same as MH370. Per-minute RMS: cruise median 0.7 Hz, **descent median 3.8 Hz with upper quartile 20.4 Hz**. That descent scatter is relevant to the 00:19:37 BFO (chapter 09).
- **BTO:** systematic drift of ~**40 µs** peak, RMS 33 µs excluding R600 packets, with R600 outliers ~200 µs. The POR BTO offset is ~40 µs, opposite in sense to the IOR drift. The author flags that his BTO calculation "may be wrong".
- **Value.** It is the only full end-to-end validation of the model on the same hardware. (a) The bias is **flight-specific**, so MH371/MH16 biases cannot be used for MH370. Only the MH370 pre-departure gate data can (chapter 02: per-channel offsets 143–171 Hz). (b) If MH370's BTO carries a similar ~40 µs systematic, arc positions are uncertain by ~6 km rather than ~4 km [INFERENCE: 40 µs × c/2 ≈ 6 km]. That is well inside any search half-width, so it does not move the search. (c) R600 log-on BTOs, which include the 00:19:29 7th-arc burst, are the noisiest class. That argues for keeping the ±22 NM rather than shrinking it. **Weight: moderate–high (error model).**

### 4.2 MH16 BFO analysis (Godfrey 2019)
`data/text/MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.md`. Sister 777, same night, digitised from Inmarsat and DSTG figures.
- BFO residual SD **3.71 Hz**, extremes +5.96/−8.76 Hz (in turns). The residual mean rose 1.4 Hz over 4.28 h, i.e. **0.327 Hz/h**. That projects to ~16 Hz after 49 h, matching the operational 48 h re-calibration limit, and **~2.5 Hz over MH370's 7 h 38 min**. MH16 needed offset 177.15 Hz for zero mean.
- **Claim.** The SD of the residuals is a usable path discriminator (proposed limit 4.8 Hz). The mean is not.
- **Quality.** Digitising error. DSTG called MH16 its worst validation flight. The 4.8 Hz limit is ad hoc.
- **Implication [INFERENCE, combining with Tas Table 3].** 2.5 Hz of unmodelled drift in the late-flight offset corresponds to ~2° of end latitude in Tas's method. That is roughly the same scale as the disagreement between "BFO-mean-favoured" latitudes in different papers. Latitude claims that rest on mean BFO residuals of a few Hz are not robust. **Weight: moderate (method).**

### 4.3 Exner, *Deriving Net L-band Propagation Delay* (2014), and the arcs ReadMe
- `data/All ARCs/Deriving Net L band Propagation Delay.pdf`: BTO = 2·TD_C + 2·TD_L + K, with K calibrated on the ground at 16:00–16:28. No numeric K is given. Superseded by chapter 02 (bias −495,679.9 µs from 48 R1200 bursts, SD 29.6 µs). **Low.**
- `data/All ARCs/ReadMe.txt`: the "FINAL 7th arcs" use Dec 2017 R600/R1200 offset calibrations from MH371 data. They moved only ~2 NM relative to the 2015 arcs, are computed for 20,000 ft, and were OI's 2018 reference. The ±22 NM KMZs are that search's nominal half-width. Chapter 02 reproduces the FINAL arc to 0.01–0.16° longitude.

### 4.4 Fuel: PDA and fuel performance factor (Godfrey 2020)
`data/text/Performance Degradation Allowance and the Fuel Performance Factor.md`.
- **Claim.** From 84 MH371 ACARS messages (3 stable cruise points, FOQA-calibrated flow sensors), fuel performance factor ~**1.41 %** (1.04–1.78 %), R/L engine flow difference **1.53 %**. This matches the MAS-set 1.5 % and the SIR statement that the right engine burns 1.5 % more.
- **Quality.** Only 3 stable points. It conflates the airline performance factor with the PDA used in endurance models, and gives no endurance number.
- **Implication.** It corroborates the **right-engine-first** flame-out sequence used in chapter 09 and the ~1.5 % PDA in IG/Blowin' fuel checks. Fuel constrains speed, and speed constrains latitude. open-search-map's fuel check (`work/osm/sources_fuel-check.md`, Boeing SIR App. 1.6E inputs, ±10 min 1σ) finds only **M0.80–0.81 (35.8–36.8°S)** steady routes reaching 00:17 ± 20 min. The best satellite fits (M0.82–0.83, ~37.6–38°S) run dry 15–35 min early unless fuel-saving behaviour is assumed. The IG needs packs-off or one-engine periods for the same reason (UGIB 2020, cited there). **Weight: moderate.** Fuel does not exclude any latitude on its own, but it penalises "fast" southern fits and is the strongest argument against post-00:19 powered flight (chapter 09).

## 5. Surface search and observations in 2014

### 5.1 Aerial search, 18 March – 28 April 2014
- **Record.** AMSA daily areas, from `Putting the Pieces of the MH370 Puzzle Together.md` (Don Thompson's tracing): 18–27 Mar at 39–41°S, mostly east of the arc; 28 Mar–3 Apr 27–33°S (esp. 30–32°S); 4–14 Apr 20–26°S (esp. 20–21°S); 15–17 Apr ~30°S; after 18 Apr 21–28°S; **35–37°S never covered**. Coverage of the CSIRO 30°S debris field was only **11.07 %** (91,435 of 826,327 km² over 7 days), with strip spacing 27.8 km, later 13.9 km. Thompson's comment is that the spacing suited a radar search for a yacht.
- **Quantified** (open-search-map, `work/osm/j_aerial-2014.json`). Forward drift from the arc through traced AMSA areas on 14 days to 6 April, POD 0.5. P(debris field missed by every traced day):

| Arc latitude | 21°S | 23°S | 25°S | 26°S | 28°S | 30°S | 32°S | 33°S | 34°S | 35°S | 36°S | 37°S | 38°S | 39°S | 40°S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P(missed) | 0.80 | 0.86 | 0.83 | 0.70 | 0.81 | 0.24 | **0.09** | 0.34 | 0.65 | 0.92 | **1.00** | 0.97 | 0.65 | 0.51 | 0.62 |

- **Caveat that matters.** No charts were archived after JACC took over: 1–5 April day by day, and 7–28 April. That is exactly when the search worked 20–28°S. open-search-map states that northern latitudes "are in reality more ruled out than this analysis shows". The ATSB/CSIRO statement, from the real polygons, is that the aerial search "effectively ruled out impacts between about 26°S and 32.5°S" (`work/osm/sources_suggestion.md`). Using P(missed) ≈ 0.7–0.85 at 24–26.5°S, as the traced data give, is therefore **optimistic for the north**. The parent synthesis's 24–26.5°S residual should be checked against the ATSB/CSIRO 26°S bound [INFERENCE].
- **Weight: moderate–high** for 30–33°S (corroborated by CSIRO with the real polygons). Low for 35–37°S, where it is uninformative and so removes nothing.

### 5.2 Satellite imagery
(`work/osm/sources_sightings.md`, `sources_catalogue-2014.md`)
- The **Australian** objects (16 Mar, 43°58'S 90°58'E and 44°03'S 91°13'E, ~24 m and ~5 m) and the **Chinese** Gaofen-1 object (18 Mar, 44.95°S 90.22°E) cannot be MH370 debris. No drift particle from the arc at 20–40°S reaches 44–45°S in 8–10 days; the nearest is 434 km away. Aerial searches there found nothing. **Refuted as MH370.**
- The **French Pléiades** objects (23 Mar: 70 objects, 12 "probably man-made", 34.4–35.4°S 90.4–91.4°E) drift back only to **34.5–36.5°S** (mean 35.3°S). The French radar box gives 34.5–36.75°S. CSIRO independently obtained 35.6°S 92.8°E, and OI 2018 covered that point without result. The objects were never identified, and Geoscience Australia found the 0.5 m imagery could detect but not identify flaperon-sized objects. **Weight: low–moderate.** It points to the 35–36.5°S band that the aerial search never covered, and only if the objects were debris.
- **Public catalogues:** no footprint in the arc band 8–20 March 2014. The scenes that matter (government-tasked) are not public. The closest public scenes, SPOT-6 on 31 Mar (99.8 % cloud) and RADARSAT-2 on 2 Apr (8 m), are unlikely to be informative.

### 5.3 Pinger detections, April 2014
(`work/osm/sources_pings-2014.md`; `Niels Tas – Summary …` "S21 acoustic ping area")
- **Haixun 01**, 4 April: 25.975°S 101.461°E, hand-held hydrophone from a boat. That is ~12 NM from the arc. A weaker detection followed on 5 April about 2–3 km away.
- **Ocean Shield** TPL-25 detections 1–4 (5–8 April): positions digitised from ATSB 2017 Figs 23 and 25 (±0.5 km). The area is about 300 NM from the Chinese contacts (BBC, 7 April 2014), near **21°S 104°E**, on the arc. A fifth "detection" was a TPL malfunction.
- **Outcome.** Bluefin-21 side-scan covered **~860 km²** around the detections and found nothing. On 29 May 2014 the ATSB said "the area can now be discounted as the final resting place of MH370". Phoenix International later traced a faulty self-test cable that made the locator emit ~33 kHz with similar characteristics (ATSB 2017 p.40). A US Navy official called the pings likely man-made; the Navy called that "speculative".
- **Status: refuted** as beacon detections. Two consequences matter for search planning. (a) **The arc near 21°S is not entirely unsearched**: ~860 km² of high-quality AUV coverage exists there. That is small next to a ±25 NM strip per degree of latitude (~5,000 km²/° [INFERENCE: 50 NM × 60 NM × 1.852²]), but it should be removed from any "never searched" residual at 20–21.5°S. (b) Tas's remark that the ping origin "remains unexplained" is superseded by the cable finding. **Weight: none** as evidence of location.

### 5.4 Ships of opportunity
(`work/osm/sources_ships-2014.md`; Global Fishing Watch AIS events, which have sparse 2014 satellite AIS)
- **XUE LONG** (Chinese research icebreaker) moved slowly for ~25 h, 12 Mar 04:14 to 13 Mar 05:11 UTC, at **34.84°S 92.98°E**, ~10 km from the arc and 4–5 days after the crash. Drift model: if the end was at 34.75–35.0°S, 10 %, 23 % or 69 % of floating debris was within 10, 20 or 50 km of it.
- **ORYONG NO801** (Korean longliner) fished 13–19 March at **35.3–36.2°S 91.8–93.7°E**. On 14 March at 35.89°S 91.82°E, 2–38 % of debris from a 35.75°S start was within 10–50 km.
- **Status.** Neither ship is known to have been asked. A "no" weakens those latitudes only slightly (night, sea state, nobody looking). A "yes" would be the first independent surface observation in the 35°S band. **Weight: none yet; cheapest open lead in this chapter.**

## Implications for the search

1. **Remove, don't add.** Most items here remove probability rather than add it:
   - Single-path reconstructions at 26.9–37.6°S are inside searched strips and are refuted as point predictions under a near-arc end.
   - The aerial search disfavours 30–33°S.
   - The 43–45°S satellite objects and the pinger areas are excluded.
   - The Bluefin-21 patch at ~21°S is searched seabed.
2. **Unsearched arc with any published support.**
   - South of 39.45°S: LANL 40.4°S, and open-search-map's best end-of-flight windows at 39.6–40.2°S.
   - North of 25°S: Godfrey's Cocos path at 23.5°S, and the parent's satellite-only drift-allowed BFO solution at 20–21.5°S.
   - None of these single-author paths carries real weight alone. They are consistent with, not evidence for, the parent's along-arc residuals.
3. **Calibration caps resolution.** BFO bias drift (~0.33 Hz/h, ~2.5 Hz per flight) and flight-specific bias (MH371 ~170 vs MH370 ~150 Hz) mean BFO-mean arguments cannot resolve end latitude better than ~2°. Search blocks should be planned along the arc in units of ≥ 2° rather than around point predictions.
4. **Concrete, cheap actions.**
   - Ask Sajo Industries (ORYONG NO801) and the Polar Research Institute of China (XUE LONG) for logbooks for 12–19 March 2014.
   - Request the full AMSA/JACC daily aerial-search polygons for 1–28 April 2014, to settle how strongly 20–28°S was covered.
   - Request raw Inmarsat burst metadata (C/N0 at 18:25 and 00:19, IAI Ep. 5).
   - Publish towed-sonar coverage/quality metadata at ~34.5°S 93.5°E (Tas).
   - Military radar raw returns and JORN/SIGINT records would only refine the start of the southern leg. They are not location evidence.

## Sources

**data/** (texts in `data/text/` unless noted)
- `Paper-IAI-Episode-1-MAS370-9M-MRO-Diversion-from-Flight-Plan.md`; `Script-IAI-Episode-2-MAS370-9M-MRO-Unforeseen-Destination.md`; `Script-IAI-Episode-3-MAS370-9M-MRO-Military-Surveillance.md`; `Script-IAI-Episode-4-MAS370-9M-MRO-Signals-Intelligence.md`; `Script-IAI-Episode-5-MAS370-9M-MRO-Withheld-Data.md`; `Script-IAI-Episode-7-MAS370-9M-MRO-Plausible-Hypothesis.md`
- `How to play Russian Roulette and Win.md`
- `Brian Anderson Deducing the Speed of MH370 Mid-Flight.md`; `articles/Deducing the Mid-Flight Speed of MH370.md`
- `articles/Comparison of MH370 Flight Paths Based on Waypoints.md`; `articles/An Investigation of a MH370 Hybrid Flight Path.md`; `articles/The long hunt for a diversion airport.md`; `articles/Where is MH370.md`; `articles/Where is MH370 and how will it be found.md`; `articles/MH370 Flight Path Model version 16.md`; `articles/MH370 Data Alignment Model.md`; `articles/More Analyses of MH370 Data.md`
- `2016-08-25 MH370 Path Towards McMurdo Station.md`; `The End Point of MH370.md`; `Reconstructed Flight Paths.md`; `Putting the Pieces of the MH370 Puzzle Together.md`; `MH370-Story-21FEB2015.md`
- `Niels Tas - Summary of MH370 Path Estimates obtained through Interpolation of the BFO and BTO data after 1941 UTC.md`; `Niels Flight Path Python Implementation V2.md`
- `Sid Bennett - The Whereabouts of MH370  12May 2020.md`; `LANL The Mathematical Search for MH370 LA-UR-14-25015.md`; `MH370_Report_Mike_Eichhorn.md`; `Blowing in the Wind - Scanning the Southern Indian Ocean for MH370 - 24th June 2019.md`
- `Steve Kent MH371 BTO BFO Calculation.md`; `MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.md`; `Performance Degradation Allowance and the Fuel Performance Factor.md`
- `data/All ARCs/Deriving Net L band Propagation Delay.pdf`; `data/All ARCs/ReadMe.txt`; `data/All ARCs/ARCs_1-7_2015-04-06.kmz`; `data/MH370 Data Alignment Model.xlsx`

**work/osm/** (open-search-map, F. Lilani, CC BY 4.0, https://github.com/lilani-dk/mh370-open-search-map)
- `sources_radars.md`, `sources_radar-traced.md`, `sources_simulator.md`, `sources_witness-sightings.md`, `sources_satellite-tests.md`, `sources_sightings.md`, `sources_catalogue-2014.md`, `sources_pings-2014.md`, `sources_ships-2014.md`, `sources_aerial-2014.md`, `j_aerial-2014.json`, `sources_fuel-check.md`, `j_fuel-check.json`, `sources_suggestion.md`
- Contrail re-run: https://github.com/lilani-dk/mh370-contrail-test

**External**
- BBC News, 7 April 2014, "Malaysia flight MH370: Pursuing those pulses" (Ocean Shield ~300 NM from the Chinese contacts): https://www.bbc.com/news/world-asia-26912071
- ATSB, *The Operational Search for MH370* (3 Oct 2017), pp.38–41, and JACC release 29 May 2014, as quoted in `work/osm/sources_pings-2014.md`
- V. Lyne (2024), J. Navigation 77(2):201–218, doi:10.1017/S0373463324000262 (contrail/cloud-trail claim; see chapter 09)
