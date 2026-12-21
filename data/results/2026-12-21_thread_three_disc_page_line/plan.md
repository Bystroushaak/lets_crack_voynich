# Pre-Registration Plan: Three-Disc Page-Turn + Line-Turn Reading on `box.wheel.thread` (`1|2|34`, `1|23|4`, `12|3|4`) (`disky_radek_stranka`) (I634)

**Date:** 2026-12-21  
**Allocated fact code:** `I634`  
**Script to be written after this commit:** `data/results/2026-12-21_thread_three_disc_page_line/thread_three_disc_page_line.py`  
**Seed:** `20261221`

## 0. Disclosures and Scope
- **`box.wheel` usage:** Directly calls `box.wheel.thread` (`TWO_TURN_GROUPINGS = ("1|2|34", "1|23|4", "12|3|4")`, `PROTOTYPE_CUTS = {whole, left, right}`, `same = CLEAN`, `RINGS = ALL_RINGS`, `Composition.region(grouping)`, `Region.holds`), `box.wheel.envelope`, and `box.wheel.arcs`.
- **Discovery honesty:** 100% blind pre-registration testing one major operationalization of the open theory `disky_radek_stranka` in `docs/teorie/teorie.toml` (RemoteFox 29 Oct 2026: *"watch out, we also have more rings. it is still possible that one sets the line and another the page"*; cf. 8 Nov 2026: *"no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri."*). Prior `box.wheel.thread` carry tests (`I296`, `I628`–`I631`) covered only two-disc `12|34`; `I302` tested rigid two-piece knife programs without a thread. Zero three-disc `box.wheel.thread` page+line scores were computed before this commit.
- **Transcription independence:** `ZL` and `IT` are two transcriptions of the same manuscript sites (transcription independence, not independent replication).
- **Single focused question:** Under any of the three three-disc groupings (`1|2|34`, `1|23|4`, `12|3|4`) on `box.wheel.thread`, when two discs stay fixed relative to each other across an entire folio (`d_page`) while the third disc is free to turn fresh on every line (`d_line(l)`), does `d_page*` fitted on even lines of a folio (`split A`) carry out-of-sample onto odd lines of the same folio excluding repeated word types (`split B_diff`) above `100× PAGE_SHUF_SYM`, `100× CORPUS_LINE_SHUF`, and `100× ARC_SHIFT_2D`?

## 1. Exact 2D Three-Disc Regions & 9 Physical Page/Line Assignments
For each grouping `g ∈ ("1|2|34", "1|23|4", "12|3|4")` (`disc 0` stands, `disc 1` turns by `d1`, `disc 2` turns by `d2`), every word `w` is decomposed via `envelope.decompose_spellings` + `thread.compositions(..., PROTOTYPE_CUTS, RINGS, groupings=(g,), same=CLEAN)`. Each valid `Region(g, (A, B1, B2))` is rasterized onto the `72 × 72` grid (`5°` step ≈ `1` Ring-2 click `5.29°`, `5,184` cells), and the union over all compositions of `w` gives `M_g(w) ∈ {0, 1}^{72 × 72}`.
- **Part A (2D profile shares):** Report exact Currier B (`ZL_B`, `IT_B`) token shares for each grouping: `0` cells (impossible), `1..5,183` cells (strictly 2D-informative, with mean active cell fraction `mean_area_pct`), and `5,184` cells (total 2D joker). Only strictly 2D-informative tokens enter the carry tests.
- **All 9 physical `(page_pair, line_disc)` assignments (`3` groupings × `3` choices of which disc turns per line):**
  For a grouping `D0|D1|D2`:
  1. `line = D2` (`d_page = d1`, `d_line = d2`): `D0` and `D1` stay fixed on the page; `D2` turns per line.
  2. `line = D1` (`d_page = d2`, `d_line = d1`): `D0` and `D2` stay fixed on the page; `D1` turns per line.
  3. `line = D0` (`d_page = (d2 - d1) mod 72`, `d_line = d1`): `D1` and `D2` stay fixed relative to each other on the page; `D0` turns per line.

**Built-in startup sanity checks:**
1. Exact `2D` rasterizer verification: across `100` sampled Currier B words × `20` random `(d1, d2)` grid points per grouping (`6,000` checks), verify that `M_g(w)[i1, i2]` agrees `100%` identically with `any(comp.region(g).holds((5.0*i1, 5.0*i2)) for comp in comps)`.
2. Verify `I290` `qokeeody` and `qokeody` on `1|2|34` (`d1 = 0°, d2 = -30°`) and `12|3|4` (`d1 = -30°, d2 = -30°`).

