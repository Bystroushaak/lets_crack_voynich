# Constant Per-Word & Per-Line Disc Stepping (`delta_0 + j·S_word` and `delta_0 + l·S_line`) on `box.wheel.thread` (`12|34`) (I630)

```toml
datum = "2026-12-21"
jmeno = "thread_stepping_delta"
rodina = "thread_two_position"
co = "Constant per-word disc stepping along lines (delta(l, j) = delta_0(l) + j*S_word) and constant per-line disc stepping along paragraphs (delta(p, l) = delta_0(p) + l*S_line) across all 359 non-zero steps S in {1..359 deg} plus 5 canonical physical steps {+-5, +-90, 180 deg} directly on box.wheel.thread (12|34, PROTOTYPE_CUTS = {whole, left, right}, CLEAN) and box.wheel.arcs for both sharp profiles BASELINE_1T and DIAMETER_180"
otazka = "Closing the stationary-delta assumption of I296, I628, and I629: if inner disc 34 advances by a constant non-zero angle S after every word on a line or after every line of a paragraph, does blind odd->even selection over S in {1..359 deg} or direct testing of {+-5, +-90, 180 deg} recover stepping on Currier B above order-destroying and arc/deal nulls?"
mira = "Pre-registered H_word_step (Part 1 line_carry_diff: even j -> odd j excluding split-A types) and H_line_step (Part 2 para_carry_diff: even l -> odd l excluding split-A types): Track 1 blind odd->even S* >= 98/100 on all 3 nulls in both ZL_B and IT_B, or Track 2 any canonical step >= 99/100 on all 3 nulls in both ZL_B and IT_B"
nula = "Part 1: 100x WLINE_SHUF (within-line word permutation), 100x ARC_SHIFT, 100x LINE_DEAL (each with identical blind odd->even S* selection on Track 1); Part 2: 100x PARA_LINE_SHUF (within-paragraph line permutation), 100x ARC_SHIFT, 100x PARA_SHUF_SYM"
kontrola = "Calibrated PLANT_WORD_STEP (S_word=+21 deg) and PLANT_LINE_STEP (S_line=+21 deg) on exact ZL_B skeleton (85% wheel [50% BASELINE_1T + 50% DIAMETER_180] / 15% OOV): both blindly recover exact S*=21 deg on odd & even folios and pass 100/100 against all 3 nulls for both profiles (Part 1: 46.27%/53.70% vs 42.5-51.2%; Part 2: 60.60%/69.21% vs 40.7-50.8%, with stationary S=0 blind at 41.24%/51.73%)"
skript = "data/results/2026-12-21_thread_stepping_delta/thread_stepping_delta.py"
verdikt = "no"
vysledek = "Part 2 (H_line_step) is cleanly refuted (0/2 Track 1, 0/10 Track 2). Part 1 (H_word_step) fails Track 1 (0/2) and meets Track 2 by the letter on 1/10 rows (DIAMETER_180 at S=355 deg [-5 deg]: 100/100/100 ZL_B, 100/99/100 IT_B), but post-run diagnosis judges this negative as a fixed j=0 line-initial split-A placement artifact: stationary S=0 deg strictly beats S=355 deg in both transcriptions (32.89%/32.99% vs 31.37%/31.51%), and dropping only the first word of each line (no_j0) eliminates the excess completely (23/50 ZL_B, 13/50 IT_B) while PLANT_WORD_STEP at S=21 deg strengthens (54.93%, 50/50)."
fakta = ["I630"]
skripty = ["data/results/2026-12-21_thread_stepping_delta/thread_stepping_delta.py"]
soubory = [
  "data/results/2026-12-21_thread_stepping_delta/plan.md",
  "data/results/2026-12-21_thread_stepping_delta/word_step_results.tsv",
  "data/results/2026-12-21_thread_stepping_delta/line_step_results.tsv",
  "data/results/2026-12-21_thread_stepping_delta/canonical_steps.tsv",
]
data_v_gitu = true
vyplneno = true
```

Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`) and `box.wheel.arcs` (`meet`, `shifted`, `merged`). Pre-registration: [plan.md](plan.md) (committed before code at `c0b42b70`, seed `20261221`, zero parameter deviations). `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).

## 1. Pre-Registered Verdicts — By the Letter First

