# 12 — The proposal: "test first, then search"

The remaining corridors depend on three untested assumptions. Three cheap tests can settle those assumptions before the next ship sails.

> **Summary**
> - After ~240,000 km² of null seabed search (ATSB/GA ~120,000, OI 2018 ~112,000, OI 2025–26 ~7,600 km²), the probability that is left (chapters 4 and 11) sits in **three corridors that exclude each other**:
>   - **C1** north end, **24.0–26.5°S** (≈ 17,700 km² at ±15 NM). It is favoured if the post-18:25 BFO bias shifted and/or open-search-map-type drift is right.
>   - **C2** SW terminus, **39.45–40.8°S** (≈ 17,500 km²). It is favoured if the BFO level is trusted absolutely and drift is discounted. It contains LANL 2014 and the HA01 E1 locus.
>   - **C3** **20.2–21.6°S** (≈ 9,400 km²). It is favoured only if a linear post-reboot BFO drift is allowed with no drift-model constraint.
>
>   (The OI 2025–26 off-arc zone at 33–36°S is being searched now and is not ranked here.)
> - Each corridor rests on **a different physical assumption that nobody has tested directly**. A seabed campaign costs ~US$70 M ("no find, no fee" contract scale) and a season. **Each assumption can be tested for < 1 % of that, within months, using data and objects that already exist.**
> - The new method is to run three discriminating tests (T1–T3), then send the ship to the corridor that survives. Each test's *idea* has precedent:
>   - bias shifts were debated by the Independent Group in 2019;
>   - analysing the largest barnacles was proposed by Herbert/Al-Qattan in 2023;
>   - calibration blasts were proposed by Kadri and Duncan in 2024.
>
>   What is new here, as far as this work can establish:
>   1. the **offset → latitude transfer function**, which turns a measured SDU property directly into corridor weights ([chapter 3](03-flight-path-families-and-bfo.md));
>   2. the **joint test design**, which assigns each test to the specific corridor pair it separates, with numerical decision thresholds;
>   3. three additions to the tests themselves: the **same-night source-of-opportunity calibration** (iceberg event A) and the multi-network shadow map for T3; the **clumped-isotope and sealed-cavity assays** for T2; and the use of **ATSB's calibration rules** to remove the step mechanism from T1.
>
>   Prior art is mapped in [chapter 13](13-novelty-and-prior-art.md).

```mermaid
flowchart TD
  A[Residual probability after all searches<br/>C1 24.0-26.5S / C2 39.45-40.8S / C3 20.2-21.6S] --> T1
  T1{T1: SDU oscillator after in-flight power cycle<br/>sustained bias shift >= 8 Hz plausible?}
  T1 -- yes --> N1[Northern families viable<br/>C1 up, C3 up if drift too]
  T1 -- no, <= 3 Hz --> S1[Mean-BFO constraint valid<br/>C2 up, C1 rests on drift only]
  N1 --> T2
  S1 --> T2
  T2{T2: debris biogeochemistry<br/>initial growth temperature}
  T2 -- ">= 24 C" --> C1[Search C1 north end]
  T2 -- "18-22 C" --> MID[Central band: re-examine<br/>off-arc glide gaps 30-36S]
  T2 -- "<= 16 C or late first settlement" --> C2[Search C2 SW terminus]
  C1 --> T3
  C2 --> T3
  T3{T3: calibrated acoustic detectability<br/>would HA01 have heard an impact here?}
  T3 -- "yes, and nothing heard" --> W[Low-energy entry: widen the swath<br/>to the glide range]
  T3 -- no --> NW[Spiral-dive width +/-15-25 NM]
```

## T1 — SDU oscillator behaviour after an in-flight power cycle (decisive between C1/C3 and C2)

**Why it matters.** Every BTO-consistent path family from 150° to 195° fits the BTOs equally well (11–16 µs). The BFO picks a latitude only once you assume what the SDU oscillator did after the 18:25 power cycle ([chapter 3](03-flight-path-families-and-bfo.md)).

