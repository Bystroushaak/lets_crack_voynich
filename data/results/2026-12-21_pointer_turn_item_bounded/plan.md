# Pre-Registration Plan: Item-Bounded (`to_end`, `from_start`, `head_tail`) Reversible Pink-Pointer Machine on Physical `f57v` (I624)

**Date:** 2026-12-21  
**Allocated fact code:** `I624`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_item_bounded/pointer_turn_item_bounded.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 `4 × 17` letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Only the two `to_end` reversible-setting counts already published in `I622` (`R1x4 to_end = 1`, `Half_R1_02 to_end = 211`) are known prior to this commit; zero `from_start`, `head_tail`, `R3`, or cross-ring item-bounded counts, and zero manuscript evaluations of item-bounded pointer tables, were run before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the item-bounded gap opened by `I622` and left open in `I623`):** `I620`–`I623` refuted continuous cross-item clockwise copying (`L = 2`, `L = 3`, and minimal prefix-free `1–4` signs) under the pink `v` pointers, and `I622` Part A2 proved that `61–66%` of drawn Ring 1's excess collisions occur *across physical gaps between items* (`ro`, `yd`, `fo`, `vs`, `aro`), whereas stopping copy at item boundaries (`to_end`) placed opposite Ring-1 pointers (`Half_R1_02`) right at the length-matched dealt median (`211` vs `195.0`, `46/100`). `I624` asks: **if the writer respects the physical item boundaries drawn on `f57v` — copying from the pointer to the end of the item (`to_end`), from the start of the item to the pointer (`from_start`), or alternating `from_start` (head) and `to_end` (tail) (`head_tail`, the pointer-turn realization of `I290`'s head+tail word assembly) — does drawn `f57v` yield a reversible pointer machine that reads Currier B prose (either continuously across word boundaries or with a fixed corpus-wide word-start pointer reset) above length-matched dealt rings and perturbed crosses?**

## 1. Exact Item-Bounded Readout Modes and Configurations
For a ring whose physical items are `w_0, w_1, ...` and a glyph at position `pos ∈ {0, ..., len(w)-1}` inside item `w`:
1. **`to_end`:** output `w[pos:]` (from the pointed glyph to the end of that item; never crosses a gap).
2. **`from_start`:** output `w[:pos + 1]` (from the start of that item to the pointed glyph; never crosses a gap).
3. **`head_tail`:** alternating item halves across pointer turns — even turn slots (`p = 0`, or `p ∈ {0, 2}` for 4-pointer) output **`from_start`**, odd turn slots (`p = 1`, or `p ∈ {1, 3}` for 4-pointer) output **`to_end`**.

