# I643: Standalone `o-` Labels as Start-Line Copying from `f57v` Ring 2 (`popisek_jako_radek`, Form b)

```toml
kod = "I643"
datum = "2026-12-21"
verdikt = "partly"
teorie = "popisek_jako_radek"
skript = "data/results/2026-12-21_label_start_line_form_b/label_start_line_form_b.py"
plan = "data/results/2026-12-21_label_start_line_form_b/plan.md"
vstup = "box.sources.pages (zl, it; kind='L' standalone labels & kind='P' interior prose / line starts / A23 signs, excl. f57v), box.sources.wheel.glyphs(2) (68 physical Ring-2 places)"
vystup = "form_b_text_results.tsv, form_b_ring2_geo_results.tsv, form_b_a23_results.tsv, form_b_unit_table.tsv, label_start_line_f57v.svg"
nuly = "200x PROSE_MATCHED (exact length+hand & same-page+length, Part 1 & Part 2); 200x RING2_PERM_ALL16 & 200x RING2_PERM_WRITTEN12 (Part 2); 200x A23 sign permutations (Part 3)"
kontrola = "Purely synthetic real-skeleton controls (zero real-label contamination): PLANT_TEXT_100/50 (Part 1), PLANT_GEO_100/50 (Part 2, 200/200 on R16/R12/PM), PLANT_A23_100/50 (Part 3, 198/200 & 197/200); 3/3 startup sanity checks passed 100%"
metriky = "JSD_LBL_PRS, DELTA_T_KT, DELTA_NEAR5 (Part 1); MEAN_FWD_DEG_LBL, MEAN_FWD_DEG_TYPE, DELTA_FWD_DEG (Part 2); cos_a23 (Part 3)"
prah = "PLANT_100 >= 196/200 on every primary null (evaluability gate); real >= 196/200 in both ZL and IT"
seed = 20261221
prepis = "ZL & IT (two transcriptions of the same sites: transcription independence, not independent replication)"
meze = "Tests Form (b) of popisek_jako_radek on standalone o- labels (len >= 2 canonical units, excl. f57v) and Ring-2 forward angular proximity from start line 308 deg (o, place 0); does not re-test Form (a) (I637, I638), multi-word labels, or non-o- label copying; Hand-4 same-hand prose o-word pool is small (documented separately from H12 and SAME_PAGE)"
poznamka = "The wheel-specific Form (b) claim (Ring-2 proximity to 308 deg) is refuted across 16/16 cells (o- labels sit FARTHER from 308 deg than matched o- prose by +1.2 to +6.5 deg, PM 0/200 on ALL & SAME_PAGE), and label-vs-A23 fails (cos -0.081/-0.110); verdikt='partly' (⚠) reflects that Part 1 JSD genuinely separates o- labels from matched o- prose across ZL & IT including SAME_PAGE and blind EVEN (197-200/200), driven chiefly by a ~half-rate drop in ol- (8.8-10.8% vs 19.9-22.7% on SAME_PAGE), not by proximity to 308 deg"
```

## 1. Question & Pre-registration

This experiment tests **Form (b)** of RemoteFox's `popisek_jako_radek` theory (26 Oct 2026: *"maybe the first letter is not a setting; maybe it is an artifact of how you copy from the wheel; the right thing is to ask what would produce `ok-` every time"*; registry Form b: `o` + another sign starts at the start line `308°`, place `0` of Ring 2 = `o`, and jumps to a nearby place of Ring 2 `ol od or ok ot` = places `1, 2, 3, 6, 10`), completing the two-form test after `I637`/`I638` (Form a) and replacing the uncalibrated `I210` pretest.

All metrics, nulls, and calibrated controls were pre-registered in `plan.md` (`@ 8aaf0af0`) before running any code on `EVEN` folios or `IT` (prior exploratory read on odd `ZL` folios only is disclosed in `plan.md`). Physical `f57v` Ring-2 geometry (`box.sources.wheel.glyphs(2)`) enters directly into Part 2.

