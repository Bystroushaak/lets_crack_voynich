# Plan — Modification Capacity `H(mod | stem, page)` and Physical `f57v` Window Clustering Behind the `I610` A2 Below-Null Anomaly (`2026-12-21_mod_capacity_and_wheel_clustering`, I611)

Pre-registered before writing code in this directory. Directly answers the two open measurements left by [I610](../2026-12-20_stem_mod_and_multislot/README.md).

## 1. Motivation

`I610` Part A1 showed that adjacent 5-axis word modifications are nearly independent within a page (`+0.068–0.074 b`, ~5× below a static `mod -> letter` Latin plant), ruling out a static mapping but leaving open whether modifications carry a message under a changing wheel state — which depends on their **capacity** `H(mod_i | stem_i, page)`, not adjacent MI. Meanwhile, `I610` Part A2 found a systematic **below-null anomaly**: physical `f57v` scored `0/100` (`ZL_B/IT_B`: `24.6%` vs `29.8%`) and `2–3/100` (`f66r`) below `100×` `box.wheel.dealt_items.dealt_rings(..., matched=True)`. A concrete candidate cause is that similar items physically cluster together on `f57v`, reducing the number of distinct stems available inside each `±15°` window compared to dealt rings.

## 2. Two Linked Measurements

### Part 1 — Modification Capacity `H(mod_i | stem_i)` and `H(mod_i | stem_i, page)` (`mod_capacity.tsv`)
- Using the exact 5-axis decomposition from `I610` (`stem_i` + `mod_i = (pref, bench, e_cls, i_cls, oa)`), measure across `ZL_B`, `IT_B`, `ZL∩IT_B`, `ZL_A`, `IT_A`, and `ZL∩IT_A`:
  - Full entropy split `H(word) = H(stem) + H(mod | stem)` and within-page `H(mod | stem, page)` (both raw plug-in over all cells and **Miller-Madow corrected on well-sampled `n >= 5` cells**, plus **held-out `odd -> even` folio cross-entropy `H_ce(mod | stem)`** so sparsity bias is controlled from both sides).
  - Per-axis capacity for `pref` (gallows words), `bench` (bench words), `e_cls` (all words & `e >= 1` words), `i_cls` (all words & `i >= 1` words), and `oa` (`o/a`-bearing words).
  - Reference benchmark on folded 17-letter Caesar Latin and Boccaccio Italian (`H1`, conditional `H2`, and bits per word) to calibrate what `H(mod | stem, page)` can carry.

### Part 2 — Distinct Stems per `±15°` Window and Physical Ring Clustering (`wheel_window_clustering.tsv`)
- Using the exact `I610` A2 `12|34` carrier-stem piece builder (`len >= 2` cuts, `±15°` bins) against **`200×` length-matched `box.wheel.dealt_items.dealt_rings(..., matched=True)`**:
  1. Count **distinct producible stems per `±15°` bin** (mean and max over all 36 bins) for all producible stems, `ZL_B` stems, `IT_B` stems, and `f66r` stems.
  2. Test whether **token coverage per distinct stem** (`best_tok_cov / max_stems_in_bin` and `mean_tok_cov / mean_stems_per_bin`) still sits below `matched` or recovers once distinct-stem count is accounted for.
  3. Measure **direct physical similarity of nearby items on `f57v` Rings 1, 3, and 4** (mean 2-gram Jaccard similarity and exact-stem match rate of ring neighbors within `±15°` and adjacent ring items) on real `f57v` vs `200×` `dealt_rings(matched=True)`, verified on a **positive planted clustered-ring control** (`200/200` power check).

## 3. Pass / Falsification Criteria

- **Part 1 (descriptive capacity measurement):** Reports bounded per-word capacity `H(mod | stem, page)` (plug-in lower bound, `n >= 5` Miller-Madow, and held-out `odd -> even` `H_ce` upper bound) across both transcriptions and agreed lines.
- **Part 2 (explaining the `I610` A2 `0/100` anomaly):** Supports the physical-clustering explanation if real `f57v` produces significantly fewer distinct stems per `±15°` window (`<= 10/200` vs `matched`) AND shows significantly higher physical neighbor similarity on `f57v` rings (`>= 190/200` vs `matched`, with planted clustered-ring control verified at `200/200`).