**Prior expectation.** The ±16 Hz automatic AES calibration cannot run within 26 h of the previous one (16:00:28), so no step was possible after 18:25. The expected retrace after ~1 h off is ≈ 1.6–4 Hz. **The most likely T1 outcome therefore confirms the mean-BFO constraint**, which removes satellite support from C1/C3 and makes C2 the satellite-preferred unsearched corridor. That is still worth paying for: the north end's support would then rest on drift alone, which T2 tests independently.

The wind-free scan gives the **constant bias offset each 7th-arc latitude needs**. That is a transfer function from a measurable SDU property to a latitude:

| 7th-arc latitude | Initial track at 19:41 | Required constant BFO offset (Hz) | Residual BFO SD after offset (Hz) | Linear drift still needed (Hz/h) |
|---|---|---|---|---|
| 20.9°S | 160° | −11.9 | 4.8 | −2.8 |
| 24.5°S | 165° | −10.6 | 2.8 | −1.4 |
| 26.2°S | 167.5° | −9.8 | 2.1 | −0.7 |
| 27.9°S | 170° | −9.0 | 1.8 | 0.0 |
| 29.6°S | 172.5° | −8.2 | 2.0 | +0.6 |
| 31.2°S | 175° | −7.2 | 2.6 | +1.2 |
| 34.3°S | 180° | −5.2 | 4.1 | +2.2 |
| 37.0°S | 185° | −3.0 | 5.4 | +3.1 |
| 39.3°S | 190° | −0.6 | 6.6 | +3.8 |
| 40.3°S | 192.5° | +1.1 | 6.7 | +3.8 |

(`work/path_scan.json`. Winds move the shape optimum about 5° to the south, i.e. a smaller offset is needed per latitude; the *ordering* is robust.)

**Test design.**

1. **Archive audit (Inmarsat, data already held).**
   - Pull every Classic Aero log-on by an aircraft whose SDU had been unpowered for 20–90 min (≥ 3 failed log-on interrogations, then an AES-initiated log-on, the criterion DSTG used). Do this for the same SDU family as 9M-MRO's (Honeywell/Thales MCS-6000) since 2014.
   - Since 2019, space-based ADS-B gives true positions and velocities everywhere. For each event, compute the BFO residual with the DSTG model at t + 3 min, + 30 min, + 1 h, + 3 h and + 6 h, relative to the pre-outage settled bias.
   - Holland (2017) analysed seven 9M-MRO log-ons, but only for the first minutes after power-up. The hour-scale "retrace" after a mid-flight power cycle, the quantity that decides C1 against C2, has never been published.
2. **Bench and aircraft test.**
   - Power an MCS-6000-class SDU off for 20–80 min with the equipment bay cold-soaked to cruise-like temperatures, then on.
   - Log the transmit frequency against a GPS-disciplined reference for 6 h. Repeat across outage lengths and units.
   - Record the 9M-MRO-specific features: the 17 Hz step about 30 s after the gate log-on, and the 273 → 176 → 144 Hz sequence at 18:25–18:28 ([chapter 2](02-satellite-model-reproduction.md)).
3. **Decision rule.**
   - Estimate the distribution *p*(Δbias at 1–6 h) and push it through the table above to get a likelihood for each corridor.
   - If sustained shifts of ≥ 8 Hz occur in more than ~10 % of events, C1 (and C3 if hour-scale drift also appears) becomes the satellite-preferred remnant.
   - If |Δbias| ≤ 3 Hz in essentially all events, the mean-BFO constraint stands. C1 then rests on drift alone and C2 rises.
4. **Built-in check.**
   - The 18:28:15 BFO (143 Hz) matches the radar track continued NW to about 1 Hz. If T1 shows that bias shifts usually appear within 3 min, that match argues *against* a later shift.
   - If T1 shows shifts accumulating over 10–60 min (thermal retrace after a cold soak), the 18:28 match is uninformative and the northern families stay viable.
   - Either way, the outcome is decided by data, not by assumption.

