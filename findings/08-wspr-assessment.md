# 08 — WSPR "GDTAAA" end points: assessment

**Key points**

- **Claim.** Godfrey, Coetzee and Maskell (GDTAAA) treat statistical anomalies in WSPRnet amateur-radio reports (SNR and drift) as passive-radar detections of MH370. Their 2023 track has 67 positions and ends at **29.128°S 99.934°E (00:26 UTC)**. The 2021 version ended at **33.177°S 95.3°E**, 630 km away, built from the same data with essentially the same method.
- **Arc agreement proves nothing.** The WSPR positions agree with the Inmarsat BTO arcs only because the track was built to pass through them. Recomputed BTO residuals are −1 to ±30 µs, all within the 1σ measurement noise (about 29 µs). The BFO match comes from a free choice of track at each arc, and the 7th-arc BFO residual is set to zero by construction.
- **Physics and statistics weigh heavily against it.** A link budget for forward scatter at HF puts the aircraft-scattered signal about 100 dB below the direct path and about 50 dB below WSPR's decode threshold (Iannello 2021, after Kent). The anomaly threshold of 0.75 SD flags about 45–55% of ordinary spots. No null test against decoy tracks was ever reported. The only blind test (QF6036, 2021) was not blind and was not scored.
- **Independent tests are negative.** Two pre-registered tests published in 2026 found no detectable effect: lilani-dk/wspr-aircraft-blind-test (AUC 0.5011 over 2.06 M Boeing 777 crossings; 0.4915 on the stations active in 2014; 0.4925 on the authors' showcase flight QTR901) and Graham's placebo-controlled test (Δ = +0.21 percentage points, 95% interval −0.53 to 0.95). The University of Liverpool study announced in March 2024 has published no result that we could find.
- **Search status.** The 2021 point is inside the 2014–17 sonar coverage and was re-reviewed by ATSB/GA in 2022, which found nothing. The 2023 00:20 point is inside Ocean Infinity's 2018 swath. The 2023 00:26 and 00:28 points lie 45–52 NM SE of the arc, outside the 2018 swath (which extends about 23.5 NM SE and 20.5 NM NW of the arc at that latitude), and have never been searched.
- **Verdict.** WSPR should carry **zero weight** in a new search plan. The unsearched 00:26 point is cheap to cover only if a vessel is already working 28–30°S for other reasons.

---

## 1. What the WSPR documents claim

| Document (`data/`) | Date | Claim / role |
|---|---|---|
| `Using the WSPRnet and Inmarsat Satellite data in the search for MH370` | 14 Apr 2021 | Feasibility paper. Of 7,708 DX links (>8,000 km) during the flight, it picks "12 possible" detections. One drift anomaly at 21:20 UTC (VK3DXE→4X1RF, −2 Hz/min) crosses 10.34°S 93.79°E, a point on the UGIB LNAV-180 path, which was an input to the analysis. It estimates a ~1-in-60 chance that any WSPR great circle crosses some aircraft (about 1 in 300 for paths wholly in the southern hemisphere). |
| `GDTAA V2 Blind Test Flight 07092021` | 28 Aug / 7 Sep 2021 | "Blind" tracking of QF6036 (Apia→Adelaide, 3 Jun 2021), set by ex-Qantas captain Mike Glynn. Over 2 h: 9 position indicators and 27 progress indicators. "Majority of WSPRnet links are within 6 nm of the actual aircraft position… up to 18 nm out of line in the worst case" (§ at 04:58). |
| `WSPRnet Propagation Technical Analysis 09092021` | 9 Sep 2021 | Ray-traces the QF6036 fix at 05:12. Predicted 18.415°S 176.410°E against an actual 18.081°S 176.863°E, an error of **32.7 NM**, while still claiming accuracy "generally within 18 nm". The red link is a 1,752 km Germany→Finland path; the aircraft is placed on its *extension*, 16,426 km (15 hops) from Tx and 14,674 km (11 hops) from Rx. |
| `Geocaching in the Ionosphere` (Westphal, HamSCI 2021) | Mar 2021 | Qualitative aircraft-scatter observations (Antarctica). Calls WSPR "a very poor detection, location and tracking system" and says the wreck "probably cannot be located by using just WSPR data" (lines 334, 446). |
| (Godfrey, *GDTAAA WSPRnet Analysis Flight Path Report*, 31 Dec 2021; not in `data/`) | Dec 2021 | End point **33.177°S 95.3°E**. Cited by ATSB/GA *MH370 Data Review – Final Report* (8 Mar 2022) p.5, per `work/osm/sources_likely-estimates-notes.md`. |
| `MH370-Flight-Path-Analysis-31st-August-2023` (Godfrey, Coetzee, Maskell) | 31 Aug 2023 | 125 anomalous links giving 67 positions from 18:01 to 00:28 UTC. Two step climbs (to FL385, then FL405), circling near 28.5°S 99°E, then a descent; a recovery is possible. Proposed box 70 × 42 NM (10,084 km²) around 28.782°S 99.362°E. Key indicator **29.128°S 99.934°E** at 00:26 (3 links). |
| IAI episode scripts (Godfrey 2026) | Jan–Feb 2026 | Ep.1 times the exit from the KL FIR at POVUS 18:43 by "WSPR aircraft detection" (table, line 237). Ep.3 gives a "WSPR" position 7.88°S 94.46°E at 21:00 (line 259). Ep.5 praises OI's "openness to investigating the WSPR-identified area" (line 35). Ep.7 restates the 2023 track and concedes "WSPR tracking of aircraft is not yet a proven technology" (line 177). |
| `The probable End Point of MH370` (12 Feb 2017), `The End Point of MH370` (12 Mar 2017) | 2017 | **Pre-WSPR** Godfrey analyses (GDP drifter drift; waypoint great circles at 494 kn). Both already put the end at 29–31°S, about 30°S. |
| `How to play Russian Roulette and Win` | 17 Feb 2019 | **Pre-WSPR** Godfrey essay. Argues the pilot flew FL385–FL405 at non-standard levels to avoid collision risk while dark. |

The last two rows matter for independence. The 2023 WSPR track ends at the latitude Godfrey's 2017 drift and waypoint work had already chosen (29–31°S). It also flies at the altitudes his 2019 essay had argued for (step climbs to FL405, `MH370-Flight-Path-Analysis-31st-August-2023` Table 5). The analyst's priors and the "detections" point the same way. Given how the track is assembled (§2), that is what one would expect if the track mostly reflects those priors [INFERENCE].

## 2. Method as published

Sources: `MH370-Flight-Path-Analysis-31st-August-2023` §§2–6 and Appendices A–H; `GDTAA V2 Blind Test Flight 07092021`.

1. **Data.** WSPRnet spots, 7 Mar 17:52 to 8 Mar 00:34 UTC: 75,822 links worldwide, of which 2,401 cross a moving target box (±1° lat × ±2° lon) and 987 lie inside the "max-reachable" radius. Each spot is one record per 2-minute slot (a 110.6 s transmission), carrying an SNR in integer dB and a drift in integer Hz/min.
2. **Anomaly.** For each Tx–Rx–frequency triple, a spot whose SNR lies ≥0.75 SD from the triple's mean over ±3 h is anomalous. If fewer than 5 spots exist, the window widens to ±3 days at the same time of day. Both enhancements and attenuations count. A temporary non-zero drift is also an anomaly. The maps additionally plot links between 0.5 and 0.75 SD.
3. **Geometry.** Each link is drawn as a great circle, short or long path, including extensions far beyond the two stations. Two anomalous links crossing at a "significant angle" form a *position indicator*; a single link is a *progress indicator*.
4. **Track building.** The next fix is the intersection lying inside the reachable circle from the previous fix. The analyst also uses look-ahead and picks between turn alternatives by fit. Inmarsat arcs are imposed: "The Inmarsat satellite data is matched at the 2nd Arc at 19:41:03 UTC" (line 328). GS and track are then derived from 2-minute displacements, and fuel is computed from those.
5. **Plausibility check.** Proplab Pro ray traces (IRI-2007) for MUF and elevation, on a few links only.

Statistical consequence [INFERENCE, our simulation]. With SNR rounded to 1 dB and window sizes n = 3–37, the 0.75 SD rule flags **45–55%** of pure-noise spots (Gaussian, SD 2–5 dB; 55% at n = 3). That means about 987/201 ≈ 4.9 candidate links per 2-minute slot, of which about 2.2 are "anomalous". If those are Poisson-distributed, P(≥2 anomalous links in a slot) ≈ 0.66 before any aircraft is involved. Whether two such links intersect inside the reachable circle depends on geometry, but the reachable circle (~16 NM radius per 2 min) is chosen around the analyst's own previous fix. A detector of this kind can produce a continuous track along almost any hypothesis. Graham (2026) measured this directly on modern data: the flag fires on 67.6% of crossed and 63.7% of uncrossed records.

### Internal inconsistencies (2023 report)

These are documented in `MH370-Flight-Path-Analysis-31st-August-2023` itself (figure labels vs Table 5 vs Appendix D):

- **Conflicting positions.** 18:46 is given as 5.774°N 93.978°E (figure) and 5.402°N 94.360°E (table). 20:36 longitude is 93.378 vs 93.758. 22:16 is 17.883°S 95.263°E vs 17.709°S 95.545°E. 19:40 is 0.643°S 93.906°E in the figure (line 323) but 0.5325°S 93.819°E in the Appendix D path. Right-engine flameout is 00:07:17 vs 00:07:27.
- **Aeronautically implausible kinematics.** GS swings 443 ↔ 562.6 kt. A 79.9°T "track" at 22:52 sits between southbound legs. Turns come every 2–6 min.
- **Below-threshold "anomalies".** Several Appendix H links do not meet the paper's own threshold: G8VDQ>W4MO AD% 8, AA7FV>W4MO −46, VK3DXE>VK6ZRY −51. They are admitted on drift of ±1 Hz/min that recurs throughout those links' histories. Taylor & Walker (QST 2010) note that "apparent frequency drifts greater than ±1 Hz per minute can usually be traced to the transmitter".
- **Tiny baselines.** Some windows hold only 3 spots: G4KPX>DC0DX/A n = 3, W4MO>SM3ULC n = 3.
- **Concentration on two transmitters.** Two Florida stations dominate. W4AC appears in 32 and W4MO in 30 of the 125 anomalous links. In the 39 Table 5 rows we could parse from the transcription, 19 involve one of them, including 17 of 29 rows after 23:00 UTC. Several "position indicators" are several links from the *same* transmitter (23:22: 6 × W4MO; 23:38: 4 × W4AC).
- **The end game coincides with dusk at those transmitters.** Sunset at 27.1°N 82.4°W on 7 Mar is at about 23:30 UTC and civil dusk ends about 00:00 UTC [our solar calculation]. Sunrise at the end point is at about 23:20 UTC. A ±3 h baseline straddling the terminator makes SNR "anomalies" on those links expected. The authors themselves label nearly all >2 SD links as grey-line links (Table 6).
- **Track drift between versions.** IAI Ep.3 (2026) gives a WSPR position of 7.88°S 94.46°E at 21:00. The 2023 track at 21:00, interpolated from 20:54 and 21:10, is 9.61°S 93.96°E, **200 km** away. Reaching the Ep.3 point from the 2023 20:41 arc fix would also need only 280 kt [our calculation].

## 3. WSPR-derived positions vs. the Inmarsat BTO arcs

Method of our check: we ran `work/mh370lib.py` (the BTO model calibrated at KLIA, bias −495,679.9 µs, 1σ ≈ 29.6 µs) on the WSPR fixes. The arc-time positions are the black "arc" markers in Appendix D of the 2023 report. 00:11 and 00:19:29 are linearly interpolated between the adjacent WSPR fixes. "Offset" is the E–W distance to the arc at the fix's latitude (− = west). For points near the 7th arc, the distance is perpendicular to the sea-level 7th arc.

| Source | UTC | WSPR position | BTO residual, ours (µs) | BTO residual, paper (µs) | Offset from arc | Comment |
|---|---|---|---|---|---|---|
| 2023 | 18:28:15 (arc 1) | 6.525°N 95.850°E | −1.3 | −1.04 | −0.3 km | Fitted to arc |
| 2023 | 19:41:03 (arc 2) | 0.758°S 93.639°E | −9.1 | −8.31 | −2.4 km | Fitted ("matched") |
| 2023 | 20:41:05 (arc 3) | 7.417°S 93.053°E | −17.0 | −16.09 | −4.6 km | Fitted |
| 2023 | 21:41:27 (arc 4) | 13.546°S 93.710°E | +30.0 | +30.94 | +8.1 km | Fitted. Track turns 236°→153° at the arc crossing |
| 2023 | 22:41:22 (arc 5) | 20.707°S 94.368°E | −27.1 | −26.17 | −7.2 km | Fitted |
| 2023 | 00:10:59.9 (arc 6) | ~28.465°S 98.458°E (interp.) | −27.4 | −26.11 | −6.6 km | Paper BFO residual **+7.33 Hz**, outside its own ±7 Hz tolerance |
| 2023 | 00:19:29 (arc 7) | ~28.772°S 99.293°E (interp., 20,335 ft) | +26.1 | — | +6.1 km | Paper zeroes the BFO residual to derive ROC (−14,773 fpm), so this is not a test |
| 2023 | 00:20 | 28.782°S 99.362°E | — | — | 8.8 NM SE of 7th arc | Inside OI 2018 coverage |
| 2023 | **00:26** | **29.128°S 99.934°E** | — | — | **45.3 NM SE** (paper: 44.27) | Needs recovery from a −14,773 fpm dive plus a ~45 NM glide. The authors themselves rank no-recovery (crash ~00:20:54) as most likely |
| 2023 | 00:28 | 29.317°S 99.934°E | — | — | 51.8 NM SE | 4 links, all from Tx W4MO ("progress indicator only") |
| 2023 | 00:34 (discarded) | 30.300°S 99.650°E | — | — | 73.9 NM SE | Would need 607 kt; dropped by the authors |
| Dec 2021 | ~00:19 | 33.177°S 95.3°E | — | — | 11.7 NM E of 7th arc | 630 km from the 2023 point |
| IAI Ep.3 (2026) | 21:00 | 7.88°S 94.46°E | (between arcs) | — | — | 200 km from the 2023 track at the same time |
| Apr 2021 | 21:20 | 10.34°S 93.79°E | (between arcs) | — | — | Lies on the UGIB path, which was an input |

Reading the table:

- **Arcs 1–6 (fitted).** Our recomputed residuals match the paper's to within about 1 µs, so the positions are transcribed correctly. Every residual is within about 1σ of BTO noise. That is expected, because the track was steered through the arcs. It is a constraint imposed on the WSPR track, not an independent confirmation of it.
- **BFO (free parameter).** At each arc the track angle can be chosen freely (§2, step 4). With the 2-minute legs as published, the BFO at 21:41 is satisfied by the outbound leg (153°, +0.4 Hz) but not the inbound leg (236°, +12 Hz) [our check]. The turn falls where the arc is.
- **7th arc.** The 7th-arc "match" is circular: the BFO residual is zeroed to obtain the descent rate.

## 4. Physics objections

| Objection | Source | Status |
|---|---|---|
| **Signal too weak to detect.** Forward-scatter RCS of a B777 at 14 MHz ≈ 18,800 m². Over a 9,868 km + 6,660 km bistatic path the scattered signal is ≈ −210 dBm against ≈ −110 dBm direct. The resulting S/N of about −81 dB is ~50 dB below the −28/−30 dB WSPR decode limit. | Iannello, "WSPR Can't Find MH370" (2021), building on Kent's 2021 skywave/scatter paper | Not rebutted quantitatively in the `data/` documents. The 2021–23 papers argue multi-hop "landing on calm water or flat ice" and "wake/exhaust footprints up to 30 nm behind" (`WSPRnet Propagation Technical Analysis 09092021` line 33), with no link budget. |
| **Scatter is masked by the direct signal.** WSPRnet stores one SNR, frequency and drift per 2-min decode. Separating a Doppler-shifted scatter component needs raw spectra. Schiffhauer (DK8OK) saw aircraft scatter from a 250 kW broadcast carrier only near the receiver, 47 dB below the carrier. | Iannello 2021 citing DK8OK; Taylor & Walker QST 2010 (decode bins ~1.5 Hz wide, SNR in 2,500 Hz) | Consistent with all independent measurements we found. |
| **Ionospheric variability dominates.** Long-path HF SNR fades by several dB within minutes. The authors' own Appendix H windows have SDs of 1.3–12.7 dB, and the anomalous spots sit inside that scatter. Exner/Ulich's plot of HB9CZF→VK1CH shows the "anomalous" spot inside the 16-h scatter band. | Iannello 2021; `MH370-Flight-Path-Analysis-31st-August-2023` App. H | Corroborated by the controlled tests in §5. |
| **Great-circle geometry is wrong for skywave.** Rays "do not follow precise great circles… introducing cross-track offsets of order 10-15 nm". Links of 12,000–38,000 km "via the aircraft" are long-path extensions of short links. | Critic quoted in AirlineRatings ("MH370 New Location Critics Sunk"); `WSPRnet Propagation Technical Analysis 09092021` | Inherent in the method. |
| **Selection bias in the scoring.** In the QTR901 case study the authors discarded duplicate links and kept "only the links that cross the true aircraft position… the majority of the discarded links are positive detections (21 out of 28)". | Steve Kent, quoted in the same AirlineRatings article | The authors replied that the cruise result "is the same at 58%" with duplicates, and quoted Maskell: "the report is logical and statistically correct". The pre-registered QTR901 re-test (§5) gives 0.49. |
| **Protocol author's view.** "I do not believe that historical data from the WSPR network can provide any information useful for aircraft tracking." | Prof. Joe Taylor (K1JT), quoted by Iannello 2021 | Opinion, from the protocol's designer. |
| **Proponents' counter-evidence.** Westphal's Antarctic coincidences (`Geocaching in the Ionosphere`). Godfrey/Coetzee/Maskell AUC claims: OE-FGR 59% (183 obs), QTR901 58% (244 obs), 48 flights 55.6% (1,078 obs). | as cited in Graham 2026 | Post-hoc windows and thresholds, no matched controls. The QTR901 claim failed replication (§5). |

## 5. Validation: claimed vs. independent

| Test | By | Result | Assessment |
|---|---|---|---|
| QF6036 "blind" test, Apia→Adelaide, 3 Jun 2021 | Godfrey; set by M. Glynn (`GDTAA V2 Blind Test Flight 07092021`) | Author reports "majority within 6 nm, worst 18 nm". The single scored fix (05:12) is off by 32.7 NM. No error table against ADS-B. | **Not blind.** The analyst knew departure point, time, type, fuel and destination region, and fitted to published airways. Glynn later wrote that "the test process was not scientific". He said the earlier JNB→PER 747 ferry test "was not a success", with the flight "reported… landed in Melbourne" when it diverted to Perth (Iannello, Aug 2022). Mick Gilbert checked the nine QF6036 position indicators and found none correct among the seven with ADS-B data (reported in Graham 2026). |
| Apr 2021 AMSA search-flight check | Godfrey (`Using the WSPRnet…`) | 36 SLDMB drops tabulated. Some "possibly detected"; the 1 Apr drop at 30.62°S 94.98°E was not detected. | Anecdotal. No false-alarm baseline. |
| Pre-registered blind test, 8 random days | lilani-dk/wspr-aircraft-blind-test (2026) | **AUC 0.5011** (95% CI 0.5005–0.5016) over 2,062,597 B777 crossings, against 0.59–0.60 claimed. +3 h null 0.4997. | Negative. Large sample. |
| Same, restricted to stations on the air on the MH370 nights | same repo, PROTOCOL-2014 | **AUC 0.4915** (0.4769–0.5061), 3,046 crossings | Negative, on the station set that matters. |
| Re-test of the authors' showcase flight QTR901 (PER→DOH, 1 Nov 2022) with real ADS-B and the authors' anomaly measure | same repo, PROTOCOL-QTR901 | **AUC 0.4925** (0.4576–0.5273) vs 351 decoy tracks. Of 110 links marked "present", none of the 104 found in WSPRnet is a direct-path crossing away from the stations. | Negative. The claimed level is ruled out. |
| Placebo-controlled test, 72 dates, ADS-B Exchange | Graham, Zenodo preprint (23 Nov 2026; AI-assisted, not peer-reviewed) | Δ = +0.21 pp (−0.53 to 0.95) same-link; +0.35 pp (−0.46 to 1.17) shared-station. Detected a simulated +6 dB effect on 10% of crossings (+2.96 pp). | Negative within its scope: mostly paths of a few hundred km over covered land. It does not bound long oceanic paths. |
| Student verification with Flightradar24 | Loi et al., Raffles/DSO, hosted by DSTA (Jan 2025), as quoted in Graham 2026 | "Unable to conclusively verify that data from WSPRnet can be used to detect and localize aircraft". Warns of chance matches. | Inconclusive / negative. |
| University of Liverpool large-scale study (Maskell, Acuto, Horridge, Lakra) | Announced 6 Mar 2024 | Plan: analyse known B777 flights against WSPR "to provide conclusive and compelling evidence". | **No published outcome found** (our search, Dec 2026; Graham reports the same). Maskell is a co-author of the 2023 report, so this is not an independent replication. |
| Internal reproducibility | Godfrey 2021 → 2022 → 2023 | End point moved 33.177°S 95.3°E → ~30°S 98.7°E (Sep 2022 press) → 29.128°S 99.934°E (`work/osm/sources_likely-estimates-notes.md`) | Same data, ~630 km of movement. The output depends on analyst choices. |

**Caveat.** Neither negative test reproduces the 2014 situation exactly: long multi-hop paths over the SIO, few stations, and the ±3-day window extension. A tiny effect confined to long oceanic paths is not formally excluded. However, the 2014-station subset and the QTR901 re-test come closest to that regime, and both are null. The burden of proof rests with the method.

## 6. Has the WSPR area been searched?

We overlaid the open-search-map traced coverage layers (`work/osm_layers/oi-2018-coverage-traced.geojson`, `atsb-2014-2017-all-coverage.geojson`) and sampled discs around each point:

| Point | In ATSB 2014–17 | In OI 2018 | Disc 10 NM: searched | Disc 30 km: searched | Disc 40 NM: searched |
|---|---|---|---|---|---|
| 2021: 33.177°S 95.3°E | yes | no | 100% (ATSB 98%) | 100% (ATSB 78%, OI 23%) | 82% (ATSB 28%, OI 55%) |
| 2023 00:20: 28.782°S 99.362°E | no | yes | 100% | 99% | 65% |
| 2023 **00:26: 29.128°S 99.934°E** | no | **no** | **0%** | **0%** | 17% |
| 2023 00:28: 29.317°S 99.934°E | no | no | 0% | 0% | 9% |

- **OI 2018 swath at 28.5–29.5°S.** It covers from about **23.5 NM SE to 20.5 NM NW** of the sea-level 7th arc, roughly 37% of a ±60 NM band. This confirms the 2023 report's statement that the 10 May 2018 coverage was "around 22 nmi" either side at this latitude (line 902). Its proposal to search beyond 22 NM is consistent with that.
- **The 2021 point.** The ATSB/GA *Data Review – Final Report* (8 Mar 2022) re-examined about 4,900 km² of high-resolution Phase 2 data, 29% of the 17,000 km² (40 NM radius) requested. It found 11 contacts, none judged to be aircraft debris, and called a debris field there "highly unlikely" (`work/osm/sources_sonar-inventory.md`). Our 28% ATSB fraction within 40 NM agrees with GA's 29%. The open-search-map 5 m mosaic scan of a 10 NM circle found only artefacts (`work/osm/sources_sonar-scan.md`). **The 2021 WSPR point is effectively searched with a negative result.**
- **The 2023 00:26/00:28 points.** These are unsearched. The OI 2025–26 campaign worked 33–36°S (`work/osm/sources_suggestion.md`, AIS), and where the resumed 2026–27 work is located is unpublished.
- **Other evidence at 29°S.** ATSB/CSIRO state that the 2014 aerial search "effectively ruled out impacts between about 26°S and 32.5°S". That claim is moderate strength and its effort data are not public (`work/osm/sources_suggestion.md`). Debris-drift studies are split: open-search-map/Nesterov favour 25.5–32°S, CSIRO about 35.6°S. The parent synthesis puts residual mass at 24.0–26.5°S (open-search-map drift) or 33.5–37.5°S (CSIRO drift), not at 29°S.

## 7. What could be tested objectively

All of the following use public data (wspr.live mirror of WSPRnet; ADS-B archives) and run in hours, not weeks [INFERENCE].

1. **Decoy-track null test on the MH370 night itself.** Run the published detector unchanged (Appendix A/E SQL, ±3 h windows, 0.75 SD, ≥2-link rule, reachable-circle chaining) along N ≥ 200 decoy tracks drawn from a BTO/BFO-consistent ensemble (e.g. `work/bitw_runs.csv`). Count position indicators per hour. If the published track is not in the extreme tail, it carries no information. This is the test the authors never reported.
2. **2014 positive controls.** Score known aircraft on 7–8 Mar 2014 on the same 2014 station set: SQ478 (cited in the 2023 report at 20:28), UAE343/EK343, CES5093, and the AMSA search sorties of 18 Mar–20 Apr 2014 with logged SLDMB drops (`Using the WSPRnet…` Table 1). Compare their detection rate against time-shifted decoys. The 2014-station follow-up in lilani-dk already gives AUC 0.4915 over 3,046 crossings.
3. **Reproducibility by blinded re-derivation.** Give two independent analysts the method document and the 2014 data with no Inmarsat arcs. If the end points do not converge within tens of NM, the result is analyst-driven. The existing 2021 → 2023 shift (630 km) already indicates this.
4. **False-detection statistics.** Report, per slot, the number of candidate links, the number of anomalous links and the number of ≥2-link crossings inside the reachable circle on control nights (e.g. 6 and 9 Mar 2014, same UTC window). A rate near ours (≈ two-thirds of slots) would explain the 67 "positions" by chance.
5. **Seabed.** A 30 km disc around 29.128°S 99.934°E is about 2,800 km². That is smaller than the 7,571 km² OI covered in 2025–26 [INFERENCE: roughly a few weeks of AUV time]. A negative result is decisive for the 2023 claim, but the prior probability is low (§8).

## Implications for the search

- **Location weight: zero.** We agree with the open-search-map residual model (`work/osm/README.md`: "WSPR and outlier claims get zero"). The method lacks a physical mechanism of adequate strength. It has no reported null test. It has failed three pre-registered or placebo-controlled tests, including one on its own showcase flight. Its outputs moved about 630 km between versions built from the same data.
- **Arc consistency is not corroboration.** The track was fitted to the BTO arcs (§3), so its arc agreement adds no information to the satellite analysis.
- **The 2021 point is closed.** It lies inside ATSB 2014–17 coverage and was re-reviewed by GA in 2022 with a negative finding.
- **The 2023 00:26 point is open but not prioritised.** It is unsearched (45 NM SE of the arc, ~22 NM beyond the OI 2018 edge). Covering it is justified only if independent evidence brings a vessel to 28–30°S anyway, for example a northern drift-based campaign plus a wide-glide end-of-flight scenario. In that case adding the 30 km disc is cheap and would also settle the WSPR claim publicly. It should not displace the 24–26.5°S or 33.5–37.5°S residual areas.
- **What would change this verdict.** A pre-registered, decoy-controlled detection on 2014-era long oceanic paths with AUC clearly above 0.5, ideally the University of Liverpool study's result if it is published. Until then, WSPR is not evidence about where MH370 is.

## Sources

`data/` (transcriptions in `data/text/*.md`):
- `MH370-Flight-Path-Analysis-31st-August-2023` (Godfrey, Coetzee, Maskell): §§2–9, Tables 5–6, Figs. 81–83, Appendices A–H; lines cited: 40, 323, 328, 902.
- `Using the WSPRnet and Inmarsat Satellite data in the search for MH370` (Godfrey, 14 Apr 2021); lines 21, 32, 63, 252, 392.
- `GDTAA V2 Blind Test Flight 07092021` (Godfrey, 2021); line 360.
- `WSPRnet Propagation Technical Analysis 09092021` (Godfrey, 2021); lines 31, 33, 43, 89, 119, 208.
- `Geocaching in the Ionosphere` (Westphal, HamSCI 2021); lines 334, 446.
- `The End Point of MH370`, `The probable End Point of MH370` (Godfrey, 2017); `How to play Russian Roulette and Win` (Godfrey, 2019).
- `Paper-IAI-Episode-1…` (line 237), `Script-IAI-Episode-3…` (line 259), `Script-IAI-Episode-5…` (line 35), `Script-IAI-Episode-7…` (lines 169–177, 253).

Project work files: `work/mh370lib.py` (BTO/BFO model, arc geometry); `work/osm_layers/oi-2018-coverage-traced.geojson`, `atsb-2014-2017-all-coverage.geojson`, `estimates-disputed.geojson`; `work/osm/README.md`, `sources_likely-estimates-notes.md`, `sources_sonar-inventory.md`, `sources_sonar-scan.md`, `sources_suggestion.md`, `sources_oi-2018-traced.md`.

External:
- V. Iannello, "WSPR Can't Find MH370", 19 Dec 2021: https://mh370.radiantphysics.com/2021/12/19/wspr-cant-find-mh370/
- V. Iannello, "WSPR Tracking Validator Now Believes Testing Was Not Scientific", 11 Aug 2022 (M. Glynn statement): https://mh370.radiantphysics.com/2022/08/11/wspr-tracking-validator-now-believes-testing-was-not-scientific/
- University of Liverpool news, 6 Mar 2024: https://news.liverpool.ac.uk/2024/03/06/university-researchers-provide-statistical-expertise-to-help-locate-mh370/
- lilani-dk, "Can WSPR detect aircraft? A pre-registered blind test" (2026): https://github.com/lilani-dk/wspr-aircraft-blind-test
- P. Graham, "A placebo-controlled test of WSPR signal anomalies on radio paths crossed by tracked aircraft", Zenodo preprint v3, 23 Nov 2026: https://doi.org/10.5281/zenodo.24459620 (also the source for the Kent, Gilbert, Loi et al. and GDTAAA AUC citations above)
- J. Taylor & B. Walker, "WSPRing Around the World", QST Nov 2010: https://wsjt.sourceforge.io/WSPR_QST_Nov_2010.pdf
- AirlineRatings, "MH370 New Location Critics Sunk" (quotes Kent and other critics, with the authors' reply): https://www.airlineratings.com/articles/critics-of-wsprnet-tracking-mh370-been-answered
