# 09 — End-of-flight dynamics: how far from the 7th arc?

> **Key points**
> - The last two satellite messages (log-on request 00:19:29, BFO 182 Hz; log-on acknowledge 00:19:37, BFO −2 Hz) are the only data on the end of flight. Every independent reduction finds the aircraft **descending and accelerating downwards**: about 3,000–6,800 fpm at 00:19:29 and 13,800–17,600 fpm 8 s later (Holland, arXiv 1702.02432). The ATSB's wider bounds (2,900–15,200 → 13,800–25,300 fpm) allow for unknown track and speed. Implied downward acceleration is about 0.65–0.68 g.
> - On that descent, with nobody flying, impact follows within roughly 1–2.5 minutes. Boeing/ATSB simulations put it **within ~10–15 NM of the arc**. A few turning solutions reach 20–40 NM, and DSTG puts 99 % within 25 NM. Every searched strip (ATSB 2014–17, OI 2018) was built on this assumption.
> - A pilot who pulled out of that dive could still have glided **~28 NM from 10,000 ft or ~56 NM from 20,000 ft** (17:1). A glide from cruise height with no dive (100–140 NM) contradicts the BFOs. A powered "ditching" after 00:19 (Vance; Lyne 2024) contradicts the fuel evidence.
> - The flaperon and flap debris evidence is **contested and not decisive**. ATSB: flap most likely retracted. CAPTIO (one SPH load case) and Vance: ditching. Kenyon (photo-based FEA) and Exner & Thompson (Jefferys Bay spoiler): flutter or wing-flex in a high-energy descent. None of these studies examined the parts directly with OEM data.
> - **Search-width consequence:** the near-arc scenarios (≤ 25 NM) are covered wherever the arc latitude was searched (≈ 25–39.45°S). Any scenario > 40 NM is uncovered almost everywhere. The arc ends (< 25°S, > 39.45°S) are uncovered for every scenario. The open-search-map weighting gives P(nobody flying) ≈ 0.96 (5–95 %: 0.81–0.99), so the probability mass that a wider search would add is small. That mass is not zero.

## 1. The data: two BFOs, eight seconds apart

| Time (UTC) | Message | BTO (µs) | BFO (Hz) | Context |
|---|---|---|---|---|
| 00:10:59.9 | Hourly handshake (6th arc) | 18,040 | 252 | Normal cruise BFO on the 19:41–00:11 linear trend (`data/text/Putting the Pieces of the MH370 Puzzle Together.md`: BFO = 0.0087·x − 509.34, R² 0.998) |
| 00:19:29.4 | **Log-on request** (aircraft-initiated) | 23,000 (R600, minus 4,600 µs log-on offset, gives the 7th arc) | **182** | SDU power-up after an interruption |
| 00:19:37.4 | **Log-on acknowledge** | — | **−2** | Last transmission |
| 01:15 | Ground-initiated call | — | — | Not answered (Lyne 2024 summarising ATSB) |

Values: `data/MH370 Flight Path Model V16.1.xlsx` (SU log; see [chapter 02](02-satellite-model-reproduction.md)), `data/text/Sid Bennett - The Whereabouts of MH370  12May 2020.md` (dashboard: 00:19:30 BFO obs 182 Hz, BTO 18,400 µs equivalent).

**Why the SDU logged on.** The ATSB reading, used by every source here, is fuel exhaustion. The right engine flamed out first, because it burns ~1.5 % more: `data/text/Performance Degradation Allowance and the Fuel Performance Factor.md` measures R/L 1.53 % on MH371. The left engine flamed out at about 00:17:30. The APU then auto-started and re-powered the SDU, which logged on ~2 minutes later (`data/text/articles/Where is MH370 and how will it be found.md`: ATSB left flame-out "near 00:17:30 UTC, with the right engine flame-out occurring up to 15 minutes beforehand"). Exner's 2015 fuel analysis put the flame-outs at 00:10:54 (right) and 00:15:49 (left), same file. open-search-map's own fuel check (`work/osm/sources_fuel-check.md`) finds steady routes that run dry at 00:17 ± 20 min only at Mach 0.80–0.81, ending 35.8–36.8°S.

