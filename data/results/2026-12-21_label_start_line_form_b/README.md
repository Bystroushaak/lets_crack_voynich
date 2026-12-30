# I643: Standalone `o-` Labels as Start-Line Copying from `f57v` Ring 2 (`popisek_jako_radek`, Form b)

```toml
code = "I643"
date = "2026-12-21"
verdict = "partly"
theory = "popisek_jako_radek"
script = "data/results/2026-12-21_label_start_line_form_b/label_start_line_form_b.py"
plan = "data/results/2026-12-21_label_start_line_form_b/plan.md"
input = "box.sources.pages (zl, it; kind='L' standalone labels & kind='P' interior prose / line starts / A23 signs, excl. f57v), box.sources.wheel.glyphs(2) (68 physical Ring-2 places)"
output = "form_b_text_results.tsv, form_b_ring2_geo_results.tsv, form_b_a23_results.tsv, form_b_unit_table.tsv, label_start_line_f57v.svg"
nulls = "200x PROSE_MATCHED (exact length+hand & same-page+length, Part 1 & Part 2); 200x RING2_PERM_ALL16 & 200x RING2_PERM_WRITTEN12 (Part 2); 200x A23 sign permutations (Part 3)"
control = "Purely synthetic real-skeleton controls (zero real-label contamination): PLANT_TEXT_100/50 (Part 1), PLANT_GEO_100/50 (Part 2, 200/200 on R16/R12/PM), PLANT_A23_100/50 (Part 3, 198/200 & 197/200); 3/3 startup sanity checks passed 100%"
metrics = "JSD_LBL_PRS, DELTA_T_KT, DELTA_NEAR5 (Part 1); MEAN_FWD_DEG_LBL, MEAN_FWD_DEG_TYPE, DELTA_FWD_DEG (Part 2); cos_a23 (Part 3)"
threshold = "PLANT_100 >= 196/200 on every primary null (evaluability gate); real >= 196/200 in both ZL and IT"
seed = 20261221
transcription = "ZL & IT (two transcriptions of the same sites, differing in label counts 511 vs 417 / SAME_PAGE 306 vs 222 and k/t/p readings; transcription independence, not independent replication)"
limits = "Tests the registry elaboration of Form (b) ('jump to a nearby place of Ring 2 from o @ 308 deg: places 1, 2, 3, 6, 10'); other ways the start line could produce o- or ok- (RemoteFox's 26 Oct question) are untested and remain open. Does not re-test Form (a) (I637, I638) or multi-word labels. Place 8 of Ring 2 carries f in quarters 1-2 and p in quarters 3-4, so op- labels (43/511 ZL, 19/417 IT; 37/306 & 14/222 SAME_PAGE) are excluded from WRITTEN12 in Part 2 (p sits at ~37.9 deg, so unlikely to reverse the result, not re-run). ZL and IT disagree in sign on SAME_PAGE t/(k+t), so k/t/p label shares cannot be interpreted; agreement holds only on the deficit of l (ol-). Hand-4 interior prose o-word pool is small (92/87 words, I638)"
note = "Nothing of Form (b) holds: both of its own predictions (Ring-2 angular proximity to 308 deg AND {l,d,r,k,t} excess on SAME_PAGE) fail with full control power, and label-vs-A23 fails (IT 0/200 unexplained, ZL 45/200). Verdict 'partly' (⚠) is assigned solely because the pre-registered plan counted any two-sided JSD difference as passing Part 1, and that difference (one underlying shift — fewer ol- — seen by four measures) runs AGAINST proximity to 308 deg, not for it"
```

## 1. Question, Attribution & Pre-registration

This experiment tests the registry's elaboration of **Form (b)** of `popisek_jako_radek`, completing the two-form test after `I637`/`I638` (Form a) and replacing the uncalibrated `I210` pretest (see also `D9`, `I3` on `o-` label dominance):

