# Pre-Registration Plan: Simultaneous Radial Two-Disc (`12|34`) Ray Composition (`R1 + R4` and `R1 + R3`) on Exact `0.1°` Ring-2 Rays Across All `3,600` Relative Rotations `Delta` (I627)

**Date:** 2026-12-21  
**Allocated fact code:** `I627`  
**Script to be written after this commit:** `data/results/2026-12-21_radial_twodisc_ray_composition/radial_twodisc_ray_composition.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, and exact Ring-2 `4 × 17` letter middles `M = RINGS[2].middles.reshape(4, 17)`). Does **not** use the pink `v` angles as reading pointers.
- **Discovery honesty:** 100% blind pre-registration. Zero simultaneous two-disc (`12|34`) ray-composition reversibility counts and zero manuscript evaluations of `R1+R4` or `R1+R3` radial ray codebooks were run prior to this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (bringing Ring 4 into a reversible `12|34` ray machine and testing exact `0.1°` `I290`-style two-disc composition across all `3,600` `Delta`):** In `I621`–`I626`, Ring 4 (`60` signs, ~`15` per quadrant) had to be excluded from single-ring 17-letter reversible machines because `15 < 17`, and in `I626` single-ring radial `L = 2` on Ring 1 and Ring 3 had `0 / 3,600` reversible settings. However, on the physical `12|34` two-disc wheel (`R1 + R2` fixed together on the outer disc, `R3 + R4` rotating together on the inner disc by a single physical angle `Delta ∈ [0°, 360°)`), **reading BOTH discs simultaneously along the Ring-2 ray `M[q, x]`** — outputting `piece_out(R1 at M[q, x]) + piece_in(R4 or R3 at (M[q, x] + Delta) mod 3600)` — allows even `60`-sign Ring 4 to participate in a fully reversible 17-output-per-quadrant machine and directly generalizes `I290`'s radial `from_start(R1) + to_end(R4)` composition at `0.1°` precision. Does simultaneous radial `12|34` ray composition (`R1_R4` or `R1_R3`) yield a reversible 4-quadrant cipher (`c1_c1`, `c2_c1`, `c1_c2`, or `head_tail_ray`) that reads continuous Currier B prose above length-matched dealt rings and independently shifted inner quadrants?

## 1. Exact Two-Disc (`12|34`) Ray Composition Model
Outer disc `12` keeps Ring 1 and Ring 2 in their drawn relative position (`contact_out(q, x) = near_R1[M[q, x]]`). Inner disc `34` rotates rigidly by `Delta ∈ {0, ..., 3599}` (`0.1°` resolution), giving `contact_in(q, x; Delta) = near_Rin[(M[q, x] + Delta) % 3600]` on `Rin ∈ {4, 3}`.

**Two two-disc ring pairs (`R1_R4` and `R1_R3`) × four parameter-free ray-piece modes (`8` rows total):**
1. **`c1_c1` (`L = 2`):** `1` sign from `R1` + `1` sign from `Rin` (exact fixed width `2`, instantaneously decodable without spaces).
2. **`c2_c1` (`L = 3`):** `2` clockwise signs from `R1` + `1` sign from `Rin` (exact fixed width `3`, instantaneously decodable).
3. **`c1_c2` (`L = 3`):** `1` sign from `R1` + `2` clockwise signs from `Rin` (exact fixed width `3`, instantaneously decodable).
4. **`head_tail_ray` (variable length, `I290` generalization):** `from_start(R1 at M[q, x])` + `to_end(Rin at (M[q, x] + Delta) % 3600)` (never crosses physical item gaps on either ring; evaluated both as exact single-turn whole-word hits `even_1turn_w` and as multi-turn word-boundary-aligned continuous 2-word pairs `even_2word_wb` and whole runs `even_run_wb` via exact `(seen1, seen2)` DP).

For every `Delta ∈ {0, ..., 3599}`, a setting is **step-reversible** iff all `4` quadrants `q ∈ {0, 1, 2, 3}` produce `17` distinct output strings for the `17` Ring-2 letters `x ∈ {0..16}`. As the writer encodes successive letters, the active quadrant advances cyclically `q -> (q + d) mod 4` (`d ∈ {+1, -1}`).

**Built-in startup sanity checks:**
1. **`I290` radial alignment check:** Verify that `R1:qokar` (`from_start` `qok`) and `R4:oteeody` (`to_end` `eeody`) lie within `±35°` and explicitly record whether any exact `0.1°` Ring-2 ray `M[q, x]` produces `qokeeody` or `qokeody` in `R1_R4 / head_tail_ray` across `Delta ∈ [0°, 360°)`.
2. **Exact 64-table `uint64` bitpacked DP verification:** Match deterministic scalar decoder `100%` on `500` `ZL_B` 2-word pairs × up to `70` unique tables for both fixed-width (`c1_c1`/`c2_c1`/`c1_c2`) and variable-length `(seen1, seen2)` (`head_tail_ray`) modes (`0` discrepancies).

## 2. Part A: Two-Disc Ray Reversibility Geometry & Drawn `Delta = 0°` Check (`100×` Nulls)
For all `8` `(pair, mode)` rows across all `3,600` `Delta` values:
- Measure exact step-reversible count `n_rev` (out of `3,600`), plus missing-output count at drawn `Delta = 0°` and minimum missing outputs in `±2.0°` around `0°`.
- Compare against:
  1. **`100× DEALT_MATCHED`:** Length-matched item permutations per ring (`R1, R3, R4`) keeping exact scanned `0.1°` sign middles fixed.
  2. **`100× SHIFTED_INNER_QUADS`:** Real `f57v` rings (`R1, R3, R4`) and drawn `R1/R2` outer contacts, but the 4 inner quadrants on `Rin` receive independent uniform random angular shifts `(s_0, s_1, s_2, s_3)` (direct two-disc analogue of `PERTURBED_CROSS`).

## 3. Part B: Out-of-Sample Currier B Prose Evaluation (`odd → even`, `50×` Nulls)
- **Corpora:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion, `ch|sh|.` tokenization), split strictly `odd` (selection) -> `even` (out-of-sample evaluation).
- **Exact global selection on `odd` folios across all unique reversible tables in `Delta ∈ [0, 3600)` × `d ∈ {+1, -1}` (`0` truncation; any `n_rev = 0` row recorded as `0`):**
  - For fixed-width modes (`c1_c1`, `c2_c1`, `c1_c2`): maximize **`odd_2word`** (exact boundary-aligned concatenated 2-word pairs, free start quadrant `q_0 ∈ {0..3}`), tie-breaking by `odd_run` and `odd_word`. Evaluate held-out **`even_2word`** (PRIMARY), **`even_run`** (`1,216` `ZL_B` / `1,215` `IT_B`), **`even_word`**, core words, and **`even_2word_ord`** (`20×` within-line word-order shuffles + spot-5 `SHIFTED_INNER_QUADS`).
  - For `head_tail_ray`: maximize **`odd_2word_wb`** (exact word-boundary-aligned consecutive 2-word pairs with continuous quadrant carry across the space, tie-breaking by `odd_2word_uniq`, `odd_run_wb`, `odd_1turn_w`). Evaluate held-out **`even_2word_wb`** (PRIMARY), **`even_2word_uniq`**, **`even_run_wb`**, **`even_1turn_w`** (exact single-turn whole-word hits = `68`-word ray dictionary coverage), core words, and **`even_2word_ord`** (`20×` shuffles + spot-5 `SHIFTED_INNER_QUADS`).
- **Nulls (`50×` each):** Full exact refitting on `odd` folios for `50× DEALT_MATCHED` and `50× SHIFTED_INNER_QUADS`.

## 4. Calibrated Positive Planted Controls
1. **`PLANT_RAY_FIXED`** (deterministic choice order: `R1_R4/c1_c1` -> `R1_R4/c2_c1` -> `R1_R3/c1_c1`, first reversible `Delta`, `d = +1`): verify `100%` exact spaceless round-trip on `8 × 1,000` random 17-letter strings; generate `500` odd + `500` even lines (`70%` wheel lines of `7–10` turns split into `3–5` words + `30%` Currier B OOV lines).
   - **Control gate:** Exact blind recovery of `(Delta, d)`, `>= 49/50` vs BOTH nulls on `even_2word` AND `even_run`, and `20/20` word order.
2. **`PLANT_RAY_HT`** (deterministic choice order: `R1_R4/head_tail_ray` -> `R1_R3/head_tail_ray`, first reversible `Delta`, `d = +1`): generate `500` odd + `500` even lines (`70%` wheel lines of `7–10` turns split into `3–5` words at turn boundaries + `30%` OOV lines); report exact `unique_parse` rate given `q_0`.
   - **Control gate:** Exact blind table recovery, `>= 49/50` vs BOTH nulls on `even_2word_wb`, `even_2word_uniq`, AND `even_run_wb`, and `20/20` word order.

## 5. Pre-Registered Decision Criterion (`H_twodisc_ray`)
Passes iff BOTH `PLANT_RAY_FIXED` and `PLANT_RAY_HT` pass their full control gates AND any of the `8` `(pair, mode)` rows simultaneously:
1. Beats `>= 49/50` of BOTH `DEALT_MATCHED` and `SHIFTED_INNER_QUADS` on held-out primary **`even_2word`** (`even_2word_wb` for `head_tail_ray`) in BOTH `ZL_B` and `IT_B`; **AND**
2. Beats `>= 19/20` within-line word-order shuffles (`even_2word_ord`) in BOTH `ZL_B` and `IT_B` with word-order excess exceeding the `5` spot-checked `SHIFTED_INNER_QUADS` draws.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `radial_twodisc_ray_composition.py`
- `ray_composition_geometry.tsv`
- `ray_composition_currier_b.tsv`
- `README.md`
