# Plan — Multi-Word `sh` Carry-and-Cancel State Trace in Currier B (`2026-12-21_sh_multiword_latch`, I612)

Pre-registered before writing code in this directory. Directly extends the 1-word forward `sh → qo` trace of [I605](../2026-12-19_sh_forward_qo/README.md) and the prefix-tendency audit of [I609](../2026-12-20_state_layer_and_decryption/README.md).

## 1. Scope and Wheel Disclosure

This experiment measures a **text-level multi-word state trace** across word sequences in `ZL`, `IT`, and agreed `ZL∩IT` (Currier B and Currier A). It **does not call `box.wheel`** and does not test physical `f57v` ring geometry; any physical half-turn interpretation is kept strictly as a structural motivation verified on a standalone synthetic 1-bit flip-flop control. In line with project axioms, cross-word correlations here are treated strictly as a **state trace**, not as a direct test of plaintext message continuity.

## 2. Specific Multi-Word State Predictions to Test

Starting from the 1-step `sh → qo` excess (`I605`, `I609`), test whether `sh` behaves like a **carried 1-bit switch** across multiple words in Currier B (comparing `P(qo- | next gallows ∈ {k, t, p, f})` under `500×` within-stratum permutations stratified by `(page, prev_last, cur_gal)` and by exact intervening word `w1`, excluding adjacent identical words `w0 == w1` and line-initial `i = 0` triggers):

1. **Carry across an ordinary word `X` (`d = 2`, unconsumed):** `sh · X · G` vs `ch · X · G`, where `X` is neither a gallows word (`qo-/o-/bare` + `k/t/p/f`) nor `ch-/sh-`.
2. **Discharge on gallows or `ch-` (`d = 2`, consumed/cleared):** `sh · GAL · G` vs `ch · GAL · G`, and `sh · ch · G` vs `ch · ch · G`.
3. **Double-`sh` cancellation (`d = 2`, `sh · sh · G`):** `sh · sh · G` vs `nonsh · sh · G` and vs `ch · sh · G`, stratified both by `(page, w1_end, cur_gal)` and by **exact second word `w1`**, plus all 10 predecessor classes `w0 → sh → G` and internal `sh` (`int_sh → sh → G` vs `int_ch → sh → G`).
4. **4-word carry-then-cancel vs. discharge-then-rearm predictions:** `sh · X · sh · G` vs `ch · X · sh · G` (predicted lower) and `sh · GAL · sh · G` vs `ch · GAL · sh · G` (predicted high).
5. **Maximal consecutive `sh`-run length `k = 1, 2, 3, 4` before `G`:** report exact counts and folio/line citations (checking whether sample size at `k >= 3` permits any claim beyond `k = 2`).
6. **`{qo, o, BARE}` channel specificity:** check whether the switch shifts `o- ↔ qo-` while leaving bare `k/t/p/f` unchanged.
7. **`qo` vs `o` persistence across `X` vs adjacent (`qo · G` vs `o · G`, `qo · X · G` vs `o · X · G`, and `qo · sh · G` vs `o · sh · G`)** and **backward direction controls** (does a gallows word *before* `sh · sh` vs `ch · sh` or before `sh · X` vs `ch · X` show the same shift?).
8. **Stability splits:** test separately on `ZL B`, `IT B`, firm `ZL∩IT B`, Currier A (`ZL A`, `IT A`, `ZL∩IT A`), `odd` vs `even` Currier B folios, and individual Currier B hands (`Hand 2`, `Hand 3`, `Hand 5`).

## 3. Positive and Negative Controls

- **Negative 1-step Markov control (no multi-word state):** generate `20×` synthetic Currier B corpora from the empirical 1-word transition probabilities `P(class/word_i | class/word_{i-1})` within each page (preserving the exact `I605` 1-step `sh → qo` and `I90/I145` ending seam, with zero memory beyond 1 word) and verify that `sh · X · G`, `sh · sh · G` (at exact `w1`), and `sh · X · sh · G` all collapse to `~0 pp`.
- **Positive planted 1-bit flip-flop control:** generate synthetic Currier B-like word-class streams driven by an explicit 1-bit state `S ∈ {0, 1}` (`sh` toggles `S = 1 - S`, `ch`/gallows resets `S = 0`, `X` preserves `S`, gallows outputs `qo-` with probability `p_high` at `S = 1` vs `p_low` at `S = 0`), verifying that our pipeline recovers the exact 5-row signature (`+` on `d1`, `+` on `sh·X·G`, `0` on `sh·GAL·G` and `sh·ch·G`, `-` on `sh·sh·G` and `sh·X·sh·G`, `+` on `sh·GAL·sh·G`).

## 4. Pass / Falsification Criteria

- Passes (`✔` / `⚠` depending on secondary limits) only if in **both `ZL B` and `IT B`** (and consistent in `ZL∩IT B` and both odd/even halves):
  - `sh · X · G` exceeds `ch · X · G` under `(page, X_end, cur_gal)` stratification (`p <= 0.01`), while `sh · GAL · G` and `sh · ch · G` vanish (`|diff| < 5 pp`), AND
  - `sh · sh · G` (`w0 != w1`) drops below `nonsh · sh · G` under BOTH `(page, w1_end, cur_gal)` and exact-`w1` stratification (`p <= 0.01`), AND
  - the 1-step Markov negative control yields `~0 pp` on both, while the planted 1-bit flip-flop control reproduces both.
