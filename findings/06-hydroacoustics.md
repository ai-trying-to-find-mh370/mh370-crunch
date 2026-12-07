# 06 — Hydroacoustics: geometry, physical gating of every published candidate, and network shadow map

> **Key points**
> - Every published HA01 (CTBTO Cape Leeuwin) candidate event was put through **one physical gate**: arrival time, back-azimuth ± σ, sound speed 1.476–1.490 km/s, an impact window derived from the final BFOs, and within ±25 NM of the 7th arc. **Only 3 of 14 pass the core gate.** Two of those map to 30.8–32.3°S, which is searched (79–100 %). The third is **LANL "E1" (00:51:58, 246.9°)**, which maps to **40.18–40.66°S on the arc, 0 % searched**.
> - E1 is **weak**: Ed Anderson's re-processing found no 248° energy, and Royer (2016) attributes the 00:52 arrival to an iceberg event (57.3°S 88.97°E, 00:16:29). A random arrival passes the core gate with ≈ 6–7 % probability per event. Open-search-map had rejected E1 as "too early" from its central bearing only; with the ±1° bearing uncertainty it is admissible.
> - All 10 Kadri (2024) events fail the gate, including the "Δt = 0" event at 268.24°, whose implied impact time (00:18:14–00:18:34) precedes the 00:19:29 log-on.
> - **New network shadow map** (`work/a_shadow.py`): with ETOPO1 and a SOFAR-blockage proxy, **HA01 has an unobstructed bathymetric path from every arc point 20.5–41.5°S except ~31.5–32.0°S** (Broken Ridge). The OHASISBIO sites (Royer 2016) add up to 5 more paths. Bathymetry therefore cannot explain the acoustic null except at 31.5–32°S. The null is consistent with either **a low-energy entry** (ditching or a near-intact entry) or **poor coupling of a surface impact into the sound channel over deep water**. Duncan (Curtin, 2024) argues the latter: steep downward radiation means detection needs water shallower than ~3,000 m sloping toward the receiver. Only calibration can separate the two ([chapter 12](12-new-method-and-lead.md), T3).

## 1. Data

| Item | Source |
|---|---|
| HA01 hydrophone triad (Cape Leeuwin), W-triad centroid ≈ (−34.8906, 114.1426) | `data/Hydrophone Data and MH370 Published.pdf`, `... Update 7th August 2016.pdf` (Curtin/Duncan figures), LANL reports |
| LANL event list and bearings (E1 at 00:51:58, 246.9° ± 1°; clusters) | `data/LANL Richard Stead Seismic and hydroacoustic analysis ... LA-UR-14-24972.pdf`; `data/LANL The Mathematical Search for MH370 LA-UR-14-25015.pdf`; `data/LANL Fenimore Kunkle Stead How Common are Noise Sources on the Crash Arc ... LA-UR-14-28179.pdf` |
| Anderson Group A bearings (280.69°, 267.2°) | IAI Episode 6 script (`data/Script-IAI-Episode-6-...Underwater-Acoustics.pdf`) and the Hydrophone PDFs |
| Kadri (2024) 10 events | Kadri U., *Scientific Reports* 14 (2024), as summarised in `data/` and open-search-map notes |
| OHASISBIO network (6 sites, events A–D) | Royer J.-Y. (2016, released July 2026), *Analysis of hydroacoustic records of OHASISBIO network ...* LDO-201608 → `work/royer2016.txt` |
| Bathymetry | ETOPO1 3′ (`work/etopo_3min.npz`) |

HA01 records were not available. IMS waveform data are restricted; the FDSN request returned 204. Everything here uses published arrival times and bearings.

## 2. Geometry from HA01 to the 7th arc

