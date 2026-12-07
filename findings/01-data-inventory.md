# 01 — Data inventory

What is in `data/`, what each item claims, how much weight it can bear, and how this report used it.

> **Key points**
> - `data/` holds 41 top-level PDFs, 2 Excel workbooks, 16 short articles (`data/articles/`), 3 KMZ arc files plus 3 "FINAL" 7th-arc KMZs, a ReadMe and one PDF note (`data/All ARCs/`), and 125 PNG run tables (`data/Blowing in the Wind/`). `data/text/` mirrors every PDF and PNG as an LLM transcription (`.md`).
> - Nearly all of it is **independent analysis by the "Independent Group" (IG)**, and most of that is by one author, Richard Godfrey (about 40 of the 60 PDF/XLSX documents). Only one item is peer reviewed (Eichhorn & Haertel, IEEE OCEANS 2016). Three are institutional reports (LANL, 2014). None is an official investigation report: the ATSB, DSTG, Malaysian SIR and Inmarsat primary documents are **not** in `data/`.
> - The only primary measurements in the folder are second-hand copies: the Inmarsat SATCOM log, the I-3F1 ephemeris and the Perth GES constants as tabulated in Godfrey's `MH370 Flight Path Model V16.1.xlsx`, and the 7th-arc geometry in the KMZs. This report validated both against its own BTO/BFO model before using them.
> - The end points claimed across the folder run from 20.5°S to 40.4°S on the 7th arc, plus some off-arc outliers (Maldives, 10–11°S 77–88°E, 29.1°S 99.9°E). Most claimed end points between 25°S and 39.45°S **have already been searched by sonar**. The exceptions that fall outside searched seabed are LANL's 40.4°S 83.0°E, Godfrey's 2018 drift point of 20.5°S, the Cocos diversion point (23.5°S 102.7°E), and the off-arc WSPR point.
> - WSPR-based documents (6 items) are **disputed**. Their detection method has no published false-alarm rate, and their own validation case does not meet the claimed accuracy.

## Legend

**Weight** (the evidential standing of the document itself, not whether its conclusion is right):

| Code | Meaning |
|---|---|
| PR | Peer-reviewed publication |
| INST | Institutional technical report (government lab), not peer reviewed |
| IND | Independent analysis: self-published or blog, method stated and reproducible in principle |
| IND-s | Independent analysis, **superseded**: by the author's later work, or because its end point has since been searched with nothing found |
| DISP | Disputed: the core method is contested, or key claims were refuted by later analysis |
| CTX | Context or advocacy (video scripts, essays); no new quantitative evidence |

**Searched?** compares the claimed end point with the seabed searches: ATSB/GA 2014–17 covered ~39.45–33°S, OI 2018 covered ~36–25°S within ±22 NM of the arc, and OI 2025–26 covered ~7,571 km² at 33–36°S. "Yes" means it lies inside a searched band near the arc. [INFERENCE] for points where the off-arc distance is estimated from the 7th-arc reference longitudes (20°S 104.48E, 25°S 101.84E, 30°S 98.13E, 33°S 95.18E, 35°S 92.77E, 38°S 88.18E, 40°S 84.08E).

Abbreviations: RG = Richard Godfrey; IG = Independent Group; UGIB = Ulich/Godfrey/Iannello/Banks 2020 "Final Resting Place" (cited in the data, not itself in `data/`); FMT = final major turn; BTOR/BFOR = BTO/BFO residual.

---

## 1. Satellite data and BTO/BFO model validation

| File | Author, date | Content | Key quantitative claim | Weight |
|---|---|---|---|---|
| `MH370 Flight Path Model V16.1.xlsx` | RG [attribution INFERENCE from naming], Dec 2015 | 5 sheets: `Key Points` (path through every log event), `MH370 Data Communication Logs` (1,118 rows, the Inmarsat log), `Constants` (Perth GES, Burum, satellite nominal, WGS-84), `Satellite Data` (I-3F1 ECEF state vectors every 1 s from 15:59:55 UTC, 37,802 rows), `FMT` | End point **38.1866°S 88.0366°E** (00:19:29); per-arc calibrated errors 1.3–5.3 km BTO, ≤1.3 Hz BFO; weight 174,000 kg at 00:19:29. Searched? **Yes** (ATSB) | IND-s (path superseded by the author); **log and ephemeris valuable as data** |
| `MH370 Data Alignment Model.xlsx` | RG, Nov 2015 | Sheets `Data`, `ADS-B`, `ACARS`, `Radar Part 1`, `Radar`, `Satellite`: merges ATC, ACARS, ADS-B, military radar and SATCOM with per-row fuel, winds and BTO/BFO error | End point **34.86°S 93.107°E** at 00:19:37, fuel 0 kg at 00:19:29; 20:41 BTO error −7.3 km is an outlier. Searched? **Yes** (ATSB + OI 2025) | IND-s |
| `Steve Kent MH371 BTO BFO Calculation.pdf` | S. Kent ("sk999"), 1 Jan 2018 | BTO/BFO model run on MH371 (Beijing–KL, same aircraft and SDU, known ACARS path) | IOR BFO residual RMS 2.0–2.4 Hz after channel offsets; BTO drift ~40 µs peak, RMS 33 µs (R1200), R600 outliers ~200 µs; descent BFO envelope ~20 Hz | IND (one of the few validations against a known flight) |
| `MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.pdf` | RG, 10 Aug 2019 | BFO model on MH16 (sister 777), digitised from the Inmarsat and DSTG figures | BFOR SD 3.71 Hz, peaks +5.96/−8.76 Hz in turns; drift 0.33 Hz/h; proposes a 4.8 Hz SD acceptance limit | IND (digitised inputs) |
| `Brian Anderson Deducing the Speed of MH370 Mid-Flight.pdf` | B. Anderson, 26 Dec 2014 | Tangent-point geometry: minimum satellite range between the 19:41 and 20:41 arcs | GS **494 kn** (TAS ≈ 484 kn) with straight, constant-speed flight; plausible range 400–510 kn | IND (sensitive to the tangent time; a turn in 19:41–20:41 breaks it) |
| `articles/Deducing the Mid-Flight Speed of MH370.pdf` | B. Anderson, blog version 20 Mar 2015 (written 26 Dec 2014) | Same tangent-point method; planar and spherical versions | Planar 476 kn; spherical GS 494 kn / TAS ≈ 484 kn; tangent 11.2 min after 19:41 | IND (duplicate of the row above) |
| `Niels Tas - Summary of MH370 Path Estimates obtained through Interpolation of the BFO and BTO data after 1941 UTC.pdf` | N. Tas, 2017–2019 | Polynomial interpolation of r(t) from BTO and D(t) from BFO; integrates a level path and picks the straightest | ~180°T path ending **~34.5°S** on the 7th arc; recommends S34.5 as the search centre. Searched? **Yes** | IND-s |
| `Niels Flight Path Python Implementation V2.pdf` | N. Tas, Feb 2021 | Python version: ~50k paths over FL, thrust mode and residual Doppler offset; 24 paths pass the filters | Impact **32.5–36.1°S**. Searched? **Yes** | IND-s |
| `All ARCs/Deriving Net L band Propagation Delay.pdf` | M. Exner, 28 May 2014 | BTO decomposition: BTO = 2·TD_C + 2·TD_L + K; K calibrated on the ground at 16:00–16:28 | Formula only; no numeric K given | IND (method note) |