## 2. Out-of-Sample Page Carry Metric & Three `100×` Nulls
- **Corpora:** `ZL_B` and `IT_B` Currier B folios (`box.sources.pages(..., language="B")`, excluding `f57v`, `f66r`, uncertain words), flattening each folio's lines in reading order `l = 0, 1, ..., L-1`.
- **Metric (`page_carry_diff`):**
  - Within each folio `p`, `split A` = even-indexed lines `l % 2 == 0`; `split B_diff` = odd-indexed lines `l % 2 == 1` excluding all word types appearing in `split A(p)`.
  - For each candidate `d_page ∈ {0..71}`, each line `l ∈ A(p)` takes its best `d_line`: `score_A(p, d_page) = sum_{l in A(p)} max_{d_line} sum_{w in l} M(w, d_page, d_line)`.
  - Select `d_page*(p) = argmax_{d_page} score_A(p, d_page)` (averaging uniformly over tied argmax `d_page`).
  - Evaluate out-of-sample on `split B_diff(p)`: `hit_B(p, d_page*) = sum_{l in B_diff(p)} max_{d_line} sum_{w in l} M(w, d_page*, d_line)`, divided by total `split B_diff` tokens across all folios.
  - Also report **strictly out-of-sample `line_split_carry_diff`** as a diagnostic (within each `B_diff` line, fit `d_line` on even words `j % 2 == 0` of that line at `d_page*` and score odd words `j % 2 == 1` excluding split-A word types of that line, preventing any per-line `d_line` overfitting inflation!).
- **Three `100×` nulls:**
  1. **`PAGE_SHUF_SYM` (`100×`):** Permute `d_page*(q)` across folios `q = perm[p]`, evaluating `d_page*(q)` on `split B(p)` excluding word types in `split A(q)` (symmetric `diff_word` conditioning matching `I629`).
  2. **`CORPUS_LINE_SHUF` (`100×`):** Permute intact whole lines across folios (preserving every line's exact words, length, and internal `d_line`, plus each folio's line count; destroys only shared folio-level `d_page`).
  3. **`ARC_SHIFT_2D` (`100×`):** Independent uniform 2D toroidal shift `(s1, s2) ∈ {0..71}^2` per word type.

## 3. Calibrated Positive Planted Controls (One Per Grouping + Assignment)
For each of the `3` groupings `g ∈ ("1|2|34", "1|23|4", "12|3|4")`, build `3` calibrated controls on the exact `ZL_B` folio/line/word-count skeleton (one for each `line_disc ∈ {D2, D1, D0}`, `9` controls total — or specifically matching each tested configuration so every single one of the `9` cells has its OWN exact positive control!):
- Assign each folio `p` an independent uniform random `d_page(p) ∈ {0..71}` and each line `l` an independent uniform random `d_line(l) ∈ {0..71}`.
- Replace `85%` of words on line `l` with frequency-weighted real `ZL_B` strictly 2D-informative words active at `(d_page(p), d_line(l))`, and `15%` with real `ZL_B` OOV words (`0` cells).
- **Control gate:** A configuration `(g, line_disc)` is **evaluable** iff its own matched `PLANT` control clears **`>= 98/100`** against ALL THREE nulls (`PAGE_SHUF_SYM`, `CORPUS_LINE_SHUF`, `ARC_SHIFT_2D`) on **`page_carry_diff`** (any configuration whose plant misses the gate is marked **`not evaluable`**).

## 4. Pre-Registered Decision Criterion (`H_three_disc_page_line`)
Passes iff any evaluable configuration `(g, line_disc)` among the `9` physical three-disc assignments simultaneously clears **`>= 98/100`** against ALL THREE nulls (`PAGE_SHUF_SYM`, `CORPUS_LINE_SHUF`, `ARC_SHIFT_2D`) on `page_carry_diff` in BOTH `ZL_B` and `IT_B` (and retains positive carry above `PAGE_SHUF_SYM` in the `line_split_carry_diff` diagnostic).

## 5. Planned Output Files
- `plan.md` (this file, committed before code)
- `thread_three_disc_page_line.py`
- `three_disc_profiles.tsv`
- `three_disc_carry.tsv`
- `README.md`