The same SDU behaviour after a power interruption is seen at 18:25:27. There the decaying BFO sequence 273 → 143 Hz matched six earlier cold log-ons of 9M-MRO (Holland, as summarised in `data/text/articles/More Analyses of MH370 Data.md`). So the 00:19 BFOs carry a **warm-up uncertainty**. Holland's bounds include it, and it is the main reason his range is a range.

## 2. What the BFOs imply: descent rate

The SDU compensates horizontal Doppler only, so the residual after the horizontal model is the vertical speed component towards the satellite (elevation ~38.8° at the 7th arc). Independent reductions:

| Source | `data/` file | 00:19:29 | 00:19:37 | Acceleration |
|---|---|---|---|---|
| Holland (DSTG), arXiv 1702.02432 (Feb 2017), two power-up hypotheses with oscillator drift | `data/text/articles/More Analyses of MH370 Data.md` (summary) | **2,900–6,800 fpm** | **13,800–17,600 fpm** | — |
| ATSB, *Operational Search* (Oct 2017) p.101, track/speed unknown | via `work/osm/j_end-of-flight.json`, `work/osm/sources_glide-band.md` | 2,900–15,200 fpm | 13,800–25,300 fpm | — |
| Holland 2018 as cited by Godfrey (IAI Ep. 7) | `data/text/Script-IAI-Episode-7-MAS370-9M-MRO-Plausible-Hypothesis.md` | 2,900–14,800 fpm | 13,800–25,300 fpm | ~0.68 g |
| LANL (Kunkle, Fenimore, Stead, Dec 2014) | `data/text/LANL The Mathematical Search for MH370 LA-UR-14-25015.md` | 4,200 fpm | 14,300 fpm | 0.65 g; impact est. ~00:20:10 |
| Godfrey, Data Alignment Model (2015) | `data/text/articles/MH370 Data Alignment Model.md` | 5,394 fpm (6.3° below horizontal) | 15,873 fpm (18.8°) | — |
| Iannello & Godfrey, McMurdo path (2016) | `data/text/2016-08-25 MH370 Path Towards McMurdo Station.md` | 4,780 fpm | 15,255 fpm | — |
| Godfrey, *End Point of MH370* (2017) | `data/text/The End Point of MH370.md` | — | ~15,500 fpm | — |
| open-search-map `src/descent.js` (bias 150 Hz, red and cyan routes) | `work/osm/sources_descent.md` | 4,418 / 4,449 fpm | 14,941 / 14,969 fpm | 0.68 g |

**Convergence.** Five independent groups using different routes get ~4,200–5,400 fpm, then ~14,300–15,900 fpm. The result barely depends on the assumed southern path. Δv ≈ 10,500 fpm (53 m/s) in 8 s is ≈ 6.7 m/s², i.e. 0.68 g of extra downward acceleration [INFERENCE: arithmetic on the open-search-map values].

**Caveats that are real:**
- Only two samples, 8 s apart. They constrain the state at 00:19:29–37, not what happened afterwards.
- The power-up transient. Steve Kent's MH371 validation (`data/text/Steve Kent MH371 BTO BFO Calculation.md`) shows per-minute BFO scatter in *descent* phases of median 3.8 Hz, but with an upper quartile of **20.4 Hz**. That compares with 0.7–1.1 Hz in cruise. A few tens of Hz of non-kinematic error on the second message cannot be excluded on validation data alone. It would still leave > 10,000 fpm [INFERENCE: 20 Hz ≈ 1,500–2,000 fpm at this geometry, scaling from the 182→−2 Hz span ≈ 10,500 fpm].

### 2.1 Contested reinterpretation: Lyne (J. Navigation 2024)

