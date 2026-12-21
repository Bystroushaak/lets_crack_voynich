# Line-Initial & Paragraph-Initial Word/Sign as `12|34` Thread Turn Setting vs. Atypical-Target Artifact on `box.wheel.thread` (I631)

```toml
datum = "2026-12-21"
jmeno = "thread_line_initial_setting"
rodina = "thread_two_position"
co = "Direct separation of Reading 1 (line-initial word as atypical/positional target) vs. Reading 2 (testing one operationalization of odstavec_nastaveni: line-initial or paragraph-initial word w_0 or first EVA unit c_0 as a key to the 12|34 thread turn delta; does not test setting the beak to a Ring-2 sign or any setting outside the thread model) directly on box.wheel.thread (12|34, PROTOTYPE_CUTS = {whole, left, right}, CLEAN) and box.wheel.arcs for BASELINE_1T and DIAMETER_180"
otazka = "Does the first word (w_0) or first EVA unit (c_0) of a Currier B line or paragraph predict a physical 12|34 turn delta on box.wheel.thread for the rest of the line or paragraph (Reading 2), or is I630's j=0 excess entirely an atypical/positional target-width artifact (Reading 1)?"
mira = "Test 1: parity-flip S=0 separation (EVEN_TO_ODD vs ODD_TO_EVEN & INTERIOR_E2O/O2E) against 100x WLINE_SHUF; Test 2 (H_initial_word_setting): direct w_0 -> rest on lines and paragraphs (l>=1) plus matched same-word interior control (w0_minus_interior); Test 3 (H_initial_sign_setting): odd->even c_0 -> delta*(c_0) on lines and paragraphs (l>=1) plus SINGLE_DELTA_GAIN"
nula = "100x WLINE_SHUF (Test 1), 100x LINE_W0_SHUF_PAGE / PARA_W0_SHUF / TYPE_POS_PERM / ARC_SHIFT (Test 2), 100x SIGN_SHUF_PAGE / SIGN_SHUF_SPLIT / ARC_SHIFT (Test 3), plus mechanistic Reading-1 control PLANT_ATYPICAL_J0"
kontrola = "Calibrated PLANT_J0_SETTING passes 100/100 on Test 2 (line_w0_to_rest 43.58%/51.78%) and does NOT drop below WLINE_SHUF on ODD_TO_EVEN (94/100 & 77/100); PLANT_C0_LINE and PLANT_C0_PARA pass 100/100 on Test 3 against both nulls for both profiles (line gain +11.53..+13.09 pp, para gain +3.74..+4.89 pp); PLANT_ATYPICAL_J0 reproduces Reading 1's EVEN_TO_ODD (+) / ODD_TO_EVEN (-) sign flip (4/100)"
skript = "data/results/2026-12-21_thread_line_initial_setting/thread_line_initial_setting.py"
verdikt = "no"
vysledek = "Cleanly confirms Reading 1 (atypical/positional target width) and refutes Reading 2 within this model (testing one operationalization of odstavec_nastaveni: first unit or first word as a key to the 12|34 thread turn delta; does not test setting the beak to a Ring-2 sign or any setting outside the thread model): H_initial_word_setting 0/4 refuted (line w_0->rest 25-80/100, matched same-word interior control <=92/100 on BASELINE_1T and negative on DIAMETER_180, para w_0->rest 24-78/100) and H_initial_sign_setting 0/4 refuted (line c_0 BASELINE_1T hits 100/100 ZL_B but collapses to 13/100 [-1.13 pp] in IT_B; para c_0 80-95/100 with gain -1.32..+0.21 pp). On Test 1, DIAMETER_180 flips below WLINE_SHUF on ODD_TO_EVEN (4/100 ZL_B, 0/100 IT_B), and INTERIOR_E2O/O2E tracks positional mean arc width (odd j=1,3,5,7 wider 102.1-114.5 deg, led by j=1 at 109.8 deg, vs even j=0,2,4 narrower 98.9-100.5 deg and para_first 53.6-77.6 deg)."
fakta = ["I631"]
skripty = ["data/results/2026-12-21_thread_line_initial_setting/thread_line_initial_setting.py"]
soubory = [
  "data/results/2026-12-21_thread_line_initial_setting/plan.md",
  "data/results/2026-12-21_thread_line_initial_setting/positional_profiles.tsv",
  "data/results/2026-12-21_thread_line_initial_setting/parity_flip_results.tsv",
  "data/results/2026-12-21_thread_line_initial_setting/initial_word_and_sign_results.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`) and `box.wheel.arcs` (`meet`, `shifted`, `merged`). Pre-registration: [plan.md](plan.md) (committed before code at `90a39d40`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication). Builds directly on `I630`'s `j = 0` finding and prior line/paragraph-initial facts (`A21`, `E3`, `E14`, `I59`, `I159`, `I255`, `I423`, `I459`, `I549`, `I589`) plus theory `odstavec_nastaveni`.

