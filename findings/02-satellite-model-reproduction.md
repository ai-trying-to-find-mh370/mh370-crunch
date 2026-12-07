# 02 — Independent reproduction of the Inmarsat BTO/BFO models

> **Key points**
> - Wrote an independent BTO and BFO model (`work/mh370lib.py`) driven only by the 1-second Inmarsat-3F1 ephemeris and the full Inmarsat SU log in `data/MH370 Flight Path Model V16.1.xlsx`.
> - BTO bias calibrated from 48 R1200 bursts while 9M-MRO sat at the KLIA gate: **−495,679.9 µs, SD 29.6 µs**. Matches ATSB/DSTG (−495,679 µs; DSTG noise σ = 29 µs).
> - The 7th arc it produces (00:19:29, R600 log-on BTO 23,000 µs minus the 4,600 µs log-on offset) matches the FINAL arc in `data/All ARCs/` to **0.01–0.16°** longitude between 20°S and 41°S.
> - The BFO model reproduces Godfrey's V16.1 per-handshake predictions to **0.3–1.1 Hz** (measurement noise about 4.3 Hz). So every path-fit number in later chapters was computed by this report's own code, not copied from anyone.
> - Side result: the V16.1 workbook keeps **a separate BFO offset for each ground-station channel unit**: 143.24 Hz (C-channel, CU6) to 171.07 Hz (CU8 just after the gate log-on). The 171 → 154 Hz change on CU8 is the **automatic ±16 Hz AES oscillator calibration at 16:00:28** reported by the ATSB. ATSB rules: it runs only at log-on, ≥ 1 h after power-on, and ≥ 26 h of on-time after the previous adjustment. **So it could not have recurred after the 18:25 power-up.** That rules out the one known mechanism for a large in-flight bias step ([chapter 3](03-flight-path-families-and-bfo.md)).

## 1. Inputs

| Input | Source | Use |
|---|---|---|
| Inmarsat SU log for 7–8 Mar 2014 (all bursts, BTO, BFO, channel, CU) | `data/MH370 Flight Path Model V16.1.xlsx`, sheet *Data Communication Logs* → `work/xlsx/MH370_Flight_Path_Model_V16.1__MH370_Data_Communication_Logs.csv` | measurements |
| Inmarsat-3F1 ephemeris at 1 s (ECEF position and velocity) | same workbook, sheet *Satellite Data* → `work/xlsx/..._Satellite_Data.csv` | satellite state |
| Godfrey V16.1 key points (BFO component columns 116–140: compensation Doppler, uplink Doppler, Perth downlink Doppler, EAFC, eclipse, CU, offset, predicted/measured BFO) | sheet *Key Points* → `work/xlsx/..._Key_Points.csv` | validation |
| Arc KMZs (Inmarsat/ATSB arcs 1–7) | `data/All ARCs/*.kmz` → `work/kmz/*.csv` | arc validation |
| Perth GES position | V16.1 workbook (−31.80463889°, 115.8874444°, 150.9 ft) | ground station |

## 2. BTO model

Following Ashton et al. (2015) and DSTG (Davey et al. 2016, ch. 5):

$$\mathrm{BTO} = \frac{2}{c}\left(|\mathbf{S}-\mathbf{G}| + |\mathbf{S}-\mathbf{A}|\right) + b$$

The model uses WGS-84 geodetic→ECEF and the satellite state interpolated from the 1-s ephemeris. The bias *b* lumps together the nominal delay and the channel term. DSTG uses T_nom = 499,962 µs and T_channel = −4,283 µs; the sum is −495,679 µs.

| Calibration | n | bias (µs) | SD (µs) |
|---|---|---|---|
| R1200 bursts, aircraft at gate C1 (16:00–16:30 UTC) | 48 | **−495,679.9** | 29.6 |
| T-channel bursts at gate | — | −500,659 | — |
| R600 log-on bursts (16:00:13, 18:25:27, 00:19:29) | — | R1200 bias + 4,600 µs offset (ATSB) | — |

The log-on offset of 4,600 µs is ATSB's empirical value for the R600 log-on request. Using it, the 00:19:29 BTO (23,000 µs) becomes the 7th arc.

