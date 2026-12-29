# 2026-10-30 baterie_b

```toml
name = "baterie_b"
date = 2026-10-30
datum_zdroj = "battery run"
family = "baterie_b"
what = "Part B of the battery of analyses: 13 analyses on box.sources and the Result contract, parity old number → ZL → his reading"
question = "Do the analyses that read through the MDL reader cipher_units_slots (and seam_row_step, column_char_line_info, label_state) give the same numbers as before after the rewrite onto box.sources, and what moves under his reading?"
measure = "each analysis its own (analysis_results.toml in both runs); reader parity by exact-match tests"
null = "each analysis its own"
control = "reader: tests/test_mdl_reader_parity.py (under ZL with sh = s, r, d exactly the old documents; under his reading exactly the old corpus remotefox), tests/test_seam_row_step.py, tests/test_column_char_line_info.py, tests/test_label_state.py (under ZL exactly the old pieces, set A23, labels); analyses: check for each separately, neprošla for 4 of 13 in both runs"
script = "scripts/analysis/run_all.py"
scripts = ["scripts/analysis/run_all.py", "scripts/cipher_units_slots.py", "scripts/analysis/stranka/gallows_e_setting.py", "scripts/analysis/stranka/page_autocorrelation.py", "scripts/analysis/stranka/page_turn_jump.py", "scripts/analysis/stranka/page_colour_core_echo.py", "scripts/analysis/stranka/page_colour_slots.py", "scripts/analysis/stranka/page_e_given_skeleton.py", "scripts/analysis/slovo/abbreviation_law.py", "scripts/analysis/slovo/codeword_grammar.py", "scripts/analysis/slovo/low_entropy_substitution.py", "scripts/analysis/sev/word_order_operations.py", "scripts/analysis/sev/seam_row_step.py", "scripts/analysis/f66r/column_char_line_info.py", "scripts/analysis/popisky/label_state.py"]
commit = "f68562fa"
verdict = "description"
result = "Under ZL the reader is exactly the old one (under his reading too the old corpus remotefox). The numbers of the hands hold to the 2nd to 3rd decimal place; what moves comes from the canon (sh also with y, 12 readings instead of 9) and from the per-unit draws, not from the reader. Under his reading only hand 1 (f49v) and label_state (+9 labels from his f66r and f49v) move against ZL. The check failed for page_turn_jump (before too), page_colour_slots (before too), page_colour_core_echo (by a hair, K2r) and word_order_operations (C1 by a hair)."
zdroj_vysledku = "README.md"
facts = ["I146", "I161", "I200", "I201", "I203", "I204", "I206", "I207", "I210"]
files = ["2026-10-30_analysis_zl_canon/analysis.md", "2026-10-30_analysis_remotefox_canon/analysis.md"]
data_in_git = true
filled = "by hand"
```

Two runs of the battery (`run_all.py --only …`, canon, 30 Oct 2026) over the same code: [under ZL](2026-10-30_analysis_zl_canon/analysis.md) and [under his reading](2026-10-30_analysis_remotefox_canon/analysis.md); the printout of each analysis lies alongside as `<name>_run.txt`. The old number is from the printout before the rewrite (`corpus.use_reading("remotefox")`, `sh` as `s`, `r`, `d`, one stream of draws for the whole run).

**Result:** the MDL reader on `box.sources` is under ZL with the old alphabet (`sh` = `s`, `r`, `d`) exactly the old one, under his reading exactly the old `corpus` remotefox; the same exact matches under ZL hold for the pieces of `seam_row_step`, the set A23 of `column_char_line_info` (508 lines) and the labels of `label_state` (1,037). The numbers of the hands move against the old ones by thousandths to hundredths (canon with `y`, per-unit draws); the verdicts hold, except for two borderline ones (below). Popis.

**Limits:** the old and the new number differ at once by the reader (no difference, tests), the canon (`sh` also with `y`) and the draws (a stream per unit instead of one stream); z and the checks move mainly by the draw. His reading so far is f49v and f66r: in hands 2 and 3 nothing changes, in hand 1 only f49v.

