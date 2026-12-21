# Pre-Registration Plan: Dynamic Two-Disc (`12|34`) Relative Rotation (`Delta` per Folio, Paragraph, and Line) in Reversible Pink-Pointer Reading on Physical `f57v` (I625)

**Date:** 2026-12-21  
**Allocated fact code:** `I625`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_dynamic_delta/pointer_turn_dynamic_delta.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 `4 × 17` letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Only the static single-half reversible setting counts already published in `I621` (`L = 2`: `Half_R1_02 = 168`, `Half_R3_13 = 155`, `Half_R1_01 = 173`, `Half_R3_23 = 62`) and `I622` (`L = 3`: `Half_R1_02 = 10,351`, `Half_R3_13 = 1,134`) are known before this commit; zero dynamic-`Delta` (per-folio, per-paragraph, or per-line) evaluations were run before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the dynamic-`Delta` gap left open in `I621` and `I622`):** `I621` refuted a *single corpus-wide fixed* relative disc rotation `Delta` across all `103,680,000` `(schedule, h_out, Delta)` two-disc (`12|34`) settings at `L = 2`, and `I622` refuted `L = 3` at `Delta = 0`. Historically, however, a 15th-century two-disc cipher (Alberti, 1467) does not keep one fixed `Delta` for an entire book — the writer keeps one outer-disc setting `(schedule, h_out, d)` and turns the inner disc (`34`, here Ring 3 since Ring 4's `60` signs allow at most `15–16` distinct outputs per pointer as proved in `I621`) to a fresh reversible `Delta` per folio, per paragraph, or per line. `I625` uses **exact `12|34` algebraic factorization** across all `103,680,000` settings on `R1_R3_alt` `(1, 3, 1, 3)` and `R1_R3_pair` `(1, 1, 3, 3)` to test whether letting `Delta` change per folio/paragraph (`L = 2`, strict within-unit out-of-sample split) or per line (`L = 2` and `L = 3`, complete whole-run decoding) reads Currier B prose above length-matched dealt rings, perturbed crosses, and key/order shuffles.

## 1. Exact `12|34` Algebraic Factorization
For fixed copy width `L ∈ {2, 3}`, a string of length divisible by `L` decomposes into fixed `L`-sign blocks `b_0, b_1, ..., b_{m-1}`. For any outer-disc half setting `(schedule, h_out, d)`, inner-disc half setting `(schedule, h_in)` (defining `Delta = (h_in - h_out) mod 3600`), and starting pointer `p_0 ∈ {0, 1, 2, 3}`:
- The blocks visited by outer-disc (`R1`) pointers depend ONLY on `(schedule, h_out, d, p_0)` -> `out_ok(s, p_0, d, h_out)`.
- The blocks visited by inner-disc (`R3`) pointers depend ONLY on `(schedule, h_in, d, p_0)` -> `in_ok(s, p_0, d, h_in)`.
- Exact factorization: `full_ok(s, p_0, d, h_out, h_in) == out_ok(s, p_0, d, h_out) AND in_ok(s, p_0, d, h_in)`.
- Consequence for per-line dynamic `Delta`: a complete line `R` is decodable by AT LEAST ONE reversible `Delta_line` under `(schedule, h_out, d)` iff:
  `exists p_0 in {0..3}: out_ok(R, p_0, d, h_out) AND any_in_ok(schedule, p_0, d, R)`
  where `any_in_ok(schedule, p_0, d, R) = OR_{h_in in rev_in(schedule)} in_ok(R, p_0, d, h_in)` — exact across all `103,680,000` settings with zero approximation.

**Built-in startup sanity checks:**
1. Exact `I621` `L = 2` half-counts (`Half_R1_02 = 168`, `Half_R3_13 = 155`, `Half_R1_01 = 173`, `Half_R3_23 = 62`) and `I622` `L = 3` half-counts (`Half_R1_02 = 10,351`, `Half_R3_13 = 1,134`).
2. Exact factorization equivalence check: verify `out_ok & any_in_ok` against an unfactored explicit loop over all `(h_out, h_in)` pairs on `200` lines (`100%` exact match, `0` discrepancies).

## 2. Part 1: Per-Folio & Per-Paragraph Dynamic `Delta` (`L = 2`, Strict Within-Unit Split)
- **Corpora:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion, `ch|sh|.` tokenization), split `odd` folios (selection of global outer-disc `(schedule, h_out, d)`) -> `even` folios (out-of-sample evaluation).
- **Within-unit split (zero overfitting of `Delta_u`):** Each folio (or paragraph with `>= 2` clean runs) is split by alternating line index into **`split A`** (even line indices `0, 2, 4, ...`: selects the single best reversible inner-disc angle `Delta_u*` for unit `u`) and **`split B`** (odd line indices `1, 3, 5, ...`: strictly blind held-out evaluation of that unit under `Delta_u*` alone).
- **Outer-disc selection on `odd` folios:** Globally select the single `(schedule, h_out, d)` maximizing total held-out `split B` boundary-aligned consecutive 2-word pairs across all `odd` units (`sum_{u in odd} score_B(u | Delta_u*(A))`).
- **Held-out evaluation on `even` folios (4 rows: `R1_R3_alt`/`R1_R3_pair` × `folio`/`paragraph`):**
  1. **`even_B_2w` (PRIMARY):** Total consecutive 2-word pairs decoded on held-out `split B` of `even` units using each unit's `split A`-fitted `Delta_u*`, compared against **`50× DEALT_MATCHED`** and **`50× PERTURBED_CROSS`** (full exact refit of `(schedule, h_out, d)` and every `Delta_u*` on every null draw).
  2. **`UNIT_DELTA_SHUF` (`20×`):** Permute the fitted `Delta_u*` assignments randomly across the `even` units (`Delta_{pi(u)}*`) and re-evaluate `split B` — directly testing whether `Delta_u*` captures a unit-specific Alberti key rather than a single corpus-wide best `Delta`.