**Six physical pointer configurations (`Delta = 0`, excluding Ring 4 because `I621` proved Ring 4's `60` signs allow at most `15–16` distinct outputs per pointer, never `17`):**
- **2-pointer (alternating `p -> 1 - p` on every turn):**
  1. `Half_R1_02`: Ring 1 under opposite pink pointers `(P0, P2)` (`329.7°, 155.0°`).
  2. `Half_R3_13`: Ring 3 under opposite pink pointers `(P1, P3)` (`65.1°, 235.5°`).
  3. `Half_R1_R3_01`: Ring 1 under `P0` (`329.7°`), Ring 3 under adjacent `P1` (`65.1°`).
  4. `Half_R1_R3_02`: Ring 1 under `P0` (`329.7°`), Ring 3 under opposite `P2` (`155.0°`).
- **4-pointer (cycling `p -> (p + d) mod 4`, `d ∈ {+1, -1}`):**
  5. `R1x4`: `(1, 1, 1, 1)` under `(P0, P1, P2, P3)`.
  6. `R1_R3_alt`: `(1, 3, 1, 3)` under `(P0, P1, P2, P3)`.

Across all `28,800` `(schedule, h)` settings (`fixed`/`follow` × `4` quarter offsets × `3,600` `0.1°` stops), a setting is **step-reversible** iff every active pointer has `17` distinct output strings for the `17` Ring-2 letters.

**Built-in startup sanity checks:**
1. Exact `I622` reproduction: `Half_R1_02 / to_end == 211` and `R1x4 / to_end == 1`.
2. Exact 64-table `uint64` bitpacked `(seen1, seen2)` DP verification (checking both `admissible` [`count >= 1`] and `strictly_unique` [`count == 1`]) against a simple deterministic scalar DP on `500` `ZL_B` 2-word pairs × `70` unique tables (`100%` exact match on both `admissible` and `unique`).

## 2. Part A: Item-Bounded Reversibility Geometry (`100×` Nulls)
For all `18` `(config, mode)` pairs (`6` configs × `3` modes), measure exact step-reversible setting count `n_rev` across `28,800` settings vs:
- **`100× DEALT_MATCHED`** (length-matched item permutations per ring keeping exact scanned `0.1°` sign middles fixed),
- **`100× PERTURBED_CROSS`** (real `f57v` rings with `4` uniform random arm angles; `Half_*` reads the corresponding 2 arms of the perturbed cross).

## 3. Part B: Out-of-Sample Currier B Prose Evaluation (`odd → even`, `50×` Nulls)
- **Corpora:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion, `ch|sh|.` tokenization), split strictly `odd` (selection) -> `even` (evaluation).
- **Exact global selection across all unique reversible tables (`0` truncation) on every `(config, mode)` with `n_rev > 0` (any `n_rev = 0` row recorded explicitly as `0`):**
  1. **Continuous word-boundary mode (`H_item_bounded_cont`, PRIMARY):**
     - Each word in a consecutive within-line 2-word pair `(w1, w2)` must end cleanly on a turn boundary (no mid-piece split across spaces), and the active pointer carries continuously from the end of `w1` to the start of `w2` (`p_next = (p_end + d) mod K`).
     - Select the single global best `(table, d)` on `odd` folios by **`odd_2word_wb`** (admissible `count >= 1`, tie-breaking by `odd_2word_uniq` [`count == 1`], `odd_run_wb`, `odd_word_wb`).
     - Report held-out **`even_2word_wb`** (PRIMARY), **`even_2word_uniq`** (`count == 1`), **`even_run_wb`** (complete held-out runs), and **`even_2word_ord`** (`20×` within-line word-order shuffles, plus spot-checking the first `5` `PERTURBED_CROSS` draws on the top `R1` and `R1+R3` rows to detect 1-step seam artifacts).
  2. **Fixed word-start reset mode (`H_item_bounded_reset`, SECONDARY):**
     - Every isolated word starts at ONE fixed corpus-wide starting pointer `p_0 ∈ {0..K-1}` (no free per-word pointer choice) and advances `(p + d) mod K` within the word.
     - Select the single global best `(table, p_0, d)` on `odd` folios by **`odd_word_reset`** (admissible, tie-breaking by `odd_word_reset_uniq`), and evaluate held-out **`even_word_reset`**, **`even_word_reset_uniq`**, and core words (`qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`, `daiin`).
- **Nulls (`50×` each):** Full exact refitting on `odd` folios across all unique reversible tables for `50× DEALT_MATCHED` and `50× PERTURBED_CROSS`.

## 4. Calibrated Positive Planted Controls
Deterministic table selection order on real `f57v` (first with `n_rev > 0`): `Half_R1_R3_02 / head_tail` -> `Half_R1_02 / head_tail` -> `Half_R1_02 / to_end`.
1. **`PLANT_IB_CONT`:** `500` odd + `500` even synthetic lines (`70%` wheel lines of `7–10` continuous alternating turns segmented into `3–5` words at turn boundaries + `30%` Currier B OOV lines). Report exact `unique_parse` rate on `1,000` generated wheel lines given `p_0`.
   - **Control gate:** Blind `odd_2word_wb` search must recover the planted table (exact table equivalence), clear `>= 49/50` vs BOTH nulls on `even_2word_wb`, `even_2word_uniq`, and `even_run_wb`, and beat `20/20` word-order shuffles.
2. **`PLANT_IB_RESET`:** `500` odd + `500` even synthetic lines (`70%` wheel lines of `3–5` words, each word `2–3` turns starting strictly from fixed `p_0 = 0` + `30%` Currier B OOV lines).
   - **Control gate:** Blind `odd_word_reset` search must recover the planted table and `p_0 = 0` and clear `>= 49/50` vs BOTH nulls on `even_word_reset` and `even_word_reset_uniq`.

## 5. Pre-Registered Decision Criteria
(Strict `>= 49/50` per null to account for the `18` `(config, mode)` rows.)
- **`H_item_bounded_cont` passes** iff `PLANT_IB_CONT` passes its full control gate AND any `(config, mode)` simultaneously:
  1. Beats `>= 49/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out **`even_2word_wb`** in BOTH `ZL_B` and `IT_B`; **AND**
  2. Beats `>= 19/20` within-line word-order shuffles (`even_2word_ord`) in BOTH `ZL_B` and `IT_B` with excess exceeding the `5` spot-checked `PERTURBED_CROSS` draws.
- **`H_item_bounded_reset` passes** iff `PLANT_IB_RESET` passes its full control gate AND any `(config, mode)` beats `>= 49/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out **`even_word_reset`** in BOTH `ZL_B` and `IT_B`.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_item_bounded.py`
- `item_bounded_geometry.tsv`
- `item_bounded_currier_b.tsv`
- `README.md`