## 1. Pre-Registered Verdicts — By the Letter First

1. **Control gates:** **100% MET.**
   - `PLANT_J0_SETTING` clears `100/100` against both `LINE_W0_SHUF_PAGE` and `ARC_SHIFT` on `T2_LINE_W0` for both `BASELINE_1T` (`43.58%`) and `DIAMETER_180` (`51.78%`), and stays above `WLINE_SHUF` on `ODD_TO_EVEN` (`+0.48 pp` `94/100` and `+0.21 pp` `77/100`).
   - `PLANT_ATYPICAL_J0` (no shared turn, real `j = 0` vs `j >= 1` marginals) reproduces Reading 1's sign flip on `DIAMETER_180` (`EVEN_TO_ODD +0.35 pp` `86/100` -> `ODD_TO_EVEN -0.50 pp` `4/100`) while sitting at null on Test 2 (`9–69/100`).
   - `PLANT_C0_LINE` and `PLANT_C0_PARA` clear `100/100` against both `SIGN_SHUF` and `ARC_SHIFT` for both profiles (`SINGLE_DELTA_GAIN`: `+13.09 / +11.53 pp` line, `+3.74 / +4.89 pp` paragraph).
2. **`H_initial_word_setting` (Reading 2 via whole first word `w_0`):** **REFUTED (`0/4`).**
   - `T2_LINE_W0`: `BASELINE_1T` `27.54%` ZL (`SHUF_PG 70/100`) / `27.80%` IT (`80/100`); `DIAMETER_180` `30.82%` ZL (`25/100`) / `30.97%` IT (`44/100`).
   - `T2_MATCHED_INT` (same word type `w` at `j = 0` vs interior `1 <= j <= len - 2`): `BASELINE_1T` `+0.94 pp` (`92/100`, `234` shared types) ZL / `+0.96 pp` (`88/100`, `243` types) IT (below `98/100`); `DIAMETER_180` `-0.32 pp` (`42/100`) ZL / `-0.48 pp` (`23/100`) IT.
   - `T2_PARA_W0` (paragraph `w_0 → l >= 1`, excluding line `0` for `I255`): `BASELINE_1T` `27.05%` ZL (`24/100`) / `27.22%` IT (`25/100`); `DIAMETER_180` `31.37%` ZL (`78/100`) / `31.36%` IT (`75/100`).
3. **`H_initial_sign_setting` (Reading 2 via first EVA unit `c_0`, `odd → even`):** **REFUTED (`0/4`).**
   - `T3_LINE_C0`: `BASELINE_1T` clears `SHUF 100/100` & `ARC 99/100` (`+0.34 pp`) in `ZL_B` alone, but drops to `39.85%` (`gain -1.13 pp`, `SHUF 13/100`) in `IT_B` (fails transcription agreement); `DIAMETER_180` sits at `57/100` ZL (`-0.17 pp`) and `53/100` IT (`+0.01 pp`).
   - `T3_PARA_C0` (`odstavec_nastaveni`, `l >= 1`): `BASELINE_1T` `80/100` ZL (`-0.22 pp`) & `86/100` IT (`-0.17 pp`); `DIAMETER_180` `82/100` ZL (`-1.32 pp`) & `95/100` IT (`+0.21 pp`).