## 3. Part 2: Per-Line Dynamic `Delta` Whole-Run Decoding (`L = 2` & `L = 3`, All `103.68M` Settings)
- **4 rows:** `R1_R3_alt` and `R1_R3_pair` × `L = 2` and `L = 3`.
- **Outer-disc selection on `odd` folios:** Globally select the single `(schedule, h_out, d)` maximizing complete `odd` runs decodable by at least one reversible `Delta_line` (`odd_run_any_delta`, tie-breaking by `odd_2w_any_delta`).
- **Held-out evaluation on `even` folios (`1,216` `ZL_B`, `1,215` `IT_B` runs):**
  1. **`even_run_any_delta` (PRIMARY):** Exact count of complete held-out `even` runs decodable from first sign to last sign under at least one reversible `Delta_line`, vs **`50× DEALT_MATCHED`** and **`50× PERTURBED_CROSS`** (full exact refit on every draw).
  2. **`even_run_ord` (`20×` within-line word-order shuffles + spot-5 `PERTURBED_CROSS`):** Compare real `even_run_any_delta` against `20×` shuffles of word order within each held-out run (checking whether whole-line decodability reflects real word order rather than word-bag / seam coincidence).
  3. Report also `even_2w_any_delta` and the median number of distinct reversible `Delta_line` angles available per schedule (`n_in_sched`) to disclose any candidate-count asymmetry cleanly.

## 4. Calibrated Positive Planted Controls
1. **`PLANT_FOLIO_DELTA` (`L = 2`, `R1_R3_alt`):** `30` odd + `30` even synthetic folios, `10` lines/folio (`70%` wheel lines generated from one global fixed outer `h_out` and a fresh random reversible inner `Delta_f` per folio + `30%` Currier B OOV lines).
   - **Control gate:** Blind `odd` search recovers `(schedule, h_out, d)` (exact table equivalence), clears `>= 49/50` vs BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on `even_B_2w`, AND beats `20/20` `UNIT_DELTA_SHUF`.
2. **`PLANT_LINE_DELTA_L2` & `PLANT_LINE_DELTA_L3` (`R1_R3_alt`):** Each `500` odd + `500` even synthetic lines (`70%` wheel lines, each line generated with its own fresh random reversible `Delta_line` under one global fixed `h_out` + `30%` OOV lines).
   - **Control gate:** Blind `odd` search recovers `(schedule, h_out, d)`, decodes `>= 300/500` held-out `even` runs, clears `>= 49/50` vs BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on `even_run_any_delta`, AND beats `20/20` `even_run_ord`.

## 5. Pre-Registered Decision Criteria
- **`H_dynamic_delta_unit` (`per-folio` / `per-paragraph` `L = 2`) passes** iff `PLANT_FOLIO_DELTA` passes its full control gate AND any of the `4` rows simultaneously:
  1. Beats `>= 49/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on `even_B_2w` in BOTH `ZL_B` and `IT_B`; **AND**
  2. Beats `>= 19/20` `UNIT_DELTA_SHUF` in BOTH `ZL_B` and `IT_B`.
- **`H_dynamic_delta_line` (`per-line` whole-run `L = 2` & `L = 3`) passes** iff BOTH `PLANT_LINE_DELTA_L2` and `PLANT_LINE_DELTA_L3` pass their full control gates AND any of the `4` rows simultaneously:
  1. Beats `>= 49/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on `even_run_any_delta` in BOTH `ZL_B` and `IT_B`; **AND**
  2. Beats `>= 19/20` `even_run_ord` in BOTH `ZL_B` and `IT_B` with excess exceeding the `5` spot-checked `PERTURBED_CROSS` draws.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_dynamic_delta.py`
- `dynamic_delta_unit.tsv`
- `dynamic_delta_line.tsv`
- `README.md`
