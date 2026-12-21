# Pre-Registration Plan: Two-Position Thread Words (`12|34`, `qo/qok` Anchor + General Two-Position Profile) on `box.wheel.thread` (I628)

**Date:** 2026-12-21  
**Allocated fact code:** `I628`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_two_position/thread_two_position.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`PROTOTYPE_CUTS = {whole, left, right}`, `grouping = "12|34"`, `same = CLEAN`, `RINGS = ALL_RINGS` — the exact glyph-span thread geometry and unit-tested `I290` engine used in `I296`, `2026-11-08_thread_envelope`).
- **Discovery honesty:** 100% blind pre-registration. Zero two-position thread profiles, `qo/qok + 1-thread` paragraph carry metrics, or `ARC_SHIFT` / `LINE_DEAL` / `PARA_SHUF` evaluations of two-position words were run before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the open limit of `I296`, distinct from `I425`/`I426`):** `I296` (`2026-11-08_thread_envelope`) refuted `I290`'s `12|34` thread rule for *one-thread* words (finding no turn carry between neighbouring lines: `1,390/3,923` vs `1,360.7`), but explicitly left **two-position thread words** open because its one-thread gauge was blind to them (*"holds for words from one position of the thread, open for words of two positions ... Words in `qo-` mostly want two thread positions (`qo` or `qok` from `qokar` and the rest elsewhere)"*). Later `I425` tested `o`-omission and narrow end windows without a planted control or paragraph `delta` carry, and `I426` tested `qok-` as one fixed place with a per-word inner-disc turn (again without a planted control or shared paragraph `delta`). `I628` directly measures two-position thread words on the exact same `box.wheel.thread` glyph-span width across all Currier B paragraphs (`ZL_B` and `IT_B`) with a calibrated two-position paragraph-turn planted control (`PLANT_TWO_POS_PARA`), testing:
  1. **`QO_PLUS_1THREAD` (PRIMARY):** `I296`'s specific two-position mechanism — `qo-` words decomposed as `qo` or `qok` (from `r1:qokar` at thread position 1) plus the remainder spelled from ONE `12|34` thread position at turn `delta`, evaluated both on `qo-` words alone (`QO_ONLY`) and jointly with one-thread `non-qo` words (`JOINT_QO_1T`).
  2. **`GENERAL_2POS` (SECONDARY):** General two-position decomposition `w = head + tail` (every nonempty split `1 <= k <= len(w)-1`, intersecting `one_thread_turns(head)` and `one_thread_turns(tail)` under `12|34` `PROTOTYPE_CUTS`) — first quantifying what fraction of Currier B tokens collapse to trivial `360°` (`True`, independent of `delta` because `head` and `tail` can sit on separate discs at independent thread angles), and then evaluating turn coherence and paragraph carry on all words retaining a non-trivial `delta` arc (`0° < width < 360°`).

## 1. Exact `box.wheel.thread` Definitions (`12|34`, `PROTOTYPE_CUTS`, `CLEAN`)
Using `box.wheel.thread.compositions` and `box.wheel.thread.one_thread_turns(..., grouping="12|34", cuts=PROTOTYPE_CUTS)` on the `1°` grid `delta ∈ {0, 1, ..., 359}`:
- **Built-in `I290` sanity check:** Verify that `qokeeody` and `qokeody` both pass `one_thread_turns` around `delta = -30°` (`330°`) in `box.wheel.thread` (exact reproduction of `I290`/`I296`).
- For every unique Currier B word type `w` (evaluated via `box.sources.pages(tr, language="B")` with `p.paragraphs`, excluding `f57v`, `f66r`, and uncertain words):
  1. **`T_1T(w)`:** Exact `1-thread` `delta` mask (`bool[360]`) from `one_thread_turns(w, "12|34", cuts=PROTOTYPE_CUTS)`.
  2. **`T_QO(w)`:** For words starting with `qo` (or `qok`, len `> 2`), the union of `T_1T(w[2:])` (strip `qo`) and, when starting with `qok` (len `> 3`), `T_1T(w[3:])` (strip `qok`), also unioned with `T_1T(w)` if `w` itself is a non-trivial 1-thread word (wait — cleanly: **`QO_ONLY`** uses strictly the stripped `qo`/`qok` remainder `T_1T(rest)` for `qo-` words that are NOT already 1-thread `True`; **`JOINT_QO_1T`** uses `T_1T(w)` on `non-qo` words and `T_1T(w) | T_QO_strip(w)` on `qo-` words!).
  3. **`T_2POS(w)`:** Union over all nonempty splits `w = head + tail` (`1 <= k <= len(w) - 1`) of `T_1T(head) & T_1T(tail)`.
