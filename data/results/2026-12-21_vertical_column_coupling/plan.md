# Pre-registration Plan: Adjacent-Line Same-Column (`dl = 1, dj = 0`) Vertical Coupling in `sh/ch` and `ee/e` on Different-Stem Interior Words in Currier B (I617)

- **Date:** 2026-12-21
- **Fact code:** `I617`
- **Family:** `neon`
- **Follows up:** Unexplained Currier B active-bit lag-4 excess in [I616](../2026-12-21_mod_bitstream_bacon_period/README.md) (prompted by the review question whether word-above-word vertical line alignment is present).

## 1. Wheel Disclosure and Pre-registration Honesty Note
This is a **text-level vertical line-to-line measurement**; it does **not** call `box.wheel` or test `f57v` geometry. Because the `sh/ch` and `ee/e` vertical `(dl = 1, dj = 0)` signal was first observed in a read-only diagnostic probe following `I616`, the full-corpus `ZL_B`/`IT_B` numbers are not blind out-of-sample tests; this plan freezes exact metrics, nulls, folio-half splits (`odd` vs. `even`), hand splits, token-agreed checks, left-vs-right and word-index-vs-char-x dissections, negative-control axes, and three synthetic controls before writing the measurement script.

## 2. Research Question
On strictly interior words (`1 <= j <= len(line) - 2`) with **different normalized stems** (`stem(l, j) != stem(l+1, j)`), do adjacent lines `(line l, word j)` and `(line l+1, word j)` in Currier B exhibit a sharp vertical correlation at exact left-counted word index `dj = 0` on `sh/ch` and `ee/e` — exceeding within-page line-order shuffles, adjacent-column shifts `dj = ±1` on the same adjacent lines, two-line separation `dl = 2`, right-margin column alignment (`len - 1 - j`), and (for `sh/ch`) physical character-x alignment without matching word index (`char_ONLY`), while absent in Currier A and absent as a sharp `dj = 0` peak on `qo/non-qo`, `ii/i`, whole words, stems, endings, and gallows?

## 3. Exact Metrics, Corpora, Nulls, and Controls
- **Seed:** `20261221`.
- **Axes (within-page mean-centered binary correlations on `diff_stem`, strictly interior columns `1 <= j <= len - 2`):**
  - Primary axes: `sh_ch` (`1` if `startswith("sh")`, `0` if `startswith("ch")`), `ee_e` (`1` if `max(e-run) >= 2`, `0` if `== 1`).
  - Comparison/negative-control axes: `qo_nonqo`, `ii_i`, plus raw match-rate comparison (`col0` vs. `col±1`) on `eq_word`, `eq_stem`, `eq_end4_ds`, and `eq_gal_ds`.
- **Core test statistics:**
  1. `r_col0 = r(dl = 1, dj = 0)` (left-counted word index `j` on adjacent lines `l` and `l+1`).
  2. `r_adj = 0.5 * (r(dl = 1, dj = -1) + r(dl = 1, dj = +1))` on the exact same adjacent lines.
  3. **`delta_col = r_col0 - r_adj`** (cancels folio-level and paragraph-level rate drift identically).
  4. Full column-offset profile `dj ∈ {-3, -2, -1, 0, +1, +2, +3}` and line-lag profile `dl ∈ {1, 2, 3}` at `dj = 0`.
  5. **Left-margin (`j`) vs. right-margin (`len - 1 - j`) alignment** at `dl = 1, dj = 0`.
  6. **Word-index (`j == j`) vs. physical character-x (`|mid_x(a) - mid_x(b)| <= 3.0` chars) decomposition:** `widx_all`, `char_all`, `BOTH` (`j == j` and `|Δx| <= 3`), `widx_ONLY` (`j == j` and `|Δx| > 3`), and `char_ONLY` (`|Δx| <= 3` and `j != jj`).
- **Corpora & slices:** `ZL_B`, `IT_B`, `TOKEN_AGREED_B` (adjacent lines with equal word count in ZL and IT, keeping only interior pairs where both words agree `ZL == IT`), `EXACT_AGREED_B` (adjacent lines 100% identical in ZL and IT), `ZL_A`, `IT_A`, plus `odd` vs. `even` folio halves and `Hand 2` vs. `Hand 3` on `ZL_B` and `IT_B` (noting `ZL` and `IT` are transcription independence, not independent replication).
- **Null (`500×` within-page line-order shuffles):** Randomly permute the order of lines within each folio (`500` draws), preserving every line's words, length, and exact column positions `j`. Compute exact empirical ranks `obs > null` for BOTH `r_col0` and `delta_col`.
- **Three synthetic controls (`5×` replicates each on the real `ZL_B` folio/line/word-length skeleton):**
  1. `PLANT_PARAGRAPH_DRIFT`: slow 4-line block drift (`±15 pp`) shared across all columns of adjacent lines -> verifies `r_col0 > 0` and `r_adj > 0` with `delta_col ≈ 0`.
  2. `PLANT_VERT_WIDX`: `+12 pp` vertical echo from `(l, j)` to `(l+1, j)` by left-counted word index `j` -> verifies `r_col0 > 0`, `delta_col > 0`, `left > right`, and `widx_ONLY > char_ONLY` (`5/5`).
  3. `PLANT_VERT_CHARX`: `+12 pp` vertical visual echo by nearest physical character-x position (`|Δx| <= 3`) -> verifies `char_ONLY > widx_ONLY` (`5/5`).

## 4. Pre-registered Evaluation Criteria
1. **Control gate:** `PLANT_PARAGRAPH_DRIFT` gives `|mean delta_col| < 0.015`, `PLANT_VERT_WIDX` yields `widx_ONLY > char_ONLY` in `5/5` replicates, and `PLANT_VERT_CHARX` yields `char_ONLY > widx_ONLY` in `5/5` replicates.
2. **`sh_ch` vertical `dj = 0` peak:** In BOTH `ZL_B` and `IT_B`, BOTH `r_col0` AND `delta_col` exceed `>= 475/500` (`>= 95%`) of within-page line-order shuffles, with `TOKEN_AGREED_B` positive on both (`r_col0 > 0`, `delta_col > 0`) and `dl = 2` below `475/500`.
3. **`ee_e` vertical `dj = 0` peak:** Same exact conjunction on `ee_e` in `ZL_B`, `IT_B`, and `TOKEN_AGREED_B`, with `dl = 2` below `475/500`.
4. **Outputs:** `vertical_core_tests.tsv`, `vertical_widx_vs_charx.tsv`, `vertical_slices_and_controls.tsv`, `vertical_examples.tsv`.