| Arc lat | lon | Distance (km) | Back-azimuth (°) | Min depth along path (m) |
|---|---|---|---|---|
| −41.0 | 81.48 | 2,931 | 246.8 | 2,408 |
| −40.0 | 84.08 | 2,706 | 249.0 | 2,951 |
| −38.0 | 88.18 | 2,345 | 253.9 | 2,949 |
| −36.0 | 91.40 | 2,064 | 260.0 | 3,535 |
| −34.0 | 94.03 | 1,848 | 267.3 | 2,631 |
| −32.5 | 95.72 | 1,726 | 273.6 | 1,802 |
| **−32.0** | 96.24 | 1,693 | 275.9 | **594** |
| **−31.5** | 96.74 | 1,663 | 278.2 | **1,294** |
| −31.0 | 97.22 | 1,638 | 280.5 | 1,622 |
| −30.0 | 98.13 | 1,598 | 285.4 | 1,753 |
| −28.0 | 99.77 | 1,563 | 295.3 | 2,194 |
| −26.0 | 101.20 | 1,584 | 305.0 | 2,662 |
| −24.0 | 102.44 | 1,655 | 313.7 | 2,601 |
| −22.0 | 103.53 | 1,764 | 321.3 | 2,419 |
| −20.0 | 104.48 | 1,904 | 327.6 | 2,261 |

(`work/acoustic_arc_geometry.json`, 0.1° spacing.) The travel time is 17.6–36.0 min, so an impact at ~00:20:30 arrives at HA01 between ~00:38 and ~00:57.

## 3. Impact window

- Last BFOs: 00:19:29 (182 Hz) and 00:19:37 (−2 Hz). Holland (2017) converts them to descent rates of 2,900–6,800 fpm and 13,800–17,600 fpm, i.e. an accelerating descent ([chapter 9](09-end-of-flight-dynamics.md)).
- **Core window 00:20:15–00:21:10**: continued acceleration to impact, no in-flight-entertainment log-on at 00:21.
- **Extended window 00:19:50–00:22:05**: any descent profile consistent with the final BFOs, including a partial recovery.
- A pilot-controlled glide (up to ~10–20 min) would place impact after 00:30. That is not compatible with any HA01 candidate gated here, and it is acknowledged as untestable acoustically with the published events.

## 4. Gating every published candidate

Method (`work/a_acoustic_gate.py`): build a grid of points within ±25 NM of the 7th arc (0.02° × 2 NM). For each candidate keep the points whose HA01 azimuth lies within ±1σ (or ±1.5σ) of the reported bearing and whose implied impact time t_a − d/c falls in the window for some c in [1.476, 1.490] km/s. Then report the latitude span of the admissible points and the fraction lying inside seabed coverage.

| Candidate | Arrival | Bearing ± σ | Core-gate arc lat span | Searched fraction |
|---|---|---|---|---|
| **LANL E1** (Stead 2014) | 00:51:58 | 246.9 ± 1° | **40.18–40.66°S** (offsets −3 … +25 NM) | **0 %** |
| LANL cluster 3 / Godfrey Group A | 00:39:39 | 275.5° | 31.78–32.30°S | 100 % (OI 2018) |
| Anderson Group A | 00:39:40 | 280.69° | 30.84–31.22°S | 79 % |
| Anderson Group A | 00:39:44.5 | 267.2° | fails core; ext. gate 33.64–33.66°S | — |
| Kadri 00:39:02 ("Δt = 0") | 00:39:02 | 268.24° | fails (implied impact 00:18:14–00:18:34) | — |
| Kadri 00:38:29 | 00:38:29 | 261.24° | fails | — |
| Kadri 00:39:53 | 00:39:53 | 256.77° | fails | — |
| Kadri 00:40:34 | 00:40:34 | 303.28° | fails (needs impact ~3 min later; maps 26.3–26.4°S) | — |
| Kadri 00:42:02 | 00:42:02 | 253.66° | fails | — |
| Kadri 00:48:55 | 00:48:55 | 291.13° | fails | — |
| Kadri 00:49:58 | 00:49:58 | 260.41° | fails | — |
| Kadri 00:52:50 | 00:52:50 | 274.84° | fails | — |
| Kadri 00:53:31 | 00:53:31 | 257.58° | fails | — |
| Kadri 00:54:30 | 00:54:30 | 306.18° | fails | — |

![Acoustic gate](figures/acoustic_gate.png)