V. Lyne, *Final two MH370 communications suggest controlled eastward descent*, J. Navigation 77(2):201–218, doi:10.1017/S0373463324000262 (CC BY 4.0). It is peer-reviewed but is not in `data/`.
- **Claim.** The "Up-Down model" is "motion-decoupled" and "fundamentally flawed". A "Declination model" explains the BFOs as a powered descent at 6–8° then 19–25° below horizontal, while the aircraft veers east towards a deep sediment-filled hole near 33°S at Penang's longitude (~100.3°E). The 0.68 g is "apparent vertical acceleration from declination rotation". Landing at ~00:53 UTC, after ~30 min more powered flight.
- **Assessment [INFERENCE].** The two models measure the same thing. The SDU compensates horizontal velocity, so the BFO residual depends on the vertical velocity S·sin θ, whatever path angle produces it. Lyne's own numbers agree with Holland's: 14° declination at cruise speed reproduces Holland's nominal 10,700 fpm. A pitch-over from 8° to 20°+ in 8 s at cruise speed is itself a real downward acceleration of ~0.7 g, which is not merely "apparent". The disagreement is therefore not physics. It is whether that manoeuvre was piloted, and whether fuel remained.
- **Against it.** (1) Fuel: every endurance model in `data/` (ATSB, Boeing via `work/osm/sources_fuel-check.md`, Godfrey/Ulich PDA work) puts exhaustion at ~00:17:30. Powered flight to ~00:53 needs ~1 t of fuel that is not in the budget. (2) The 00:19 log-on itself needs a power interruption. Lyne's "warm reboot" alternative has no other evidence. (3) The PL point (33°S 100.3°E) is **~198 NM from the 7th arc** (computed against `data/All ARCs/ARCs_1-7_2015-04-06.kmz`, 0 ft arc). (4) The "riddles" read into the simulator data and the claimed cloud-anomaly trail are unreplicated.
- **Verdict:** low weight. It is useful mainly as a reminder that the BFO constrains vertical speed, not who was flying.

## 3. Simulations of an end with nobody flying

| Study | Source as available here | Result |
|---|---|---|
| BEA review of AF447-type upsets, used by ATSB June 2014 | `work/osm/sources_glide-band.md` (ATSB *Definition of Underwater Search Areas* 2014, pp.34–35) | All impacts within 20 NM of the emergency start, most within 10 NM. Initial width chosen: 20 NM left, 30 NM right of the arc |
| Boeing simulator runs (ATSB, Dec 2015, p.13) | same | Final position within a box **10 NM forward × 10 NM left** of the flame-out point. Turn analysis: "some of these solutions ended between 20 and 40 NM from the 7th arc" |
| Boeing April 2016 sims (10 runs) | `data/text/Script-IAI-Episode-7-MAS370-9M-MRO-Plausible-Hypothesis.md` | Impacts spread over 44 NM N–S × 39 NM E–W. That spread is across simulation start points, not distance from the arc |
| ATSB/DSTG *First Principles Review* (Dec 2016), p.16–17 | `work/osm/j_end-of-flight.json`, `sources_glide-band.md` | New simulations: high descent rates "broadly consistent with the BFO analysis"; aircraft "likely to be within 15 NM of the 7th arc"; 99 % of DSTG results within 25 NM |
| DSTG, Davey et al. 2016, kernel | same | Uniform 15 NM disc + Gaussian tail σ 30 NM. Predates the flap and BFO evidence |
| Barry Martin spiral-dive model (Feb 2015) | `data/text/MH370-Story-21FEB2015.md` | Scenario I: 2nd engine out 3 min 40 s before 00:19:29, spiral radius ~4.5 km, average ROD ~9,000 fpm, impact ~10 s after the last message. Scenario II: ROD ~7,300 fpm, impact ~70 s after. The 7th arc at 35,000 ft and at the surface are ~5 NM apart |
| open-search-map `descent.js` | `work/osm/sources_descent.md` | Sea reached 48–144 s after 00:19:29, **4–20 NM** further on if the heading was held (spiral: closer) |

