# 04 — Where the seabed has been searched, and where the published end points fall

> **Key points**
> - The searched seabed was intersected with a ±15 NM band either side of this report's 7th arc. Layers: ATSB/GA 2014–17 coverage, Ocean Infinity (OI) 2018 traced coverage, and the OI 2025–26 ship-track (AIS) footprint, all from open-search-map, CC BY 4.0. Code: `work/a_synthesis.py`, shapely.
> - **Near-arc coverage is continuous from 39.45°S to ~26.5°S.** Coverage at 26.5–24.9°S is undocumented: OI worked there in 2018 according to AIS, but no coverage map was published. **North of 24.9°S and south of 39.45°S the arc has never been searched.**
> - Of 21 published or derived end points checked, 13 lie inside searched polygons. The 8 outside are: LANL 2014 (40.4°S), the HA01-E1 locus (40.42°S), the open-search-map SW terminus (39.8°S, 21 NM off the arc), WSPR 2023 (29.13°S, **55 NM** off the arc, 23 NM beyond the OI 2018 edge), the open-search-map north end (26.2°S), BitW LNAV-LRC-FL350-165° (24.51°S), Ocean Shield pings (21.1°S), plus the OI 2025 remainder.
> - The search so far is consistent with three explanations: a near-arc impact in an unsearched latitude band (north of 26.5°S or south of 39.45°S); a glide beyond the swath; or a detection miss inside searched areas (e.g. steep terrain at 33–35°S).

## 1. Coverage by 7th-arc latitude (±15 NM band)

| Band | ATSB 2014–17 | OI 2018 | OI 2025–26 | P(miss) with POD 0.95/0.85/0.85 |
|---|---|---|---|---|
| 41.5–40.0°S | 0 | 0 | 0 | 1.00 |
| 39.5°S | 0.38 | 0 | 0 | 0.64 |
| 39.0–35.5°S | 0.99–1.00 | 0–0.01 | 0 | 0.05 |
| 35.0°S | 0.92 | 0.09 | 0.04 | 0.11 |
| 34.5–33.0°S | 0.46–0.73 | 0.35–0.56 | 0–0.06 | 0.20–0.29 |
| 32.5–27.0°S | 0–0.11 | 0.91–1.00 | 0 | 0.15–0.20 |
| 26.5°S | 0 | 0.5 | 0 | 0.58 |
| 26.0–25.0°S | 0 | undocumented (counted as 0.5) | 0 | 0.57 |
| 24.5–17.5°S | 0 | 0 | 0 | 1.00 |

PODs: 0.95 for ATSB (AUV and towed sonar plus bathymetry reprocessing, per ATSB final report), 0.85 for OI 2018 (its AUV coverage includes data gaps over steep terrain), 0.85 for OI 2025–26. The ATSB/GA coverage layer includes infill.

![Coverage and residual](figures/coverage_and_residual.png)

Notes:

- The OI 2018 traced coverage is wider than ±15 NM (about ±22–32 NM). ATSB 2014–17 is about ±20–40 NM in parts. A ±15 NM band is the conservative "spiral-dive" scenario (Boeing simulations put impact within ~15 NM of the 00:19:37 position). Wider glide scenarios are discussed in [chapter 9](09-end-of-flight-dynamics.md).
- The OI 2025–26 footprint (7,502 km² from AIS; OI reported ~7,571 km²) covers 35.2–36.5°S 92.1–93.7°E and 34.03–35.49°S 93.61–94.97°E. About 7,429 km² of OI's 15,000 km² zone remains. Search resumed 6 Dec 2026 under the contract extended to 30 Jun 2027.

## 2. Published and derived end points against coverage