**False-alarm rate.** The admissible region in (arrival time, bearing) space covers ≈ 6–7 % of the 00:35–01:00 × 240–330° box searched by the published studies (core gate, ±1σ). With 14 published events, 0.8–1.0 chance passes are expected. Three passes is not significant evidence of an impact signal. The LANL "how common are noise sources" study (LA-UR-14-28179) reached a similar conclusion for its own catalogue.

**E1 in detail.**

- *For*: it passes the gate at both 1σ and 1.5σ. Its admissible region lies entirely in never-searched seabed (40.18–40.66°S, 82.6–83.9°E) and contains LANL's 2014 mathematical estimate (40.4°S 83.0°E). It is also consistent with the level-BFO 190–192.5° families ([chapter 3](03-flight-path-families-and-bfo.md)).
- *Against*:
  1. Royer (2016) found that the S1 signal at 00:52 on HA01 is dominated by iceberg event A (57.3°S 88.97°E, origin 00:16:29), with only a tentative WSW component.
  2. Ed Anderson's independent processing found no coherent 248° energy.
  3. OHASISBIO SWAMS (42.96°S 74.58°E) is ~650–700 km from the E1 locus with an unobstructed path ([§6](#6-network-shadow-map-new)) and recorded no matching event. SWAMS sensitivity at that range is not documented.
- **Verdict:** a low-weight lead, kept only because it costs nothing to test with the calibration shot described in [chapter 12](12-new-method-and-lead.md) (T3).

## 5. OHASISBIO (Royer 2016)

| Event | Location | Time (UTC 8 Mar) | Royer's assessment |
|---|---|---|---|
| A | 57.3°S 88.97°E | 00:16:29 | ice event; largest signal in record |
| B | 35.224°S 99.922°E (alt. 35.14°S 101.42°E) | 00:21:30.6 (alt. 00:20) | 7 hydrophones; "too far from arc" (~440–580 km east) |
| C1/C2 | Curtin event region | — | Curtin's event, not near the arc |
| D1/D2 | 25.4°S / 27.9°S, 93.5°E | ~01:05 | seismic/volcanic, 600–800 km west of arc, too late |
| — | — | — | **no event near the 7th arc** in any record |

NEAMS (31.57°S 83.19°E, the closest site) was lost. Records west of 90°E were masked by an airgun survey in the Bay of Bengal.

Event B coincides in time with the impact window (00:21:30). It lies 440–580 km east of the arc at 35°S, which BTO excludes for any aircraft position at 00:19:29 (the 00:19:29 BTO fixes the 7th arc to ±10 km). The aircraft cannot cover ~500 km in ~2 min. Rejected.

## 6. Network shadow map (new)

Method:

- Grid source points every 0.25° over 20–42°S, 80–106°E.
- Draw great-circle paths to each receiver that was recording: HA01; OHASISBIO SSEIR, SWAMS, NCRO, WKER, MAD. NEAMS (lost) was computed for reference.
- Count a path as **obstructed** when ≥ 20 km of it is shallower than 1,500 m (SOFAR-axis proxy at mid-latitudes), excluding the first 10 km and the last 80 km.
- Paths west of 60°E are outside the ETOPO subset and were treated as deep (conservative).

Along the 7th arc (km of path shallower than 1,500 m):

| Arc lat | HA01 | SSEIR | SWAMS | NCRO | WKER | MAD | NEAMS (lost) | Open operating receivers (of 6) |
|---|---|---|---|---|---|---|---|---|
| −41.0 | 0 | 40 | 0 | 0 | 0 | 20 | 20 | 4 |
| −40.0 | 0 | 5 | 0 | 0 | 0 | 40 | 5 | 5 |
| −38.0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 6 |
| −35.0 | 0 | 0 | 0 | 30 | 0 | 0 | 0 | 5 |
| −33.0 | 0 | 0 | 0 | 80 | 0 | 5 | 0 | 5 |
| **−32.0** | **75** | 0 | 0 | 45 | 0 | 0 | 20 | 4 |
| −31.0 | 0 | 60 | 5 | 65 | 5 | 190 | 70 | 3 |
| −30.0 | 0 | 120 | 40 | 85 | 45 | 70 | 155 | 1 |
| −28.0 | 0 | 140 | 65 | 140 | 60 | 65 | 75 | 1 |
| −26.0 | 0 | 30 | 80 | 30 | 60 | 5 | 30 | 2 |
| −24.0 | 0 | 40 | 105 | 25 | 85 | 0 | 20 | 2 |
| −22.0 | 0 | 0 | 65 | 110 | 30 | 0 | 10 | 3 |

(`work/shadow_arc.json`; full grid `work/shadow_map.npz`.)

![Shadow map](figures/acoustic_shadow.png)

Findings:

1. **HA01 sees the whole arc except 31.5–32.0°S.** Off-arc HA01 shadows only reach the arc at 31–32.5°S (blocked cells at 95.75–97.75°E). No off-arc shadow exists near the arc at 24–27°S or at 38–41°S.
2. North of ~31°S the OHASISBIO sites are mostly blocked (Broken Ridge, Ninety East Ridge), so for northern impacts **HA01 is the only witness**. South of 33°S, 4–6 receivers have open paths.
3. Combined with Kadri's (2024) argument that HA01 should detect an aircraft impact at these ranges, and with Royer's finding of no event near the arc, the null result would favour a **low-acoustic-energy entry** (ditching or a near-intact low-angle entry). That would lean towards the "controlled end" scenarios, whose debris and search-width consequences are in [chapter 9](09-end-of-flight-dynamics.md). Duncan (2024) argues the opposite: most surface-impact energy radiates steeply downward and enters the sound channel only where water is shallower than ~3,000 m and the seafloor slopes toward the receiver.

   On the arc (ETOPO1) the water is 3,400–5,900 m deep almost everywhere. The exceptions are Broken Ridge at 29–32°S (0.8–3.0 km), patches near 22–23°S, and the **SW terminus at 40.5–41°S (2.5–3.0 km)**. By Duncan's criterion, an unheard impact in the deep north end (C1, 4.0–5.4 km) is unremarkable, while the null carries more weight at the SW terminus and on Broken Ridge.

   The shadow map handles bathymetric *blockage* only, not source *coupling*. That missing calibration is what test T3 in [chapter 12](12-new-method-and-lead.md) supplies; Kadri and Duncan proposed calibration shots in 2024.

Limits: the 1,500 m / 20 km proxy is crude. Open-search-map ran a ray model with seabed contact for HA01 only (best heard 22.5–26°S and 34–38°S, 0 to −8 dB). Its HA01 conclusions agree with §6.1 in the shadow location. It did not combine HA01 with the OHASISBIO sites.

## Sources

- `data/Hydrophone Data and MH370 Published.pdf`; `data/Hydrophone Data and MH370 Update 7th August 2016.pdf`; `data/LANL ... LA-UR-14-24972.pdf`; `data/LANL ... LA-UR-14-25015.pdf`; `data/LANL ... LA-UR-14-28179.pdf`; `data/Script-IAI-Episode-6-MAS370-9M-MRO-Underwater-Acoustics.pdf`
- Royer J.-Y. (2016) OHASISBIO report LDO-201608 (released 2026) → `work/royer2016.pdf`
- Kadri U. et al. (2024) *Underwater acoustic analysis reveals unique pressure signals associated with aircraft crashes in the sea: revisiting MH370*, *Scientific Reports* 14 — https://www.nature.com/articles/s41598-024-60529-1
- Gartland A. (2024) *MH370: experimental ocean blasts could bring investigators closer to the truth* (interviews with U. Kadri and A. Duncan: calibration-shot proposal, deep-water coupling caveat) — https://changingtimes.media/2024/06/22/mh370-experimental-ocean-blasts-could-bring-investigators-closer-to-the-truth/
- Holland (2017) arXiv:1702.02432
- open-search-map hydro notes (`work/osm/*.md`, `work/osm/j_hydro-visibility.json`)
- Scripts: `work/a_acoustic.py`, `work/a_acoustic_gate.py`, `work/a_shadow.py`