1. **Control gate (`PLANT_WORD_STEP` and `PLANT_LINE_STEP` at `S = +21°`):** **100% MET.** Both positive controls blindly recover the exact planted step **`S* = 21°`** on `odd` (and `even`) folios and clear **`100/100`** against all three nulls on `even` folios for both `BASELINE_1T` and `DIAMETER_180`. On `PLANT_LINE_STEP`, stationary `S = 0°` sits right at null (`41.24%` / `51.73%`), confirming that `I296`/`I628`/`I629` are blind to a constant step while `I630` detects it at `100/100` (`60.60%` / `69.21%`).
2. **Part 2 (`H_line_step` — per-line stepping `delta_0(p) + l·S_line`):** **REFUTED (`0/2` Track 1, `0/10` Track 2).** No profile clears `>= 98/100` on Track 1 (`odd → even`) or `>= 99/100` on any of the `5` canonical steps (`{±5°, ±90°, 180°}`) across `PARA_LINE_SHUF`, `ARC_SHIFT`, and `PARA_SHUF_SYM` in both `ZL_B` and `IT_B`.
3. **Part 1 (`H_word_step` — per-word stepping `delta_0(l) + j·S_word`):**
   - **Track 1 (blind `odd → even` over `1..359°`):** **NOT MET (`0/2`):** `BASELINE_1T` fails in both transcriptions (`ZL_B` `S*=220°` `42/91/72`; `IT_B` `S*=2°` `40/63/44`); `DIAMETER_180` clears `ZL_B` at `S*=359°` (`100/100/100`) but fails `IT_B` at `S*=216°` (`57/81/67`).
   - **Track 2 (5 canonical steps `{±5°, ±90°, 180°}`):** **MET BY THE LETTER on `1/10` rows** — `DIAMETER_180` at `S = 355° (-5°)` clears `>= 99/100` against all three nulls in both `ZL_B` (`31.37%`, `WLINE 100/100`, `ARC 100/100`, `DEAL 100/100`) and `IT_B` (`31.51%`, `WLINE 100/100`, `ARC 99/100`, `DEAL 100/100`); the other `9/10` rows fail.
   - **Post-run diagnosis → judged NEGATIVE (line-initial `j = 0` placement artifact, NOT a non-zero wheel step; see §5):** Stationary `S = 0°` strictly beats `S = 355°` and `S = 359°` in both transcriptions (`32.89%` / `32.99%` vs `31.37%` / `31.51%`), and dropping only the first word of each line (`no_j0: ln[1:]`) removes the `S = 355°` excess completely (`23/50` `ZL_B`, `13/50` `IT_B`) while strengthening `PLANT_WORD_STEP` at `S = 21°` (`54.93%`, `50/50`).

## 2. Startup Sanity Checks

1. **Exact `I290` & rasterizer check:** `qokeeody` and `qokeody` active at `delta = -30°`; fast rasterizer matched `thread.holds_at` `100%` identically.
2. **Exact vectorized vs. scalar tie-averaged check:** Across `20` tested steps (`0, 5, 21, 90, 180` plus `15` random steps in `1..359`), contiguous pos-grouped `score_step_fast` matched the independent scalar reference within floating-point rounding (`max_err = 1.11e-16` Part 1, `5.55e-17` Part 2).

## 3. Part 1 — Per-Word Stepping Along Lines (`word_step_results.tsv`, `canonical_steps.tsv`)

### Track 1: Blind `odd → even` search over `S_word ∈ {1..359°}` (`100×` nulls)

| Corpus | Profile | `n_even` | `S*` (`odd`) | `odd_pct` | **`even_pct`** | `S=0` (`even`) | `even_best` | `WLINE_SHUF` | `ARC_SHIFT` | `LINE_DEAL` |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `ZL_B` | `BASELINE_1T` | 2,342 | 220° | 26.89% | 27.25% | 28.70% | 359° (28.45%) | 42/100 (27.34%) | 91/100 (26.74%) | 72/100 (26.92%) |
| `ZL_B` | `DIAMETER_180` | 2,542 | 359° | 31.89% | 32.86% | **33.22%** | 359° (32.86%) | 100/100 (31.11%) | 100/100 (31.14%) | 100/100 (30.74%) |
| `IT_B` | `BASELINE_1T` | 2,301 | 2° | 27.88% | 26.41% | 27.25% | 144° (27.62%) | 40/100 (26.62%) | 63/100 (26.34%) | 44/100 (26.52%) |
| `IT_B` | `DIAMETER_180` | 2,445 | 216° | 32.48% | 30.72% | **33.34%** | 92° (31.79%) | 57/100 (30.59%) | 81/100 (30.34%) | 67/100 (30.36%) |
| `PLANT_WORD_STEP` | `BASELINE_1T` | 3,802 | **21°** | 46.04% | **46.27%** | 44.01% | **21°** (46.27%) | **100/100** (42.57%) | **100/100** (42.47%) | **100/100** (42.75%) |
| `PLANT_WORD_STEP` | `DIAMETER_180` | 3,378 | **21°** | 54.27% | **53.70%** | 52.08% | **21°** (53.70%) | **100/100** (51.00%) | **100/100** (50.56%) | **100/100** (51.20%) |