Visual overview of all three parts: [`label_start_line_f57v.svg`](label_start_line_f57v.svg).

---

## 2. Pre-registered Verdict (By the Letter of `plan.md`)

**Overall verdict: `partly` (`⚠`) — the wheel-specific Form (b) mechanism (physical Ring-2 proximity to the `308°` start line) and the `A23` label comparison are cleanly refuted with `198–200/200` control power, while Part 1 establishes a genuine text-level difference (`JSD`) between `o-` labels and exact length+hand/page-matched `o-` prose that goes in the *opposite* direction from Ring-2 proximity:**

1. **Part 2 — Physical `f57v` Ring-2 proximity to start line `308°` (`FORM_B_RING2_GEO`): `✖` (cleanly refuted, `0/16` real cells pass; `PLANT_GEO_100 = 200/200` on every null).**
   - All `3/3` calibrated `PLANT_GEO_100` controls (`ALL`, `H12`, `SAME_PAGE`) pass **`200/200`** on `RING2_PERM_ALL16` (token & type), **`200/200`** on `RING2_PERM_WRITTEN12` (token & type), and **`200/200`** on `PROSE_MATCHED` (`PLANT_GEO_50`: `193–200/200` token).
   - Real `o-` labels (`84.3–98.4%` covered by `WRITTEN12`) sit squarely at the random median against `RING2_PERM_WRITTEN12` (`83–154/200` across all `16` `ZL`/`IT` cells) and `RING2_PERM_ALL16` (`124–175/200`), and sit **systematically FARTHER from `308°` than length+hand/page-matched `o-` prose in `16/16` cells** (`ALL FULL`: `ZL 36.15° vs 32.63°` [`+3.52°`, `PM 0/200`], `IT 35.77° vs 33.15°` [`+2.62°`, `PM 0/200`]; `SAME_PAGE FULL`: `ZL 34.00° vs 29.66°` [`+4.34°`, `PM 0/200`], `IT 33.58° vs 27.08°` [`+6.50°`, `PM 0/200`]; `H12 FULL`: `ZL +1.73°` `PM 24/200`, `IT +2.38°` `PM 7/200`).
2. **Part 3 — General label `u0 -> u1` vs. `A23` margin-sign `sign -> u0` (`LABEL_VS_A23`, `shared = d, k, s, t, y`): `✖` (cleanly refuted).**
   - `PLANT_A23_100` clears `198/200` (`cos = +1.0000`) and `PLANT_A23_50` clears `197/200` (`+0.9563`), whereas real `ZL` (`-0.0814`, `45/200`) and `IT` (`-0.1099`, `0/200`) are negative.
