# 03 — Flight-path families after 19:41 and the BFO "level vs shape" split

> **Key points**
> - **Re-analysis of all 114 *Blowing in the Wind* (BitW) runs** (`data/Blowing in the Wind/*.png`, parsed to `work/bitw_runs.csv`): the lowest BTO residuals belong to **northern families (155–170°)** ending at **17.4–28°S**: RMS 34–42 µs against 29.6 µs noise. Their raw BFO SD is 4–9 Hz, with a strong negative BFO-vs-time correlation (CC ≈ −0.9).
> - **The new wind-free path scan in this report** (`work/a_paths.py`, `work/path_scan.json`) fits great-circle tracks with a linearly varying ground speed to the five R1200 BTOs. It shows the BFO evidence splits in two:
>   - **BFO shape** (residual SD) is best at **167.5–172.5°** (SD 1.8–2.1 Hz), ending at **26.2–29.6°S**. These need a constant BFO offset of **−8 to −10 Hz**.
>   - **BFO level** (residual mean ≈ 0) is met only at **187.5–192.5°** (38.2–40.3°S). There the shape is poor: SD 6–7 Hz, slope +3.5–3.8 Hz/h.
>   - The canonical 180–185° solutions (34–37°S) are a compromise between the two.
> - BitW's northern LNAV runs give the same offset independently: implied mean BFO residual **≈ −9.5 Hz** for LNAV CM0.84 FL403 159–161° (from their RMS and SD columns).
> - So the north–south choice comes down to one physical question: **can the post-18:25 BFO bias of this SDU sit ~9 Hz below the gate calibration?**
>   - The best-known step mechanism is ruled out for the in-flight power cycle. The ±16 Hz automatic AES calibration (the −17 Hz step at the gate at 16:00:28) needs ≥ 26 h since the last adjustment.
>   - That leaves oscillator retrace after ~1 h off with possible cold soak. Expected values are ~1.6 Hz (~1 ppb, an IG estimate) to ~4 Hz (Iannello's inferred ground retrace). That is **well below 9 Hz**, but it has **never been measured** for an in-flight power cycle.
>   - Against a large shift: the 18:28 BFO matches the pre-turn track to ~1 Hz; the 20-flight in-flight mean is ≈ 0; MH16 drift is 0.33 Hz/h.
>   - **Present balance: the northern families are disfavoured on BFO level.** That pushes the satellite-only remnant to the SW terminus. The cheap direct measurement in test T1 ([chapter 12](12-new-method-and-lead.md)) would settle it either way.
> - The northern families also need a non-standard 18:25–19:41 route. The aircraft has to be at 9–12°N at 19:41, and the 18:40 call BFO then means descent or a W/SW track at 18:40. This is a real prior penalty, and it is stated rather than hidden.

## 1. BitW re-analysis (114 runs)

BitW (Godfrey, Coetzee & Maskell, June 2019; `data/Blowing in the Wind - Scanning the Southern Indian Ocean for MH370 - 24th June 2019.pdf`) published a run table per flight-path setting: navigation mode, speed mode, flight level, initial bearing. The 125 PNG tables were transcribed (114 complete runs) and each run's final 00:11 position and track were projected to the 7th arc with this report's BTO model. Two statistics were added that BitW did not publish:

- the BFO SD after removing a linear trend (allowing a post-reboot oscillator drift), and
- the drift that trend implies.

Results are in `work/bitw_analysis.json` (script `work/a_bitw.py`).

Best BTO fits (RMS BTO residual):

| BitW run | 7th-arc lat | RMS BTO (µs) | SD BFO (Hz) | SD BFO detrended | implied drift (Hz/h) | CC(BFO, t) |
|---|---|---|---|---|---|---|
| CTT CM0.84 FL403 160° | −20.67 | 34.0 | 7.95 | 2.59 | −4.81 | −0.95 |
| LNAV LRC FL350 155° | −17.37 | 35.6 | 9.22 | 2.82 | −5.62 | −0.95 |
| LNAV LRC FL350 160° | −21.00 | 36.2 | 6.94 | 2.48 | −4.15 | −0.93 |
| **LNAV LRC FL350 165°** | **−24.51** | **37.1** | **4.97** | **2.36** | **−2.80** | −0.88 |
| CMT CM0.84 FL403 160° | −19.92 | 37.6 | 8.47 | 2.74 | −5.13 | −0.95 |
| CMH LRC FL290 170° | −25.63 | 40.0 | 4.05 | 2.43 | −2.08 | −0.80 |
| LNAV CM0.84 FL403 185° | −36.97 | 40.9 | 4.30 | — | — | — |
| **LNAV LRC FL350 170°** | **−27.98** | **42.3** | **2.81** | **1.91** | −1.32 | −0.73 |
| LNAV LRC FL350 175° | −31.27 | 44.3 | 1.90 | 1.88 | +0.20 | +0.17 |
| LNAV CM0.84 FL403 180° | −34.23 | 45.9 | 2.67 | 2.21 | +0.96 | +0.56 |

![BitW fit quality vs end latitude](figures/bitw_fit_vs_lat.png)

Reading the table:

- On BTO alone, the northern half of the arc is not disfavoured. With a linear BFO drift allowed, all families fit at the noise level, with detrended SD 1.9–2.8 Hz against 2.4 Hz measured in-flight noise (Kent, MH371).
- BitW rejected its ROI2 (LNAV 170° → 28.18°S) on mean BFO residual (−6.87 Hz). Godfrey's own MH16 paper (`data/MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.pdf`) treats the absolute BFO level as unreliable at that size.
- Fuel: the FL290 runs are probably infeasible (performance-degradation allowance ≈ 2.7 %, `data/Performance Degradation Allowance and the Fuel Performance Factor.pdf`). LNAV LRC FL350 165–170° is within BitW's own fuel limits.

## 2. Wind-free path family scan (new)

**Model.**

- Great-circle ground path from a point on the 19:41 BTO ring.
- Initial track θ from 150° to 195° in 2.5° steps.
- Ground speed GS(t) = g₀ + g₁·(t − 19:41), a linear trend that absorbs the systematic wind change.
- For each θ, (lat₁₉₄₁, g₀, g₁) were fitted by grid search and refinement to the five R1200 BTOs (19:41, 20:41, 21:41, 22:41, 00:11).
- BFO residuals were then computed with the validated BFO model ([chapter 2](02-satellite-model-reproduction.md)) at the same five times and at the 23:14 C-channel call.
- The path continues along its final track to the 7th arc.

| θ (19:41) | lat at 19:41 | GS₀ (kt) | RMS BTO (µs) | BFO mean (Hz) | BFO SD | slope (Hz/h) | 23:14 call resid | 7th-arc lat | lon |
|---|---|---|---|---|---|---|---|---|---|
| 155.0 | 16.95 | 528 | 13.7 | −13.04 | 7.03 | −4.31 | −22.9 | −17.35 | 105.56 |
| 160.0 | 14.50 | 528 | 11.7 | −11.86 | 4.78 | −2.81 | −19.3 | −20.94 | 104.05 |
| 165.0 | 12.00 | 530 | 12.1 | −10.55 | 2.79 | −1.37 | −15.8 | −24.50 | 102.15 |
| 167.5 | 10.70 | 530 | 14.5 | −9.77 | 2.10 | −0.72 | −14.0 | −26.23 | 101.04 |
| **170.0** | 9.40 | 532 | 12.1 | **−9.00** | **1.77** | −0.04 | −12.1 | **−27.94** | 99.81 |
| 172.5 | 8.15 | 536 | 15.8 | −8.23 | 2.04 | +0.64 | −10.2 | −29.61 | 98.47 |
| 175.0 | 6.70 | 536 | 11.0 | −7.20 | 2.64 | +1.20 | −8.3 | −31.22 | 97.01 |
| 180.0 | 3.95 | 538 | 12.1 | −5.18 | 4.05 | +2.23 | −4.6 | −34.26 | 93.70 |
| 185.0 | 1.20 | 542 | 14.6 | −2.98 | 5.43 | +3.12 | −0.9 | −37.00 | 89.88 |
| 190.0 | −1.60 | 546 | 11.5 | −0.57 | 6.63 | +3.82 | +2.7 | −39.34 | 85.56 |
| 192.5 | −3.20 | 536 | 13.9 | +1.06 | 6.68 | +3.80 | +4.3 | −40.34 | 83.24 |

(Full table, 150–195°, in `work/path_scan.json`.)

![BFO level vs shape across path families](figures/path_scan_bfo.png)

**What it shows.**

- BTO alone cannot discriminate: every family fits to 11–16 µs with three free parameters.
- The BFO separates into two near-orthogonal pieces of information that point to different latitudes:
  - **Shape** (SD, slope) is minimised at 170° (SD 1.77 Hz, slope ≈ 0). That family ends at **27.9°S** if the whole post-18:25 BFO sequence sits **9 Hz** below the gate-calibrated model. The 23:14 call residual (−12 Hz) also becomes ≈ −3 Hz once that offset is applied.
  - **Level** (mean ≈ 0) requires 187.5–192.5° (38–40°S), and then needs a linear BFO drift of about **+3.5 Hz/h** to explain the shape.
- Winds change the numbers. With BitW's GFS winds and real speed schedules the shape optimum moves to 175–180° (SD 1.7–2.7 Hz, 30–34°S). The *structure* stays the same: northern families need a negative offset of roughly 7–10 Hz. That conclusion is robust to the wind treatment; the exact latitude of the shape optimum is not.
- Both hypotheses therefore need **an oscillator anomaly of a few × 10⁻⁹ fractional frequency**. 10 Hz at 1.6466 GHz is 6.1 × 10⁻⁹:
  - north: a constant offset of −8 to −10 Hz after the 18:25 power cycle;
  - south (at 38–40°S): a drift of ~+3.5 Hz/h;
  - centre (34–37°S): a mix of −3 to −5 Hz offset and +2 to +3 Hz/h drift.

  This symmetry is the key observation of this chapter. **The BFO *shape* by itself does not favour the south. Only the BFO *level* does**, and the level argument depends on the bias being nearly unchanged by the in-flight power cycle. §3 weighs that assumption. The current evidence supports it, but the support is not measured.

## 3. Is a ~9 Hz post-power-cycle bias change physically plausible?

| Evidence | Direction | Source |
|---|---|---|
| CU8 BFO stepped 103–104 → 85–88 Hz at 16:00:23–27 (aircraft parked) | **not** a warm-up effect. It is the ATSB-identified automatic AES calibration (07/03 16:00:28, −17 Hz; actual steps ±16 Hz) | Inmarsat log in V16.1; ATSB statement quoted on radiantphysics.com (29 Jul 2019) |
| Automatic calibration rules: only after log-on, ≥ 1 h after power-on, ≥ 26 h of on-time since the last adjustment | **against**: no ±16 Hz step was possible after 18:25 (2.4 h after the last adjustment) | same |
| MH371 bias 170–175 Hz vs MH370 149.5 Hz | explained by the −17 Hz calibration plus ≈ −4 Hz retrace (Iannello 2019) | `data/Steve Kent MH371 BTO BFO Calculation.pdf`; radiantphysics.com |
| LGA-period BFOs "show offsets that vary from one log-on to the next" | weakly for: log-on-dependent offsets exist, at least on the low-gain antenna | Kent |
| 18:25:34 BFO 273 Hz, 18:27 175–176 Hz, 18:27:08 172 Hz, then 18:28:05 **144 Hz** (a 28 Hz drop in 57 s) | settling is not a smooth exponential, so "settled" at 3 min does not prove the final state | Inmarsat log |
| OCXO retrace: ~5 × 10⁻⁹ (≈ 8 Hz) after 1–14 days off, relaxing over days; ~1 × 10⁻⁹ (≈ 1.6 Hz) expected after ~1 h off (airlandseaman, 2019); cold-soak effect unquantified | **mostly against** a 9 Hz shift, unless a cold soak acts much more strongly than a long power-off | radiantphysics.com comments (IG), not a manufacturer spec |
| 18:28:15 BFO 143 Hz vs 141.4–141.9 Hz predicted for the radar track continued NW at FL350 | **against**: bias ≈ unchanged 3 min after power-up, *if* the aircraft was still on the NW track | this work; V16.1 |
| 7 log-ons of 9M-MRO (22 Feb–7 Mar) all decay to "steady state" within minutes | partly against; steady state relative to the pre-outage bias was not reported | Holland (2017) Table II |
| 20 prior flights: in-flight mean BFO error ≈ 0 with the tarmac bias | against, but all 20 had ≥ 40 min of warm-up at the gate before take-off | DSTG ch. 5 |
| MH16 (same evening, other aircraft) drift ≈ 0.33 Hz/h | against large linear drift (different SDU) | `data/MH16 ... BFO Analysis.pdf` |
| DSTG gave the bias a 25 Hz prior σ | DSTG already allowed constant offsets | DSTG ch. 5 |

**Assessment.**

- A post-18:25 offset of −9 Hz needs a retrace about 5 times larger than expected for a ~1 h power-off. No step mechanism is available.
- The northern families are therefore **disfavoured** on current knowledge, and the satellite-only remnant moves to the level-consistent families (38–40.3°S, partly unsearched beyond 39.45°S).
- This is not a measurement, though. The decisive data exist but have never been published:

1. Inmarsat logs of other in-flight SDU power cycles (any aircraft with the same SDU model) followed by hours of known ADS-B positions.
2. Bench tests of an MCS-6000-class SDU: power off 20–80 min, then on, with the frequency logged for 6 h. Reference [8] in Holland logged only the first minutes.

This is cheap and decisive, and it is the core of test T1 in [chapter 12](12-new-method-and-lead.md).

## 4. Consequences for 18:25–19:41

The northern families start at **9–12°N, 92–93°E at 19:41**. Ending at 7th-arc latitudes 24.5–28°S needs about a 9 Hz offset. The 18:40 C-channel call (mean BFO 87.6 Hz over 61 s) then constrains the route. This report's model, at 7.6°N 94.4°E and 480 kt:

| Track at 18:40 | level | −1,500 fpm | −3,000 fpm |
|---|---|---|---|
| 296° (radar track continued) | −52.7 | −19.1 | +14.5 |
| 270° | −34.2 | −0.6 | +33.0 |
| 240° | −13.3 | +20.3 | +53.9 |
| 200° | +5.0 | +38.6 | +72.2 |
| 180° | +7.4 | +41.0 | +74.6 |

Values are measured minus predicted BFO in Hz, gate bias, C-channel offset 143.24 Hz.

- With the gate bias, a **level southward** track fits (+5 to +7 Hz; DSTG reached the same conclusion with Inmarsat's exact C-channel parameters).
- With a −9 Hz bias, a level southward track misfits by +14 to +16 Hz. The call then fits **a NW track in descent at ~1,700–2,300 fpm** or **a level track near 230°**.

So the northern hypothesis implies a non-standard 18:25–19:41 sequence: continuing NW, descending around 18:40, then turning south near 9–12°N around 19:20–19:35. Prior art: Godfrey's *Putting the Pieces of the MH370 Puzzle Together* (`data/`) and open-search-map's loiter scenarios (hold 11–52 min, end 28.5–36.7°S) both explored this. The prior penalty is real and enters the synthesis ([chapter 11](11-synthesis-and-residual.md)) through the BFO-level scenarios S7–S9.

## 5. Southern families against searched seabed

The level-consistent end points are LNAV 187.5–192.5° at 38.2–40.3°S, and BitW Fig. 8 LNAV 192° CM0.838 FL355 at 40.30°S (SD BTOR 40, SD BFOR 6.14, PDA 1.28 %). They sit:

- partly inside the ATSB 2014–17 coverage (which ends at about **39.45°S**), and
- partly on **never-searched arc at 39.45–40.8°S** ([chapter 4](04-search-coverage-and-endpoint-catalogue.md)).

These are the only satellite-consistent end points at the southern end that remain unsearched near the arc.

## 6. Conclusions

1. On BTO, every path family from 150° to 195° fits. The BFO picks a latitude only once you assume how the SDU oscillator behaved after the 18:25 power cycle.
2. Constant-offset hypothesis (≈ −9 Hz) → northern families. LNAV 165–170° gives **24.5–28°S**, plus 20–21.6°S if a drift is also allowed. Unchanged-bias hypothesis → southern families, **34–40°S**. On present knowledge a −9 Hz offset is implausible: no step mechanism, and the expected retrace is ≈ 1.6–4 Hz. So on satellite data alone the **southern families are preferred**, and their unsearched part is 39.45–40.8°S. The northern corridor's support comes mainly from drift ([chapter 5](05-debris-drift-and-biology.md), [chapter 11](11-synthesis-and-residual.md)).
3. 24.5–26.3°S and 39.45–40.8°S have never been (or have not documentably been) searched near the arc. They are the satellite-consistent remnants ranked in [chapter 11](11-synthesis-and-residual.md).

## Sources

- `data/Blowing in the Wind - Scanning the Southern Indian Ocean for MH370 - 24th June 2019.pdf`; `data/Blowing in the Wind/*.png`
- `data/MH370 Flight Path Model V16.1.xlsx`; `data/Steve Kent MH371 BTO BFO Calculation.pdf` (and `data/text/` transcription lines 15, 36, 126); `data/MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.pdf`; `data/Performance Degradation Allowance and the Fuel Performance Factor.pdf`; `data/Putting the Pieces of the MH370 Puzzle Together.pdf`
- Holland (2017) arXiv:1702.02432, section V and Table II
- Davey et al. (2016) DSTG ch. 5 (25 Hz bias prior, 7 Hz noise, 18:40 track analysis)
- ATSB statement on automatic SDU calibration and IG discussion of retrace (Iannello, airlandseaman, DrB), radiantphysics.com, Jun–Aug 2019 — https://mh370.radiantphysics.com/2019/06/30/a-comprehensive-survey-of-possible-mh370-paths/
- open-search-map (Lilani 2026), loiter/hold scenarios — https://github.com/lilani-dk/mh370-open-search-map
- Scripts: `work/a_bitw.py`, `work/a_paths.py`, `work/mh370lib.py`
