# Pre-Registration Plan: Copy-Length Reversibility Curve (`L = 2, 3, 4`, `to-item-end`), Ring-1 Collision Forensics, and 3-Sign Reversible Pointer-Turn Evaluation on Currier B (I622)

**Date:** 2026-12-21  
**Allocated fact code:** `I622`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_copy_length/pointer_turn_copy_length.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 `4×17` letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Only the `L = 2` and `L = 3` real-wheel counts already published in `I620` (`R1x4: 5 / 4,336`, `R3x4: 0 / 62`, `R1_R3_alt: 1 / 475`, `R1_R1_R3_R4: 0 / 15`) are known before this commit; zero `L = 3, 4` or `to_end` dealt comparisons, zero Ring-1 colliding-pair diagnostics, and zero `L = 3` manuscript evaluations were executed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single cohesive question (directly following `I620` and `I621`):** In `I620` and `I621`, drawn `f57v` Ring 1 showed a decisive deficit of reversible 2-sign pointer tables relative to length-matched dealt rings (`R1x4`: `5` vs `50/50` dealt higher, mean `231.1`; `Half R1`: `168–173` vs `50/50` dealt higher, mean `1,530–1,570`), while `L = 3` jumped to `4,336` reversible settings on `R1x4` and `475` on `R1_R3_alt` without being compared to dealt rings or tested on Currier B prose. `I622` asks: **(Part A)** at what copy length (`L = 2, 3, 4` contiguous clockwise signs, or copying to the end of the contacted ring item) does drawn `f57v` Ring 1 recover into the `DEALT_MATCHED` band, and which exact sign-pairs on drawn Ring 1 cause the `L = 2` collision excess (`I613` candidate check, including an explicit ablation of adjacent `okal | okal`)? **(Part B)** Do the resulting reversible **3-sign** 17-output pointer tables (`R1x4`, `R3x4`, `R1_R3_alt`, `R1_R1_R3_R4`) read continuous Currier B consecutive 2-word pairs and whole lines above length-matched dealt rings, perturbed crosses, and within-line word-order shuffles?

## 1. Part A — Copy-Length Reversibility Curve (`100x DEALT_MATCHED` & `100x PERTURBED_CROSS`) and Ring-1 Collision Forensics
- **Configurations:** Four 4-pointer configs (`R1x4` = `(1,1,1,1)`, `R3x4` = `(3,3,3,3)`, `R1_R3_alt` = `(1,3,1,3)`, `R1_R1_R3_R4` = `(1,1,3,4)`) plus two 2-pointer halves (`Half R1(0,2)` and `Half R3(1,3)`).
- **Copy lengths tested across all `28,800` `(schedule, h)` settings:**
  1. `L = 2` (2 contiguous clockwise signs — **built-in `I620` sanity check:** MUST reproduce `R1x4 = 5`, `R3x4 = 0`, `R1_R3_alt = 1`, `R1_R1_R3_R4 = 0`).
  2. `L = 3` (3 contiguous clockwise signs — **built-in `I620` sanity check:** MUST reproduce `R1x4 = 4,336`, `R3x4 = 62`, `R1_R3_alt = 475`, `R1_R1_R3_R4 = 15`).
  3. `L = 4` (4 contiguous clockwise signs).
  4. `to_end` (from the contacted sign clockwise to the end of that ring item, length `1..len(item)` — tests physical item boundaries).
  5. **Prefix-free minimum disambiguating length** on `R1x4` and `R3x4`: for each `(schedule, h)` where `L = 4` is 17-way reversible, compute the mean minimal copy length `1..4` needed to distinguish each of the `17` inputs at its pointer (averaged over all `4 × 17 = 68` entries) and report the minimum across all `28,800` settings vs `100x DEALT_MATCHED`.