- **Attribution (who said what):** RemoteFox's 26 Oct 2026 remark states only that a label may be copied from the start line (which is why it almost always begins with `o`) and asks *"what would produce `ok-` every time"*. The specific Form (b) operationalization tested here — jumping from `o` (`308°`, place `0` of Ring 2) to a nearby place on Ring 2 (`ol od or ok ot` = places `1, 2, 3, 6, 10`) — is the elaboration recorded in the theory registry. **Other ways the start line could produce `o-` or `ok-` are not tested here, and RemoteFox's question remains open.**
- All metrics, nulls, and purely synthetic controls were pre-registered in `plan.md` (`@ 8aaf0af0`) before running any code on `EVEN` folios or `IT` (prior exploratory read on odd `ZL` folios only is disclosed in `plan.md`). Physical `f57v` Ring-2 geometry (`box.sources.wheel.glyphs(2)`) enters directly into Part 2.

Visual overview of all three parts: [`label_start_line_f57v.svg`](label_start_line_f57v.svg).

---

## 2. Pre-registered Verdict (By the Letter of `plan.md`)

**Nothing of Form (b) holds. Both of its own pre-registered predictions fail cleanly with full control power (`197–200/200`), and the `A23` label comparison also fails. Overall verdict `partly` (`⚠`) is assigned solely because the pre-registered plan counted any two-sided `JSD` difference as passing Part 1, and that difference runs *against* proximity to `308°`, not for it:**

