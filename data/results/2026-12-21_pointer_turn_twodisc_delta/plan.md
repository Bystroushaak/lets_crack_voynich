# Pre-Registration Plan: Two-Disc Relative Rotation (`Delta ∈ [0°, 360°)`) on Astra's Reversible 2-Sign Pink-Pointer Machine (`I583`/`I620`) on Physical `f57v` (I621)

**Date:** 2026-12-21  
**Allocated fact code:** `I621`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_twodisc_delta/pointer_turn_twodisc_delta.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 `4×17` letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Zero 2-pointer ring distinctness scans (`H_1`, `H_3`, `H_4`), zero `Delta != 0` scans, and zero manuscript evaluations were executed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing `I620` Limit #2 and `I614` Limit #3):** In `I620`, extending Astra's `I583` turn-and-read-next-pink-pointer machine to Rings 1, 3, and 4 at **drawn relative ring alignment (`Delta = 0`)** yielded `0/28,800` reversible 2-sign settings on 5 of 6 extra-ring configs and `1/28,800` on `R1_R3_alt` (`fixed/Q2/h=109.8°`, `d=-1`), which met soft isolated-word admissibility (`8` free alignment choices/word) but failed completely across word boundaries (`1/1,216` whole runs, `4.63%` vs `4.68%` shuffled consecutive 2-word pairs). Under RemoteFox's physical two-disc `12|34` cut (outer disc carrying Ring 1 + Ring 2, inner disc carrying Ring 3 + Ring 4; cf. `I290` at `Delta ≈ -32°`), unlocking an arbitrary fixed relative disc offset `Delta ∈ [0°, 360°)` decouples the outer-ring mark `h_out = h_1` from the inner-ring mark `h_in = (h_1 + Delta) mod 3600`, expanding the search space from `28,800` to **`103,680,000`** `(schedule, h_out, Delta)` settings at `0.1°` resolution. `I621` exhaustively tests whether **any** relative disc phase `Delta` on `12|34` yields a reversible 2-sign pink-pointer reader that reads **continuous consecutive 2-word pairs and whole lines** in Currier B above length-matched dealt rings, perturbed crosses, and within-line word-order shuffles.

## 1. Four Two-Disc (`12|34`) Configurations and Built-In `I620` Sanity Checks
Each configuration assigns two pink pointers to outer Ring 1 (at mark `h_out`) and two pink pointers to an inner ring `r_in ∈ {3, 4}` (at mark `h_in = (h_out + Delta) mod 3600`):
1. **`R1_R3_alt`** = `(1, 3, 1, 3)` — alternating outer Ring 1 (`P0, P2`) and inner Ring 3 (`P1, P3`). **Sanity check:** its `Delta = 0` (`h_in == h_out`) slice MUST reproduce `I620`'s exact `1` reversible 2-sign setting `('fixed', 2, 1098)`.
2. **`R1_R3_pair`** = `(1, 1, 3, 3)` — two consecutive outer Ring 1 pointers (`P0, P1`), then two consecutive inner Ring 3 pointers (`P2, P3`).
3. **`R1_R4_alt`** = `(1, 4, 1, 4)` — alternating outer Ring 1 (`P0, P2`) and inner Ring 4 (`P1, P3`). **Sanity check:** its `Delta = 0` slice MUST reproduce `I620`'s exact `0` reversible 2-sign settings.
4. **`R1_R4_pair`** = `(1, 1, 4, 4)` — two consecutive outer Ring 1 pointers (`P0, P1`), then two consecutive inner Ring 4 pointers (`P2, P3`).

## 2. Exact Factored Search Over All `103,680,000` Settings
For each schedule `(g, o) ∈ {fixed, follow} × {0..3}`:
- A `(h_out, h_in)` setting is 17-way reversible on all 4 pointers iff BOTH outer pointers (`P_out`) have `17` distinct 2-sign outputs at `h_out` **AND** BOTH inner pointers (`P_in`) have `17` distinct 2-sign outputs at `h_in`.
- Enumerate the exact sets `H_out(g, o)` and `H_in(g, o)` across all `3,600` `0.1°` cells, reporting the exact total count of reversible `(g, o, h_out, Delta)` settings (`sum_{g,o} |H_out(g, o)| * |H_in(g, o)|`) and deduplicating identical 2-pointer output-set pairs (`uniq(H_out)` and `uniq(H_in)`).
- **Exact global optimization on `odd` folios (zero truncation):** For every `(g, o)` and pointer direction `d ∈ {+1, -1}`, each alignment `c ∈ {0..7}` (`4` starts × `2` pair-boundary phases) factors strictly into an outer-pointer condition on `h_out` and an inner-pointer condition on `h_in`. Using exact matrix upper bounds `UB = sum_c (A_c * w) @ B_c.T` with branch-and-bound exact bitset evaluation (`stop when UB + 1 <= best_exact`), find the **100% exact global maximum** on `odd` folios by:
  - Primary objective: **`odd_2word_fac`** (count of consecutive within-line 2-word pairs, concatenated without space, that are factor-admissible continuously across the word boundary), breaking ties by `odd_run_exact` (exact boundary-aligned whole runs) and `odd_word_exact4` (exact boundary-aligned even-length words of length `>= 4`).