| End point | lat | lon | Offset from 7th arc (NM) | Inside coverage | Distance to nearest coverage |
|---|---|---|---|---|---|
| UGIB 2020 LEP (Ulich, Godfrey, Iannello, Banks) | −34.234 | 93.788 | 2 | ATSB | 0 |
| CSIRO 2017 (Griffin & Oke) | −35.6 | 92.8 | 41 | OI 2018 | 0 |
| Blelly–Marchand | −35.70 | 93.03 | 59 | OI 2025 | 0 |
| WSPR 2021 (Godfrey) | −33.177 | 95.30 | 16 | ATSB | 0 |
| **WSPR 2023 (Godfrey)** | −29.128 | 99.934 | **55** | — | **23 NM** |
| Bennett 2020 | −37.57 | 88.99 | 3 | ATSB | 0 |
| Godfrey V16.1 | −38.187 | 88.037 | 9 | ATSB | 0 |
| DSTG 2016 mode (approx.) | −38.0 | 88.0 | 9 | ATSB | 0 |
| Data Alignment Model | −34.86 | 93.107 | 8 | ATSB | 0 |
| Tas | −34.54 | 93.52 | 8 | ATSB | 0 |
| BitW ROI1 | −34.4 | 93.4 | 7 | OI 2018 | 0 |
| BitW ROI2 | −28.9 | 99.2 | 7 | OI 2018 | 0 |
| BitW LNAV LRC FL350 170° (this re-analysis) | −27.98 | 99.6 | 10 | OI 2018 | 0 |
| open-search-map slope (34.52°S 93.84°E) | −34.52 | 93.84 | 22 | ATSB | 0 |
| open-search-map sonar contact #33 | −34.357 | 93.317 | 14 | ATSB, OI 2018 | 0 |
| **LANL 2014 (math. search)** | −40.4 | 83.0 | 4 | — | **148 NM** |
| **HA01 E1 gate locus (this work)** | −40.42 | 83.11 | 3 | — | **143 NM** |
| **open-search-map SW terminus** | −39.8 | 85.0 | 21 | — | 29 NM |
| **open-search-map north end** | −26.2 | 101.1 | 2 | — (undocumented OI 2018) | 22 NM |
| **BitW LNAV LRC FL350 165° (this re-analysis)** | −24.51 | 102.14 | 0 | — | **141 NM** |
| **Ocean Shield / Haixun pinger detections 2014** | −21.1 | 104.05 | 4 | Bluefin-21 ~860 km² only | 375 NM (sonar) |

Distances are approximate: degrees × 111 km, from the polygons. Offsets were measured along the parallel to this report's arc.

![Overview map](figures/map_overview.png)

## 3. What the coverage pattern implies

1. **The "southern consensus" band (33–39.45°S) has been searched near the arc at POD ≈ 0.95**, with 0.72–0.8 effective POD at 33–35°S where steep terrain and overlapping campaigns leave gaps. If the aircraft is there, it is either off-arc (glide) or in a detection gap. Open-search-map lists 9 unexplained sonar contacts in this band (e.g. #33 at 34.357°S 93.317°E).
2. **North of 26.5°S** the satellite data allow end points (northern families, [chapter 3](03-flight-path-families-and-bfo.md)). Several drift studies favour them ([chapter 5](05-debris-drift-and-biology.md)). The 2014 aerial search did not cover the area well (49–86 % chance it missed debris, open-search-map). And no documented sonar coverage exists there.
3. **South of 39.45°S** the arc runs into the unsearched SW terminus (39.45–41°S). This is where unchanged-bias, level-BFO families end (LNAV 190–192.5°), together with LANL's 2014 mathematical estimate and the only hydroacoustic candidate that passes the 7th-arc gate with zero coverage (E1, [chapter 6](06-hydroacoustics.md)).

## Sources

- open-search-map GIS layers (`work/osm_layers/*.geojson`; F. Lilani 2026, CC BY 4.0) — https://github.com/lilani-dk/mh370-open-search-map
- ATSB (2017) *The Operational Search for MH370* (final report); ATSB search updates
- Ocean Infinity public statements 2018, 2025–26 (as compiled by open-search-map)
- End-point sources: `data/The probable End Point of MH370.pdf`, `data/MH370-Flight-Path-Analysis-31st-August-2023.pdf`, `data/Sid Bennett - The Whereabouts of MH370  12May 2020.pdf`, `data/MH370 Data Alignment Model.xlsx`, `data/Niels Tas - Summary of MH370 Path Estimates ... .pdf`, `data/LANL The Mathematical Search for MH370 LA-UR-14-25015.pdf`, `data/Blowing in the Wind ... 24th June 2019.pdf`, `data/MH370 Flight Path Model V16.1.xlsx`
