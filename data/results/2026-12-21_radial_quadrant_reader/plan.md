# Pre-Registration Plan: Direct Radial 4-Quadrant Reading (`+M[q, x] + offset`, Without Pink Pointers) on Physical `f57v` (I626)

**Date:** 2026-12-21  
**Allocated fact code:** `I626`  
**Script to be written after this commit:** `data/results/2026-12-21_radial_quadrant_reader/radial_quadrant_reader.py`  
**Seed:** 20261221

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.angle_rings.load()` (exact scanned `0.1°` glyph centers on Rings 1–4, `A = 3,600`, and exact Ring-2 `4 × 17` letter middles `M = RINGS[2].middles.reshape(4, 17)`). Does **not** use the pink `v` angles as reading pointers; the four pink `v` marks simply separate the four `17`-letter quadrant copies `Q0, Q1, Q2, Q3` on Ring 2.
- **Discovery honesty:** 100% blind pre-registration. Zero direct radial `+M[q, x]` reversibility counts and zero manuscript evaluations of radial 4-quadrant codebooks were run prior to this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question (stepping outside the closed `I620`–`I625` pink-pointer family):** All six facts `I620`–`I625` tested turning Ring 2 so that input letter `x` lands under a fixed mark `h` and reading under the four pink `v` pointers (`contact = (h + arms[p] - M[k, x]) mod 3600`, negative `-M` mirror orientation). Here we test the simpler, non-pointer physical use of `f57v`: **the writer finds plaintext letter `x ∈ {0..16}` directly in active quadrant `q ∈ {0, 1, 2, 3}` on Ring 2 (`angle = (M[q, x] + offset) mod 3600`, positive `+M` radial orientation), copies directly outward on Ring 1 or inward on Ring 3 (`L = 2`, `L = 3`, or parameter-free minimal prefix-free `1–4` signs), and advances to the next quadrant `q -> (q + d) mod 4` (`d ∈ {+1, -1}`)**. Does direct radial 4-quadrant reading — either at the drawn wheel position `offset = 0°` or at any rigid rotation `offset ∈ [0°, 360°)` of Ring 2 against Rings 1 and 3 — yield higher reversibility (Part A) or read continuous Currier B prose (Part B) above length-matched dealt rings and independently shifted quadrants?

## 1. Exact Radial 4-Quadrant Model (`+M[q, x] + offset`)
For any rigid angular offset `offset ∈ {0, ..., 3599}` (`0.1°` resolution) between Ring 2 and the output ring(s), quadrant `q ∈ {0, 1, 2, 3}`, and Ring-2 letter `x ∈ {0..16}`:
- Radial contact angle on output ring `r_q ∈ {1, 3}`: `angle = (M[q, x] + offset) % 3600` (nearest scanned glyph center on ring `r_q`).
- **Four radial ring assignments (excluding Ring 4 because its `60` signs allow at most `15–16` distinct outputs per quadrant, never `17`, cf. `I621`):**
  1. `R1_rad`: `(1, 1, 1, 1)` — all 4 quadrants read outward on Ring 1.
  2. `R3_rad`: `(3, 3, 3, 3)` — all 4 quadrants read inward on Ring 3.
  3. `R1_R3_alt_rad`: `(1, 3, 1, 3)` — even quadrants (`Q0, Q2`) read outward on Ring 1, odd (`Q1, Q3`) inward on Ring 3.
  4. `R1_R3_pair_rad`: `(1, 1, 3, 3)` — `Q0, Q1` outward on Ring 1, `Q2, Q3` inward on Ring 3.
- **Three exact parameter-free reversible readout widths:**
  1. **`L = 2`**: 2 contiguous clockwise signs from the radial contact; reversible iff all `4` quadrants have `17` distinct 2-sign pieces.
  2. **`L = 3`**: 3 contiguous clockwise signs; reversible iff all `4` quadrants have `17` distinct 3-sign pieces.
  3. **`PF` (`1–4` sign minimal prefix-free)**: at every `L = 4`-reversible `offset`, take `code(q, x) = t_x[:k_x]` where `k_x ∈ {1, 2, 3, 4}` is the minimal length unique among `{t_0[:k_x], ..., t_16[:k_x]}` (`100%` instantaneous spaceless round-trip decoding, zero fitted parameters).

**Built-in startup sanity checks:**
1. Exact orientation distinction check: confirm `+M[q, x]` produces distinct contact sequences from `-M[q, x]` (`I620`–`I623`) on `R1` and `R3`.
2. Exact 64-table `uint64` bitpacked DP verification (for `L = 2`, `L = 3`, and `PF`) against a deterministic scalar decoder on `500` `ZL_B` 2-word pairs × `70` unique tables (`100%` exact match, `0` discrepancies).

## 2. Part A: Direct Radial Reversibility Geometry & Drawn `offset = 0°` Check (`100×` Nulls)
For all `4` configs across all `3,600` offsets:
- Measure exact reversible counts `n_rev(L = 2)`, `n_rev(L = 3)`, `n_rev(L = 4)`, `n_rev(to_end)`, and `min_pf_len` (minimum mean minimal prefix-free length across `L = 4`-reversible offsets), plus **exact collision count at the drawn wheel position `offset = 0°`** (and minimum collision count within `±2.0°` of `0°`, i.e., `offset ∈ [-20..+20] mod 3600`).
- Compare against:
  1. **`100× DEALT_MATCHED`:** Length-matched item permutations per ring keeping exact scanned `0.1°` sign middles fixed.
  2. **`100× SHIFTED_QUADRANTS`:** Real `f57v` rings (`R1, R3`) and real intra-quadrant Ring-2 spacing `M[q, :]`, but each of the 4 quadrants `Q0..Q3` is shifted independently by a uniform random angle `s_q ∈ [0, 3600)` (direct radial analogue of `PERTURBED_CROSS`).

## 3. Part B: Out-of-Sample Currier B Prose Evaluation (`odd → even`, `50×` Nulls)
- **Corpora:** `ZL_B` and `IT_B` Currier B prose (`box.sources.pages`, excluding `f57v`, `f66r`, uncertain words; `Xch` expansion, `ch|sh|.` tokenization), split strictly `odd` (selection) -> `even` (out-of-sample evaluation).
- **12 rows (`4` configs × `3` widths `L = 2, L = 3, PF`):**
  - Across all unique reversible 4-quadrant tables in `offset ∈ [0, 3600)` and both quadrant cycle directions `d ∈ {+1, -1}` (zero truncation; `0` reversible tables recorded explicitly as `0`), select the single global maximum on `odd` folios by **`odd_2word`** (exact boundary-aligned deterministic decoding of consecutive within-line 2-word pairs concatenated without spaces, starting at any `q_0 ∈ {0..3}`), breaking ties by `odd_run` and `odd_word`.
  - Evaluate held-out **`even_2word`** (PRIMARY), **`even_run`** (complete held-out `even` runs, `1,216` `ZL_B` / `1,215` `IT_B`), **`even_word`**, core word admissibility (`qokee`, `qokeedy`, `shedy`, `chedy`, `qokaiin`, `daiin`), and **`even_2word_ord`** (`20×` within-line word-order shuffles + spot-5 `SHIFTED_QUADRANTS` word-order check on every active row to detect Currier B's 1-step seam artifact).
  - Compare against **`50× DEALT_MATCHED`** and **`50× SHIFTED_QUADRANTS`** with full exact `odd_2word` refitting on every null draw.

## 4. Calibrated Positive Planted Controls (`PLANT_RAD_L2` & `PLANT_RAD_PF`)
Built on real `f57v` `R1_R3_alt_rad` (fallback order if `n_rev == 0`: `R1_R3_alt_rad` -> `R1_rad` -> `R3_rad`, using the first reversible `offset`, `d = +1`):
- Verify **`100%` exact spaceless round-trip decoding** on `8 × 1,000` random 17-letter strings (`4` start quadrants × `2` directions) for both `PLANT_RAD_L2` and `PLANT_RAD_PF`.
- Generate `500` odd + `500` even synthetic lines (`70%` wheel lines of `7–10` consecutive quadrant turns segmented into `3–5` words at turn boundaries + `30%` Currier B OOV lines).
- **Control gate:** Blind `odd_2word` search across all `3,600 × 2` settings must recover the planted `(offset, d)` (exact table equivalence), clear `>= 49/50` against BOTH `DEALT_MATCHED` and `SHIFTED_QUADRANTS` on held-out `even_2word` AND `even_run`, and beat `20/20` within-line word-order shuffles.

## 5. Pre-Registered Decision Criterion (`H_radial_quadrant`)
Passes iff BOTH `PLANT_RAD_L2` and `PLANT_RAD_PF` pass their full control gates AND any of the `12` `(config, width)` rows simultaneously:
1. Beats `>= 49/50` of BOTH `DEALT_MATCHED` and `SHIFTED_QUADRANTS` on held-out **`even_2word`** in BOTH `ZL_B` and `IT_B`; **AND**
2. Beats `>= 19/20` within-line word-order shuffles (`even_2word_ord`) in BOTH `ZL_B` and `IT_B` with word-order excess exceeding the `5` spot-checked `SHIFTED_QUADRANTS` draws.

## 6. Planned Output Files
- `plan.md` (this file, committed before code)
- `radial_quadrant_reader.py`
- `radial_geometry.tsv`
- `radial_currier_b.tsv`
- `README.md`