**Cost and time.** Archive query plus analysis: weeks, ~US$10–50 k. Bench test: a used SDU and a frequency lab, ~US$50–100 k. No ship time.

## T2 — Debris biogeochemical fingerprint (independent of satellites and drift models)

**Why it matters.** The drift models disagree (north 23–27°S against CSIRO 35.6°S, [chapter 5](05-debris-drift-and-biology.md)). March 2014 sea surface temperature on the arc spans 13 °C:

| Arc point | 8 Mar 2014 | Mean 8 Mar – 7 Apr 2014 |
|---|---|---|
| 20°S | 27.3 °C | 27.1 °C |
| 25°S | 24.1 °C | 24.0 °C |
| 30°S | 21.7 °C | 21.3 °C |
| 35°S | 18.3 °C | 19.0 °C |
| 40°S | 15.5 °C | 15.2 °C |

(OISST v2.1, from chapter 5.) The *first weeks* of growth or settlement therefore carry a latitude signal much larger than the 2–3 °C calibration disputes.

**Assays, in order of cost.**

1. **The largest flaperon barnacles** (≈ 36–39 mm), held under French judicial control and never analysed. Run growth-resolved δ¹⁸O and **clumped isotopes (Δ47)** on the earliest increments. Δ47 removes the seawater-δ¹⁸O/salinity ambiguity behind the earlier disputes. Herbert/Al-Qattan (2023) proposed analysing the largest barnacles; the Δ47 variant was not found in the literature reviewed [INFERENCE].
2. **Settlement timing.** South of ~36–38°S, March water is below the ~18–19 °C *Lepas* settlement threshold. A southern start predicts the oldest shell post-dates the crash by weeks. A 24–33°S start allows settlement within days. Growth-band counting plus the find date gives the settlement date.
3. **Sealed-cavity contents** of honeycomb panels (flap and flaperon pieces held by ATSB/Malaysia/France): trapped water, sediment, micro-plankton (coccolithophores, foraminifera, diatoms) and eDNA. Assemblages are strongly latitude-zoned (subtropical gyre against subantarctic-front taxa). Not found as a proposal in the sources reviewed [INFERENCE: new].

**Decision rule.** Initial growth temperature ≥ 24 °C → C1. 18–22 °C → central band (off-arc glide gaps). ≤ 16 °C, or first settlement weeks after the crash → C2.

**Cost.** ~US$5–20 k for laboratory work. The barrier is legal access (French judiciary, Malaysia), not money.

## T3 — Calibrated acoustic detectability (fixes the swath width; extends Kadri & Duncan 2024)

**Why it matters.**

- HA01 has a clear bathymetric path to every arc point from 20.5 to 41.5°S except 31.5–32°S ([chapter 6](06-hydroacoustics.md)).
- No candidate other than chance-level ones exists.
- Either the impact was quieter than the HA01 detection threshold, or the entry was low-energy. A ditching implies a glide and therefore a wider search box.
- Without calibration nobody can say which. The island seismometers are demonstrably deaf ([chapter 7](07-seismic-calibration.md)), so they cannot help.
- Prior art: Kadri (Cardiff) and Duncan (Curtin) publicly recommended calibration explosions or airgun shots along the 7th arc in 2024. This was modelled on the ARA San Juan grenade calibration. Duncan stressed that near-surface sources couple poorly into the sound channel over deep water (> ~3,000 m), and that detectability depends on source depth, latitude and seafloor slope. The additions below are a no-ship first step (source of opportunity), a specific site list tied to C1/C2, and the OHASISBIO receivers.

**Test design.**