- **Nulls (`100x` each):** `DEALT_MATCHED` (length-matched item permutation per ring keeping exact scanned `0.1°` sign middles fixed) and `PERTURBED_CROSS` (real rings with 4 uniform random arm angles). Report exact `DEALT > real` rank out of `100`, mean, median, and `min–max`.
- **Ring-1 collision attribution (`L = 2` and `L = 3`):**
  - Across all `4 × 3,600 = 14,400` single-pointer `(quarter k, offset h)` positions on Ring 1, count total colliding input pairs (`sum C(count(piece), 2)` over the 17 contacted pieces) and break down by exact colliding `2`-sign (and `3`-sign) string, comparing drawn Ring 1 directly against the `100x DEALT_MATCHED` mean per string (ranking top excess colliding pairs and identifying whether they occur at item-initial positions vs item-internal/cross-item positions).
  - **Adjacent `okal | okal` ablation (`R1_SWAP_OKAL`):** Swap one of the two adjacent 4-sign `okal` items on Ring 1 (`index 24` or `25`) with the antipodal 4-sign item on Ring 1 (preserving item length and all `0.1°` glyph middles identically), and re-measure `R1x4` `n_rev(L = 2, 3, 4)` and `Half R1(0,2)` to quantify exactly how much of drawn Ring 1's `L = 2` deficit is caused by adjacent `okal | okal` vs broader Ring-1 item clustering.

## 2. Part B — Continuous Currier B Evaluation of Reversible `L = 3` Tables (`50x DEALT_MATCHED` & `50x PERTURBED_CROSS`)
- **Configs:** `R1x4`, `R3x4`, `R1_R3_alt`, `R1_R1_R3_R4` (all 4 configs from `I620` with `n_rev_three > 0`).
- **Corpora & fold split:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion `c([ktpf])h -> \1ch`, tokenized by `ch|sh|.`), split strictly `odd` (selection) -> `even` (out-of-sample evaluation).
- **Exact selection on `odd` folios (zero truncation, full table deduplication):** Across all unique reversible `L = 3` 4-tables and both pointer directions `d ∈ {+1, -1}`, select the single global maximum on `odd` folios by **`odd_2word_fac3`** (continuous consecutive within-line 2-word pairs without space, factor-admissible over `4 × 3 = 12` start×phase alignments), breaking ties by `odd_run_exact3` (exact 3-sign aligned whole runs) and `odd_word_exact6` (exact 3-sign aligned words of sign length `>= 6`).
- **Out-of-sample metrics on `even` folios:**
  1. **`even_2word_fac3` (PRIMARY):** Consecutive within-line 2-word pairs continuously admissible across the space.
  2. **`even_2word_ord`:** Recorded `even_2word_fac3` vs `20x` within-line word-order shuffles (plus spot-checking the first `5` `PERTURBED_CROSS` draws on `R1x4` and `R1_R3_alt` to detect seam-driven word-order artifacts, as established in `I621`).
  3. **`even_run_exact3`:** Complete held-out `even` runs with exact 3-sign boundary alignment.
  4. **`even_word_fac3`** and core word admissibility (`qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`, `daiin`) reported for comparison with `I620`.
- **Nulls (`50x` each):** Full exact `odd_2word_fac3` refitting over ALL unique reversible `L = 3` tables on every draw of `DEALT_MATCHED` and `PERTURBED_CROSS`.

## 3. Calibrated Positive Planted Control (`PLANT_THREE_REV`)
- Pick the first reversible `L = 3` setting on real `f57v` `R1_R3_alt`. Verify **`100%` exact round-trip decoding** on `8 × 1,000` random 17-letter strings (4 starts × 2 directions).
- Generate `500` odd + `500` even synthetic lines (`70%` wheel lines of `4–6` consecutive 3-sign turns = `12–18` signs segmented into `3–5` words of lengths `3–5` signs + `30%` Currier B OOV lines).
- **Control gate:** Blind `odd_2word_fac3` search across all `28,800` settings × 2 directions MUST recover the planted setting on `odd` lines, clear `>= 48/50` against BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_2word_fac3` AND `even_run_exact3`, and beat `20/20` within-line word-order shuffles.

## 4. Pre-Registered Decision Criteria
- **Part A (Geometry):** Purely quantitative copy-length curve (`L = 2, 3, 4`, `to_end`, `min_pf_len`) with exact `DEALT_MATCHED > real` ranks out of `100`, exact colliding-pair attribution vs `100x DEALT_MATCHED`, and `R1_SWAP_OKAL` ablation.
- **Part B (`H_three_rev`):** Passes iff any of the 4 configs simultaneously beats `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_2word_fac3` in BOTH `ZL_B` and `IT_B` AND beats `>= 19/20` within-line word-order shuffles (with `even_2word_ord` excess exceeding the `5` spot-checked `PERTURBED_CROSS` draws), with `PLANT_THREE_REV` clearing its full control gate.

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_copy_length.py`
- `copy_length_curve.tsv`
- `r1_collision_pairs.tsv`
- `three_sign_currier_b.tsv`
- `README.md`