All of these assume no control inputs. With the right engine out first, thrust-asymmetry compensation keeps the aircraft straight until the left engine stops (`work/osm/sources_descent.md`). The autopilot then disconnects, and the typical result is a descending left turn or spiral. **Quality:** the Boeing runs themselves were never published. Their results are known only through ATSB summaries. The convergence with the BFO-derived rates is the strongest corroboration available.

## 4. Piloted alternatives: glide and ditching

| Scenario | Proponent / source | Distance from 7th arc | Status |
|---|---|---|---|
| Glide from cruise height, no dive (17:1, 2.8 NM per 1,000 ft) | ATSB 2014/2015/2017; DSTG; IG A2/A3 (`work/osm/sources_glide-band.md`) | ~100 NM realistic, up to 110–125 NM from flame-out; IG up to 140 NM | **Contradicted** by both BFOs (2,900+ fpm at 00:19:29, accelerating). The ATSB says the descent rates "ruled out a controlled unpowered glide with the intent to extend range" |
| Dive, then pull-out and glide from ~20,000 ft | open-search-map `ditching.js` (`work/osm/sources_ditching.md`) | ~56 NM (less after turns) | Possible. Requires a conscious pilot to recover from ~15,000 fpm immediately after 00:19:37 |
| Dive, then pull-out and glide from ~10,000 ft | same | ~28 NM | Possible, same caveat |
| Piloted glide and ditching, Blelly & Marchand 2023 | Ep. 7 script; `work/osm/sources_suggestion.md` | 45–67 NM past the 7th arc (authors' arc). Point 35.70°S 93.03°E is **~40 NM from the 0 ft arc** [computed] | Published reconstruction, not peer-reviewed. Lies 5 km from open-search-map's suggestion A start point. Partly worked over by OI in 2025 (ARMADA 78 06, 35.2–36.5°S 92.1–93.7°E, `sources_suggestion.md`) |
| Powered ditching with fuel remaining (Vance 2018, *MH370: Mystery Solved*; Lyne 2024) | external | Unbounded in principle; Lyne's PL point ~198 NM | **Contradicted** by fuel endurance and by the log-on itself (see §2.1) |
| Ditching near Christmas Island after fuel miscalculation (CAPTIO) | `data/text/CAPTIO MH370-Flaperon-Ditching-from-CAPTIO-3AF-English.md` | Christmas Island is ~109 NM from the nearest point of the 0 ft 7th arc (10.8°S 107.5°E) [computed] | Requires a path ending ≲ 11°S. The southern route fits (chapter 02) and all drift studies exclude this. Not quantified by CAPTIO |
| Controlled ditching advocacy (Byron Bailey, ex-Emirates 777 captain, press articles 2016–2018) | external, opinion | not quantified | Opinion; no analysis to weigh |

Conditions at the arc favour a pilot only marginally. Sun ~4–6° above the horizon at 00:19 (sunrise ~23:55 UTC, Ep. 7; open-search-map 3.3–3.9°). Combined sea about 3.6–3.7 m from the SW, wind 17 kt (`work/osm/sources_ditching.md`). A ditching in that sea state is not survivable as an intact landing [INFERENCE from Ep. 7 "waves/swell 2.5–4.6 m"]. Proponents therefore argue a "failed ditching" (Ep. 7), which then predicts the same breakup debris as a high-energy impact. That makes the debris non-discriminating.

## 5. Debris damage arguments

| Item / study | `data/` file | Claim | Method quality | Verdict |
|---|---|---|---|---|
| ATSB examination of the Pemba outboard flap section (2 Nov 2016) and flaperon | via `work/osm/j_end-of-flight.json` | Flap "most likely in a retracted position". With the flaperon, this makes a controlled ditching "very unlikely" (ATSB 2017 p.101) | Physical examination of the part; relies on actuator/seal witness marks | Strongest single debris finding, but "most likely" rather than certain. Vance and Lyne dispute the witness-mark reading |
| CAPTIO / Kamoulakos (3AF, c. 2019) | `data/text/CAPTIO MH370-Flaperon-Ditching-from-CAPTIO-3AF-English.md` | Loss of the flaperon trailing edge is best explained by a **ditching with the flaperon attached and deflected ~30°**. Free fall after in-flight separation would damage the leading edge, which is intact. "Consistent with" the DGA report (Malaysian SIR App. 1.12A-2) | PAM-CRASH FE + SPH water, validated on a von Kármán wedge. **One** ditching state (68.4 m/s, 2.54 m/s ≈ 500 fpm; figure labelled "133 kts" vs 153 mph in the text). No OEM geometry or materials. No high-speed attached-impact case. Free-fall mass 50 kg looks low [INFERENCE] | Shows a ditching *can* break the trailing edge. Does **not** show that a high-energy impact cannot. Weak discrimination |
| Kenyon FEA Rev 1.2 (25 Nov 2020) | `data/text/Tom Kenyon MH370 Flaperon Feasibility FEA Analysis (Rev 1.2).md` | Inboard hinge flange failures reproduced by fully-reversed lateral loading (**torsional flutter**). A ditching-type upward TE load predicts tear-out and PCU compression damage, which is not seen | SolidWorks static FEA, geometry from photos, alloy assumed ("feasibility grade"), composite infinitely stiff. No load magnitudes or cycle counts for flutter | Suggestive only; author calls it feasibility grade. Favours in-flight separation at high speed |
| Exner & Thompson, Jefferys Bay spoiler (2021) | `data/text/Jefferys Bay Debris Analysis 2021-03-07.md` | Right-wing inboard spoiler (#8 or #9). With flaperon, outboard-flap inboard section and fixed panel, four adjacent right-wing trailing-edge parts separated at rear-spar attachments, "consistent with a span-wise, destructive, flex of the right wing" after fuel exhaustion in an uncontrolled descent | Photographs only, no nameplate; qualitative | Weak–moderate; consistent with high energy, not proof |
| Debris population (≥ 27 items incl. cabin interior, both wings, tail) | `data/text/Putting the Pieces of the MH370 Puzzle Together.md`; Steel addendum in `data/text/articles/The Routes Taken by Floating Debris from MH370.md` (">10,000 floating fragments") | Many small fragments imply a high-energy breakup | Fragment-count inference is loose; a failed ditching also breaks up | Weak (open-search-map LR 1–3) |

**Net:** the debris neither proves a ditching nor excludes one. The independent, quantitative end-of-flight evidence is the BFO pair (§2) and the simulations that match it (§3). The debris studies are all secondary analyses of photographs or of the DGA appendix.

## 6. Weighing it: open-search-map end-of-flight model

`work/osm/j_end-of-flight.json` (built 2026-12-03, script `src/end-of-flight.js`). Prior P(nobody flying) is uniform 0.2–0.8. Likelihood ratios are log-uniform in the stated ranges:

| Evidence | LR range (no pilot : pilot) |
|---|---|
| Final BFOs: steep, accelerating descent | 3–20 |
| Flaps most likely retracted | 1.2–3 |
| Debris breakup pattern | 1–3 |
| Hours of steady flight without input | 0.5–2 |
| **Combined LR** | median 25.4 (5–95 %: 6.9–95.1) |
| **P(nobody flying at end)** | median **0.962**, mean 0.94, 5–95 % **0.806–0.994** |

The model also chooses the **narrow (First Principles Review) no-pilot kernel**: 99 % within 25 NM, sd ~9.7 NM in their implementation. It prefers this to the older DSTG kernel with its 30 NM tail, because the narrow kernel post-dates the BFO and flap evidence (`work/osm/sources_end-of-flight.md`). With that end model, open-search-map's P(missed by every search) drops from 0.40 to **0.16**. 59 % of the probability then sits within 25 NM of the arc. Their best unsearched windows move to **39.6–40.2°S, 83.8–85.3°E, on the arc**, the never-searched south-west end.

**Our weighting.** We accept the structure. The LR ranges are judgements, but we would not move them much. The BFO LR (3–20) is the only one with physical backing. Halving the top of every range still gives P(no pilot) ≈ 0.9 (`sources_end-of-flight.md`, "Limits"). We use 0.9–0.96 [INFERENCE].

## 7. Consequence for search width

Approximate searched widths about the arc. ATSB/GA 2014–17: ~33–39.45°S, ±~20–25 NM at the ends, extended to ~40 NM (and to ~50 NM SE in places at 36.7–39.2°S, `work/osm/sources_combined.md`) in the middle. Ocean Infinity 2018: ~25–36°S, ±~22–32 NM (the ±22 NM arcs `data/All ARCs/FINAL 7th arcs/7th_arc±22nm.kmz` were OI's reference). OI 2025–26: ~7,571 km² at 33–36°S, no map published. Never searched: arc < ~25°S (except the small 2014 Bluefin-21 patch near 21°S, see [chapter 10](10-other-evidence.md)) and arc > 39.45°S.

| Scenario | Distance from 7th arc (sea-level arc) | Evidence status | Covered by ATSB 2014–17 (33–39.45°S) | Covered by OI 2018 (~25–36°S) | Uncovered |
|---|---|---|---|---|---|
| Spiral / steep dive, nobody flying (Boeing, FPR, Martin) | ≤ 10–15 NM; arc altitude offset adds ≤ 5 NM NW | **Favoured** (BFOs + sims; P ≈ 0.9–0.96) | Yes | Yes | Arc < 25°S and > 39.45°S; residual sonar miss (POD ~0.85–0.95) |
| Dive held straight, no turn (open-search-map) | 4–20 NM | Favoured variant | Yes | Yes | same |
| No-pilot turning outliers (ATSB 2015) | 20–40 NM | Minority of sim runs | Mostly (where width ±40 NM) | Partly (edge at 22–32 NM) | OI 2018 margins; 25–33°S beyond ~30 NM |
| Pull-out and glide from ~10,000 ft | ≤ ~28 NM | Possible, needs pilot | Mostly | Marginal | Down-track side beyond the strip |
| Pull-out and glide from ~20,000 ft | ≤ ~56 NM | Possible, needs pilot | **No** beyond ~40 NM | **No** | Most of the 30–56 NM band at all latitudes |
| Blelly & Marchand ditching | ~40 NM SE at 35.7°S | Single published point | Edge / just outside | Edge | Partly worked by OI 2025 |
| Glide from cruise, no dive | 100–140 NM | **Contradicted by BFOs** | No | No | Everywhere |
| Powered flight/ditching after 00:19 (Vance, Lyne) | 100–200+ NM | **Contradicted by fuel**; no data support | No | No | Everywhere |

The open-search-map glide-band study (`work/osm/sources_glide-band.md`) quantifies what a glide would do. Under a uniform 100 NM any-direction glide, P(missed by every search) rises to **0.59–0.73**, depending on the latitude weighting, against 0.39 for the no-pilot DSTG kernel. Four fifths of the unsearched glide mass lies 40–100 NM from the arc. The search area such a scenario defines is ~10× larger per degree of arc than the near-arc strip.

## Implications for the search

1. **Width is not the main gap.** The BFOs, the simulations and the open-search-map evidence weighting all put ~90–96 % of the end-of-flight mass within ~25 NM of the arc. That strip was searched wherever the arc latitude was. The remaining probability is mostly **along** the arc (the never-searched ends < 25°S and > 39.45°S, and the OI 2018 north end 24.9–26.3°S with undocumented coverage), plus sonar misses inside searched strips. Widening is not the main lever.
2. **Order of work.** (a) Extend along the arc, at the width the chosen latitude model favours: ±25 NM is sufficient for the no-pilot case. (b) Re-check low-POD patches (steep terrain, shadow zones) inside the existing strips. (c) Only then widen to ~40–56 NM, and preferentially on the down-track side. A pull-out glide continues roughly ahead, and both open-search-map glide variants put the unsearched glide mass beyond the ATSB edges at 36–40°S.
3. **What would change this.** (i) A credible demonstration that the 00:19:37 BFO is dominated by a power-up transient of ≥ 100 Hz. Validation flights show up to ~20 Hz in descent, not 100+. (ii) Re-examination of the flaperon and flap by an independent lab with OEM data. The parts are in French judicial custody (CAPTIO). (iii) Release of the Boeing end-of-flight simulation outputs. Until then, glide and ditching scenarios deserve a few per cent of the prior, not search priority.
4. **Ranking note.** Lyne (2024) and Vance (2018) are the most-cited arguments for a far-from-arc end. Both rely on powered flight after fuel exhaustion and on contested readings of flap damage. We give them low weight.

## Sources

**data/**
- `data/text/articles/More Analyses of MH370 Data.md` (Holland BFO bounds, summarised by Iannello)
- `data/text/LANL The Mathematical Search for MH370 LA-UR-14-25015.md`
- `data/text/articles/MH370 Data Alignment Model.md`; `data/MH370 Data Alignment Model.xlsx`
- `data/text/2016-08-25 MH370 Path Towards McMurdo Station.md`
- `data/text/The End Point of MH370.md`
- `data/text/MH370-Story-21FEB2015.md` (Barry Martin spiral-dive scenarios)
- `data/text/Script-IAI-Episode-7-MAS370-9M-MRO-Plausible-Hypothesis.md`
- `data/text/Steve Kent MH371 BTO BFO Calculation.md`
- `data/text/Performance Degradation Allowance and the Fuel Performance Factor.md`
- `data/text/articles/Where is MH370 and how will it be found.md`
- `data/text/Putting the Pieces of the MH370 Puzzle Together.md`
- `data/text/Sid Bennett - The Whereabouts of MH370  12May 2020.md`
- `data/text/CAPTIO MH370-Flaperon-Ditching-from-CAPTIO-3AF-English.md`
- `data/text/Tom Kenyon MH370 Flaperon Feasibility FEA Analysis (Rev 1.2).md`
- `data/text/Jefferys Bay Debris Analysis 2021-03-07.md`
- `data/text/articles/The Routes Taken by Floating Debris from MH370.md`
- `data/MH370 Flight Path Model V16.1.xlsx`
- `data/All ARCs/ARCs_1-7_2015-04-06.kmz`; `data/All ARCs/FINAL 7th arcs/7th_arc+22nm.kmz`, `7th_arc-22nm.kmz`

**work/osm/** (open-search-map, F. Lilani, CC BY 4.0, https://github.com/lilani-dk/mh370-open-search-map)
- `j_end-of-flight.json`, `sources_end-of-flight.md`, `sources_descent.md`, `sources_ditching.md`, `sources_glide-band.md`, `sources_fuel-check.md`, `sources_combined.md`, `sources_suggestion.md`

**External**
- I. D. Holland, *MH370 Burst Frequency Offset Analysis and Implications on Descent Rate at End-of-Flight*, arXiv:1702.02432 (2017): https://arxiv.org/abs/1702.02432
- V. Lyne, *Final two MH370 communications suggest controlled eastward descent*, J. Navigation 77(2):201–218 (2024), doi:10.1017/S0373463324000262: https://www.cambridge.org/core/journals/journal-of-navigation/article/final-two-mh370-communications-suggest-controlled-eastward-descent/3B8A244FB86B058D36A406BE6EB17345
- ATSB, *The Operational Search for MH370* (3 Oct 2017), pp.98–101; ATSB, *MH370 – Definition of Underwater Search Areas* (2014, 2015); ATSB, *MH370 – First Principles Review* (2016). Quoted via `work/osm/sources_glide-band.md`, not re-read here.
- L. Vance, *MH370: Mystery Solved* (Group of Three Ventures, 2018). Cited only as characterised by Lyne 2024 and `j_end-of-flight.json`, not read.
