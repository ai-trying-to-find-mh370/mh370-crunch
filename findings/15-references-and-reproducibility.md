# 15 — References and how to reproduce every number

## 1. Reproducing the analysis

All code is in `work/`. Environment: system `python3` (numpy, matplotlib) for the core and figures; `.venv/bin/python` (adds shapely, PyMuPDF) for coverage geometry. No other tools were installed.

| Step | Command (from `work/`) | Output | Chapter |
|---|---|---|---|
| Satellite model library | `mh370lib.py` (imported) | BTO bias −495,679.9 µs; `bto_model`, `bfo_model`, `arc_lon` | 2 |
| BitW re-analysis | `python3 a_bitw.py` | `bitw_analysis.json` | 3 |
| Wind-free path family scan | `python3 a_paths.py` (~2 min) | `path_scan.json` | 3, 12 |
| Acoustic arc geometry and candidate mapping | `python3 a_acoustic.py` | `acoustic_arc_geometry.json`, `acoustic_candidates.json` | 6 |
| Acoustic physical gate | `../.venv/bin/python a_acoustic_gate.py` | `acoustic_gate.json` | 6 |
| Network shadow map | `python3 a_shadow.py` (~5 s) | `shadow_map.npz`, `shadow_arc.json` | 6 |
| Seismic (AIS/PAF) | `python3 a_seismic.py` (uses `mseed.py`) | `seis_out/*` | 7 |
| Synthesis (9 scenarios) | `../.venv/bin/python a_synthesis.py` | `synthesis.json` | 11 |
| Figures | `python3 make_figures.py` | `../findings/figures/*.png` | all |

Derived inputs:

- `work/xlsx/*.csv`: V16.1 and Data Alignment workbooks exported sheet by sheet.
- `work/kmz/*.csv`: arc KMZ vertices.
- `work/bitw_runs.csv`: transcribed BitW PNG tables.
- `work/etopo_3min.npz`: ETOPO1 50°S–5°N, 60–120°E at 3′.
- `work/osm/`, `work/osm_layers/`: open-search-map notes, JSON and GIS layers, CC BY 4.0.
- `work/seis/*.mseed`: RESIF GEOSCOPE data.
- `work/royer2016.pdf/.txt`, `work/holland.txt`.

## 2. Primary data in `data/`

See [chapter 1](01-data-inventory.md) for the full inventory. The items used quantitatively:

- `MH370 Flight Path Model V16.1.xlsx`: Inmarsat SU log, I-3F1 ephemeris, BFO components.
- `All ARCs/*.kmz`: arcs.
- `Blowing in the Wind/*.png` and `Blowing in the Wind - ... 24th June 2019.pdf`.
- `Steve Kent MH371 BTO BFO Calculation.pdf`; `MH16 ... BFO Analysis.pdf`.
- `LANL ... LA-UR-14-24972.pdf`, `LA-UR-14-25015.pdf`, `LA-UR-14-28179.pdf`; `Hydrophone Data and MH370 Published.pdf` and `... Update 7th August 2016.pdf`.
- Drift and biology documents ([chapter 5](05-debris-drift-and-biology.md)), WSPR documents ([chapter 8](08-wspr-assessment.md)), the remaining documents ([chapters 9](09-end-of-flight-dynamics.md), [10](10-other-evidence.md)).

## 3. External references

**Official and institutional**

- Ashton C., Shuster Bruce A., Colledge G., Dickinson M. (2015). *The Search for MH370*. Journal of Navigation 68(1):1–22. https://doi.org/10.1017/S037346331400068X
- Davey S., Gordon N., Holland I., Rutten M., Williams J. (2016). *Bayesian Methods in the Search for MH370*. Springer (open access). https://link.springer.com/book/10.1007/978-981-10-0379-0
- Holland I. (2017). *MH370 Burst Frequency Offset Analysis and Implications on Descent Rate at End-of-Flight*. arXiv:1702.02432. https://arxiv.org/abs/1702.02432
- ATSB (2017). *The Operational Search for MH370*. https://www.atsb.gov.au/mh370
- ATSB (2015–2017). Flight path analysis updates; search and debris examination update (Aug 2017).
- Malaysian ICAO Annex 13 Safety Investigation Team (2018). *Safety Investigation Report MH370/01/2018*. https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf
- Griffin D., Oke P. (CSIRO, 2016–2017). MH370 drift analyses (via ATSB).
- Royer J.-Y. (2016, released 2026). *Search for the flight MH370 impact site in the Indian Ocean from hydroacoustic data, March 8, 2014*. Report LDO-201608, CNRS/UBO Brest.

**Peer-reviewed and preprints**

- Kadri U. et al. (2024). *Underwater acoustic analysis reveals unique pressure signals associated with aircraft crashes in the sea: revisiting MH370*. Scientific Reports 14. https://www.nature.com/articles/s41598-024-60529-1
- Al-Qattan N., Herbert G. et al. (2023). *A Stable Isotope Sclerochronology-Based Forensic Method for Reconstructing Debris Drift Paths With Application to the MH370 Crash*. AGU Advances. https://doi.org/10.1029/2023AV000915
- Eichhorn M., Haertel A. (2016). IEEE OCEANS Shanghai (in `data/`).
- Lyne V. (2024). Journal of Navigation 77(2). https://doi.org/10.1017/S0373463324000262

**Independent and online**

- Lilani F. (2026). *MH370 open search map* (CC BY 4.0). https://github.com/lilani-dk/mh370-open-search-map
- Iannello V. and commenters, radiantphysics.com, incl. the ATSB statement on automatic SDU calibration (29 Jul 2019). https://mh370.radiantphysics.com/2019/06/30/a-comprehensive-survey-of-possible-mh370-paths/
- Gartland A. (2024). *MH370: experimental ocean blasts could bring investigators closer to the truth* (Kadri, Duncan interviews). https://changingtimes.media/2024/06/22/mh370-experimental-ocean-blasts-could-bring-investigators-closer-to-the-truth/
- Anderson E., 370location.org (acoustic and seismic analyses).

**Data services**

- NOAA NCEI ETOPO1 (via CoastWatch ERDDAP); NOAA OISST v2.1 (via ERDDAP).
- RESIF FDSN dataselect, GEOSCOPE network G (doi:10.18715/GEOSCOPE.G); USGS ComCat / ISC bulletin.

## 4. Licences

- The open-search-map layers and notes are CC BY 4.0 (© F. Lilani); they are reused here with attribution.
- ATSB material is CC BY 3.0 AU.
- The `data/` documents remain their authors' property and are cited, not redistributed.