### Track 2: Canonical 5 steps on full Currier B (`canonical_steps.tsv`, `100×` nulls)

| Profile | Step | `ZL_B` obs (`WLINE / ARC / DEAL`) | `IT_B` obs (`WLINE / ARC / DEAL`) | Note |
|---|---:|---|---|---|
| `BASELINE_1T` | +5° | 26.43% (`38 / 79 / 50`) | 26.47% (`34 / 69 / 33`) | fail |
| `BASELINE_1T` | 355° (-5°) | 26.66% (`66 / 97 / 67`) | 27.14% (`89 / 100 / 91`) | fail |
| `BASELINE_1T` | +90° | 26.37% (`86 / 74 / 92`) | 26.72% (`94 / 86 / 97`) | fail |
| `BASELINE_1T` | 270° (-90°) | 26.46% (`91 / 80 / 92`) | 26.37% (`79 / 54 / 91`) | fail |
| `BASELINE_1T` | 180° | 26.24% (`86 / 59 / 90`) | 26.36% (`78 / 55 / 88`) | fail |
| `DIAMETER_180` | +5° | 30.74% (`93 / 60 / 92`) | 30.91% (`91 / 77 / 93`) | fail |
| `DIAMETER_180` | **355° (-5°)** | **31.37% (`100 / 100 / 100`)** | **31.51% (`100 / 99 / 100`)** | **met by letter → `j=0` artifact (§5)** |
| `DIAMETER_180` | +90° | 30.64% (`94 / 46 / 98`) | 30.73% (`96 / 60 / 98`) | fail |
| `DIAMETER_180` | 270° (-90°) | 30.34% (`89 / 20 / 90`) | 29.92% (`31 / 1 / 54`) | fail |
| `DIAMETER_180` | 180° | 31.03% (`96 / 78 / 97`) | 31.15% (`96 / 83 / 99`) | fail |

## 4. Part 2 — Per-Line Stepping Along Paragraphs (`line_step_results.tsv`, `canonical_steps.tsv`)

### Track 1: Blind `odd → even` search over `S_line ∈ {1..359°}` (`100×` nulls)

| Corpus | Profile | `n_even` | `S*` (`odd`) | `odd_pct` | **`even_pct`** | `S=0` (`even`) | `even_best` | `PARA_LINE_SHUF` | `ARC_SHIFT` | `PARA_SHUF_SYM` |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `ZL_B` | `BASELINE_1T` | 1,953 | 10° | 28.47% | 27.39% | **29.87%** | 1° (28.49%) | 81/100 (26.57%) | 99/100 (25.71%) | 42/100 (27.58%) |
| `ZL_B` | `DIAMETER_180` | 2,083 | 359° | 33.49% | 32.74% | **34.48%** | 1° (33.77%) | 79/100 (31.73%) | 100/100 (30.20%) | 63/100 (32.36%) |
| `IT_B` | `BASELINE_1T` | 1,920 | 348° | 28.69% | 26.40% | **28.26%** | 344° (27.86%) | 54/100 (26.25%) | 88/100 (25.51%) | 26/100 (27.01%) |
| `IT_B` | `DIAMETER_180` | 2,013 | 263° | 33.21% | 31.61% | **33.85%** | 359° (33.18%) | 53/100 (31.45%) | 88/100 (30.57%) | 21/100 (32.25%) |
| `PLANT_LINE_STEP` | `BASELINE_1T` | 2,962 | **21°** | 57.02% | **60.60%** | 41.24% | **21°** (60.60%) | **100/100** (41.43%) | **100/100** (40.72%) | **100/100** (41.96%) |
| `PLANT_LINE_STEP` | `DIAMETER_180` | 2,680 | **21°** | 70.79% | **69.21%** | 51.73% | **21°** (69.21%) | **100/100** (50.45%) | **100/100** (49.69%) | **100/100** (50.75%) |

