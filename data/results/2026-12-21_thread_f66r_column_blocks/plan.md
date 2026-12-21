# Pre-Registration Plan: `f66r` Column-Word Blocks on `box.wheel.thread` (`slovo_sloupce_blok`) (I636)

**Date:** 2026-12-21  
**Allocated fact code:** `I636`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_f66r_column_blocks/thread_f66r_column_blocks.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`12|34` at `1°` resolution and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")` at `5°` `72 × 72` resolution, `PROTOTYPE_CUTS = {whole, left, right}`, `same = CLEAN`, `RINGS = ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)`, `box.sources.f66r`, and `box.sources.pages`.
- **Discovery honesty:** 100% blind pre-registration directly testing open theory **`slovo_sloupce_blok`** in `docs/teorie/teorie.toml` (RemoteFox 29 Oct 2026: *"four lines with the sign y want four different turns; this is data … very interesting is what those words on 66 before those signs are"*; `teorie.toml` TODO T122: *"a measure without the artifact δ 60–67, registered in advance, null blocks dealt"*). Zero `box.wheel.thread` block-carry or column-word-arc scores on `f66r` were computed before this commit (only the static `12|34` arc widths of the `15` column words were inspected to verify that `8/15` are strictly informative).
- **Operationalization scope:** Tests one focused operationalization of `slovo_sloupce_blok` on `f66r` (`15` canonical paper blocks from `box.sources.f66r.blocks(by="paper")`, `32` lines `f66r.50`–`f66r.81`) directly on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`): (Track 1) within-block turn sharing on `12|34` (exact `±0°`, fine-tuned `±15°`, leave-one-line-out, and circular distance) and on all `9` three-disc `(page_pair, block_disc)` assignments; (Track 2) combined block turn + Ring-2 margin-sign fine-tuning (`delta(l) = d_block(b) + dir · θ_R2(s_l, q)`); and (Track 3) direct `12|34` arc overlap of the `8/15` strictly informative column words with their own blocks. Does **not** test non-thread wheel procedures, 4-disc `1|2|3|4`, two-position thread words, or pages other than `f66r` (note `f49v` has only single margin signs without column words).
- **Transcription independence:** `remotefox`, `zl`, and `it` are three transcriptions of the same `f66r` sites (transcription independence, not independent replication).
- **Single focused question:** On `f66r`'s `15` column-word blocks (`32` lines), do lines grouped under the same column word share a `box.wheel.thread` wheel turn (directly, fine-tuned by their Ring-2 margin sign, or constrained by their column word's own `12|34` arc) more strongly than under exact block-size-preserving line shuffles (`200× BLOCK_SHUF`), adjacency-preserving cyclic shifts (`31` exact `CONTIG_SHIFT`s), and sign/column-word permutations?

## 1. Data & Three Tracks on `f66r`
Canonical block structure from `box.sources.f66r.blocks(by="paper")` (`15` blocks: `13` blocks of `2` lines + `2` blocks of `3` lines = `32` lines `f66r.50`–`f66r.81`), evaluated on `remotefox`, `zl`, and `it` using only strictly informative tokens (`1..359` cells on `12|34`, `1..5,183` cells on 3-disc `72 × 72`; excluding uncertain tokens, `0`-cell impossible words, and full jokers).

### Track 1: Pure Within-Block Turn Sharing (`BLOCK_SHARE`)
- **Track 1a (`12|34`, `1°` grid, all `15` blocks / `32` lines):**
  - `pooled_tol0`: `sum_b max_d sum_{l in b} hits(l, d)` / `n_info`
  - `pooled_tol15`: `sum_b max_d sum_{l in b} max_{|e| <= 15°} hits(l, (d + e) mod 360)` / `n_info` (allowing ±3 Ring-2 places of within-block fine-tuning)
  - `lolo_tol0_diff`: strictly out-of-sample leave-one-line-out within each block (fit `d*` on the other `1–2` lines of block `b`, score held-out line `l` excluding word types appearing in the fit lines of block `b`, averaging uniformly over tied argmax `d*`)
  - `lolo_tol0_all`: same leave-one-line-out including all informative tokens of line `l`
  - `circ_dist`: mean pairwise circular distance (in degrees `0..180°`, lower = closer; direct `box.wheel.thread` analogue of `I245`) between per-line best `delta*(l)` (averaging over ties) for line pairs within the same block
- **Track 1b (`3-disc` `page + block`, `5°` `72 × 72` grid, all `9` `(grouping, block_disc)` assignments across `1|2|34`, `1|23|4`, `12|3|4`):**
  - Two discs stay fixed across the entire `f66r` page (`d_page`), while the third disc (`block_disc ∈ {D2, D1, D0}`) stays fixed across all `2–3` lines of each block `b`:
    `score = max_{d_page} sum_b max_{d_block} sum_{l in b} hits(l, d_page, d_block)` / `n_info`.
- **Track 1 nulls:**
  1. **`200× BLOCK_SHUF`:** Permute the `32` lines uniformly at random into `15` blocks of the exact same block-size template `[2, 2, 3, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 2]`.
  2. **`31` exact `CONTIG_SHIFT`s:** Enumerate ALL `31` non-zero cyclic shifts `k = 1..31` of the `32` lines into the exact same block-size template (preserving `31/32` line adjacencies and local vocabulary/babble continuity while shifting the column-word block boundaries).

### Track 2: Literal `slovo_sloupce_blok` (`BLOCK_PLUS_SIGN` on `12|34`)
- Restricted to the `11/15` blocks where ALL `2–3` lines have Ring-2-mapped margin signs (`24` lines; excludes the `4` blocks `B01, B04, B05, B11` containing an off-row sign).
- Each block `b` takes one free block turn `d_block(b) ∈ {0..359°}`, and each line `l` in block `b` is fine-tuned by its margin sign `s_l`: `delta(l) = (d_block(b) + dir · θ_R2(s_l, q)) mod 360`, under both **`FIXED_Q`** (global `q ∈ {0..3}, dir ∈ {+1, -1}` across `f66r`) and **`ANY_Q`** (global `dir`, per-line `q_l ∈ {0..3}`).
- **Track 2 nulls (`200×` each):**
  1. **`200× SIGN_SHUF`:** Permute the `24` margin signs across the `24` lines while keeping all `11` blocks intact.
  2. **`200× SIGN_ANGLE_SHUF`:** Hold the sign-to-line partition and blocks fixed while permuting the `17` Ring-2 places over the `68` physical Ring-2 angles.

### Track 3: Direct Column-Word Arc Constraint (`COLWORD_ARC` on `12|34`)
- Restricted to the `8/15` blocks whose column word `w_col(b)` is strictly `12|34`-informative (`rary, sals, qor, dary, ykeol, salf, ykaly, qokal`; `18` lines total).
- Score: `colword_max` = `sum_{b in 8} max_{d : M(w_col(b))[d] == 1} sum_{l in b} hits(l, d)` / `n_info`, plus `colword_mean` = mean hit rate averaged uniformly over all `d` inside `w_col(b)`'s active `12|34` arc.
- **Track 3 nulls (`200×` each):**
  1. **`200× COLWORD_SHUF`:** Permute the `8` column words uniformly at random across those `8` blocks.
  2. **`200× ARC_SHIFT`:** Independent uniform circular shift `s_b ∈ {0..359°}` of each column word's `12|34` arc.

## 2. Startup Sanity Checks
1. Verify all `15` `f66r` paper blocks (`32` lines total, sizes `[2,2,3,2,2,2,2,2,2,3,2,2,2,2,2]`), exact `11` fully Ring-2-mapped blocks (`24` lines), and exact `8` strictly `12|34`-informative column words (`18` lines).
2. Verify `1D` (`12|34`) and `2D` (3-disc) rasterizers `100%` exact vs `Region.holds` on `100` sampled words × `20` random turns (`8,000` checks, within `±1e-6°` IEEE-754 boundary rounding), plus `I290` `qokeeody`/`qokeody` anchor.
3. Verify fast `pooled_tol15` sliding-window max and `BLOCK_PLUS_SIGN` scorers match naive scalar loops `100%` identically (`max_diff == 0`).

## 3. Exact Real-Density Calibrated Controls (Pre-Registered From Start)
For EVERY SINGLE cell across Tracks 1a, 1b, 2, and 3, run **TWO** exact real-density controls matching each `f66r` (`remotefox`) line's exact real `(n_info_l, n_joker_l, n_zero_l)` token counts (using frequency-weighted real `ZL_B` strictly informative words):
- **`PLANT_MATCHED_100`:** `100%` of each line's real `n_info_l` informative tokens generated at that block's true turn (and at `d_block(b) + dir · θ_R2(s_l, q)` for Track 2; and inside `w_col(b)`'s true arc for Track 3).
- **`PLANT_MATCHED_50`:** Sparse-signal stress test (`50%` of each line's real `n_info_l` informative tokens at the true turn, `50%` random strictly informative noise tokens).
- **Control gate:** A cell/metric is **evaluable** iff its own exact real-density `PLANT_MATCHED_100` clears:
  - Track 1: `>= 196/200` on `BLOCK_SHUF` AND `>= 30/31` on `CONTIG_SHIFT` (for `circ_dist`, strictly *less* than null: `lt >= 196/200` & `>= 30/31`).
  - Track 2: `>= 196/200` on BOTH `SIGN_SHUF` AND `SIGN_ANGLE_SHUF`.
  - Track 3: `>= 196/200` on BOTH `COLWORD_SHUF` AND `ARC_SHIFT`.
  Any cell whose `PLANT_MATCHED_100` misses its gate is explicitly marked **`not evaluable`**.

## 4. Pre-Registered Decision Criterion (`H_column_block`)
Passes on a track iff any evaluable cell simultaneously clears **`>= 196/200`** against all `200×` primary nulls (and `>= 30/31` against `CONTIG_SHIFT` on Track 1) across all three transcriptions of `f66r` (`remotefox`, `zl`, `it`).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_f66r_column_blocks.py`
- `block_share_12_34.tsv`
- `block_share_3disc.tsv`
- `block_plus_sign.tsv`
- `block_colword_arc.tsv`
- `README.md`
