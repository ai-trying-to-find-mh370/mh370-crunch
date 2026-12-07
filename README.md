# MH370: where the evidence still allows, and how to decide before searching

This study used everything in `data/` (60+ PDFs and workbooks, arc KMZs, 125 *Blowing in the Wind* run tables, and the LLM transcriptions), plus external data fetched for the purpose: Inmarsat-derived ephemeris, ETOPO1, open-search-map GIS layers, GEOSCOPE seismograms, the OHASISBIO report, DSTG/Holland papers and OISST. The aim was a new, data-driven way to find MH370. Every number in `findings/` was produced by the code in `work/` or is cited to a source.

> **Data in this repository.** The original `data/` documents (PDFs, XLSX, KMZ, PNG run tables) are third-party works and are **not included**; only their text transcriptions in `data/text/` are. Every original is listed with author and date in [chapter 1](findings/01-data-inventory.md). Most come from the MH370 Independent Group and Richard Godfrey's published papers. The derived tables the scripts actually read are committed in `work/` (`work/xlsx/*.csv` from the V16.1 and Data Alignment workbooks, `work/kmz/*.csv`, `work/bitw_runs.csv`), so `work/` runs without the originals.

## Bottom line

1. **No public dataset pins a point.** After ~240,000 km² of null seabed search, the remaining probability sits in three mutually exclusive near-arc corridors, plus off-arc and detection gaps in the already-searched central band.

   | Corridor | 7th-arc span | Area | Favoured by |
   |---|---|---|---|
   | **C1** north end | 24.0–26.5°S | ≈ 17,700 km² at ±15 NM | open-search-map-type drift, aerial-search geometry, no documented sonar. Peaks in 6 of 9 synthesis scenarios |
   | **C2** SW terminus | 39.45–40.8°S | ≈ 17,500 km² | the BFO level taken at face value. Contains LANL 2014 and the only acoustic candidate (E1) that passes the arc gate and lies in unsearched seabed |
   | **C3** | 20.2–21.6°S | ≈ 9,400 km² | only a linear post-reboot BFO drift |

2. **The satellite data split in a way not previously quantified.** BTO fits every path family from 150° to 195° equally well. BFO *shape* favours ~170° (end ~28°S) but needs a −9 Hz post-reboot bias offset. BFO *level* favours 187.5–192.5° (38–40°S) but needs a +3.5 Hz/h drift.

   The ATSB's SDU auto-calibration rules exclude a calibration step after the 18:25 power-up. The expected oscillator retrace (~1.6–4 Hz) is too small for the northern families. **On satellite data alone the south is preferred**, and its unsearched remnant is C2. The north end's support comes from drift, not from satellites.

3. **The proposed method: test first, then search.** Three cheap tests (< 1 % of a seabed campaign) each decide between corridors before a ship sails:
   - **T1** Measure SDU oscillator retrace after an in-flight power cycle (Inmarsat archive + space-based ADS-B; bench test). The new **offset → latitude table** converts the result directly into corridor weights.
   - **T2** Read the crash-latitude temperature from the oldest, never-analysed flaperon barnacles with **clumped isotopes (Δ47)**, check the oldest settlement date, and assay sealed honeycomb cavities for latitude-zoned plankton/eDNA. Arc SST spans 27 °C at 20°S to 15 °C at 40°S.
   - **T3** Calibrate HA01/OHASISBIO detectability. Start with a **same-night source of opportunity** (the iceberg event at 00:16:29), then run calibration shots at C1, at the E1 locus in C2, and at a control. This extends the 2024 Kadri/Duncan proposal and sets the swath width.

4. **Negative results recorded:**
   - the Amsterdam/Kerguelen seismometers are calibrated deaf (an M4.8 ridge quake at ~1,000 km shows nothing);
   - the AIS "00:26 event" is noise;
   - all Kadri 2024 events fail the 7th-arc gate;
   - Royer's event B is 440–580 km off the arc;
   - WSPR carries no weight.

## Contents

