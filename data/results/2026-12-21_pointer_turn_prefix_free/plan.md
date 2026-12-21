# Pre-Registration Plan: Parameter-Free Minimal Prefix-Free (`1–4` Sign) Reversible Pink-Pointer Machine Across Rings 1, 3, and 4 on Physical `f57v` (I623)

**Date:** 2026-12-21  
**Allocated fact code:** `I623`  
**Script to be written after this commit:** `data/results/2026-12-21_pointer_turn_prefix_free/pointer_turn_prefix_free.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, exact Ring-2 `4×17` letter middles `M = RINGS[2].middles.reshape(4, 17)`, and exact pink `v` pointer angles `PINK = (3297, 651, 1550, 2355)`).
- **Discovery honesty:** 100% blind pre-registration. Only the `L = 4` reversible-setting counts (`R1x4 = 19,156`, `R3x4 = 177`, `R1_R3_alt = 1,259`, `R1_R1_R3_R4 = 97`) and `min_pf_len` (`1.559`, `1.574`) already published in `I622` are known before this commit; zero minimal prefix-free tables were ever constructed or evaluated on any manuscript corpus before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (closing the variable-length prefix-free gap between `I584`–`I586` and `I620`–`I622`):** Fixed-width reversible pink-pointer tables failed on Currier B at both `L = 2` (`I620`, `I621`) and `L = 3` (`I622` Part B) partly because fixed `mod 2` / `mod 3` turn widths misalign with variable-length Voynich words (`qokeedy` = 7 signs, `shedy` = 5), while `I620` Mode 2's non-reversible flexible `1–3` superset allowed `262–319/500` false-positive whole runs on random nulls. Meanwhile, Astra's variable-length prefix-free pointer tables (`I584`–`I586`) were hand-fitted on Ring 1 only. `I623` tests the **exact, zero-parameter minimal prefix-free (`1–4` sign) reversible machine** uniquely determined by the physical `f57v` drawing at every `L = 4`-reversible `(schedule, h)` across all `28,800` settings on `R1x4`, `R3x4`, `R1_R3_alt`, and `R1_R1_R3_R4`: does variable-length prefix-free copying (mean `~1.56` signs/input, instantaneously decodable without spaces) read continuous Currier B consecutive 2-word pairs and whole lines above length-matched dealt rings, perturbed crosses, and within-line word-order shuffles?

## 1. Exact Definition of the Parameter-Free Minimal Prefix-Free Code
For any `(schedule, h)` in the `28,800` settings where all `4` pointers have `17` distinct 4-sign clockwise pieces `t_0..t_16`:
- At pointer `p ∈ {0, 1, 2, 3}` and input `x ∈ {0..16}`, set `code(p, x) = t_x[:k_x]`, where `k_x ∈ {1, 2, 3, 4}` is the **smallest length** such that `t_x[:k_x]` is unique among `{t_0[:k_x], ..., t_16[:k_x]}`.
- **Instantaneous prefix-free property:** No `code(p, x)` is a prefix of any other `code(p, y)` (`y != x`), so from any starting pointer `p_0 ∈ {0..3}` and direction `d ∈ {+1, -1}`, any string has **at most one** exact parsing (`100%` unambiguous round-trip decoding without spaces, zero fitted length parameters).
- **Four configs:** `R1x4` `(1,1,1,1)`, `R3x4` `(3,3,3,3)`, `R1_R3_alt` `(1,3,1,3)`, `R1_R1_R3_R4` `(1,1,3,4)`. **Built-in `I622` sanity check:** exact `L = 4` reversible counts MUST match `19,156`, `177`, `1,259`, `97`.

## 2. Corpora, Fold Split, and Exact Out-of-Sample Evaluation
- **Corpora:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion `c([ktpf])h -> \1ch`, tokenized by `ch|sh|.`), split strictly `odd` (selection) -> `even` (out-of-sample evaluation).
- **Exact global selection on `odd` folios (zero truncation, full deduplication of prefix-free 4-tables):**
  - Across all unique minimal prefix-free 4-tables and both directions `d ∈ {+1, -1}`, select the single global maximum on `odd` folios by **`odd_2word_pf`** (exact boundary-aligned deterministic decoding of consecutive within-line 2-word pairs concatenated without space, starting from any `p_0 ∈ {0..3}` and ending cleanly on a turn boundary — NO mid-piece breaks!), breaking ties by **`odd_run_pf`** (exact deterministic whole-run decoding) and **`odd_word_pf`** (exact deterministic whole-word decoding).
- **Held-out metrics on `even` folios:**
  1. **`even_2word_pf` (PRIMARY):** Exact deterministic boundary-aligned consecutive 2-word pairs decoded cleanly across the space.
  2. **`even_2word_ord`:** Recorded `even_2word_pf` vs `20x` within-line word-order shuffles (plus spot-checking the first `5` `PERTURBED_CROSS` draws on `R1x4` and `R1_R3_alt` to detect 1-step seam artifacts, as established in `I621`/`I622`).
  3. **`even_run_pf`:** Complete held-out `even` runs decoded deterministically from start to finish (zero ambiguity, zero spaces needed).
  4. **`even_word_pf`** and core word decoding (`qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`, `daiin`), plus exact mean piece length (`mean_k`) of the selected table.

## 3. Null Controls (`50x` Each, Full Exact Refitting on `odd` Folios)
1. **`DEALT_MATCHED` (`50x`):** Length-matched item permutation within each of Rings 1, 3, 4 keeping exact scanned `0.1°` sign middles fixed; full exact `odd_2word_pf` refitting across ALL unique minimal prefix-free tables on every draw.
2. **`PERTURBED_CROSS` (`50x`):** Real `f57v` rings with 4 uniform random arm angles; full exact `odd_2word_pf` refitting on every draw.

## 4. Calibrated Positive Planted Control (`PLANT_PF_REV`)
- Pick the first `L = 4`-reversible setting on real `f57v` `R1_R3_alt`, build its exact minimal prefix-free `1–4` sign table, verify **`100%` exact spaceless round-trip decoding** on `8 × 1,000` random 17-letter strings (4 starts × 2 directions, confirming zero prefix ambiguity).
- Generate `500` odd + `500` even synthetic lines (`70%` wheel lines of `7–10` consecutive prefix-free turns segmented into `3–5` words at arbitrary turn boundaries + `30%` Currier B OOV lines).
- **Control gate:** Blind `odd_2word_pf` search across all `28,800` settings × 2 directions MUST recover the planted setting on `odd` lines, clear `>= 48/50` against BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out `even_2word_pf` AND `even_run_pf`, and beat `20/20` within-line word-order shuffles.

## 5. Pre-Registered Decision Criterion (`H_prefix_free_rev`)
Passes iff any of the 4 configs (`R1x4`, `R3x4`, `R1_R3_alt`, `R1_R1_R3_R4`) simultaneously:
1. Beats `>= 48/50` of BOTH `DEALT_MATCHED` and `PERTURBED_CROSS` on held-out **`even_2word_pf`** in BOTH `ZL_B` and `IT_B`; **AND**
2. Beats `>= 19/20` within-line word-order shuffles (`even_2word_ord`) in BOTH `ZL_B` and `IT_B` with word-order excess exceeding the `5` spot-checked `PERTURBED_CROSS` draws;
with `PLANT_PF_REV` passing its full control gate.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `pointer_turn_prefix_free.py`
- `prefix_free_currier_b.tsv`
- `README.md`