- **Active `delta`-informative tokens:** A token contributes to turn-coherence and carry metrics iff its mask `M(w)` is **strictly non-trivial** (`1 <= M(w).sum() <= 359`, i.e., neither impossible `0°` nor a `360°` joker that matches every `delta`). The exact shares of `0°` (impossible), `1–359°` (`delta`-informative), and `360°` (joker) tokens are reported explicitly for all three profiles (`QO_ONLY`, `JOINT_QO_1T`, `GENERAL_2POS`), plus `BASELINE_1T` (`I296` baseline for direct comparison).

## 2. Out-of-Sample Paragraph Coherence & Carry Metrics (Currier B, `ZL_B` & `IT_B`)
Across all Currier B paragraphs with `>= 2` lines (`p.paragraphs`, excluding `f57v`, `f66r`):
1. **`para_best_cov`:** Fraction of `delta`-informative tokens in each paragraph covered by the single best `delta ∈ {0..359}` of that paragraph (averaged across all tokens).
2. **`para_carry_oos` (PRIMARY):** Strict alternating-line within-paragraph split — select the single best `delta_p*` on the odd-indexed lines (`split A`: `0, 2, 4, ...`) of paragraph `p`, and evaluate coverage **blindly** on the even-indexed lines (`split B`: `1, 3, 5, ...`) of that same paragraph `p` (reporting both all tokens and **`diff_word`**, excluding word types that also appeared in `split A` of that paragraph so exact word repetitions cannot inflate carry!).
3. **`adj_carry_diffword`:** Adjacent-line carry within paragraphs — select best `delta_l*` on line `l`, evaluate blindly on line `l + 1` of the same paragraph **strictly on word types absent from line `l`** (`diff_word`, removing repeated-word carry).
4. **`line_best_cov`:** Single-line best-`delta` coverage (direct counterpart of `I296`'s `66.8%` line measure).

## 3. Three Independent Null Controls (`100×` Each)
1. **`ARC_SHIFT` (`100×`, `I296` H2):** Circularly shift each unique word type's `360`-bit `delta` mask by an independent uniform random angle `u_type ∈ {0..359}` (preserves `100%` of word repetitions, arc widths, line/paragraph structure, and folio vocabulary; destroys shared physical `delta` across distinct word types).
2. **`LINE_DEAL` (`100×`, `I296` line-against-page):** Randomly deal tokens among the lines of the same page preserving exact line lengths (preserves `100%` of folio vocabulary and page drift `I112`).
3. **`PARA_SHUF` (`100×`, for `para_carry_oos`):** Randomly permute the `split A`-fitted `delta_p*` assignments across paragraphs (`delta_{pi(p)}*`) and re-evaluate `split B` — directly testing whether `delta_p*` is specific to paragraph `p` rather than a corpus-wide attractor like `I298`'s `-113°`.

## 4. Calibrated Positive Planted Control (`PLANT_TWO_POS_PARA`, Exact Same Thread Width)
Built directly on the real `ZL_B` folio/paragraph/line-length skeleton using `box.wheel.thread`:
- Assign each paragraph `p` an independent uniform random physical turn `delta_p ∈ {0..359}`.
- Replace `85%` of words in paragraph `p` with real `ZL_B` word types sampled from the pool of `delta`-informative types active at `delta_p` (matching real Currier B's `qo-` word rate using `QO_ONLY` words whose `qo`/`qok`-stripped remainder is `1-thread` active at `delta_p`, and `non-qo` words from `1-thread` active at `delta_p`), and keep `15%` real Currier B OOV words.
- **Control gate:** `PLANT_TWO_POS_PARA` MUST clear **`>= 98/100`** against ALL THREE nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF`) on **`para_carry_oos` (both all and `diff_word`)** AND **`adj_carry_diffword`** for BOTH `QO_ONLY` and `JOINT_QO_1T`, verifying that the two-position gauge has full detection power at the exact `box.wheel.thread` width where `I296`'s one-thread gauge was blind.

## 5. Pre-Registered Decision Criterion (`H_two_pos_thread`)
Passes iff `PLANT_TWO_POS_PARA` passes its full control gate AND any of the three two-position profiles (`QO_ONLY`, `JOINT_QO_1T`, `GENERAL_2POS`) simultaneously clears **`>= 98/100`** against ALL THREE nulls (`ARC_SHIFT`, `LINE_DEAL`, `PARA_SHUF`) on **`para_carry_oos` (`diff_word`)** in BOTH `ZL_B` and `IT_B`.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_two_position.py`
- `two_position_profiles.tsv`
- `two_position_carry.tsv`
- `README.md`