| # | Chapter | Summary |
|---|---|---|
| 01 | [Data inventory](findings/01-data-inventory.md) | Every file in `data/`: content, key claim, evidence weight, and how it was used |
| 02 | [Satellite model reproduction](findings/02-satellite-model-reproduction.md) | Independent BTO/BFO model; bias −495,679.9 µs; 7th arc matches KMZ to 0.01–0.16°; BFO matches V16.1 to ≤ 1.1 Hz; the 16:00:28 auto-calibration and its 26 h rule |
| 03 | [Flight-path families and the BFO split](findings/03-flight-path-families-and-bfo.md) | Re-analysis of 114 BitW runs; new wind-free family scan; level-vs-shape split; plausibility of a post-reboot bias shift |
| 04 | [Search coverage vs end points](findings/04-search-coverage-and-endpoint-catalogue.md) | Coverage by latitude; 21 published end points checked against searched polygons |
| 05 | [Debris, drift and biology](findings/05-debris-drift-and-biology.md) | 30+ finds; 21 drift studies; why they disagree; barnacles; OISST along the arc; untested assays |
| 06 | [Hydroacoustics](findings/06-hydroacoustics.md) | Geometry; physical gate of 14 candidates; E1; OHASISBIO; network shadow map; coupling caveat |
| 07 | [Seismic calibration](findings/07-seismic-calibration.md) | AIS/PAF records decoded; 00:26 "event" is noise; M4.8 calibration shows the stations are deaf |
| 08 | [WSPR assessment](findings/08-wspr-assessment.md) | Method, physics, blind tests (AUC ≈ 0.50); verdict: zero weight |
| 09 | [End-of-flight dynamics](findings/09-end-of-flight-dynamics.md) | Final BFOs, descent rates, glide vs dive, search-width consequences |
| 10 | [Other evidence](findings/10-other-evidence.md) | Radar, path reconstructions, calibration flights, fuel, aerial search, pingers, ships of opportunity |
| 11 | [Synthesis and residual probability](findings/11-synthesis-and-residual.md) | Nine switchable scenarios; residual after all searches; sensitivities |
| 12 | [**The proposal: test first, then search**](findings/12-new-method-and-lead.md) | T1–T3 designs, decision rules, offset → latitude table, corridor boxes with corner coordinates |
| 13 | [Novelty and prior art](findings/13-novelty-and-prior-art.md) | What is new (N1–N8) and what is reproduction; limits of the check |
| 14 | [Every avenue examined](findings/14-possibilities-explored-and-rejected.md) | Status of every line of investigation (keep / test / weak / reject / blocked) |
| 15 | [References and reproducibility](findings/15-references-and-reproducibility.md) | Commands, outputs, sources, licences |

Figures are in `findings/figures/`: overview map, BFO level/shape scan, BitW fit vs latitude, acoustic gate, acoustic shadow map, coverage and residual, seismic calibration.

## What was done (brief)

- **Satellite.**
  - Rebuilt the Inmarsat BTO/BFO measurement models from the raw SU log and ephemeris, and validated them against ATSB/DSTG and Godfrey's V16.1.
  - Transcribed and re-analysed the 114 BitW runs and projected each to the 7th arc.
  - Ran a new wind-free great-circle family scan that separates BFO level from shape.
  - Evaluated the 18:40 and 23:14 calls.
  - Established from ATSB's calibration rules that no auto-calibration step could follow the 18:25 power-up.
- **Search coverage.** Intersected the arc with ATSB 2014–17, OI 2018 and OI 2025–26 coverage, and checked 21 end points against it.
- **Synthesis.** A switchable Bayesian-style band model (satellite × drift × aerial × BFO level × sonar null). Nine scenarios plus sensitivity runs.
- **Acoustics.**
  - Gated all 14 published HA01 candidates physically and estimated the false-alarm rate.
  - Read the OHASISBIO report.
  - Built a joint bathymetric shadow map for the six receivers recording that night.
- **Seismics.** Decoded the GEOSCOPE AIS/PAF miniSEED with a purpose-written reader; analysed the night of 7–8 March; calibrated against the 21 Feb 2014 M4.8 earthquake.
- **Debris, biology, WSPR and other evidence.** Covered by sub-studies drawing on every document in `data/`. Sea surface temperatures along the arc were retrieved from OISST.
- **Prior-art check.** open-search-map, the IG (radiantphysics.com), Kadri/Duncan, Royer, LANL, ATSB/DSTG. Novelty claims are limited accordingly ([chapter 13](findings/13-novelty-and-prior-art.md)).

## Honest limits

- HA01 waveforms, IMS infrasound, raw Inmarsat telemetry and military radar are not public.
- The path scan is wind-free. Winds shift the latitudes by ~5° of track but not the structure.
- The synthesis uses coarse priors. The drift-model disagreement dominates it, and nothing here resolves that disagreement; T2 is designed to.
