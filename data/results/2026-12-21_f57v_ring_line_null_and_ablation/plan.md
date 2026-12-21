# Pre-registration Plan: `f57v` Ring Adjacency vs. Manuscript-Line Null and Single-Ring Dealt Ablation (I613)

- **Date:** 2026-12-21
- **Fact code:** `I613`
- **Family:** `neon`
- **Follow-up to:** [I611](../2026-12-21_mod_capacity_and_wheel_clustering/README.md) Part 2 (specifically limits 4 and 5: single-ring attribution of the `±15°` window-stem deficit, and the open alternative reading that `f57v` Ring 3 / Ring 1 neighbor similarity does not exceed ordinary Voynich manuscript prose).

## 1. Wheel Disclosure
This measurement calls `box.wheel.Wheel(discs="12|34")` and `box.wheel.dealt_items.dealt_rings(..., matched=True)` directly. Both item identity and physical order / angular position on `f57v` directly drive every metric in Parts A and B.

## 2. Research Questions
1. **Part A (Manuscript-line-neighbor null):** Does adjacent 2-gram Jaccard similarity on `f57v` Ring 1 (`33` multi-char items) or Ring 3 (`21` multi-char items) exceed ordinary contiguous slices of Voynich manuscript text — both in raw adjacent Jaccard and in vocabulary-controlled sequential order lift (`obs - within_slice_perm`)?
2. **Part B (Single-ring dealt ablation):** Which individual ring (`R1`, `R3`, or `R4`) drives the `I610`/`I611` below-null deficit (`0/200`) in distinct producible stems per `±15°` window when dealt alone via `dealt_rings(..., matched=True)`?

## 3. Exact Metrics, Nulls, and Controls

### Part A — `ring_vs_manuscript_lines.tsv`
- **Wheel sequences:** Multi-character alphabetical items (`len >= 2`, excluding `@...`, `v`, `x`, matching `I611` `ring_neighbor_similarity`) from `f57v` Ring 1 (`L = 33`) and Ring 3 (`L = 21`).
- **Two token representations:**
  1. `NORM`: `I611` `norm_wheel_piece` (`sh->ch`, `e+->e`, `i+->i`, `a->o`).
  2. `RAW`: exact EVA strings without normalization.
- **Metrics per sequence:**
  - `adj_jac_lin` (mean 2-gram Jaccard over `L - 1` linear adjacent pairs) and `adj_jac_circ` (over `L` circular pairs).
  - `within_perm_mean`: mean `adj_jac_lin` over random permutations of the exact same `L` items (`1,000` permutations for real `f57v` and planted/shuffled reference sequences; `50` permutations per slice for each of the `500` manuscript slices).
  - `seq_lift = adj_jac_lin - within_perm_mean` (controls for baseline vocabulary overlap differences between `f57v` and prose pages).
  - Supporting feature-adjacency checks: `norm_head_adj` (normalized initial character/digraph match), `last_char_adj` (final character match), and `has_adj_repeat` (`>= 1` exact adjacent word repeat, testing `okal | okal` on R1).
- **Manuscript-line-neighbor null (`500×` contiguous slices per corpus, seed `20261221`):**
  - Corpora: `ZL_A`, `ZL_B`, `IT_A`, `IT_B` (plus agreed `ZLandIT_B` pages with `>= 35` valid tokens, concatenating lines within each folio and drawing contiguous length-`L` slices uniformly at random from eligible folios).
- **Positive planted control:** `f57v` R1 and R3 sorted lexicographically by `(norm_wheel_piece(t), t)` (exact same words, clustered order).
- **Negative shuffled control:** mean across `20×` random permutations of `f57v` R1 and R3 (verifying `seq_lift ≈ 0`).

### Part B — `single_ring_ablation.tsv`
- Exact `I611` `collect_stem_pieces(..., strip_gal_pref=True/False)` and `±15°` 36-bin `mean_stems_per_bin` and `best_tok_cov_pct` on `ZL_B`, `IT_B`, and `f66r` (`box.wheel.Wheel(discs="12|34")`).
- **`200×` `box.wheel.dealt_items.dealt_rings(..., matched=True)` (seed `20261221`)** under four ablation modes:
  1. `ONLY_R1` (deal R1; keep R3, R4 drawn)
  2. `ONLY_R3` (deal R3; keep R1, R4 drawn)
  3. `ONLY_R4` (deal R4; keep R1, R3 drawn)
  4. `R1+R3+R4` (deal all three, exact `I611` reproduction)
- **Positive single-ring planted controls:** `PLANTED_ONLY_R1` (sort R1 alone by normalized stem, keep R3/R4 drawn) and `PLANTED_ONLY_R3` (sort R3 alone, keep R1/R4 drawn), verifying each ablation selectively responds to clustering on its own ring.

## 4. Pre-registered Pass / Refutation Criteria
- **`H_above_prose` (device-level clustering above ordinary manuscript prose):** Passes ONLY if, on `f57v` Ring 1 OR Ring 3 (`NORM` representation), BOTH `adj_jac_lin` AND vocabulary-controlled `seq_lift` exceed `>= 475/500` (`>= 95%`) of contiguous manuscript slices across all four full corpora (`ZL_A`, `ZL_B`, `IT_A`, `IT_B`), while the positive planted clustered-ring control passes `>= 475/500` on both metrics.
- If `H_above_prose` fails while the positive planted control passes, the above-prose device-clustering reading of `I611` Part 2 is **refuted** (even if Part B isolates which individual ring drives the `I610`/`I611` dealt-ring window deficit).
- Single-ring attribution in Part B is deemed clear if one ring alone yields `<= 10/200` (`<= 5%`, `real > dealt`) on `ZL_B` and `IT_B` `mean_stems_per_bin` while the other two rings remain above `10/200`.