3. **Part 1 — Text distribution of 2nd unit after leading `o` (`FORM_B_TEXT`): `✔` on overall `JSD` (`SAME_PAGE`, `H12`, `H1`, `H4`, `ALL`, including blind `EVEN`), `✖` on blind `EVEN` `t/(k+t)` shift and `near5` (`{l, d, r, k, t}`) excess.**
   - **`JSD_LBL_PRS`** (`PLANT_100` `197–200/200` on all `8/8` strata): real `o-` labels beat `200× PROSE_MATCHED` in both `ZL` and `IT` on `SAME_PAGE FULL` (`200/200` both), **`SAME_PAGE EVEN` (`200/200` both)**, `H12 FULL` (`199/197`), `H1 FULL` (`198/198`), `H4 FULL` (`200/200`), `ALL FULL` (`200/200`), and `ALL EVEN` (`200/200`).
   - **What drives the `JSD` difference (measured directly on `SAME_PAGE`):** `o-` labels carry roughly **half as much `l`** (place `1`, `3.89°` — the closest sign to `o` on Ring 2!) as exact same-page length-matched `o-` prose (`ZL SAME_PAGE FULL`: `8.8% vs 22.0%` [`-13.2 pp`]; `ZL EVEN`: `9.9% vs 20.9%` [`-11.0 pp`]; `IT FULL`: `10.8% vs 22.7%` [`-11.9 pp`]; `IT EVEN`: `8.9% vs 19.9%` [`-11.1 pp`]), with compensating increases in `f`, `s`, and transcription-dependent `p`/`t`/`k`. This directly explains why `o-` labels are farther from `308°` than matched prose.
   - **Confirmatory blind `EVEN` test of the odd-folio `t/(k+t)` shift (`DELTA_T_KT`):** Fails on the untouched `EVEN` holdout (`H12 EVEN`: `ZL -0.095` [`19/200`, opposite sign], `IT +0.002` [`89/200`] vs `ODD +0.127/+0.161`; `SAME_PAGE EVEN`: `ZL -0.022` [`57/200`], `IT +0.070` [`187/200`]; `ALL EVEN`: `ZL -0.050` [`15/200`], `IT -0.012` [`70/200`]).
   - **Length-matched re-check of `I210`'s `{l, d, r, k, t}` share (`DELTA_NEAR5`):** On evaluable `SAME_PAGE FULL` (`PLANT_100 197/200`) and `ALL FULL` (`197/200`), `o-` labels do **not** exceed matched `o-` prose (`SAME_PAGE FULL`: `ZL -0.098` [`0/200`], `IT -0.022` [`24/200`]; `ALL FULL`: `ZL -0.025` [`12/200`], `IT +0.004` [`94/200`]).
   - **Comparison to line starts (`H12 FULL` descriptive JSD):** `o-` labels are far closer to interior `o-` prose (`JSD 0.052–0.060 b`) than to `o-` line starts (`0.159–0.163 b`) or line-start 1st units (`0.535–0.547 b`) — `o-` labels are not `o` + an ordinary line-initial word.

---

## 3. Startup Sanity Checks (100% Passed)

1. **Physical `f57v` Ring-2 geometry (`box.sources.wheel.glyphs(2)`):** Verified `68` places (`4` copies × `17` signs), all `4` copies of place `0` are `'o'`, first `'o'` at `309.3°` (`308° ± 2°`), and mean forward angles `fwd_deg(0 -> p)` strictly increasing from `3.89°` (`p=1`, `l`) to `83.75°` (`p=16`, `@172;`).
2. **Exact length & exclusion checks:** Zero `f57v` labels, zero `wi == 0` line starts in interior prose pools, `99.4%` exact canonical length match on `ZL H12` (`85–100%` across all strata).
3. **Metric exactness:** Batch evaluators matched independent naive scalar loops across `50` random draws with `max_diff = 1.421e-14`.

---

## 4. Detailed Results

### 4.1 Part 1 — Text Distribution of 2nd Unit After Leading `o` (`form_b_text_results.tsv`, `200× PROSE_MATCHED`)