Notes: the **Inmarsat log, ephemeris and GES constants** in V16.1 are transcriptions of material Inmarsat, ATSB and Malaysia published in 2014–15 (Ashton et al. 2015, *J. Navigation* 68(1)). The originals are not in `data/`. This report reproduced the R1200 BTO bias from 48 KLIA-gate bursts in that log (−495,679.9 µs, SD 29.6 µs; `work/mh370lib.py`). That agrees with Ashton et al.'s −495,679 µs, which is evidence that the transcription is faithful [INFERENCE].

## 2. Arc geometry (KMZ)

| File | Author, date | Content | Key quantitative claim | Weight |
|---|---|---|---|---|
| `All ARCs/ARCs_1-7_2015-04-06.kmz` | IG (M. Exner per folder context [INFERENCE]), 6 Apr 2015 | Ping rings ARC-1…ARC-6 Rev4 and ARC-7 at 0 ft and 35,000 ft (279–502 vertices each) | 7th arc (0 ft) at 25°S 101.889E, 30°S 98.255E, 35°S 92.637E, 40°S 84.141E | IND (geometry) |
| `All ARCs/ARCs_1a-1f_2015-04-06.kmz` | same, 6 Apr 2015 | Rings for the 18:25–18:28 log-on sequence (ARC_1a…1f) | 306–308 vertices each | IND |
| `All ARCs/ARCs_A-D_2015-04-06.kmz` | same, 6 Apr 2015 | Rings A, B (Rev4), C, D (Rev5); not labelled; [INFERENCE] they belong to non-hourly events (calls, etc.) | 370–385 vertices each | IND (unlabelled) |
| `All ARCs/FINAL 7th arcs/001933_Combined_R600&R1200_20000.kmz` | same, Dec 2017 calibration | 7th arc at 20,000 ft from the R600/R1200 offsets recalibrated on MH371 | ~2 NM from the 2015 arc; 501 vertices, 43.7°S–44.8°N | IND; **used operationally by OI 2018** (per ReadMe) |
| `All ARCs/FINAL 7th arcs/7th_arc+22nm.kmz` | same | Arc offset +22 NM (outer) | Edge of the OI 2018 search swath | IND |
| `All ARCs/FINAL 7th arcs/7th_arc-22nm.kmz` | same | Arc offset −22 NM (inner) | Edge of the OI 2018 search swath | IND |
| `All ARCs/ReadMe.txt` | same | Provenance of the FINAL arcs | "All three FINAL 7th arc files are for Altitude=20,000 feet… used by OI for the Jan-May 2018 search" | IND (provenance statement) |

## 3. Flight-path reconstructions (satellite + winds + fuel models)

