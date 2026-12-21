# Pre-Registration Plan: Fixed-Angle Two-Position Thread Words (`180°` Diameter, `90°` Cross, and Pink-`v` Cross) on `box.wheel.thread` (`12|34`) (I629)

**Date:** 2026-12-21  
**Allocated fact code:** `I629`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_fixed_angle/thread_fixed_angle.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS`) and `box.wheel.arcs` (`meet`, `shifted`, `merged`) — exact glyph-span interval geometry of `I290`/`I296`/`I628`. Pink-`v` angles for `PINK_CROSS` come from `box.wheel.angle_rings.load()`.
- **Discovery honesty:** 100% blind pre-registration. Zero fixed-angle two-position thread profiles (`180°` diameter, `90°` cross, or pink-`v` cross) were computed or evaluated before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the remaining bound two-position branch left open by `I296` and `I628`):** `I628` refuted `I296`'s `qo/qok + 1-thread` paragraph carry while showing that *unconstrained* two-position splits (`GENERAL_2POS`) collapse `76–77%` of Currier B tokens to `360°` jokers. The remaining physically grounded way to bind the second thread position `theta_2` to the first `theta_1` in one sentence is a **fixed geometric angle `phi`** between them (`theta_2 = theta_1 + phi`): specifically, a **straight thread laid across the center of `f57v` (`phi = 180°` opposite ends of one diameter)**, a **perpendicular cross (`phi ∈ {0°, 90°, 180°, 270°}`)**, or the **drawn four-pink-`v` cross (`phi ∈ {arms[j] - arms[i]}`)**. Because `phi` fixes `theta_2` relative to `theta_1`, even a word whose `head` sits on outer disc `12` and whose `tail` sits on inner disc `34` retains a sharp `delta` arc rather than collapsing into a `360°` joker. Does fixed-angle two-position thread reading recover a shared physical `12|34` turn `delta` that carries across lines of Currier B paragraphs on non-repeated word types above `ARC_SHIFT`, `LINE_DEAL`, and symmetric `PARA_SHUF_SYM`?

## 1. Exact Continuous Interval Algebra (`theta_2 = theta_1 + phi`)
For any word `w` and nonempty EVA-unit split `w = head + tail` (`1 <= k <= len(units) - 1`, splitting on `c[ktpf]h|ch|sh|.`):
- Let `P_head = thread.disc_pairs(comps(head), PROTOTYPE_CUTS, grouping="12|34")` and `P_tail = thread.disc_pairs(comps(tail), PROTOTYPE_CUTS, grouping="12|34")`. Each pair `(A, B)` gives the exact continuous interval `A` of `theta` on disc `12` (`None` if disc `12` unused) and `B` of `theta - delta` on disc `34` (`None` if disc `34` unused).
- At fixed offset `phi`, `tail` at `theta_2 = theta_1 + phi` constrains `theta_1` to `(shifted(A_2, -phi), shifted(B_2, -phi))`. Combining `(A_1, B_1) ∈ P_head` and `(A_2, B_2) ∈ P_tail`:
  - `A = combine(A_1, shifted(A_2, -phi))` (`meet` if both non-`None`, else whichever is non-`None`; invalid if `meet` is `None`).
  - `B = combine(B_1, shifted(B_2, -phi))` (same rule).
  - If valid: allowed `delta` is `True` (`360°`) when `A is None` or `B is None`, else exact continuous arc `arc(A[0] - B[1], A[1] - B[0])`.
- **Four physical fixed-angle profiles (rasterized onto the `1°` grid `delta ∈ {0..359}`):**
  1. **`DIAMETER_180`:** Strictly `phi = 180°` (opposite ends of a straight thread across the center).
  2. **`DIAMETER_0_180`:** Union of `BASELINE_1T` (`phi = 0°`, same end of the thread) and `DIAMETER_180` (`phi = 180°`, opposite end of the same straight thread).
  3. **`CROSS_90`:** Union of `BASELINE_1T` and `phi ∈ {90°, 180°, 270°}` (two perpendicular threads across the center).
  4. **`PINK_CROSS`:** Union of `BASELINE_1T` and the non-zero pairwise differences `{ (arms[j] - arms[i]) mod 360 }` of the `4` drawn pink `v` pointers (`329.7°, 65.1°, 155.0°, 235.5°`).

**Built-in startup sanity checks:**
1. Exact `I290` check (`qokeeody` and `qokeody` active at `delta = -30°` in `BASELINE_1T` and `DIAMETER_0_180`).
2. Exact algebra check at `phi = 0°`: verify that for a sample of `200` words, combining `(A_1, B_1)` and `(A_2, B_2)` at `phi = 0°` agrees with `1-thread` two-piece geometry (never producing turns impossible for the single thread at `phi = 0°`, and strictly tightening `GENERAL_2POS`).

## 2. Out-of-Sample Paragraph Coherence, Symmetric `PARA_SHUF_SYM`, and Nulls (`100×`)
- **Corpora:** `ZL_B` and `IT_B` Currier B paragraphs (`box.sources.pages(..., language="B")`, `p.paragraphs`, excluding `f57v`, `f66r`, uncertain words).
- **Part A (Profile shares):** Report exact token shares (`0°` impossible, `1–359°` `delta`-informative with mean arc width, `360°` joker) for all `4` fixed-angle profiles (plus `BASELINE_1T`).
- **Part B (Paragraph coherence & carry on strictly `delta`-informative tokens `1 <= sum(mask) <= 359`):**
  - `para_best_cov`, `line_best_cov`, `adj_carry_diff` (`l -> l+1` excluding types in line `l`), and **`para_carry_diff` (PRIMARY)** (`split A` odd-indexed lines `->` `split B` even-indexed lines excluding word types appearing in `split A`).
  - **Three `100×` nulls:**
    1. **`ARC_SHIFT` (`100×`):** Independent uniform circular shift per word type.
    2. **`LINE_DEAL` (`100×`):** Deal tokens among lines of the same page preserving exact paragraph/line lengths.
    3. **`PARA_SHUF_SYM` (`100×`, symmetric `diff_word` conditioning — fixing `I628`'s negative selection bias):** When evaluating permuted turn `delta_q*` (fitted to `split A(q)` of another paragraph `q`) on `split B(p)`, exclude from `split B(p)` the word types appearing in **`split A(q)`** (the training set of `delta_q*`, identically to how real `delta_p*` excludes `split A(p)`!), removing the asymmetric negative bias observed in `I628` while still excluding all repeated-word leakage. (We also report standard `PARA_SHUF` alongside `PARA_SHUF_SYM` for full continuity with `I628`.)

## 3. Calibrated Positive Planted Control (`PLANT_DIAMETER_PARA`)
Built directly on the exact `ZL_B` folio/paragraph/line skeleton using `box.wheel.thread`:
- Assign each paragraph `p` an independent uniform random turn `delta_p ∈ {0..359}`.
- Replace `85%` of words with real `ZL_B` `delta`-informative word types active at `delta_p` (`50%` from `DIAMETER_180` words + `50%` from `BASELINE_1T` words, frequency-weighted), and keep `15%` real Currier B OOV words.
- **Control gate:** `PLANT_DIAMETER_PARA` MUST clear **`>= 98/100`** against ALL THREE nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF_SYM`) on **`para_carry_diff`** AND **`adj_carry_diff`** for BOTH `DIAMETER_180` and `DIAMETER_0_180` (verifying full detection power for straight-thread two-position reading on the exact `box.wheel.thread` width).

## 4. Pre-Registered Decision Criterion (`H_fixed_angle_thread`)
Passes iff `PLANT_DIAMETER_PARA` passes its full control gate AND any of the `4` fixed-angle profiles (`DIAMETER_180`, `DIAMETER_0_180`, `CROSS_90`, `PINK_CROSS`) simultaneously clears **`>= 98/100`** against ALL THREE nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF_SYM`) on **`para_carry_diff`** in BOTH `ZL_B` and `IT_B` (with any profile whose positive control misses the gate marked `not evaluable`).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_fixed_angle.py`
- `fixed_angle_profiles.tsv`
- `fixed_angle_carry.tsv`
- `README.md`
