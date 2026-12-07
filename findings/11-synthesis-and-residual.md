# 11 — Evidence synthesis and residual probability after all seabed searches

> **Key points**
> - A transparent, switchable near-arc synthesis in 0.5° bands from 41.5°S to 17.5°S (`work/a_synthesis.py`, output `work/synthesis.json`). It combines satellite fit (114 BitW runs, [chapter 3](03-flight-path-families-and-bfo.md)), drift (open-search-map ensemble or CSIRO), aerial-search non-detection, an optional BFO-level penalty, and the sonar-coverage null ([chapter 4](04-search-coverage-and-endpoint-catalogue.md)).
> - **Nine scenarios. In six of them the residual mass after the searches peaks at 24.0–26.5°S** (S1, S3, S4, S6, S8, S9). S2 (CSIRO drift) puts it at **33.5–34.5°S and 36.5–37.5°S**, in steep-terrain and edge gaps of searched areas. S5 (drift-allowed BFO, satellite only) puts it at **20–21.5°S**. S7 (satellite plus a strict 5 Hz BFO-level prior, no drift) splits it between **34°S, 31.5°S and 24.5–25.5°S**.
> - Even with a strict 5 Hz BFO-level prior plus drift (S8), the north end keeps **78 %** of the residual (24.0–26.5°S). The north end's ranking does not rest on dropping the BFO level; it rests mainly on the drift evidence plus the lack of sonar coverage there. Only a **very strict 2 Hz level prior with no drift term** moves the residual south, to 36.5–40°S, with 25–32 % at 39.5–41.5°S. In that case the searches already had a **~93 %** chance of finding the aircraft.
> - The probability that all searches to date missed the aircraft, given each scenario's prior, ranges from **0.13 (S2) to 0.82 (S5)**. The searches have been much more decisive against the CSIRO-type hypothesis than against the northern hypotheses.

## 1. Model

For each 0.5° band *b* along the 7th arc, within ±15 NM of it:

$$P(b \mid \text{data}, \text{not found}) \propto \underbrace{L_{SAT}(b)\,[L_{LVL}(b)]\,L_{DRIFT}(b)\,L_{AER}(b)}_{\text{prior}} \times \underbrace{\left(1 - \sum_k c_k(b)\,POD_k\right)}_{P(\text{missed by sonar})}$$

| Term | Definition | Source |
|---|---|---|
| L_SAT | max over BitW runs ending in *b* of exp(−χ²/2), with χ² = 5(RMS_BTO/29.6)² + 5(SD_BFO/4.3)², smoothed [¼ ½ ¼]. Variant "drift-allowed": linearly detrended BFO SD | `work/bitw_analysis.json` |
| L_LVL (S7–S9) | exp(−½(m(b)/σ_b)²), with m(b) the mean BFO residual of the wind-free family ending in *b*; σ_b = 5 or 10 Hz | `work/path_scan.json` |
| L_DRIFT | open-search-map drift-ensemble posterior (OSCAR/BRAN/HYCOM × MERRA-2/CCMP) **or** CSIRO: Gaussian at 35.6°S, σ 1.5° | `work/osm/j_drift-ensemble.json`; Griffin & Oke 2017 |
| L_AER | P(2014 aerial search missed the debris field), POD 0.5 per sortie, from traced charts | `work/osm/j_aerial-2014.json` |
| c_k, POD_k | fraction of band covered by campaign *k*; POD 0.95 (ATSB/GA), 0.85 (OI 2018), 0.85 (OI 2025–26); undocumented OI 2018 work at 24.9–26.3°S counted at half coverage | open-search-map layers, shapely |

## 2. Results