| File | Author, date | Content | Key end point claim | Searched? | Weight |
|---|---|---|---|---|---|
| `Blowing in the Wind - Scanning the Southern Indian Ocean for MH370 - 24th June 2019.pdf` | RG, B. Ulich, V. Iannello, 24 Jun 2019 | Systematic scan of 1,372 paths: 5 nav modes × speed modes × FL, GDAS winds, filters on SD BTOR < 47 µs, SD BFOR < 4.3 Hz, PDA | All end points already searched within ≥±25 NM; one ROI **~34.4°S** (LNAV 180°T from near BEDAX, LRC, FL385–403) | Yes | IND (most systematic IG scan) |
| `Blowing in the Wind/*.png` (125 files) | RG, 2019 (model "V19.2 RG") | One statistics table per run; see §3.1 | Best BTO runs reach ~17–20°S by 00:11; best BFO runs ~30.5°S; compromise runs 30.35–33.42°S at 00:11 | Mostly yes | IND (raw model output) |
| `Sid Bennett - The Whereabouts of MH370  12May 2020.pdf` | S. Bennett, 28 Mar 2020 rev. 12 May 2020 (+Addendum Oct 2020) | Fit with B. Martin's spreadsheet: 296°T offset on N571, FMT near IGOGU, 186°T, LRC FL390–410 | 7th arc **37.57°S 88.99°E** | Yes | IND-s |
| `LANL The Mathematical Search for MH370 LA-UR-14-25015.pdf` | T. Kunkle, E. Fenimore, R. Stead (LANL), 28 Dec 2014 | Least-squares constant-GS great circles fitted to BTO ranges; BFO as a check; adds the HA01 acoustic candidate | **40.4°S 83.0°E**, initial bearing 193°T, 492 kn, impact ~00:20:15 | **No** (south of 39.45°S) | INST, but the method is weak: zero wind, constant GS, the 18:40 BFO ignored, and the authors' own fuel model gives exhaustion at 00:13 |
| `MH370-Story-21FEB2015.pdf` | RG / IG compilation, 21 Feb 2015 | Slide-deck history of 2014 IG and ATSB estimates; reproduces the Inmarsat log | IG estimates ~36–38°S (e.g. Hyman & Martin 36.25–38.75°S, 86.75–90.25°E) | Yes | IND-s (historical) |
| `Putting the Pieces of the MH370 Puzzle Together.pdf` | RG, 1 Aug 2017 | Synthesis: fuel, 18:40 BFO, winds, simulator data, no WA debris, centre-line drift | **30.5°S** on the arc (late FMT, toward NZPG/YWKS) | Yes (OI 2018) | IND-s |
| `2016-08-25 MH370 Path Towards McMurdo Station.pdf` | V. Iannello & RG, 24–25 Aug 2016 | Great circle toward NZPG from the captain's simulator points; M0.798 FL350 | **26.90°S 100.57°E** | Yes (OI 2018) | IND-s (BFO errors up to 11.75 Hz; 43-min hold assumed) |
| `The End Point of MH370.pdf` | RG, 12 Mar 2017 | Waypoint-traced BFO-zero tracks at 494 kn, FL340 | **28.5–32.0°S**, with drift 29–31°S; ~30°S fits YWKS | Yes | IND-s |
| `Reconstructed Flight Paths.pdf` | [INFERENCE] RG, c. 2017–18, undated | >700 paths from 2nd-arc starts 4°S–16°N | ~30°S favoured; labelled ends 26.8°S 100.9E, 28.3°S 99.6E, 30.0°S 98.3E, 34.3°S 93.7E | Yes | IND-s |
| `How to play Russian Roulette and Win.pdf` | RG, 17 Feb 2019 | Essay on mid-air collision risk while flying dark; argues for FL385–405 and an offset on N571 | No end point | — | CTX (speculative intent) |
| `articles/An Investigation of a MH370 Hybrid Flight Path.pdf` | D. Thompson & RG, 12–15 Mar 2016 | Great circle to waypoint 30S 090E, then a constant-magnetic-heading leg | **37.34°S 89.48°E**; RMS BTO 3.4 km, BFO 1.0 Hz excluding 19:41 | Yes | IND-s (waypoint chosen from earlier fits; circular) |
| `articles/Comparison of MH370 Flight Paths Based on Waypoints.pdf` | RG, 1 Feb 2016 | Single and triple waypoint fits from early and late FMT | Best 3090S (30S 90E) RMS BTO ~12.4 km; triplet NISOK→ISBIX→3090S RMS BFO 1.7 Hz | Yes | IND-s (overfitting risk) |
| `articles/MH370 Flight Path Model version 16.pdf` | RG, 9–10 Dec 2015 | Write-up of model v16/v16.1 (the V16.1 workbook) | v16.0 **38.4°S 87.7°E**; v16.1 **38.2°S 88.0°E** | Yes | IND-s |
| `articles/MH370 Data Alignment Model.pdf` | RG, 24–27 Nov 2015 | Write-up of the Data Alignment workbook | Two-source points; 00:19:29 needs 5,394 fpm descent, 00:19:37 needs 15,873 fpm | Yes | IND-s |
| `articles/Where is MH370.pdf` | RG, 14 Feb 2016 | Mach sweep M0.68–0.84 at FL340, late and early FMT | Best M0.81, 186.1°T, **37.3°S 89.3°E** (RMS BTO 7.0 km) | Yes | IND-s |
| `articles/Where is MH370 and how will it be found.pdf` | RG, 10 Jul 2016 | Ground-speed bounds from radar and Anderson; ignores BFO and drift | Example path **34.09°S 94.01°E**; recommends 31.5–35.0°S ±10 NM | Yes | IND-s |
| `articles/The long hunt for a diversion airport.pdf` | RG, 18 Oct 2016 | Sequential diversion hypothesis ending at Cocos (YPCC) | **~23.5°S 102.7°E** on the arc | **No** (north of 25°S) | IND (overfit; requires an active pilot) |
| `articles/More Analyses of MH370 Data.pdf` | V. Iannello, 16 Feb 2017 | Blog summary of RG's drift result and Holland's BFO paper | Holland: descent 2,900–6,800 fpm at 00:19:29, 13,800–17,600 fpm at 00:19:37 | n/a | IND (secondary summary) |

### 3.1 The 125 "Blowing in the Wind" PNG run tables