4. **Test 1 parity-flip separation:** **Unambiguously confirms Reading 1 (atypical/positional target width).** On `DIAMETER_180`, moving `j = 0` into the evaluation split (`ODD_TO_EVEN`) flips real Currier B decisively *below* `WLINE_SHUF` (`-0.76 pp`, `4/100` ZL; `-1.01 pp`, `0/100` IT).

## 2. Startup Sanity Checks

1. **Exact `I290` & rasterizer check:** `qokeeody` and `qokeody` active at `delta = -30°`; fast rasterizer matched `thread.holds_at` `100%` identically.
2. **Parity symmetry on `100` shuffled lines (`50×`):** `E2O = 31.08%` vs `O2E = 31.13%` (`diff = -0.05 pp`).

## 3. Part A — Positional Profile Shares (`positional_profiles.tsv`) & Per-Index Width Check

Paragraph-initial words (`para_first`) are markedly narrower and more often impossible (`0°`) than interior words, while line-final words (`line_last`) are the widest and most joker-heavy:

| Corpus | Profile | `para_first` (`0° / info [w] / 360°`) | `line_first` (`0° / info [w] / 360°`) | `interior` (`0° / info [w] / 360°`) | `line_last` (`0° / info [w] / 360°`) |
|---|---|---|---|---|---|
| `ZL_B` | `BASELINE_1T` | 43.5% / 51.8% [**53.6°**] / 4.8% | 22.1% / 53.4% [99.1°] / 24.5% | 22.6% / 46.8% [92.7°] / 30.6% | 19.5% / 47.2% [111.4°] / 33.3% |
| `ZL_B` | `DIAMETER_180` | 32.5% / 62.9% [**71.9°**] / 4.6% | 16.5% / 56.1% [108.4°] / 27.4% | 18.5% / 49.9% [105.7°] / 31.7% | 14.8% / 47.8% [133.2°] / 37.4% |
| `IT_B` | `BASELINE_1T` | 40.6% / 53.4% [**59.9°**] / 6.1% | 22.7% / 55.4% [99.0°] / 21.9% | 23.0% / 48.1% [92.9°] / 28.8% | 18.6% / 47.4% [113.1°] / 34.0% |
| `IT_B` | `DIAMETER_180` | 29.0% / 65.7% [**77.6°**] / 5.3% | 14.2% / 57.9% [108.5°] / 27.9% | 16.9% / 51.4% [106.0°] / 31.7% | 12.7% / 49.0% [133.2°] / 38.3% |

A follow-up per-index check on `ZL_B` (excluding `line_last`) reveals why `INTERIOR_E2O` and `INTERIOR_O2E` also flip sign on `DIAMETER_180` (while `BASELINE_1T` stays flat at `89.4–91.9°` for `j = 0..5`): in `DIAMETER_180`, odd word indices (`j = 1: 109.77°`, `j = 3: 102.10°`, `j = 5: 103.83°`, `j = 7: 114.47°`) carry wider arcs than even word indices (`j = 0: 100.51°`, `j = 2: 100.05°`, `j = 4: 98.89°`). Both `EVEN_TO_ODD` (full line) and `INTERIOR_O2E` (`ln[1:-1]`) place original odd indices `j = 1, 3, 5, ...` into the target split `B_diff`, whereas `ODD_TO_EVEN` and `INTERIOR_E2O` place original even indices `j = 0, 2, 4, ...` into `B_diff`.

## 4. Test 1 — Parity-Flip Separation (`parity_flip_results.tsv`, `100× WLINE_SHUF`)

