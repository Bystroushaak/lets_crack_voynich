# Pre-Registration Plan: Same-Ring Angular Stepping of 1-Substitution Rhyming Neighbors on Physical `f57v` (1 Nov Variant of `rym_stridani_prstencu`) (I633)

**Date:** 2026-12-21  
**Allocated fact code:** `I633`  
**Script to be written after this commit:** `data/results/2026-12-21_rhyme_same_ring_step/rhyme_same_ring_step.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **Physical `f57v` geometry usage:** Directly loads exact glyph-span angular intervals from `box.sources.wheel.glyphs(ring)` (`rings = 1, 3, 4`, `CANON`) and verifies interval math against `box.wheel.arcs`.
- **Discovery honesty:** 100% blind pre-registration testing the remaining untested **1 Nov same-ring variant** of `rym_stridani_prstencu` noted in `I632` and `docs/teorie/teorie.toml` (RemoteFox 1 Nov 2026: *"on row 4 `k -> t` is about 90°. just to that yesterday's theory that words that have `t` often have a following word that has `k` in it"*). Zero same-ring stepping scores were computed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** Do 1-substitution rhyming neighbors on the same manuscript line (`len(u1) == len(u2) >= 2`, unit Hamming distance `== 1`) take their differing contextual pieces `(p_1, p_2)` (`len >= 2` EVA units) from the **same output ring** (`r_1 == r_2 ∈ {1, 3, 4}`) separated by a constant directed angular step `S ∈ {1..359°}` — specifically near a quarter turn (`+90°`, `-90°`, or `180°` within `±10°` to accommodate `f57v`'s unequal quadrants `84.7°–97.7°`, cf. `I293`) or any blind `odd → even` step `S*` — more often than under `200× DEALT_MATCHED` and `200× NON_ADJ_SAME_PAGE`?

## 1. Neighbor Definition, Same-Ring Contextual Pieces, and Sanity Checks
- **Corpora:** Currier B (`ZL_B`, `IT_B` primary) and Currier A (`ZL_A`, `IT_A` secondary), loaded via `box.sources.pages(..., language=...)` excluding `f57v`, `f66r`, and uncertain words.
- **1-substitution rhyming neighbors:** Identical to `I632` (`len(u1) == len(u2) >= 2`, exactly one differing EVA unit `a != b` at index `di` under `c[ktpf]h|ch|sh|.`).
- **Same-ring contextual piece pairs (`len >= 2` units):** For each rhyming neighbor pair `(w_1, w_2)` differing at `di`, collect all aligned substrings `(p_1, p_2)` covering `di` (`len >= 2`) where both `p_1` and `p_2` occur on the **same ring `r`** (`r ∈ {1, 3, 4}`).
- **Directed angular step `S ∈ {1..359°}`:** An occurrence `(p_1, a_1)` and `(p_2, a_2)` on the same ring `r` matches step `S` within tolerance `tol` (`tol = 10.0°` primary for unequal quadrants `84.7°–97.7°`; also reporting `tol = 5.0°` as a secondary check) iff `arc_dist(shifted(a_1, S), a_2) <= tol` (i.e. `p_2` sits `+S°` clockwise from `p_1` on ring `r`).
- **Metric (`same_ring_density(S)`):** Over all eligible rhyming neighbor pairs having at least one same-ring contextual piece pair `(p_1, p_2)` on the ring scope (`R1`, `R3`, `R4`, or pooled `SAME_RING_134`), the mean fraction of same-ring piece-occurrence pairs matching directed step `S` within `<= tol`.

**Built-in startup sanity checks:**
1. Inspect the drawn `k` and `t` positions on Ring 4 directly from `box.sources.wheel.glyphs(4)` (verifying the `~74°` offset cited in `teorie.toml`).
2. Verify exact equivalence between O(1) prefix-sum `add_step_interval` and direct `box.wheel.arcs` `arc_dist` across `500` random arc pairs (`100%` exact).

## 2. Two Measurement Tracks & `200×` Nulls

### Track 1 — Blind Full-Circle Same-Ring Step (`odd → even` Folios, `S* ∈ {1..359°}`, `tol = 10.0°`)
Evaluated on `SAME_RING_134` (primary pooled), plus individual rings `R1`, `R3`, `R4` (where eligible `n_even >= 20`):
- On `odd` folios, select `S* = argmax_{S in 1..359} same_ring_density_odd(S)`.
- On `even` folios, evaluate `same_ring_density_even(S*)`.
- Also report undirected/symmetric step `|S| ∈ {1..180°}` (matching either `+S` or `-S`) as a secondary check.

### Track 2 — Direct Canonical Quarter/Half Steps (`S ∈ {+90°, 270° [-90°], 180°}`, Full Corpus, `tol = 10.0°` & `5.0°`)
Evaluated directly on full Currier B and A without searching over `359` angles (directly testing RemoteFox's 1 Nov `~90°` hypothesis), plus a direct `t → k` vs `k → t` directional balance count on adjacent 1-sub rhymes (`w_1` has `t`, `w_2` has `k` vs reverse, tested by exact two-sided binomial sign check).

### Two `200×` Nulls (Plus Directional Swap Check)
1. **`DEALT_MATCHED` (`200×`):** Independently shuffle circular order of whole items on each ring `r ∈ {1, 3, 4}` preserving exact item spans and drawn gap lengths (destroys all fixed same-ring angular steps `S`). Identical blind `odd → even` `S*` selection on Track 1.
2. **`NON_ADJ_SAME_PAGE` (`200×`):** Sample the exact same count of 1-substitution rhymes per page from non-adjacent pairs of the same page (separates adjacent stepping from general page vocabulary similarity). Identical blind `odd → even` `S*` selection on Track 1.
3. **`PAIR_ORDER_SWAP` (`200×`, Track 2 directional check):** Randomly swap `(w_1, w_2) ↔ (w_2, w_1)` with probability `0.5` on every adjacent rhyme pair (tests whether `+90°` beats `-90°` directionally).

## 3. Calibrated Positive Planted Control (`PLANT_SAME_RING_90`)
Built on exact `ZL_B` per-page 1-substitution rhyme counts:
- `50%` of pairs are drawn uniformly from genuine 1-substitution contextual piece pairs `(p_1, p_2)` (`len >= 2`) lying on the **same ring `r ∈ {1, 3, 4}`** with `p_2` sitting `+90° ± 10°` clockwise from `p_1` on drawn `f57v`.
- `50%` of pairs are drawn from `ZL_B` non-adjacent same-page rhymes.
- **Control gate:** `PLANT_SAME_RING_90` MUST (a) blindly recover `S*` within `±10°` of `90°` on `odd` folios in Track 1 (`SAME_RING_134`), AND (b) clear **`>= 196/200`** against BOTH `DEALT_MATCHED` and `NON_ADJ_SAME_PAGE` on Track 1 (`SAME_RING_134` `even` folios) AND on Track 2 (`SAME_RING_134` at `S = +90°`). Any individual ring (`R1`, `R3`, `R4`) whose control misses its gate is marked `not evaluable`.

## 4. Pre-Registered Decision Criterion (`H_same_ring_step`)
Passes iff `PLANT_SAME_RING_90` passes its control gate AND on real Currier B (`ZL_B` AND `IT_B` simultaneously) any evaluated scope clears **`>= 196/200`** against BOTH `DEALT_MATCHED` and `NON_ADJ_SAME_PAGE` on Track 1 (`odd → even` `S*`) OR on any canonical step `S ∈ {+90°, 270°, 180°}` in Track 2 (`>= 198/200` Bonferroni-tightened for 3 steps). Currier A (`ZL_A`, `IT_A`) is reported alongside with the same criterion.

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `rhyme_same_ring_step.py`
- `same_ring_track1.tsv`
- `same_ring_track2.tsv`
- `README.md`
