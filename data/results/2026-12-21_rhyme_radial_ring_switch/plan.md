# Pre-Registration Plan: Radial Ring-Switching of 1-Substitution Rhyming Neighbors on Physical `f57v` (`rym_stridani_prstencu`) (I632)

**Date:** 2026-12-21  
**Allocated fact code:** `I632`  
**Script to be written after this commit:** `data/results/2026-12-21_rhyme_radial_ring_switch/rhyme_radial_ring_switch.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **Physical `f57v` geometry usage:** Directly loads exact glyph and canon-unit angular intervals from `box.sources.wheel.glyphs(ring)` (`rings = 1, 2, 3, 4`, `CANON`) and interval geometry from `box.wheel.arcs`.
- **Discovery honesty:** 100% blind pre-registration testing the open theory `rym_stridani_prstencu` in `docs/teorie/teorie.toml` (RemoteFox 31 Oct – 1 Nov 2026; left untested by `I249` [Ring-2 shift only] and `I304` [ways solver, not radial alignment]). Zero radial-rhyme scores were computed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** Do 1-substitution rhyming neighbors on the same manuscript line (`len(u1) == len(u2) >= 2`, unit Hamming distance `== 1`, e.g., `otar ↔ okar`, `qokeedy ↔ qoteedy`, `chedy ↔ shedy`, `daiin ↔ saiin`) draw their differing unit `(a, b)` (Track A) or their differing contextual piece `(p_1, p_2)` of length `>= 2` units (Track B) from items standing radially above each other across different rings (`r_1 != r_2`) of physical `f57v` — either in the drawn orientation (`Delta = 0°`) or at a single fixed relative rotation `Delta*` between rings (Track C) — more often than under `200× RING_ROT`, `200× DEALT_MATCHED`, and `200× NON_ADJ_SAME_PAGE`?

## 1. Neighbor Definition & Physical Radial Geometry
- **Corpora:** Currier B (`ZL_B`, `IT_B` primary) and Currier A (`ZL_A`, `IT_A` secondary), loaded via `box.sources.pages(..., language=...)` excluding `f57v`, `f66r`, and uncertain words.
- **Unit tokenization:** Standard EVA/wheel units (`c[ktpf]h|ch|sh|.`) applied identically to manuscript words and `box.sources.wheel.glyphs(ring)` item texts.
- **1-substitution rhyming neighbors:** All consecutive same-line pairs `(w_1, w_2)` with `len(u1) == len(u2) >= 2` and exactly one differing unit position `i` (`a = u1[i] != u2[i] = b`, all other positions identical). (Also report the `k ↔ t` subset separately as a diagnostic, since `k ↔ t` motivated the theory.)
- **Angular distance between two intervals `[s1, e1]` and `[s2, e2]` on the circle:** `0°` if the intervals overlap, else the shortest circular gap between endpoints (`arcs.gap`). Two occurrences on rings `r_1 != r_2` are radially aligned within tolerance `tol` iff `ang_dist <= tol` (primary `tol = 5.0°`; also report exact overlap `0.0°` and `10.0°`).

**Built-in startup sanity checks:**
1. Verify the exact angular alignments noted in `docs/teorie/teorie.toml` (`rym_stridani_prstencu`) directly from `box.sources.wheel.glyphs`: `karody` (R1) vs `tchor` (R3) vs `teodar` (R4) near `184°`; `kedar` (R3) vs `otodal` (R4) near `208°`; `dkals` (R1) vs `chety` (R3) near `137°`.
2. Verify `RING_ROT` preserves exact ring item counts, glyph counts, and interval widths.

## 2. Three Measurement Tracks & Three `200×` Nulls

### Track A — Single-Unit Radial Ring Switch (`a` on `r_1`, `b` on `r_2 != r_1`, `Delta = 0°`)
Evaluated on both **output rings `{1, 3, 4}`** and **all rings `{1, 2, 3, 4}`**:
- For each rhyming neighbor pair `(w_1, w_2)` with differing units `(a, b)` (restricted to pairs where both `a` and `b` appear on the ring set with at least one cross-ring pair `(r_1 != r_2)`):
  - **`glyph_density` (PRIMARY for Track A, avoids 100% ceiling saturation):** Fraction of all cross-ring occurrence pairs `(occ(a) on r_1, occ(b) on r_2)` with `r_1 != r_2` that lie within `<= 5.0°` radially, averaged over all eligible rhyming neighbor pairs.
  - **`glyph_any_hit` (secondary):** Fraction of eligible pairs having at least one cross-ring radial alignment (`<= 5.0°`, plus `0.0°` and `10.0°`).

### Track B — Contextual Piece Radial Ring Switch (`p_1` on `r_1`, `p_2` on `r_2 != r_1`, `len >= 2` units, `Delta = 0°`)
Using all contiguous unit substrings of length `>= 2` from physical items on output rings `{1, 3, 4}` (each occurrence carries its exact glyph-span interval `[g_start, g_end]` from `box.sources.wheel.glyphs`):
- For each rhyming neighbor pair `(w_1, w_2)` differing at unit `i`, collect all aligned contextual piece pairs `(p_1, p_2)` (`p_1 = u1[s:e]`, `p_2 = u2[s:e]`, `s <= i < e`, `e - s >= 2`) such that `p_1` and `p_2` occur on different rings `r_1 != r_2` of `{1, 3, 4}`:
  - **`piece_density` (PRIMARY for Track B):** Mean over eligible pairs of `(cross-ring aligned piece occurrences within <= 5.0°) / (total cross-ring piece occurrences)`.
  - **`piece_any_hit` (co-primary for Track B):** Fraction of eligible pairs having at least one cross-ring contextual piece pair within `<= 5.0°` (also reporting `0.0°` and `10.0°`).

### Track C — Fixed Relative Rotation Between Rings (`odd → even` Folios, `Delta* ∈ {0..359°}`)
For each cross-ring pair `(R1, R3)`, `(R1, R4)`, `(R3, R4)` (plus `12|34` pooling `R1` against `R3+R4`):
- On `odd` folios, select `Delta* ∈ {0..359°}` maximizing `piece_density` (and separately `glyph_density`) within `<= 5.0°` (breaking ties by smallest `Delta`).
- On `even` folios, evaluate at `Delta*` (all three nulls perform identical blind `odd → even` `Delta*` selection!).

### Three `200×` Nulls
1. **`RING_ROT` (`200×`):** Independently rotate each ring `r` by a uniform random angle `u_r ∈ [0°, 360°)` (preserves exact internal ring layout; destroys drawn cross-ring radial alignment).
2. **`DEALT_MATCHED` (`200×`):** Independently shuffle the circular order of whole items within each ring `r` (preserving exact item lengths/spans packed around `360°` proportionally to drawn gaps; destroys drawn angular placement).
3. **`NON_ADJ_SAME_PAGE` (`200×`):** Sample the exact same number of 1-substitution rhyming pairs per page from *non-adjacent* words of the same page (`|j_2 - j_1| >= 2` on the same line, or words on different lines of the same page; separates *neighbor* ring-switching from general page vocabulary similarity as in `I249`).

## 3. Calibrated Positive Planted Controls (`50%` Wheel Rhyme / `50%` Noise)
1. **`PLANT_RADIAL_GLYPH_0`:** Same number of pairs per page as `ZL_B`; `50%` of pairs have `(a, b)` drawn from true cross-ring (`{1, 3, 4}`) radially aligned (`<= 5.0°`) unit pairs on drawn `f57v`, `50%` from `ZL_B` non-adjacent same-page rhymes. **Gate:** `>= 196/200` against ALL THREE nulls on Track A (`glyph_density`).
2. **`PLANT_RADIAL_PIECE_0`:** Same number of pairs per page as `ZL_B`; `50%` of pairs are genuine 1-substitution contextual piece pairs (`len >= 2`) lying radially above each other (`<= 5.0°`) across different rings `{1, 3, 4}` on drawn `f57v`, `50%` from `ZL_B` non-adjacent same-page rhymes. **Gate:** `>= 196/200` against ALL THREE nulls on Track B (`piece_density` and `piece_any_hit`).
3. **`PLANT_RADIAL_PIECE_90`:** Same setup on `(R1, R4)` with inner ring R4 rotated by fixed `Delta = +90°` (`50%` aligned at `+90°` / `50%` noise). **Gate:** Must blindly recover `Delta*` within `±5°` of `90°` on `odd` folios AND clear `>= 196/200` against ALL THREE nulls on `even` folios in Track C (`(R1, R4)` `piece_density`).

## 4. Pre-Registered Decision Criterion (`H_rhyme_radial_switch`)
Passes iff all three positive control gates pass AND on real Currier B (`ZL_B` AND `IT_B` simultaneously) any primary metric in Track A (`glyph_density`), Track B (`piece_density` or `piece_any_hit`), or Track C (`odd → even` `piece_density` or `glyph_density`) clears **`>= 196/200`** against ALL THREE nulls (`RING_ROT`, `DEALT_MATCHED`, `NON_ADJ_SAME_PAGE`). Currier A (`ZL_A`, `IT_A`) is reported alongside with the same criterion.

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `rhyme_radial_ring_switch.py`
- `rhyme_radial_tracks_ab.tsv`
- `rhyme_radial_track_c.tsv`
- `README.md`
