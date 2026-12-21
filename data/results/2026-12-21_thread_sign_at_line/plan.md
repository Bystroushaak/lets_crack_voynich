# Pre-Registration Plan: Margin Sign-at-Line Setting on Physical `f57v` Ring 2 via `box.wheel.thread` (`f66r` & `f49v`) (`disky_radek_stranka` / `nastav_znakem`) (I635)

**Date:** 2026-12-21  
**Allocated fact code:** `I635`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_sign_at_line/thread_sign_at_line.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`12|34` and `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `same = CLEAN`, `RINGS = ALL_RINGS`, `Composition.region`, `Region.holds`), `box.wheel.envelope`, `box.wheel.arcs`, `box.sources.wheel.glyphs(2)` (exact physical Ring-2 glyph midpoint angles across all 4 quadrants), `box.sources.f66r`, and `box.sources.pages`.
- **Discovery honesty:** 100% blind pre-registration directly addressing the sign-at-line gap explicitly left open by `I634` (`disky_radek_stranka`: *"the line turn is free per line; a key taken from the sign at the line is still untested"*) and testing the physical Ring-2 angle form of `nastav_znakem` on `f66r` and `f49v` without `I245`'s `qokar`/`delta 60–67` scoring artifact. Zero `box.wheel.thread` sign-at-line scores on `f66r` or `f49v` were computed before this commit.
- **Operationalization scope:** Tests one focused operationalization of the sign-at-line clause of `disky_radek_stranka` and `nastav_znakem`: one-thread reading on `box.wheel.thread` (`PROTOTYPE_CUTS`, `CLEAN`) where the margin sign `s_l` beside line `l` sets the rotating line disc to `d_line(l) = d_line_0 + dir · θ_R2(s_l, q)` using exact physical Ring-2 midpoint angles of `f57v` (under both 2-disc `12|34` and all `9` physical 3-disc `(page_pair, line_disc)` assignments where two discs stay fixed across the page). Does **not** test non-thread wheel procedures, 4-disc `1|2|3|4` reading, two-position thread words, or pages without a margin sign column.
- **Transcription independence:** `remotefox`, `zl`, and `it` are three transcriptions of the same manuscript sites (`f66r` and `f49v`), giving transcription independence, not independent replication.
- **Single focused question:** On `f66r` (`28/32` lines with Ring-2 margin signs) and `f49v` (`22/26` mapped lines in `remotefox`, `20/26` in `zl`/`it`), when the line's margin sign `s_l` directly sets the line disc's turn to its physical Ring-2 angle (`d_line(l) = d_line_0 + dir · θ_R2(s_l, q)` under `FIXED_Q` or `ANY_Q`), does the true sign-to-line assignment explain more strictly informative tokens on `box.wheel.thread` than `200× SIGN_SHUF` and `200× SIGN_ANGLE_SHUF` under `12|34` or any of the `9` three-disc `(page_pair, line_disc)` assignments?

## 1. Data, Ring-2 Angle Map, and Exact Configurations
- **Pages and transcriptions:**
  - **`f66r` (Hand 5, Currier B, `32` non-empty text lines `f66r.50`–`f66r.81`):** Paired 1-to-1 with the `32` non-empty rows of `box.sources.f66r.paper_rows()` (`28/32` mapped to Ring-2 places `0..16`; `4` off-row signs `(sh)` × 2, `air`, `195` excluded from sign-angle scoring). Evaluated on `remotefox` (`f66r.lines()`), `zl`, and `it` (same `28` canonical `f66r` paper margin signs).
  - **`f49v` (Hand 1, Currier A, `26` text lines `f49v.2`–`f49v.52`):** Paired 1-to-1 with its `26` margin sign lines (`f49v.1`–`f49v.51`): `22/26` mapped to Ring 2 in `remotefox` (`4` off-row: `@140;, @192;, @140;, @164;`), `20/26` in `zl` and `it` (each using its own transcription's margin column signs).
- **Physical Ring-2 angles (`box.sources.wheel.glyphs(2)`):** Exact glyph-span midpoint `θ_R2(p, q) = 0.5 * (start + end)` for place `p ∈ {0..16}` and quadrant `q ∈ {0, 1, 2, 3}` (merging `p`/`f` at place `8`, `169`/`@169;` → `@169;v` at place `9`, `c` → `e` at place `15`, `172` → `@172;` at place `16`).
- **10 physical disc configurations per page:**
  - **2-disc `12|34`** (`1°` resolution, `360` cells): `delta(l) = (d_0 + dir · θ_R2(s_l, q)) mod 360`.
  - **All `9` 3-disc `(page_pair, line_disc)` assignments** across `TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")` × `line_disc ∈ {D2, D1, D0}` (`5°` `72 × 72` grid = `5,184` cells, identical to `I634`): `d_page` constant across the page, `d_line(l) = (d_line_0 + dir · θ_R2(s_l, q)) mod 360`.