| analysis | number | old | ZL | his reading | verdict old → new |
|---|---|---|---|---|---|
| gallows_e_setting | page excess (e in the core), hands 1 / 2 / 3 | 1.051 / 1.134 / 1.122 | 1.051 / 1.136 / 1.120 | 1.051 / 1.136 / 1.120 | page, not line → holds |
| page_autocorrelation | r(1) e, hands 1 / 2 / 3 | 0.309 / 0.381 / 0.397 | 0.309 / 0.377 / 0.367 | 0.312 / 0.377 / 0.367 | hand 1 declines, 2 and 3 undecided (hand 3 correlated before) → partly |
| page_turn_jump | z of the folio e, hands 1 / 2 / 3 | 1.4 / 1.7 / 1.0 | 1.9 / 1.4 / 1.0 | 1.9 / 1.4 / 1.0 | K5 of the shape of hand 2 failed (2.7 → 2.8) → check failed |
| page_colour_core_echo | core colour that remains (ramstav), hands 1 / 2 / 3 | 0.258 / 0.220 / 0.203 | 0.246 / 0.209 / 0.180 | 0.320 / 0.209 / 0.180 | holds → check failed: K2r by a hair (frame of the core plant +0.0001, should be < 0; before −0.018) |
| page_colour_slots | core excess (units2), hands 1 / 2 / 3 | 0.044 / 0.018 / 0.062 | 0.037 / 0.022 / 0.061 | 0.044 / 0.022 / 0.061 | K4 failed before too (0.014; now 0.012) → check failed |
| page_e_given_skeleton | z above the null, hands 1 / 2 / 3 | 3.2 / 4.1 / 8.2 | 2.8 / 4.0 / 4.9 | 2.8 / 4.0 / 4.9 | hand 1 across the threshold 3 downwards → partly |
| abbreviation_law | ρ, hands 1 / 2 / 3 | −0.308 / −0.244 / −0.273 | −0.308 / −0.246 / −0.274 | −0.310 / −0.246 / −0.274 | holds → holds |
| codeword_grammar | bits above H of the type per transition, hands 1 / 2 / 3 | 0.421 / 0.411 / 0.404 | 0.430 / 0.419 / 0.414 | 0.437 / 0.419 / 0.414 | no → no (nearest point top 800 → top 2000, 7 of 11) |
| low_entropy_substitution | H within, hands 1 / 2 / 3 | 2.214 / 2.060 / 2.219 | 2.227 / 2.068 / 2.228 | 2.228 / 2.068 / 2.228 | no → no (best candidate P+ → K5, 1 of 3) |
| word_order_operations | page colour, hands 1 / 2 / 3 | 0.191 / 0.129 / 0.147 | 0.189 / 0.124 / 0.145 | 0.186 / 0.124 / 0.145 | partly → check failed: C1 median F1 of Latin 0.070 → 0.048 (threshold 0.05) |
| seam_row_step | d = 1 (standing), hand 3: share, z above (b) | 5.4 %, 3.3 | 5.5 %, 3.1 | 5.5 %, 3.1 | no → no (d = 1 above (b) and (c) nowhere) |
| column_char_line_info | S above the page null (A23) | +0.095, z 5.1 | +0.093, z 5.3 | +0.093, z 5.3 | with a caveat → weak (S3 above the null (4) z 1.4) |
| label_state | distance without state / page / section / occurrence | 6.1 / 19.8 / 12.3 / 34.5 | 6.1 / 19.8 / 12.3 / 34.5 | 6.7 / 19.9 / 10.9 / 43.2 | labels do not need state → no (under his reading 1,046 labels instead of 1,037) |

`low_entropy_substitution` and `codeword_grammar` measure the M1 types differently even within one run (hand 3 2,166 against 2,323): the merging of starts in `core_vocabulary.derive` depends on the draws; the old 2,304.

**Files:** `2026-10-30_analysis_zl_canon/`, `2026-10-30_analysis_remotefox_canon/` (battery output: `analysis.md`, `analysis_results.toml`, `<name>_run.txt`).