| Stratum | Parity | Source | `n_lbl` | `JSD` (`wins`) | `t/(k+t)` lbl vs prs (`Δ`, `wins`) | `near5` lbl vs prs (`Δ`, `wins`) |
|---|---|---|---:|---:|---:|---:|
| `SAME_PAGE` | `FULL` | `PLANT_100` | 306 | `0.0178` (**200**) | `+0.151` (**200**) | `+0.036` (**197**) |
| `SAME_PAGE` | `FULL` | **`ZL` / `IT`** | 306 / 222 | `0.0507` (**200**) / `0.0505` (**200**) | `-0.043` (11) / `+0.134` (200) | `-0.098` (0) / `-0.022` (24) |
| `SAME_PAGE` | `EVEN` | `PLANT_100` | 131 | `0.0361` (**200**) | `+0.151` (**200**) | `-0.001` (82*) |
| `SAME_PAGE` | `EVEN` | **`ZL` / `IT`** | 131 / 124 | `0.0675` (**200**) / `0.0650` (**200**) | `-0.022` (57) / `+0.070` (187) | `-0.054` (0) / `-0.033` (11) |
| `H12` | `FULL` | `PLANT_100` | 178 | `0.0338` (**197**) | `+0.143` (**200**) | `+0.040` (188*) |
| `H12` | `FULL` | **`ZL` / `IT`** | 178 / 171 | `0.0411` (**199**) / `0.0373` (**197**) | `+0.012` (120) / `+0.069` (186) | `-0.005` (74) / `+0.004` (95) |
| `H12` | `EVEN` | **`ZL` / `IT`** | 91 / 85 | `0.0654` (**200**) / `0.0579` (195) | `-0.095` (19) / `+0.002` (89) | `+0.009` (115) / `+0.025` (145) |
| `H12` | `ODD` | `ZL` / `IT` (expl.) | 87 / 86 | `0.0502` (183) / `0.0525` (184) | `+0.127` (196) / `+0.161` (197) | `-0.026` (38) / `-0.021` (44) |
| `H1` | `FULL` | **`ZL` / `IT`** | 115 / 110 | `0.0578` (**198**) / `0.0559` (**198**) | `+0.057` (169) / `+0.111` (190) | `-0.050` (7) / `-0.045` (14) |
| `H2` | `FULL` | **`ZL` / `IT`** | 63 / 61 | `0.0660` (195) / `0.0602` (188) | `-0.067` (35) / `-0.004` (102) | `+0.077` (197*) / `+0.090` (199*) |
| `H4` | `FULL` | **`ZL` / `IT`** | 333 / 246 | `0.0506` (**200**) / `0.0423` (**200**) | `+0.099` (199) / `+0.115` (200) | `-0.036` (16) / `+0.004` (103) |
| `ALL` | `FULL` | **`ZL` / `IT`** | 511 / 417 | `0.0296` (**200**) / `0.0198` (**200**) | `+0.068` (197) / `+0.096` (200) | `-0.025` (12) / `+0.004` (94) |
| `ALL` | `EVEN` | **`ZL` / `IT`** | 280 / 263 | `0.0649` (**200**) / `0.0460` (**200**) | `-0.050` (15) / `-0.012` (70) | `-0.041` (8) / `-0.060` (0) |

(`*` = `PLANT_100` missed `196/200` on that metric/stratum -> `not evaluable`.)

### 4.2 Part 2 — Physical `f57v` Ring-2 Proximity to Start Line `308°` (`form_b_ring2_geo_results.tsv`)

Lower `mean_deg` = closer to `o` (`308°`, place `0`). Wins are `obs < null` out of `200` (`R16`: `RING2_PERM_ALL16` tok/typ; `R12`: `RING2_PERM_WRITTEN12` tok/typ; `PM`: `PROSE_MATCHED` tok).