- **Two quadrant modes per configuration:**
  - **`FIXED_Q`:** One fixed quadrant `q ∈ {0, 1, 2, 3}` across the whole page, optimizing `(q, dir, d_0)` (2-disc) or `(q, dir, d_page, d_line_0)` (3-disc).
  - **`ANY_Q`:** Each line `l` may take whichever of the `4` quadrants `q_l ∈ {0, 1, 2, 3}` of sign `s_l` maximizes line hits, keeping `dir ∈ {+1, -1}` and `(d_0)` or `(d_page, d_line_0)` fixed across the whole page.
- **Strictly informative token filter:** Only tokens with `1..359` active `1°` cells (for `12|34`) or `1..5,183` active `5°` cells (for 3-disc) on mapped lines enter the score (uncertain tokens, `0`-cell impossible words, and full-circle/full-torus jokers excluded and reported in Part A).

**Built-in startup sanity checks:**
1. Verify all `68` Ring-2 physical midpoint angles (`17 × 4`) and exact `f66r` (`28/32`) & `f49v` (`22/26` `remotefox`, `20/26` `zl`/`it`) sign-to-Ring-2 place mappings.
2. Verify fast 1D (`12|34`) and 2D (`1|2|34`, `1|23|4`, `12|3|4`) rasterizers `100%` exact vs `Region.holds` (within `±1e-6°` IEEE-754 boundary rounding) on `100` sampled words × `20` random turns per grouping.
3. Verify `I290` `qokeeody` & `qokeody` active on `f66r.54` (`12|34` at `-30°`, `1|2|34` at `(0°, -30°)`, `12|3|4` at `(-30°, -30°)`).
4. Verify fast vectorized `FIXED_Q` and `ANY_Q` line-shift scoring matches naive scalar loops identically (`max_diff == 0`).

## 2. Primary Exact Permutation Nulls (`200×` Each) & Secondary Diagnostic
- **Metric (`hit_pct`):** Maximum total hits on strictly informative tokens across all mapped lines of the page divided by `n_info`.
- **Null 1 (`200× SIGN_SHUF`):** Permute the page's mapped margin signs `(s_1, ..., s_L)` uniformly at random across its `L` mapped lines (holding every line, word, and sign multiset identical), running the exact same global `max` optimization on every draw.
- **Null 2 (`200× SIGN_ANGLE_SHUF`):** Hold the sign-to-line partition fixed (lines sharing a margin sign still share the same angle) and permute the `17` Ring-2 sign places `{0..16}` uniformly at random over the fixed `68` physical Ring-2 angles, running the exact same global `max` optimization on every draw.
- **Secondary diagnostic (`SIGN_GROUP_12_34`):** Non-parametric same-sign consistency on `12|34` (`1°` grid) over repeated-sign groups (`|G| >= 2` on `f66r` and `f49v`), scoring both pooled `max_delta` consistency and leave-one-line-out carry against `200× SIGN_SHUF` (without assuming Ring-2 angles; includes its own matched `PLANT` control).

## 3. Calibrated Positive Planted Controls (`40` Matched Controls + `2` Group Controls)
For EVERY SINGLE ONE of the `40` cells (`{f66r, f49v} × {12|34 + 9 three-disc assignments} × {FIXED_Q, ANY_Q}`), build its own matched calibrated `PLANT` control on the exact `remotefox` page skeleton (exact mapped lines, exact per-line word counts, exact real margin signs `s_l`):
- Draw random true `(d_page*, d_line_0*, dir*, q*)` (or independent `q_l* ∈ {0..3}` per line for `ANY_Q`).
- At each line `l`, replace `85%` of tokens with frequency-weighted real strictly-informative words active at that line's target turn (drawn from `ZL_B` for `f66r`, `ZL_A` for `f49v`), and `15%` with real OOV (`0`-cell) words of that language.
- **Control gate:** A cell `(page, config, mode)` is **evaluable** iff its own matched `PLANT` control clears **`>= 196/200`** against **BOTH** `SIGN_SHUF` AND `SIGN_ANGLE_SHUF`. Any cell whose matched `PLANT` misses `196/200` on either null is explicitly marked **`not evaluable`**.

## 4. Pre-Registered Decision Criterion (`H_sign_at_line`)
Passes on a page (`f66r` or `f49v`) iff any evaluable `(config, mode)` cell among the `10 configs × 2 modes` simultaneously clears **`>= 196/200`** against **BOTH** `SIGN_SHUF` AND `SIGN_ANGLE_SHUF` across all three transcriptions of that page (`remotefox`, `zl`, `it`). Any passing cell is additionally checked for cross-page replication (`f66r` vs `f49v`) and whether it survives `200/200` (Bonferroni guard across `20` cells).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_sign_at_line.py`
- `sign_at_line_profiles.tsv`
- `sign_at_line_results.tsv`
- `sign_group_diag.tsv`
- `README.md`