1. **Source of opportunity.** Use HA01 and OHASISBIO raw data (CTBTO vDEC research access; Royer's archive) to measure received levels at HA01 of the same-night iceberg event A (57.3°S 88.97°E, 00:16:29) and of Royer's event B. Combine them with transmission-loss modelling to get the HA01 detection threshold along each corridor's path, from the actual noise on 8 March 2014.
2. **Calibration shots.** A vessel transiting to the search area (e.g. the Armada fleet, operating since Dec 2026) deploys calibrated sources at three points:
   - C1 (25.5°S 101.4°E);
   - the E1 locus inside C2 (40.42°S 83.11°E);
   - a control at 37°S 89.9°E.

   Sources: SUS charges, or a dropped mass of known kinetic energy. HA01 records them.
3. **Decision rule.**
   - If a 10⁹–10¹⁰ J surface source at C1 or C2 is clearly detectable at HA01 and nothing was recorded on 8 March, a high-energy spiral impact in that corridor is disfavoured. Search it with a **glide-width swath** (±40–60 NM) rather than ±15 NM, or move on.
   - If it is not detectable, the acoustic null carries no weight and the ±15–25 NM spiral-dive swath stands.
   - The E1 shot also directly tests the weak E1 candidate: does a source there reproduce E1's bearing and timing at HA01?

**Cost.** Days of ship time on a vessel already deployed. CTBTO collaboration.

## Search boxes (to be activated by the test outcomes)

| Corridor | 7th-arc span | ±15 NM box corners (lon, lat) | Area ±15 NM / ±25 NM | Currently searched |
|---|---|---|---|---|
| **C1** north end | 24.0–26.5°S | (100.620, −26.369), (102.199, −23.882), (102.682, −24.117), (101.095, −26.631) | 17,719 / 29,532 km² | none documented (OI 2018 AIS tracks at 24.9–26.3°S, no published coverage) |
| **C2** SW terminus | 39.45–40.8°S | (81.900, −40.575), (85.163, −39.235), (85.494, −39.665), (82.186, −41.025) | 17,540 / 29,234 km² | none |
| **C3** | 20.2–21.6°S | (103.486, −21.495), (104.147, −20.102), (104.637, −20.297), (103.974, −21.704) | 9,414 / 15,689 km² | none (2014 Bluefin-21 ~860 km² at the Ocean Shield pings only) |

Priorities within boxes:

- C1: the stretch 25.0–26.3°S first. That is where synthesis scenarios S1/S3/S6/S8/S9 peak, where BitW LNAV-LRC-FL350 165–167.5° ends (24.5–26.2°S), and where open-search-map's north-end suggestion sits (26.2°S 101.1°E). The 2014 Haixun 01 "ping" position (25.975°S 101.461°E, ~12 NM east of the arc) also falls inside this stretch.
  - The Haixun detection carries **no evidential weight**. It was made with a hand-held hydrophone from a boat over ~4.5 km of water, beyond the range of a 37.5 kHz beacon.
  - Its seabed was never sonar-searched, though, so a C1 survey covers it at no extra cost.
- C2: the E1 admissible region (40.18–40.66°S, offsets −3 to +25 NM) and the LANL point (40.4°S 83.0°E) first.

## What would prove this proposal wrong

- **T1 shows bias shifts of ≥ 8 Hz are common, yet T2 gives ≤ 16 °C.** The satellite and biology lines then contradict each other. The cause would be a wrong BFO model term (e.g. the eclipse correction) or a wrong biology assumption. Re-examine before searching.
- **All three tests point to the central band (30–36°S).** Then the aircraft is most likely in an *off-arc* gap or a steep-terrain detection gap of already-searched areas. The right next step is a POD re-audit of the 2014–18 data (open-search-map's 9 unexplained contacts) and the off-arc glide zones, not a new corridor. OI's current 2025–27 zone is a version of this.
- The method's value does not depend on which way the tests come out. It converts US$70 M decisions from assumption-driven to evidence-driven.

## Sources

[Chapters 2–11](../README.md#contents) and their sources; specifically `work/path_scan.json` (T1 table), `findings/05-debris-drift-and-biology.md` (SST table, barnacle custody), `work/shadow_arc.json` and Royer 2016 (T3), and `work/synthesis.json` (corridor ranking).
