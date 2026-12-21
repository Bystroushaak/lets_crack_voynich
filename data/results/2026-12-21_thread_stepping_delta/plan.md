# Pre-Registration Plan: Constant Per-Word & Per-Line Disc Stepping (`delta_0 + j·S_word` and `delta_0 + l·S_line`) on `box.wheel.thread` (`12|34`) (I630)

**Date:** 2026-12-21  
**Allocated fact code:** `I630`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_stepping_delta/thread_stepping_delta.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`) and `box.wheel.arcs` (`meet`, `shifted`, `merged`) — the exact glyph-span interval geometry of `I290`/`I296`/`I628`/`I629`.
- **Discovery honesty:** 100% blind pre-registration. Zero stepping-`delta` scores on `box.wheel.thread` were computed or inspected before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the static-`delta` gap across `I296`, `I628`, and `I629`):** Every prior test on `box.wheel.thread` (`I296`, `I628`, `I629`) assumed that the relative turn `delta` of inner disc `34` stays *stationary* (`S = 0°`) across an entire line or paragraph. If the scribe instead advanced inner disc `34` by a constant physical step `S != 0°` after every word along a line (`delta(l, j) = (delta_0(l) + j · S_word) mod 360`) or after every line of a paragraph (`delta(p, l) = (delta_0(p) + l · S_line) mod 360`) — for example by `±1` place of Ring 2 (`≈ ±5°`), a quarter turn (`±90°`), a half turn (`180°`), or any other fixed angle `S ∈ {1°..359°}` — then all stationary `S = 0°` carry tests (`I296`, `I628`, `I629`) would be blind by construction (e.g. a `180°` per-line step puts odd and even lines in exact anti-phase). Under both sharp thread profiles (`BASELINE_1T` and `DIAMETER_180`), does blind `odd → even` folio selection over all `359` non-zero steps `S ∈ {1°..359°}` — or direct evaluation of the `5` canonical physical steps `S ∈ {+5°, -5°, +90°, -90°, 180°}` — recover constant per-word or per-line stepping on Currier B above order-destroying and arc/deal nulls?

## 1. Thread Profiles & Exact Stepping Algebra
Both tested profiles are the two sharp `box.wheel.thread` (`12|34`, `PROTOTYPE_CUTS`, `CLEAN`) profiles verified in `I629` (rasterized to `1°` masks `M(w) ∈ {0, 1}^{360}`):
1. **`BASELINE_1T`:** Single-thread words (`47.5–48.8%` `delta`-informative, mean width `94.4–94.8°`).
2. **`DIAMETER_180`:** Fixed `180°` straight-diameter two-position words (`theta_2 = theta_1 + 180°`; `50.5–52.0%` `delta`-informative, mean width `107.8–108.2°`).

Only strictly `delta`-informative tokens (`1 <= sum(M(w)) <= 359`) enter the carry scores. For any constant step `S ∈ {0..359}`:
- A word `w` at step index `t` (`t = j` word position within a line in Part 1; `t = l` line index within a paragraph in Part 2) constrains the initial turn `delta_0` to the backward-shifted mask `M_shifted(w, t, S)[d] = M(w)[(d + t · S) mod 360]`.

**Built-in startup sanity checks:**
1. Exact `I290` & rasterizer check (`qokeeody` and `qokeody` active at `delta = -30°` in `BASELINE_1T`, fast rasterizer 100% exact against `thread.turns`).
2. Exact vectorized vs. scalar tie-averaged score verification on `20` random steps `S ∈ {0..359}` for both Part 1 (`line_carry_diff`) and Part 2 (`para_carry_diff`) (`max |vec - scalar| < 1e-12`).

## 2. Part 1 — Per-Word Stepping Along a Line (`delta(l, j) = delta_0(l) + j · S_word`)
- **Corpora:** `ZL_B` and `IT_B` Currier B lines (`box.sources.pages(..., language="B")`, `p.paragraphs`, excluding `f57v`, `f66r`, uncertain words), split strictly by folio parity (`odd` folios = training for `S_word*`, `even` folios = held-out evaluation).
- **Metric (`line_carry_diff(S)`):** Within each line `l` (indexing words `j = 0, 1, ..., len(l)-1` across ALL words on the line including non-informative tokens so physical word steps `j` are preserved), split strictly `delta`-informative tokens into `split A` (even indices `j % 2 == 0`) and `split B_diff` (odd indices `j % 2 == 1` whose word type does NOT appear in `split A` of line `l`). Fit `delta_0*(l, S) = argmax_d sum_{i in A(l)} M(w_i)[(d + j_i · S) mod 360]` (averaging uniformly over tied argmax angles `d`), and evaluate the hit rate on `split B_diff`.
- **Two evaluation tracks:**
  1. **Blind full-circle search (`S_word ∈ {1..359}`):** Pick `S_word* = argmax_{S in 1..359} line_carry_diff_odd(S)` on `odd` folios; evaluate `line_carry_diff_even(S_word*)` on `even` folios.
  2. **Canonical 5-step direct check (`S ∈ {+5°, 355° [-5°], +90°, 270° [-90°], 180°}`):** Evaluate directly on full Currier B (`odd + even`, no search over `359` angles).
- **Three `100×` nulls (each performing identical blind `odd → even` `S_word*` selection on Track 1, and identical evaluation on Track 2):**
  1. **`WLINE_SHUF` (`100×`):** Independently permute word order within every line (preserves exact line vocabulary, line lengths, and any stationary `S = 0°` turn; destroys only non-zero word stepping `S_word != 0`).
  2. **`ARC_SHIFT` (`100×`):** Independent uniform circular shift per word type.
  3. **`LINE_DEAL` (`100×`):** Deal tokens among lines of the same page preserving exact line lengths.

## 3. Part 2 — Per-Line Stepping Along a Paragraph (`delta(p, l) = delta_0(p) + l · S_line`)
- **Metric (`para_carry_diff(S)`):** Within each paragraph `p` (indexing lines `l = 0, 1, ..., len(p)-1`), split strictly `delta`-informative tokens into `split A` (even line indices `l % 2 == 0`) and `split B_diff` (odd line indices `l % 2 == 1` whose word type does NOT appear in `split A` of paragraph `p`). Fit `delta_0*(p, S) = argmax_d sum_{i in A(p)} M(w_i)[(d + l_i · S) mod 360]` (averaging uniformly over ties) and evaluate hit rate on `split B_diff`.
- **Two evaluation tracks:**
  1. **Blind full-circle search (`S_line ∈ {1..359}`):** Pick `S_line*` on `odd` folios; evaluate on `even` folios.
  2. **Canonical 5-step direct check (`S ∈ {+5°, 355° [-5°], +90°, 270° [-90°], 180°}`):** Evaluate directly on full Currier B.
- **Three `100×` nulls (with identical blind `odd → even` `S_line*` selection on Track 1):**
  1. **`PARA_LINE_SHUF` (`100×`):** Independently permute the order of lines within every paragraph (preserves exact lines, exact paragraph membership, and any stationary `S = 0°` paragraph turn; destroys only progressive per-line stepping `S_line != 0`).
  2. **`ARC_SHIFT` (`100×`):** Independent uniform circular shift per word type.
  3. **`PARA_SHUF_SYM` (`100×`):** Symmetric cross-paragraph turn permutation (evaluating `delta_0*(q, S)` on `split B(p)` excluding types in `split A(q)`, matching `I629`).

## 4. Calibrated Positive Planted Controls
Built directly on the exact `ZL_B` folio/paragraph/line/word-count skeleton (`box.wheel.thread`, `85%` wheel [`50% BASELINE_1T + 50% DIAMETER_180`] / `15%` real Currier B OOV):
1. **`PLANT_WORD_STEP` (`S_word = +21°` — `4` clicks of Ring 2, order `120`, invisible to stationary `S = 0°`):** Each line `l` gets an independent uniform random `delta_0(l) ∈ {0..359}`, and word `j` is drawn from real `ZL_B` `delta`-informative types active at `(delta_0(l) + j · 21) mod 360`.
   - **Control gate:** Must blindly recover `S_word*` within `±2°` of `21°` on `odd` folios AND clear **`>= 98/100`** against ALL THREE nulls (`WLINE_SHUF`, `ARC_SHIFT`, `LINE_DEAL`) on `even` folios for BOTH `BASELINE_1T` and `DIAMETER_180` (also reporting stationary `S = 0°` to confirm `S = 0°` blindness).
2. **`PLANT_LINE_STEP` (`S_line = +21°`):** Each paragraph `p` gets an independent uniform random `delta_0(p) ∈ {0..359}`, and every wheel word on line `l` is drawn active at `(delta_0(p) + l · 21) mod 360`.
   - **Control gate:** Must blindly recover `S_line*` within `±2°` of `21°` on `odd` folios AND clear **`>= 98/100`** against ALL THREE nulls (`PARA_LINE_SHUF`, `ARC_SHIFT`, `PARA_SHUF_SYM`) on `even` folios for BOTH `BASELINE_1T` and `DIAMETER_180` (also reporting stationary `S = 0°`).

## 5. Pre-Registered Decision Criteria (`H_word_step` & `H_line_step`)
- **`H_word_step`** passes iff `PLANT_WORD_STEP` passes its full control gate AND on real Currier B either `BASELINE_1T` or `DIAMETER_180` either (a) clears **`>= 98/100`** against ALL THREE nulls (`WLINE_SHUF`, `ARC_SHIFT`, `LINE_DEAL`) on Track 1 (`even`-folio blind `S_word*`) in BOTH `ZL_B` and `IT_B`, OR (b) clears **`>= 99/100`** against ALL THREE nulls on any single canonical step `S ∈ {+5°, 355°, +90°, 270°, 180°}` (Track 2) in BOTH `ZL_B` and `IT_B`.
- **`H_line_step`** passes iff `PLANT_LINE_STEP` passes its full control gate AND on real Currier B either `BASELINE_1T` or `DIAMETER_180` either (a) clears **`>= 98/100`** against ALL THREE nulls (`PARA_LINE_SHUF`, `ARC_SHIFT`, `PARA_SHUF_SYM`) on Track 1 (`even`-folio blind `S_line*`) in BOTH `ZL_B` and `IT_B`, OR (b) clears **`>= 99/100`** against ALL THREE nulls on any single canonical step `S ∈ {+5°, 355°, +90°, 270°, 180°}` (Track 2) in BOTH `ZL_B` and `IT_B`.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_stepping_delta.py`
- `word_step_results.tsv`
- `line_step_results.tsv`
- `canonical_steps.tsv`
- `README.md`