| Stratum | Parity | Source | `n_r2` (`cov`) | `mean_deg` lbl vs prs (`Δ`) | `R16` tok/typ | `R12` tok/typ | `PM` tok |
|---|---|---|---:|---:|---:|---:|---:|
| `ALL` | `FULL` | `PLANT_GEO_100` | 443 (`1.00`) | `19.26°` vs `32.63°` (`-13.37°`) | **200/200** | **200/200** | **200** |
| `ALL` | `FULL` | `PLANT_GEO_50` | 443 (`1.00`) | `26.51°` vs `32.63°` (`-6.12°`) | 198/197 | 194/193 | 200 |
| `ALL` | `FULL` | **`ZL` / `IT`** | 443 (`0.87`) / 376 (`0.90`) | `36.15°` (`+3.52°`) / `35.77°` (`+2.62°`) | 140/143 \| 132/137 | 98/97 \| 96/95 | **0** \| **0** |
| `ALL` | `EVEN` | **`ZL` / `IT`** | 250 / 238 | `36.11°` (`+1.52°`) / `36.16°` (`+1.97°`) | 137/138 \| 138/141 | 84/84 \| 91/87 | 10 \| 4 |
| `SAME_PAGE` | `FULL` | `PLANT_GEO_100` | 258 (`1.00`) | `19.51°` vs `29.66°` (`-10.15°`) | **200/200** | **200/200** | **200** |
| `SAME_PAGE` | `FULL` | **`ZL` / `IT`** | 258 (`0.84`) / 199 (`0.90`) | `34.00°` (`+4.34°`) / `33.58°` (`+6.50°`) | 144/156 \| 144/150 | 97/108 \| 84/93 | **0** \| **0** |
| `H12` | `FULL` | `PLANT_GEO_100` | 162 (`1.00`) | `19.24°` vs `30.12°` (`-10.88°`) | **200/200** | **200/200** | **200** |
| `H12` | `FULL` | **`ZL` / `IT`** | 162 (`0.91`) / 157 (`0.92`) | `31.85°` (`+1.73°`) / `32.38°` (`+2.38°`) | 151/157 \| 166/174 | 117/127 \| 121/128 | 24 \| 7 |
| `H12` | `EVEN` | **`ZL` / `IT`** | 85 / 79 | `30.85°` (`+1.47°`) / `31.87°` (`+2.34°`) | 164/167 \| 161/162 | 118/124 \| 119/122 | 47 \| 16 |
| `H1` / `H2` / `H4` | `FULL` | **`ZL`** | 101 / 61 / 281 | `+1.49°` / `+2.14°` / `+4.56°` | 156 / 170 / 131 | 105 / 140 / 83 | 38 / 36 / 0 |
| `H1` / `H2` / `H4` | `FULL` | **`IT`** | 97 / 60 / 219 | `+1.16°` / `+4.35°` / `+2.79°` | 154 / 163 / 124 | 103 / 118 / 91 | 51 / 6 / 2 |

### 4.3 Part 3 — General Label `u0 -> u1` vs. `A23` Table (`form_b_a23_results.tsv`, `shared = d, k, s, t, y`)

| Source | Shared signs (`n`) | `cos_a23` (null mean) | `wins/200` |
|---|---:|---:|---:|
| `PLANT_A23_100` | `dksty` (5) | `+1.0000` (`+0.0000`) | **198/200** |
| `PLANT_A23_50` | `dksty` (5) | `+0.9563` (`+0.0114`) | **197/200** |
| **`ZL`** | `dksty` (5) | **`-0.0814`** (`+0.0166`) | **45/200** |
| **`IT`** | `dksty` (5) | **`-0.1099`** (`-0.0065`) | **0/200** |

---

## 5. Honest Limits

- **Scope:** Tests Form (b) of `popisek_jako_radek` on standalone `o-` labels (`len >= 2` canonical units, excluding `f57v`) and forward angular proximity along physical Ring 2 from `308°` (`o`, place `0`). Does not re-test Form (a) (`I637`, `I638`), multi-word labels, or non-`o-` label copying from other sectors.
- **Hand-4 prose scarcity & `ZL`/`IT` differences:** Hand 4 has a small interior prose `o-` pool (`92`/`87` words, `I638`), which is why `H12` and `SAME_PAGE` are reported separately; `ZL` and `IT` differ in total `SAME_PAGE` counts (`306` vs `222`) and `p` vs `t` readings on some label folios, yet agree on the core `-11` to `-13 pp` deficit of `l` (`ol-`), the `200/200` `JSD` difference, and the complete failure of Ring-2 proximity (`PM 0/200`).
- **Cause of the `ol-` deficit:** Why standalone `o-` labels avoid `ol-` (`8.8–10.8%` vs `19.9–22.7%` on `SAME_PAGE`) relative to length-matched `o-` prose is an empirical finding left open (not explained by `308°` start-line proximity or by line-start word distributions).
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same sites (not independent replication).