- **Naming:** `MH370 Flight Path Model V19.2 RG <mode> <speed> <FL> <initial bearing>.png`. Modes: CMH, CMT, CTH, CTT, LNAV. Speed: `CM 0.84 FL403` or `LRC FL290|FL350|FL390`. Bearing: 155.0–190.0°.
- **Grid:** each of the 12 CM/CT combinations has 7 bearings (160–190° in 5° steps). LNAV LRC FL290/350/390 have 8 each (155–190°). LNAV CM 0.84 FL403 has 17, including fine steps near 160°.
- **Content of each table** (table only, no maps):
  - start time (all 19:32:00 UTC) and the fitted start lat/lon;
  - nav mode, initial bearing (°M for CMH, °T otherwise), Mach (a range for LRC), FL and altitude;
  - the 19:41:03 and 00:11:00 positions and tracks (no 00:19 point);
  - MEAN/RMS/STDEV BTOR, STDEV BFOR, RMS GSE;
  - correlation coefficients (BTOR start vs end, vs time, ∂BTOR vs downwind GSE+ATW, BFOR vs time, BFOR vs BTOR).
  - 41 tables use a shorter 25-field layout with RMS BFOR and two CCs.
- **Transcription quality:** `data/text/Blowing in the Wind/*.md`. Three tables were checked field by field and match. The OCR drops decimal points in a few cells (e.g. `5999` for 5.999), and `work/a_bitw.py` repairs these.
- **Caveats:**
  - The start position at 19:32 is free. The lowest-BTOR runs start at 14–17°N. Reaching that from the 18:22 radar point (6.58°N 96.34°E) means ~1,000 km in 70 min, about 460 kt: possible at cruise speed, but only with no southward turn before ~19:20. The 18:40 call BFO then needs a descent or a non-southern track ([chapter 3](03-flight-path-families-and-bfo.md) §4).
  - RMS BTOR values (34–400 µs) are mostly well above the ~29 µs BTO noise.
  - The CTT and LNAV CM 180 tables are identical.

## 4. Fuel and performance

| File | Author, date | Content | Key quantitative claim | Weight |
|---|---|---|---|---|
| `Performance Degradation Allowance and the Fuel Performance Factor.pdf` | RG, 12 Apr 2020 | MH371 ACARS fuel-flow calibration for 9M-MRO | Fuel performance factor ~1.41% (individual 1.04–1.78%); right engine burns 1.53% more than the left, matching the MAS 1.5% and the SIR | IND (useful constraint; single flight) |

Fuel figures also appear in V16.1, the Data Alignment workbook and `Blowing in the Wind` (PDA for MEFE at 00:17:30). No official Boeing endurance tables are in `data/`.

## 5. Drift, debris and marine biology