**Checks run**

- The modelled 7th arc against `data/All ARCs` FINAL arc: Δlon 0.01–0.16° over 20–41°S. The residual is consistent with a different altitude assumption in the KMZ.
- The modelled BTOs along Godfrey's V16.1 path (positions/altitudes from *Key Points*) against measured BTOs: residuals of **5–10 µs** at 19:41, 20:41, 21:41, 22:41, 00:11 and 00:19.

Reference arc positions at sea level (used in all chapters):

| 7th-arc lat | lon |
|---|---|
| 20°S | 104.48°E |
| 25°S | 101.84°E |
| 30°S | 98.13°E |
| 33°S | 95.18°E |
| 35°S | 92.77°E |
| 38°S | 88.18°E |
| 40°S | 84.08°E |
| 40.5°S | 82.84°E |
| 41°S | 81.48°E |

## 3. BFO model

$$\mathrm{BFO} = \Delta F_{up} + \delta f_{comp} + \Delta F_{down} + \delta f_{EAFC} + \delta f_{eclipse} + \delta f_{offset,CU}$$

Term by term:

- $\Delta F_{up} = -f_{up}\,\dot r_{AS}/c$ is the aircraft→satellite Doppler. The aircraft velocity includes vertical speed. $f_{up}$ = 1,646.6525 MHz for R-channel; the C-channel call uses 1,621.74 MHz.
- $\delta f_{comp}$ is the AES pre-compensation. It uses horizontal velocity only and assumes a motionless satellite at 0°N 64.5°E (DSTG ch. 5).
- $\Delta F_{down}$ is the satellite→Perth Doppler at 3,615.1525 MHz.
- EAFC and eclipse terms are proprietary to Inmarsat. They were interpolated in time from the values Godfrey tabulates in V16.1. EAFC values: +32.31 Hz at 16:00, +11.38 Hz at 18:28, −1.25 Hz at 19:41, −11.63 Hz at 20:41, −21.26 Hz at 21:41, −29.37 Hz at 22:41, −32.97 Hz at 23:14, −37.61 Hz at 00:11, −38.10 Hz at 00:19. Eclipse values: 0.04, 10.32, 3.3 and 0 Hz at 19:41, 20:41, 21:41 and 22:41.
- The offset is per channel unit: CU4 149.8317 Hz, CU6 (C-channel) 143.2372 Hz, CU10 (R600 log-on) 167.1418 Hz, CU11 150.52 Hz, CU8 154.6/171.07 Hz.