| Corpus | Profile | `EVEN_TO_ODD` (`diff`, rank) | `ODD_TO_EVEN` (`diff`, rank) | `INTERIOR_E2O` (`diff`, rank) | `INTERIOR_O2E` (`diff`, rank) |
|---|---|---|---|---|---|
| `ZL_B` | `BASELINE_1T` | 27.77% (`+0.17 pp`, 68/100) | 27.34% (`-0.25 pp`, 22/100) | 26.85% (`-0.17 pp`, 35/100) | 26.96% (`+0.01 pp`, 47/100) |
| `ZL_B` | `DIAMETER_180` | **32.89% (`+1.01 pp`, 100/100)** | **31.06% (`-0.76 pp`, 4/100)** | 30.69% (`-0.72 pp`, 2/100) | 32.43% (`+1.09 pp`, 100/100) |
| `IT_B` | `BASELINE_1T` | 27.66% (`-0.15 pp`, 32/100) | 27.58% (`-0.20 pp`, 29/100) | 26.85% (`-0.17 pp`, 33/100) | 26.87% (`-0.15 pp`, 32/100) |
| `IT_B` | `DIAMETER_180` | **32.99% (`+0.72 pp`, 98/100)** | **31.14% (`-1.01 pp`, 0/100)** | 30.70% (`-0.88 pp`, 3/100) | 32.33% (`+0.75 pp`, 97/100) |
| `PLANT_ATYPICAL_J0` | `DIAMETER_180` | 32.34% (`+0.35 pp`, 86/100) | **31.32% (`-0.50 pp`, 4/100)** | 32.65% (`+0.14 pp`, 63/100) | 32.02% (`-0.31 pp`, 18/100) |
| `PLANT_J0_SETTING` | `BASELINE_1T` | 46.94% (`-0.37 pp`, 17/100) | **47.45% (`+0.48 pp`, 94/100)** | 46.87% (`+0.15 pp`, 65/100) | 45.85% (`-0.47 pp`, 10/100) |
| `PLANT_J0_SETTING` | `DIAMETER_180` | 56.20% (`-0.28 pp`, 21/100) | **56.05% (`+0.21 pp`, 77/100)** | 55.95% (`+0.52 pp`, 92/100) | 54.45% (`-0.39 pp`, 11/100) |

## 5. Test 2 & Test 3 — Initial Word (`w_0`) and Initial EVA Unit (`c_0`) as Turn Keys (`initial_word_and_sign_results.tsv`)