| File | Author, date | Content | Key quantitative claim | Searched? | Weight |
|---|---|---|---|---|---|
| `MH370 Floating Debris Drift Analysis - 12th January 2021.pdf` | RG, 1/12 Jan 2021 | Statistical fit of 18 usable debris finds to the CSIRO (Griffin) simulation output | Common origin **34.13°S ± 1.06°**, within 65 NM of the UGIB LEP 34.2342°S 93.7875°E | Yes | IND (relies on CSIRO data; agrees with CSIRO's 35.6°S [INFERENCE]) |
| `Drift Analysis of MH370 Floating Debris.pdf` | RG, 16 Jul 2018 | Deterministic mean-flow tracks from GDP drifters, one track per start latitude | Start **~20.5°S**; recommends searching 25.0–20.0°S ±22 NM | **No** | IND-s / DISP (no dispersion; contradicted by the author's own 2021 study) |
| `The probable End Point of MH370.pdf` | RG, 12 Feb 2017 | GDP drifter database (67 drifters, 1995–2016) with a 60-day efficiency factor, plus barnacle temperatures | **~30°S (29–31°S)**; great circle to YWKS crosses the arc at 29.87°S | Yes | IND-s |
| `2016_Eichhorn Haertel_IEEEOceansShanghai_A Debris Backwards Flow Simulation System for Malaysia Airlines Flight 370.pdf` | M. Eichhorn, A. Haertel (TU Ilmenau), IEEE OCEANS 2016 Shanghai | Backward/forward particle tracking (HYCOM, CMEMS currents only) from the Réunion flaperon | "Source 2" ~10–11°S, 77–88°E, far off the arc; the authors stress the large uncertainty | n/a (off-arc) | **PR**, but currents-only with no leeway; conflicts with the satellite data |
| `MH370_Report_Mike_Eichhorn.pdf` | M. Eichhorn, 17 Mar 2021 (CC BY-SA) | Two-way particle tracking, 32 debris items, CMEMS currents + L4 wind leeway α, DBSCAN clusters | Result driven by α: α 0–0.4% → Maldives (0.19°N 70.14°E); α 1.2% → 20.5°S 107.56°E; on the 7th arc favours **Source 5, 32.00°S 96.34°E** (range 20–28°S also suggested) | Source 5 yes | IND (extends PR method; highly α-dependent) |
| `Barnacles Temperature Path.pdf` | RG, 31 Dec 2016 | GDP buoys matching the De Deckker flaperon-barnacle temperature cycle (24 → 18–20 → 25°C) | Two fitting buoys left the arc near 28.9°S 98.5E and 28.2°S 99.5E | n/a | IND (qualitative) |
| `Optimum Sea Temperatures for Barnacle Growth.pdf` | RG, 1 Jan 2017 | Lepas growth temperatures vs 21 GDP buoy paths | Flaperon route E→W in the 20–30°S band | n/a | IND (qualitative; no inversion) |
| `Jefferys Bay Debris Analysis 2021-03-07.pdf` | M. Exner & D. Thompson, 7 Mar 2021 | Identification of an Aug 2020 find at Jeffreys Bay (34.041°S 24.91°E) from photos | B777 right-wing inboard spoiler #8/#9; fracture pattern suggests span-wise wing flex, i.e. a high-load descent, not a ditching | n/a | IND (photo-only ID; not officially confirmed) |
| `CAPTIO MH370-Flaperon-Ditching-from-CAPTIO-3AF-English.pdf` | A. Kamoulakos / CAPTIO team (3AF), c. 2018–19 | FE + SPH simulation of flaperon trailing-edge damage | Controlled ditching (153 mph, 500 fpm) explains the trailing-edge loss; wider scenario: ditching **near Christmas Island** | [INFERENCE] unsearched, but inconsistent with the Inmarsat end-of-flight timing | DISP (single load case; contradicted by Kenyon FEA and by the BFO descent rates) |
| `Tom Kenyon MH370 Flaperon Feasibility FEA Analysis (Rev 1.2).pdf` | T. Kenyon, 25 Nov 2020 | SolidWorks FEA of the inboard hinge | Flutter (cyclic lateral load) reproduces the fractures; a ditching load predicts damage that is not seen | n/a | IND ("feasibility grade"; photo-derived geometry) |
| `articles/An Investigation into Indian Ocean Drift Patterns from 37S on the 7th Arc.pdf` | RG, 10 Mar 2016 | Adrift model from a single start at 37°S | 5.8% of items reach the 4–34°S, 33–60°E box after 24 months; finds "consistent" with 37°S | Yes | IND-s (one start latitude; non-discriminating) |
| `articles/Destinations of Floating Debris from MH370  Starting on the 7th Arc between 30S and 38S.pdf` | RG, 30–31 Mar 2016 | Adrift, starts 30–38°S | Most likely start for the first three finds **30°S**; Mossel Bay reachable only from 30–34°S; notes the aerial search missed 34.5–37°S | Yes | IND-s |
| `articles/Drift of floating debris from close to the 7th arc in the weeks following the crash of MH370.pdf` | RG, 24 Mar 2016 | 20-day near-field drift; French satellite objects F1–F3 | Crash **35.92°S 91.65°E** if F1–F3 were MH370 | Yes | IND-s (object identity unverified) |
| `articles/Godfrey- Drift Model Says MH370 Might Have Crashed Further North on Arc.pdf` | V. Iannello summarising RG, 20 Jul 2018 | Blog version of the 2018 GDP-buoy study | Impacts as far north as 19–20.5°S possible; search 25–20°S | **No** | IND-s / DISP (same as the 2018 PDF) |
| `articles/Implications of the Absence of MH370 Debris on the Coast of Western Australia.pdf` | RG & D. Steel, 11–12 May 2016 | Adrift P(WA landfall) by start latitude 27–39°S | Minimum P at 34°S (0.00063); "best bet" **34°S 94°E** | Yes | IND-s (noisy, non-monotonic; ignores beach-search effort) |
| `articles/The Routes Taken by Floating Debris from MH370.pdf` | RG + Steel/Thompson addenda, 2–4 Apr 2016 | Adrift route split around Madagascar; barnacle discussion | 56/44 north/south split; >10,000 fragments implied, i.e. a high-energy impact | n/a | IND-s |
| `articles/What the nine debris finds may tell us about the MH370 end point.pdf` | RG, 2 Jun 2016 | Adrift weighting of nine finds by start cell | On arc **30°S 98°E** (3.27%); hot spot **30°S 99°E just outside the arc** (1.03%); unlikely south of 36°S | On-arc yes; 30S 99E is ~45 NM east of the arc, outside the OI ±22 NM swath [INFERENCE] | IND-s |

## 6. Hydroacoustic and seismic

| File | Author, date | Content | Key quantitative claim | Weight |
|---|---|---|---|---|
| `LANL Richard Stead Seismic and hydroacoustic analysis relevant to MH370 03072014 LA-UR-14-24972.pdf` | R. J. Stead (LANL EES-17), 3 Jul 2014 | Review of the open stations H01, H08S, AIS | Weak H01 candidate at **~00:51:58 from 246.9°**; an AIS arrival ~00:26:25 dismissed as a local source; inconclusive | INST (no false-alarm statistics; DOA partly imposed by the picking constraint) |
| `LANL Fenimore Kunkle Stead How Common are Noise Sources on the Crash Arc of Malaysian Flight 370? LA-UR-14-28179.pdf` | E. Fenimore, T. Kunkle, R. Stead (LANL), late 2014 | H01 data back-projected onto the 7th arc | The Stead event is the strongest on-arc source but projects more strongly off-arc; the method cannot range | INST (figure labelling errors; phase speed 1.466 km/s) |
| `Hydrophone Data and MH370 Published.pdf` | RG, 28 Jul 2016 upd. 7 Aug 2016 (blog on D. Steel's site) | Re-ranges LANL "Signal Group A" (cluster 3) to the arc | If Group A is MH370: **30.0–33.6°S** near the arc | DISP (Group A is weak, likely ice-dominated; bearings inconsistent across versions) |
| `Hydrophone Data and MH370 Update 7th August 2016.pdf` | RG, same paper as standalone PDF | Same as above | Same; ice bearing differs between versions (196° vs 192.75°) | DISP (duplicate) |
| `Script-IAI-Episode-6-MAS370-9M-MRO-Underwater-Acoustics.pdf` | RG (IAI video script), 13 Feb 2026 | Review of Curtin, LANL and Cardiff candidates; Maskell proposal to use non-detection | No definitive impact signal; suggests using the negative information | CTX |

Cross-check by this report: `work/acoustic_candidates.json` and `work/a_acoustic_gate.py` test whether each published HA01 candidate could come from an impact on the 7th arc in the allowed impact window. Stead's 00:51:58 / 246.9° event crosses the arc at ~41°S, but only with a group speed of **1.51–1.60 km/s**, which is above the physical SOFAR range of 1.476–1.490 km/s. The open-search-map project's reconciliation (`work/osm/sources_hydro-reconcile.md`) also found that ~71% of *random* arrivals "fit" the arc. No published candidate stands out.

## 7. WSPR (amateur-radio "passive radar")

| File | Author, date | Content | Key quantitative claim | Weight |
|---|---|---|---|---|
| `Using the WSPRnet and Inmarsat Satellite data in the search for MH370.pdf` | RG, 14 Apr 2021 | Feasibility study: SNR and drift anomalies on long WSPR links | 12 "possible" detections, e.g. 21:20 UTC near 10.34°S 93.79°E, fitted to the UGIB LNAV-180 path | DISP (no baseline anomaly rate; ~128 chance crossings expected from 7,708 links; post-hoc selection) |
| `WSPRnet Propagation Technical Analysis 09092021.pdf` | RG, 9 Sep 2021 | Multi-hop propagation explanation; QF6036 example | "Generally within 18 nm" | DISP (a 1-SD SNR threshold flags ~32% of links by chance; its own example error is 32.7 nm; geometry physically implausible) |
| `GDTAA V2 Blind Test Flight 07092021.pdf` | RG, 28 Aug upd. 7 Sep 2021; test set by M. Glynn | Blind tracking of an A330 flight (revealed as QF6036) | Track overlay only; **no numeric error or detection rate scored against truth** | DISP |
| `MH370-Flight-Path-Analysis-31st-August-2023.pdf` | RG, H. Coetzee, S. Maskell, 31 Aug 2023 (232 pp) | 125 anomalous links → 67 positions 18:01–00:28 UTC; meandering track | Position indicator **29.128°S 99.934°E** at 00:26 (44.27 NM off the arc on 124.4°T); search box 70 × 42 NM around 28.782°S 99.362°E | DISP. Searched? **No** (outside the ±22 NM OI 2018 swath) |
| `Geocaching in the Ionosphere.pdf` | R. Westphal DJ4FF (DARC), HamSCI 2021 poster | WSPR aircraft scatter, including an MH370 claim | U-turn 17:22, FMT heading 180° at ~19:00 UTC; the author concedes WSPR is "a very poor detection, location and tracking system" | DISP (no false-alarm control; the FMT timing conflicts with the satellite consensus of ~18:40) |
| `Script-IAI-Episode-7-MAS370-9M-MRO-Plausible-Hypothesis.pdf` | RG (IAI), Feb 2026 | Captain-initiated diversion; WSPR track; failed ditching beyond the searched width | Map end ~29–30°S, 99–100°E; no coordinates in the text; WSPR "not yet a proven technology" (admitted) | CTX / DISP |

## 8. Radar, military and context (IAI video series)

| File | Author, date | Content | Key claim | Weight |
|---|---|---|---|---|
| `Paper-IAI-Episode-1-MAS370-9M-MRO-Diversion-from-Flight-Plan.pdf` | RG (IAI), 9 Jan 2026 | Deliberate "going dark" in 12 steps; military intercept failure | ADS-B end 17:20:34.55 (other RG documents give 17:21:34.55) | CTX |
| `Script-IAI-Episode-2-MAS370-9M-MRO-Unforeseen-Destination.pdf` | RG (IAI), 16 Jan 2026 | Satellite + fuel + debris → SIO; turn near SANOB to avoid RSAF AEW radar | End point 28–36°S near the 7th arc | CTX (the AEW assumption is not evidenced) |
| `Script-IAI-Episode-3-MAS370-9M-MRO-Military-Surveillance.pdf` | RG (IAI), 23 Jan 2026 | JORN OTHR could geometrically have seen MH370 | Capability only; RAAF says JORN was not operating | CTX |
| `Script-IAI-Episode-4-MAS370-9M-MRO-Signals-Intelligence.pdf` | RG (IAI), 30 Jan 2026 | Pine Gap / Diego Garcia could have intercepted the L/C-band signals | Capability only; no evidence of tasking | CTX |
| `Script-IAI-Episode-5-MAS370-9M-MRO-Withheld-Data.pdf` | RG (IAI), 6 Feb 2026 | Disclosure status of 41 data categories | Military radar and satellite surveillance described as withheld | CTX (useful checklist of data that may exist) |

(Episodes 6 and 7 are listed under §6 and §7.)

## 9. Coverage check

- **Every non-PNG file** in `data/` appears above:
  - top level: 41 PDFs + 2 XLSX;
  - `data/articles/`: 16 PDFs;
  - `data/All ARCs/`: 3 KMZ + 1 PDF + ReadMe;
  - `data/All ARCs/FINAL 7th arcs/`: 3 KMZ.
- The 125 PNGs are described as a set in §3.1.
- `data/text/` mirrors all of these as `.md` transcriptions:
  - top level (one per top-level PDF);
  - `articles/` (16);
  - `All ARCs/` (Exner PDF only);
  - `Blowing in the Wind/` (125).
- The transcriptions were produced by an LLM. Numbers stated in this report were checked against them, and they carry OCR risk where figures were transcribed.

---

## How the parent analysis used each item

| Item(s) | Used for | Where |
|---|---|---|
| `MH370 Flight Path Model V16.1.xlsx`: `Constants` | Perth GES position; satellite nominal values | `work/xlsx/*Constants.csv` → `work/mh370lib.py` |
| V16.1 `Satellite Data` | I-3F1 ECEF position/velocity at 1 s for every BTO/BFO prediction | `work/xlsx/*Satellite_Data.csv` → `mh370lib` ephemeris loader |
| V16.1 `MH370 Data Communication Logs` | Measured BTO/BFO; R1200 BTO bias recalibrated from 48 KLIA-gate bursts (−495,679.9 µs, SD 29.6 µs) | `work/xlsx/*Communication_Logs.csv` → `mh370lib.BTO_BIAS_R1200` |
| V16.1 BFO component columns ("EAFC Effect", "Eclipse Effect") | EAFC and eclipse terms of the BFO model (uplink Doppler + AES compensation + downlink Doppler + EAFC + eclipse + offset), validated on the logged data | `mh370lib.bfo_model`; `work/path_scan.json` (`work/a_paths.py`, wind-free path family scan) |
| V16.1 `Key Points`, Data Alignment workbook | Reference end points for comparison only; no calculations depend on them | `work/make_figures.py` (map markers) |
| KMZ arcs + ReadMe | Arc verification: the 7th arc from this report's BTO model (sea level, 00:19:29) matches ARC-7-0Kft to 0.01–0.16° longitude over 20–41°S (checked in `work/kmz/*.csv`). The ±22 NM files mark the OI 2018 swath | `work/kmz/*.csv` |
| `Blowing in the Wind` PNG tables | Re-analysis: 114 of 125 tables parsed into `work/bitw_runs.csv` (11 failed parsing or lacked fields); each 00:11 position projected to the 7th arc; BFO SD with a linear bias drift allowed, SD·√(1−CC²) | `work/a_bitw.py` → `work/bitw_analysis.json` → SAT likelihood in `work/a_synthesis.py`; `findings/figures/bitw_fit_vs_lat.png` |
| `Blowing in the Wind` 2019 PDF | Filter thresholds (SD BFOR 4.3 Hz) and the scan design | `a_synthesis.py` likelihood σ |
| LANL LA-UR-14-24972, LA-UR-14-28179, Godfrey hydrophone papers, IAI ep. 6 | Candidate HA01 arrivals (time, bearing) for physical gating against the arc and the impact window; the Stead AIS ~00:26:25 arrival tested against GEOSCOPE data | `work/a_acoustic.py`, `work/a_acoustic_gate.py` → `work/acoustic_candidates.json`, `work/acoustic_gate.json`; `work/a_seismic.py`; `findings/figures/acoustic_gate.png`, `ais_zoom.png` |
| Drift documents (§5) | Synthesis priors are taken from **external** models: the open-search-map drift ensemble and a CSIRO Gaussian (35.6°S, SD 1.5°). Godfrey 2021 (34.13 ± 1.06°S) is consistent with the CSIRO prior; Godfrey 2018 (20.5°S) and Eichhorn are compared but not used as likelihoods | `work/a_synthesis.py` (`DRIFT_OSM`, `DRIFT_CSIRO`) |
| Fuel document, Anderson, Kent, MH16 | Plausibility bounds (speed, BFO noise, fuel factor) when judging path families; not used as separate likelihood terms | narrative chapters |
| WSPR documents (§7) | Assessed for validity; not used as a likelihood term | WSPR assessment chapter |
| Debris failure-mode documents (CAPTIO, Kenyon, Jeffreys Bay) and Holland (external) | End-of-flight regime: high-energy descent near the arc vs glide/ditching; sets the near-arc ±15 NM band used in the synthesis | `a_acoustic_gate.py` impact windows; synthesis band width |

## External datasets fetched by the parent

| Dataset | Source | Local file(s) | Used for | Licence / status |
|---|---|---|---|---|
| ETOPO1 global relief, subsampled to 3′ (0.05°) | NOAA NCEI, https://www.ncei.noaa.gov/products/etopo-global-relief-model | `work/etopo_3min.npz` (50°S–5°N, 60–120°E, 1101 × 1201) | Bathymetry along HA01 and OHASISBIO propagation paths; acoustic shadow map; figure basemap | Public domain (US Gov) |
| MH370 Open Search Map GIS layers and analysis JSON | F. Lilani, https://github.com/lilani-dk/mh370-open-search-map | `work/osm_layers/*.geojson` (ATSB 2014–17 coverage and gaps, OI 2018 traced coverage and sites, OI 2025 AIS footprint, aerial 2014, 7th arc, sonar contacts, steep patches, hydrophones, estimates); `work/osm/j_*.json` (drift-ensemble, drift-buoys, drift-results, arc-likelihood, fuel-check, hydro-visibility, aerial-2014, end-of-flight); `work/osm/*.md` notes | Search-coverage fractions, aerial-miss probability and drift prior in the synthesis; acoustic-gate coverage test | CC BY 4.0. Underlying GA layers are CC BY 4.0, "Governments of Australia, Malaysia and the People's Republic of China, 2018". The `caption-tracks` AIS layer is credited, not CC BY |
| GEOSCOPE broadband, stations G.AIS (Amsterdam Island) and G.PAF (Port-aux-Français, Kerguelen) | RESIF FDSN web services, https://ws.resif.fr/ (network G, doi:10.18715/GEOSCOPE.G) | `work/seis/G.{AIS,PAF}.00.BH?.night.mseed` (BHZ/N/E, 20 Hz, 7 Mar 21:58 – 8 Mar ~03:00 UTC); `…cal0221.mseed` (21 Feb 2014 ~16:28–18:30 UTC reference window) | Test of the Stead AIS arrival and a joint AIS/PAF/HA01 impact hypothesis | Open data. Result (`work/seis_out/seismic_summary.json`): AIS 6 picks in 5 h, none in 00:15–00:45; PAF none |
| FDSN station metadata (AU and IM networks, incl. HA01 W1–W3) | EarthScope/IRIS FDSN station service | `work/stations.txt` | HA01 triad coordinates in `mh370lib.HA01` | Open. HA01 **waveforms are not public** (IMS): the waveform request returned no data |
| Royer, J.-Y. (2016), *Search for the flight MH370 impact site in the Indian Ocean from hydroacoustic data March 8, 2014*, Report LDO-201608, CNRS/UBO Brest, 22 Dec 2016 | Author report (OHASISBIO array) | `work/royer2016.pdf`, `.txt` | Receiver positions and status (SSEIR, SWAMS, NCRO, WKER, MAD; NEAMS lost on recovery) for the shadow map `work/a_shadow.py` | Report; no MH370 signal identified (per the parent's reading) |
| Holland, I. D. (DSTG), *MH370 Burst Frequency Offset Analysis and Implications on Descent Rate at End-of-Flight*, arXiv:1702.02432v3 | https://arxiv.org/abs/1702.02432 | `work/holland.html`, `.txt` | BFO model terms, handling of the 18:25 log-on BFOs, end-of-flight descent rates → impact window for acoustic gating | Preprint by a DSTG author (institutional) |
| Davey, Gordon, Holland, Rutten, Williams (2016), *Bayesian Methods in the Search for MH370*, ch. 5 "Measurement Model, Satellite Communications", pp. 23–34, Springer (open access) | https://link.springer.com/chapter/10.1007/978-981-10-0379-0_5 | read online (no local copy) | BTO σ 29 µs and R1200 T_channel −4,283 µs; BFO in-flight SD 4.3 Hz (Table 5.1), modelled σ 7 Hz; **BFO bias modelled as unknown constant, prior σ 25 Hz**; 18:40 C-channel track analysis | Institutional (DSTG), peer-reviewed book |

---

## Implications for the search

- **The folder is one school of thought.** About 40 of the 60 documents come from one author, and most of the rest come from his IG collaborators. Their end points moved over time: 38.2°S (2015) → 30°S (2016–17) → 20.5°S (2018) → 34.1–34.4°S (2019–21) → 29.1°S off-arc (WSPR, 2023). Each move partly tracked where the seabed had already been searched. Agreement between these documents is therefore not independent corroboration.
- **Primary data:** the only primary data here are the satellite log and ephemeris (second-hand, but they reproduce the published bias to <1 µs) and the arc geometry. Satellite-only evidence remains the backbone. Every other evidence line in `data/` (drift, acoustic, WSPR, simulator, fuel) is either model-dependent with wide uncertainty or disputed.
- **Unsearched claims in the folder:**

  | Claim | Location | Source | Status |
  |---|---|---|---|
  | LANL constant-speed solution | 40.4°S 83.0°E | LANL LA-UR-14-25015 | Weak method; its acoustic support fails the parent's speed gate |
  | Drift start latitude | 20.5°S | Godfrey 2018 | Disowned by its author's 2021 study, but consistent with the parent's satellite-only, drift-allowed BFO band of 20–21.5°S |
  | Cocos diversion | 23.5°S 102.7°E | Godfrey 2016 | Overfit, but inside the parent's highest-residual band of 24.0–26.5°S when combined with the open-search-map drift ensemble |
  | WSPR point | 29.1°S 99.9°E | Godfrey et al. 2023 | Disputed |
  | Adrift hot spot | 30°S 99°E | Godfrey 2016 | Lies outside the ±22 NM swath |

- **North end of the arc:** the PNG run tables carry real, if weak, information about the northern arc that the authors' own filters discarded. Their best-BFO family crosses the arc near 30.5–31°S. Their best-BTO family reaches the arc only north of ~21°S, but needs implausible start points. The parent's re-analysis (`work/bitw_analysis.json`) is the main way `data/` contributes to the north-of-25°S question.
- **What is missing:** none of the official primary sources are in `data/`. Missing items include the ATSB final and operational search reports, DSTG's full book, the Malaysian SIR and its debris appendices, CSIRO's drift reports, OI's per-site 2018 coverage, and the HA01 waveforms. Any decision on a new search area should be checked against those, not against this folder alone.

## Sources

**`data/`:** every file named in the tables above, under `data/`, `data/articles/`, `data/All ARCs/` and `data/Blowing in the Wind/`, with transcriptions in `data/text/`.

**Derived files (this project):**
- `work/xlsx/*.csv`, `work/kmz/*.csv`
- `work/bitw_runs.csv`, `work/bitw_analysis.json`
- `work/acoustic_candidates.json`, `work/seis_out/seismic_summary.json`
- `work/mh370lib.py`, `work/a_*.py`

**External:**
- NOAA NCEI ETOPO1 — https://www.ncei.noaa.gov/products/etopo-global-relief-model
- MH370 Open Search Map (CC BY 4.0) — https://github.com/lilani-dk/mh370-open-search-map
- RESIF FDSN web services, GEOSCOPE network G — https://ws.resif.fr/
- Royer 2016, LDO-201608 (local copy `work/royer2016.pdf`)
- Holland, arXiv:1702.02432 — https://arxiv.org/abs/1702.02432
- Davey et al. 2016, ch. 5 — https://link.springer.com/chapter/10.1007/978-981-10-0379-0_5
- Ashton et al. 2015, *J. Navigation* 68(1), doi:10.1017/S037346331400068X (cited via `work/osm/SOURCES.md` for the BTO bias)