**Validation against V16.1** (inputs: Godfrey's own lat/lon/altitude/track/ground speed/rate of climb at each handshake):

| Time | this work (Hz) | Godfrey V16.1 (Hz) | measured (Hz) |
|---|---|---|---|
| 18:28:15 | 141.44 | 141.89 | 143 |
| 19:41:03 | 111.09 | 110.00 | 111 |
| 20:41:05 | 141.73 | 140.70 | 141 |
| 21:41:27 | 170.22 | 169.33 | 168 |
| 22:41:22 | 205.27 | 204.61 | 204 |
| 00:10:59 | 253.29 | 253.00 | 252 |

The 0.3–1.1 Hz difference most likely comes from the compensation term: the SDU uses a satellite radius 422 km above nominal and sets aircraft altitude to zero. It is far below the 4.3 Hz noise SD found from 20 earlier flights (DSTG Table 5.1), so it does not affect any conclusion here.

## 4. Things noticed while reproducing

1. **Per-channel-unit offsets and the 16:00:28 automatic calibration.** V16.1 needs offsets from 143.2 Hz to 171.1 Hz depending on the Perth channel unit that received the burst. The two CU8 values, 171.07 Hz and 154.05 Hz, are the same unit before and after a step:
   - 16:00:13–16:00:23: BFO 103–104 Hz;
   - from 16:00:27: T-channel 86–88 Hz;
   - 16:00:32: R1200 burst 85 Hz;
   - the aircraft was parked throughout (`work/xlsx/..._Data_Communication_Logs.csv`).

   The ATSB (quoted by V. Iannello, radiantphysics.com, 29 Jul 2019) identified this as one of three automatic SDU calibration events in 9M-MRO's 4–8 March logs: 04/03 11:43:32 (−15 Hz), 06/03 00:35:25 (+16 Hz) and **07/03 16:00:28 (−17 Hz)**. Actual adjustments are ±16 Hz. The calibration runs after log-on, only if ≥ 1 h has elapsed since power-on and ≥ 26 h of on-time since the last adjustment. The 18:25 log-on came 2.4 h after the previous adjustment, so **no calibration step could occur after the in-flight power cycle**. The step also explains most of the MH371 → MH370 bias difference (point 3).
2. **DSTG did not assume the BFO bias was fixed.** DSTG ch. 5 gave the bias a prior σ of **25 Hz** around the tarmac value and marginalised over it with a Rao-Blackwellised filter. It also inflated the noise from 4.3 to 7 Hz. DSTG's 38°S result therefore did not rely on the absolute BFO level. Its southern preference came mainly from (a) its dynamics prior (few manoeuvres after the turn) and (b) the C-channel BFO at 18:40, which DSTG read as a level, southward track.

   Whether the bias shifted after 18:25 was also argued at length on radiantphysics.com in 2019. One IG analyst allowed a post-18:24 shift and inferred "at most 3–4 Hz" from best-fitting southern routes, which is circular. Another estimated retrace at ~1 ppb. Iannello noted a ≈ −4 Hz retrace on the ground before MH370.

   So the *question* is prior art. What this report adds is the quantified offset → latitude relation in [chapter 3](03-flight-path-families-and-bfo.md), and the observation that no measurement exists to settle it.
3. **Mean BFO residual between flights.** DSTG reports the tarmac-calibrated in-flight mean error was "close to zero in all cases" over 20 flights. Kent's MH371 analysis (`data/Steve Kent MH371 BTO BFO Calculation.pdf`) gives 170–175 Hz for the previous flight against 149.5 Hz for MH370. The −17 Hz calibration at 16:00:28 accounts for most of that difference. Iannello (2019) attributes a further ≈ −4 Hz to oscillator "retrace" after power-up. So the bias moves by ±16 Hz in discrete ground calibrations and by a few Hz through retrace. Retrace after a ~1 h in-flight power-off with possible cold soak has **never been measured** for this SDU type. airlandseaman (2019) estimates ~1 ppb ≈ 1.6 Hz; this is the quantity test T1 measures.

## 5. Reproducibility

```
cd work
python3 -c "import mh370lib as L; print(L.BTO_BIAS_R1200)"
python3 a_paths.py        # path family scan (chapter 3), ~2 min
```

`mh370lib.py` functions: `bto_model`, `bfo_model`, `arc_lon`, `sat_state`, `inmarsat_log`, `gc_*`, `vincenty_inverse`.

## Sources

- `data/MH370 Flight Path Model V16.1.xlsx` (Godfrey; Inmarsat log, ephemeris, BFO components); `data/articles/MH370 Flight Path Model version 16.pdf`
- `data/All ARCs/` (arc KMZs, ReadMe)
- `data/Steve Kent MH371 BTO BFO Calculation.pdf`; `data/MH16 Kuala Lumpur to Amsterdam 7th March 2014 BFO Analysis.pdf`
- Ashton C. et al. (2015), *The Search for MH370*, J. Navigation 68(1) — https://doi.org/10.1017/S037346331400068X
- Davey S. et al. (2016), *Bayesian Methods in the Search for MH370*, ch. 5 — https://link.springer.com/chapter/10.1007/978-981-10-0379-0_5
- Holland I. (2017), *MH370 BFO analysis and implications on descent rate*, arXiv:1702.02432 — https://arxiv.org/abs/1702.02432
- Iannello V. et al., comment thread on *A Comprehensive Survey of Possible MH370 Paths* (30 Jun 2019), incl. the ATSB statement on automatic SDU calibration (29 Jul 2019) — https://mh370.radiantphysics.com/2019/06/30/a-comprehensive-survey-of-possible-mh370-paths/