| Test | Corpus | Profile | `n` | Obs | Null 1 (`SHUF` / `PERM`) | Null 2 (`ARC`) / Extra | Verdict |
|---|---|---|---:|---:|---|---|---|
| `T2_LINE_W0` | `ZL_B` | `BASELINE_1T` | 5,043 | 27.54% | 70/100 (27.36%) | 100/100 (26.82%) | fail |
| `T2_LINE_W0` | `ZL_B` | `DIAMETER_180` | 5,799 | 30.82% | 25/100 (31.04%) | 100/100 (30.08%) | fail |
| `T2_LINE_W0` | `IT_B` | `BASELINE_1T` | 5,295 | 27.80% | 80/100 (27.50%) | 100/100 (26.88%) | fail |
| `T2_LINE_W0` | `IT_B` | `DIAMETER_180` | 6,074 | 30.97% | 44/100 (31.03%) | 100/100 (30.08%) | fail |
| `T2_LINE_W0` | `PLANT_J0_SETTING` | `BASELINE_1T` / `DIAM_180` | 12,791 / 10,711 | **43.58% / 51.78%** | **100/100 / 100/100** | **100/100 / 100/100** | control PASS |
| `T2_MATCHED_INT` | `ZL_B` / `IT_B` | `BASELINE_1T` | 644 / 663 | +0.94 / +0.96 pp | 92/100 / 88/100 | 234 / 243 types | fail |
| `T2_MATCHED_INT` | `ZL_B` / `IT_B` | `DIAMETER_180` | 676 / 697 | -0.32 / -0.48 pp | 42/100 / 23/100 | 266 / 277 types | fail |
| `T2_PARA_W0` | `ZL_B` / `IT_B` | `BASELINE_1T` | 4,120 / 4,405 | 27.05% / 27.22% | 24/100 / 25/100 | 44/100 / 58/100 | fail |
| `T2_PARA_W0` | `ZL_B` / `IT_B` | `DIAMETER_180` | 5,236 / 6,011 | 31.37% / 31.36% | 78/100 / 75/100 | 94/100 / 68/100 | fail |
| `T3_LINE_C0` | `ZL_B` | `BASELINE_1T` | 4,664 | 41.42% | 100/100 (40.59%) | 99/100 (`+0.34 pp`, 11 c0s) | ZL only (IT fails) |
| `T3_LINE_C0` | `IT_B` | `BASELINE_1T` | 4,600 | 39.85% | **13/100 (40.33%)** | 99/100 (`-1.13 pp`, 12 c0s) | fail |
| `T3_LINE_C0` | `ZL_B` / `IT_B` | `DIAMETER_180` | 4,989 / 4,822 | 44.97% / 43.77% | 57/100 / 53/100 | 98/96 (`-0.17 / +0.01 pp`) | fail |
| `T3_LINE_C0` | `PLANT_C0_LINE` | `BASELINE_1T` / `DIAM_180` | 7,102 / 6,833 | **74.19% / 82.48%** | **100/100 / 100/100** | **100/100 (`+13.09 / +11.53 pp`)** | control PASS |
| `T3_PARA_C0` | `ZL_B` / `IT_B` | `BASELINE_1T` | 3,800 / 4,084 | 41.74% / 41.97% | 80/100 / 86/100 | 100/100 (`-0.22 / -0.17 pp`) | fail |
| `T3_PARA_C0` | `ZL_B` / `IT_B` | `DIAMETER_180` | 4,004 / 4,266 | 46.80% / 46.01% | 82/100 / 95/100 | 99/98 (`-1.32 / +0.21 pp`) | fail |
| `T3_PARA_C0` | `PLANT_C0_PARA` | `BASELINE_1T` / `DIAM_180` | 5,716 / 5,641 | **74.07% / 83.73%** | **100/100 / 100/100** | **100/100 (`+3.74 / +4.89 pp`)** | control PASS |

## 6. Limits & Uncovered Scope

- Directly resolves `I630`'s `j = 0` parity asymmetry in favour of Reading 1 (positional target-width differences across word positions) and tests one operationalization of `odstavec_nastaveni` (whole first word `w_0` or first EVA unit `c_0` as a key to the `12|34` thread turn `delta` on `box.wheel.thread` `PROTOTYPE_CUTS`, `CLEAN`); does not test setting the beak to a Ring-2 sign or any setting outside the thread model.
- **Transcription divergence on `T3_LINE_C0` (`BASELINE_1T`):** `ZL_B` reaches `100/100` (`+0.34 pp`) while `IT_B` drops to `13/100` (`-1.13 pp`) across the same manuscript sites (whether transcription differences at line-initial signs specifically drive this split was not measured here).
- **Lower paragraph-level power on `T3_PARA_C0`:** `IT_B` `DIAMETER_180` reaches `95/100` (`+0.21 pp`, below the `98/100` threshold), and `PLANT_C0_PARA` shows a smaller gain over a single global turn (`+3.74..+4.89 pp`) than `PLANT_C0_LINE` (`+11.53..+13.09 pp`), so paragraph-level `c_0` power is lower than line-level power.
- Note on `T2_LINE_W0`: `PLANT_J0_SETTING` draws `w_0` and `rest` from the same `delta_l` (so `w_0` has no extra predictive privilege over interior words inside `PLANT_J0_SETTING`, giving `T2_MATCHED_INT ≈ 0` as expected for a uniform line turn; the matched-interior control specifically tests whether real `j = 0` carries *stronger* line-turn information than the same word type inside a line).
- Does not cover Currier A, non-`12|34` disc groupings (`1|2|34`, `1|23|4`, `12|3|4`), setting the beak directly to a Ring-2 sign, or any setting outside the thread model.