On Track 2 (`canonical_steps.tsv`, `0/10` pass): `BASELINE_1T +5°` reaches `PARA_LINE_SHUF 99/100` & `ARC 100/100` but fails `PARA_SHUF_SYM` (`82/100` ZL, `89/100` IT); `DIAMETER_180 355°` gives `PARA_SHUF_SYM 83/100` ZL & `41/100` IT; all `90°`, `270°`, and `180°` steps fall well below `S = 0°` (with `BASELINE_1T 90°/180°` sitting at `0/100` `PARA_SHUF_SYM`).

## 5. Post-Run Diagnosis of Part 1 `DIAMETER_180` at `S = 355° (-5°)` (Why It Is an Artifact, Not a Step)

Two direct follow-up checks (read-only on `DIAMETER_180`, `50× WLINE_SHUF`, full `ZL_B`, `IT_B`, and `PLANT_WORD_STEP`) show that the `100/100` hit at `S = 355°` (and `ZL_B` Track 1 `S* = 359°`) is driven by fixed `j = 0` line-initial placement in `split A` combined with the stationary `S = 0°` peak:

| Corpus (`DIAMETER_180`) | Step `S` | Full line (`j = 0` in `split A`) | `no_j0` (`ln[1:]`, dropping first word of line) |
|---|---:|---|---|
| `ZL_B` | **0°** | **32.89%** vs 31.82% (`50/50`) | 31.75% vs 32.30% (`5/50`) |
| `ZL_B` | 359° (-1°) | 32.38% vs 31.08% (`50/50`) | 31.06% vs 31.65% (`3/50`) |
| `ZL_B` | **355° (-5°)** | **31.37%** vs 30.09% (`50/50`) | **30.50% vs 30.50% (`23/50`)** |
| `ZL_B` | +5° | 30.74% vs 30.21% (`46/50`) | 29.52% vs 30.60% (`1/50`) |
| `IT_B` | **0°** | **32.99%** vs 32.13% (`49/50`) | 31.76% vs 32.53% (`1/50`) |
| `IT_B` | 359° (-1°) | 32.07% vs 31.28% (`48/50`) | 30.95% vs 31.70% (`1/50`) |
| `IT_B` | **355° (-5°)** | **31.51%** vs 30.22% (`50/50`) | **30.21% vs 30.54% (`13/50`)** |
| `IT_B` | +5° | 30.91% vs 30.23% (`48/50`) | 29.56% vs 30.65% (`0/50`) |
| `PLANT_WORD_STEP` (`S = +21°`) | 0° | 51.90% vs 51.94% (`18/50`) | 51.97% vs 51.77% (`40/50`) |
| `PLANT_WORD_STEP` (`S = +21°`) | **21°** | **53.99%** vs 50.77% (`50/50`) | **54.93% vs 50.79% (`50/50`)** |

1. **Global peak is at `S = 0°`, not at `-5°`:** Stationary `S = 0°` beats `S = 355°` by `+1.52 pp` (`ZL_B`) and `+1.48 pp` (`IT_B`) — and `S = 0°` itself beats `49–50/50` `WLINE_SHUF` draws under `full`, showing that `WLINE_SHUF` already loses to real word order at zero step. On `PLANT_WORD_STEP`, the peak is strictly at `S = +21°` (`+2.09 pp` above `S = 0°`).
2. **Dropping `j = 0` wipes the excess completely:** In `full`, line-initial word `j = 0` always sits in `split A` (`j % 2 == 0`), whereas `WLINE_SHUF` and `LINE_DEAL` redistribute line-initial words across both parities. Dropping only `j = 0` (`no_j0: ln[1:]`) collapses real `S = 355°` to the null (`23/50` `ZL_B`, `13/50` `IT_B`) and moves `S = 0°/359°/+5°` below `WLINE_SHUF` (`0–5/50`; exact cause of the slight below-null shift under `no_j0` not further tested), while genuine planted stepping (`PLANT_WORD_STEP` at `S = +21°`) grows stronger (`54.93%`, `50/50`).

## 6. Limits & Uncovered Scope

- Directly closes constant-angle per-word (`delta_0(l) + j·S_word`) and per-line (`delta_0(p) + l·S_line`) stepping of inner disc `34` across all `359` non-zero integer steps on `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS = {whole, left, right}`, `CLEAN`) for both `BASELINE_1T` and `DIAMETER_180`.
- Does not cover variable/plaintext-driven per-word `delta` steps (where step size changes from word to word), fractional sub-degree steps not approximated by integer degrees over a line/paragraph, other disc groupings (`1|2|34`, `1|23|4`, `12|3|4`), or non-`box.wheel.thread` copying rules.