1. **Both Form (b) predictions are refuted with full control power (`✖`):**
   - **Prediction 1 — `{l, d, r, k, t}` excess (`DELTA_NEAR5`) against same-page length-matched `o-` prose:** On evaluable `SAME_PAGE FULL` (`PLANT_100 = 197/200`) and `ALL FULL` (`197/200`), `o-` labels go **in the opposite direction**: `SAME_PAGE FULL` `ZL -0.098` (`0/200`, `75.8% vs 85.6%`) and `IT -0.022` (`24/200`, `83.8% vs 86.0%`); `ALL FULL` `ZL -0.025` (`12/200`) and `IT +0.004` (`94/200`). (The difference from `I210`'s unmatched `0.765 vs 0.767` comes from exact length and same-page matching.)
   - **Prediction 2 — Physical `f57v` Ring-2 angular proximity to start line `308°` (`o`, place `0`):** Purely synthetic `PLANT_GEO_100` passes **`200/200`** on `RING2_PERM_ALL16` (token & type), **`200/200`** on `RING2_PERM_WRITTEN12` (token & type), and **`200/200`** on `PROSE_MATCHED` across `ALL`, `H12`, and `SAME_PAGE` (`PLANT_GEO_50`: `193–200/200` token). Real `o-` labels (`84.3–98.4%` in `WRITTEN12`) pass in **zero** tested strata across `ZL` and `IT`: they sit at the random median against `RING2_PERM_WRITTEN12` (`83–154/200`) and `RING2_PERM_ALL16` (`124–175/200`), and sit systematically **farther from `308°`** than matched `o-` prose across all tested strata (`ALL FULL`: `ZL +3.52°`, `IT +2.62°`, `PM 0/200` both; `SAME_PAGE FULL`: `ZL +4.34°`, `IT +6.50°`, `PM 0/200` both; `H12 FULL`: `+1.73°/+2.38°`, `PM 24/7`).
2. **One underlying shift seen through four measures (`Part 1 JSD` = `⚠` trigger):**
   - `JSD_LBL_PRS` (`PLANT_100` `197–200/200` across all 8 strata) separates `o-` labels from exact length+hand/same-page matched `o-` prose across both `ZL` and `IT`, including `SAME_PAGE FULL` (`200/200` both), blind `SAME_PAGE EVEN` (`200/200` both), `H12 FULL` (`199/197`), `H1 FULL` (`198/198`), `H4 FULL` (`200/200`), and `ALL FULL`/`EVEN` (`200/200`).
   - However, **four numbers here are one and the same shift viewed four ways**: on `SAME_PAGE`, `o-` labels carry roughly **half as much `l` (`ol-`, place `1` at `3.89°`, the sign closest to `308°`)** as exact length-matched `o-` prose (`ZL FULL 8.8% vs 22.0%` [`-13.2 pp`]; `ZL EVEN 9.9% vs 20.9%` [`-11.0 pp`]; `IT FULL 10.8% vs 22.7%` [`-11.9 pp`]; `IT EVEN 8.9% vs 19.9%` [`-11.1 pp`]). That single `ol-` deficit simultaneously produces the elevated `JSD`, the negative `DELTA_NEAR5`, and the `PM 0/200` shift *away* from `308°`.
   - **`t/(k+t)` (`DELTA_T_KT`) and `ZL`/`IT` transcription disagreement:** `ALL FULL` (`197/200` `ZL`, `200/200` `IT`) and `H4 FULL` (`199/200`, `200/200`) clear the gate, **but `FULL` contains the exploratory odd half where the hypothesis originated, and Hand 4 has a small interior prose `o-` pool (`92`/`87` words, `I638`)**. On the untouched blind `EVEN` holdout, `t/(k+t)` fails (`H12 EVEN`: `ZL -0.095 [19/200]`, `IT +0.002 [89/200]`; `ALL EVEN`: `-0.050 [15]`, `-0.012 [70]`). Moreover, `ZL` and `IT` do not share the exact same label set (`511` vs `417` `o-` labels; `306` vs `222` on `SAME_PAGE`) and **contradict each other in sign** on `SAME_PAGE FULL` `t/(k+t)` (`ZL -0.043 [11/200]` vs `IT +0.134 [200/200]`): label `k`/`t`/`p` shares depend on transcription and cannot be interpreted; `ZL` and `IT` agree only on the deficit of `l` (`ol-`).
   - **Comparison to line starts (`H12 FULL` descriptive JSD):** `o-` labels are much closer to interior `o-` prose (`JSD 0.052–0.060 b`) than to `o-` line starts (`0.159–0.163 b`) or line-start 1st units (`0.535–0.547 b`).
3. **Part 3 — General label `u0 -> u1` vs. `A23` margin-sign `sign -> u0` (`shared = d, k, s, t, y`): `✖` (cleanly fails).**
   - `PLANT_A23_100` clears `198/200` (`cos = +1.0000`) and `PLANT_A23_50` clears `197/200` (`+0.9563`), whereas real `ZL` sits at `-0.0814` (`45/200`) and `IT` sits at the bottom of the null at `-0.1099` (`0/200`, unexplained).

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

- **Scope & attribution:** Tests the registry elaboration of Form (b) ("jump from `o` at `308°` to a nearby Ring-2 place: `l, d, r, k, t` = places `1, 2, 3, 6, 10`") on standalone `o-` labels (`len >= 2` canonical units, excluding `f57v`). Other ways the start line could produce `o-` or `ok-` (RemoteFox's 26 Oct question) are untested and remain open. Does not re-test Form (a) (`I637`, `I638`), multi-word labels, or non-`o-` label copying.
- **`op-` excluded from `WRITTEN12`:** Place `8` of Ring 2 carries `f` in quarters `1–2` (`350.1°`, `85.0°`) and `p` in quarters `3–4` (`175.2°`, `254.9°`, mean forward angle `37.9°` from `o`). Because `WRITTEN12` took row symbols from quarter `1`, `op-` labels (`43/511 = 8.4%` in `ZL`, `19/417 = 4.6%` in `IT`; `37/306 = 12.1%` and `14/222 = 6.3%` on `SAME_PAGE`) were excluded from Part 2 (`84.3–98.4%` coverage). Since `p` sits at `~37.9°` (beyond the prose mean `~30–33°`), including it is unlikely to reverse the failure of proximity, though Part 2 was not re-run with `p`.
- **Transcription differences (`ZL` vs `IT`) and Hand-4 prose scarcity:** `ZL` and `IT` do not contain the exact same label sets (`511` vs `417` total `o-` labels; `306` vs `222` on `SAME_PAGE`) and contradict each other in sign on `SAME_PAGE FULL` `t/(k+t)` (`ZL -0.043` vs `IT +0.134`), so `k`/`t`/`p` label shares depend on transcription and cannot be interpreted; agreement holds only on the `ol-` deficit. Hand 4 has a small interior prose `o-` pool (`92`/`87` words, `I638`), so `H12` and `SAME_PAGE` are reported separately.
- **Unexplained `IT` bottom-of-null in Part 3:** On `LABEL_VS_A23`, `IT` sits at the bottom of the null (`0/200`, `cos = -0.1099`) while `ZL` sits at `45/200` (`-0.0814`); this difference is unexplained.
- **Cause of the `ol-` deficit:** Why standalone `o-` labels avoid `ol-` (`8.8–10.8%` vs `19.9–22.7%` on `SAME_PAGE`; unlike unmatched `I210`'s `0.765 vs 0.767`, see also `D9`, `I3`) remains an open empirical question.