| Scenario | P(all searches missed | prior) | Top residual bands (posterior) |
|---|---|---|
| S1 sat × drift(OSM) × aerial | 0.433 | 26.0 (0.29), 25.5 (0.29), 26.5 (0.13), 25.0 (0.12) |
| S2 sat × drift(CSIRO) × aerial | 0.133 | 34.0 (0.44), 34.5 (0.25), 37.0 (0.11), 33.5 (0.09) |
| S3 sat(drift-allowed BFO) × drift(OSM) × aerial | 0.553 | 26.0 (0.25), 25.5 (0.25), 25.0 (0.20), 24.5 (0.12) |
| S4 sat only | 0.284 | 24.5 (0.14), 25.5 (0.13), 25.0 (0.11), 24.0 (0.07), 31.5 (0.07) |
| S5 sat(drift-allowed BFO) only | 0.819 | 20.5 (0.23), 21.0 (0.17), 20.0 (0.13), 24.5 (0.09) |
| S6 drift(OSM) × aerial only | 0.447 | 26.0 (0.33), 26.5 (0.19), 25.5 (0.16), 25.0 (0.09) |
| S7 sat × BFO-level (5 Hz) | 0.198 | 34.0 (0.13), 31.5 (0.11), 25.5 (0.08), 24.5 (0.07), 32.0 (0.06) |
| S8 sat × BFO-level (5 Hz) × drift(OSM) × aerial | 0.355 | 26.0 (0.27), 25.5 (0.24), 26.5 (0.13), 25.0 (0.10), 31.0 (0.08) |
| S9 sat × BFO-level (10 Hz) × drift(OSM) × aerial | 0.415 | 26.0 (0.29), 25.5 (0.28), 26.5 (0.13), 25.0 (0.12) |

![Coverage and residual](figures/coverage_and_residual.png)

## 3. Sensitivities and caveats

1. **Satellite term.** The BitW grid is coarse (5° bearings, 5 nav modes, 4 speed/FL settings). Profile likelihood over runs favours whichever band happens to hold a well-fitting run. The wind-free scan in [chapter 3](03-flight-path-families-and-bfo.md) shows that BTO alone is flat across 17–41°S, so the BFO assumptions do most of the discriminating.
2. **Drift term.** The open-search-map ensemble (best start 30.75°S; mass 7/39/54 % in 20–25.5 / 25.5–30 / 30–33°S) and CSIRO (35.6°S) disagree. [Chapter 5](05-debris-drift-and-biology.md) lists the causes (windage, arrival-date treatment, the WA-absence argument). This is the largest unresolved input. S2 against S1 is essentially "which drift model".
3. **Southern unsearched tail (39.45–41°S).** It gets little mass here because:
   - drift models put little probability there (CSIRO's Gaussian gives 39.5–41.5°S 0.7 % of its mass; the OSM ensemble less);
   - the BitW runs ending there have mediocre BFO shape (SD 6–7 Hz).
   
   It rises sharply if BFO level is trusted absolutely **and** drift is discounted. Computed for σ_b = 2 Hz with no drift term (POD 0.85/0.7): P(all missed) = 0.07–0.08, and the remainder is 37.0°S (0.25–0.34), 37.5°S (0.17–0.20), 39.5°S (0.15–0.20), 40.0°S (0.10–0.12), 36.5°S (0.10–0.14). So the SW terminus is the main *unsearched* corridor for the "trust the BFO level" school, agreeing with LANL 2014 and open-search-map's "SW terminus" recommendation.
4. **End-of-flight width.** ±15 NM assumes an uncontrolled spiral. A glide (up to ~100 NM) changes the coverage term entirely: OI 2018 (±22–32 NM) and ATSB (±20–40 NM) leave large off-arc gaps everywhere. Covered in [chapter 9](09-end-of-flight-dynamics.md).
5. **POD.** Recomputed with OI 2018's POD lowered to 0.7 (steep terrain, data holidays): 27–32.5°S rises modestly (P(miss) 0.15 → 0.30), but the north end keeps 74–85 % of the residual in S1 and S8. The ranking is not overturned.
6. **What did *not* enter.** Hydroacoustics (only weak, chance-level candidates, [chapter 6](06-hydroacoustics.md)); seismic (uninformative, [chapter 7](07-seismic-calibration.md)); WSPR (not validated, [chapter 8](08-wspr-assessment.md)).

## 4. Interpretation

- The residual concentrates where the evidence is weakest or where the search never went: **the north end (24.0–26.5°S)**, and conditionally **20–21.6°S** and **39.45–40.8°S**. That is the expected outcome after ~240,000 km² of null search in the central band.
- Which corridor deserves the next search depends on assumptions that **cheap tests can settle** before any ship sails: SDU oscillator behaviour after a power cycle, the debris drift/biology fingerprint, and acoustic detectability. That is the method proposed in [chapter 12](12-new-method-and-lead.md).

## Sources

- `work/a_synthesis.py`, `work/synthesis.json`; inputs `work/bitw_analysis.json`, `work/path_scan.json`, `work/osm/j_drift-ensemble.json`, `work/osm/j_aerial-2014.json`, `work/osm_layers/*.geojson`
- Griffin D. & Oke P. (2017) CSIRO drift reports (via ATSB)
- open-search-map (Lilani 2026), CC BY 4.0