## 3. Corpora, Fold Split, and Hard Held-Out Evaluation Metrics
- **Corpora:** `ZL_B` and `IT_B` Currier B prose lines from `box.sources.pages` (excluding `f57v`, `f66r`, and uncertain words; `Xch` bench expansion `c([ktpf])h -> \1ch`, tokenized by `ch|sh|.`, matching `I583`/`I620`), split strictly by numeric folio parity `odd` (selection) vs `even` (out-of-sample evaluation).
- **Held-out metrics on `even` folios (fixing the soft isolated-word metric of `I620`):**
  1. **`even_2word_fac` (PRIMARY):** Count of consecutive within-line 2-word pairs (concatenated without space) admissible continuously across the space under the `odd`-selected `(g, o, d, h_out, h_in)` table.
  2. **`even_2word_ord` (cross-word order test):** Compare `even_2word_fac` on recorded adjacent word pairs against **`20×` within-line word-order shuffles** on the same `even` runs (computing `real - shuf_mean` and `real > shuf` out of `20`). A genuine continuous reader must exceed shuffled word order (`I620`'s `R1_R3_alt` scored `4.63%` real vs `4.68%` shuffled).
  3. **`even_run_exact`:** Count of complete held-out `even` runs admissible with exact boundary alignment (no free phase).
  4. **`even_word_exact4`:** Count of even-length held-out `even` words of length `>= 4` signs admissible with exact boundary alignment (removing 1–3 sign inflation and mid-pair word endings).
  5. **`n_rev_total` (intrinsic geometry):** Total reversible `(g, o, h_out, Delta)` settings on real `f57v` vs `50× DEALT_MATCHED` and `50× PERTURBED_CROSS`.

## 4. Null Controls (`50x` Each, Full Exact Refitting on `odd` Folios)
1. **`DEALT_MATCHED` (`50x`):** Within each ring `r ∈ {1, 3, 4}`, randomly permute items of identical sign-length (`len(RINGS[r].signs[k])`) keeping exact scanned `0.1°` glyph centers, Ring-2 `M`, and pink pointers fixed. On every draw, run the **exact same** `103.68M`-setting factored scan and exact branch-and-bound `odd_2word_fac` selection, then evaluate on `even` folios.
2. **`PERTURBED_CROSS` (`50x`):** Keep real `f57v` rings fixed; draw 4 uniform random arm angles on `[0, 3600)` (sorted clockwise) and run the exact same `103.68M`-setting factored scan and `odd_2word_fac` selection on every draw.

## 5. Calibrated Positive Planted Control (`PLANT_TWO_REV_DELTA`)
- Pick the first reversible `(g, o, h_out, h_in)` setting on real `f57v` `R1_R3_alt` with non-zero relative rotation `|Delta| >= 30°` (preferring `Delta` closest to `-32°` / `328°` as in `I290`, if available).
- Verify **`100%` exact round-trip decoding** on `8 × 1,000` random 17-letter strings (4 starts × 2 directions).
- Generate `500` odd + `500` even synthetic lines (`70%` wheel lines of `6–8` consecutive 2-sign turns segmented into `3–5` words per line + `30%` Currier B OOV lines).
- **Control gate:** Our blind `103.68M`-setting search (knowing only the config `R1_R3_alt`, NOT `(g, o, d, h_out, h_in)`) MUST recover the planted setting on `odd` lines, beat `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_2word_fac` AND `even_run_exact`, and beat `20/20` within-line word-order shuffles on `even_2word_ord`.

## 6. Pre-Registered Decision Criterion (`H_twodisc_delta_rev`)
Passes iff any of the 4 two-disc configs (`R1_R3_alt`, `R1_R3_pair`, `R1_R4_alt`, `R1_R4_pair`) simultaneously:
1. Beats `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out **`even_2word_fac`** in BOTH `ZL_B` and `IT_B`; **AND**
2. Beats `>= 19/20` within-line word-order shuffles (`even_2word_ord`) in BOTH `ZL_B` and `IT_B`;
with `PLANT_TWO_REV_DELTA` passing its full control gate.

## 7. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_twodisc_delta.py`
- `twodisc_delta_reversible.tsv`
- `README.md`
