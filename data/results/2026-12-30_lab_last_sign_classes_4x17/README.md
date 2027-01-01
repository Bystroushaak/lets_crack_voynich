# Do just 2-4 classes of the last sign suffice for a row of 17?

```toml
date = "2026-12-30"
name = "lab_last_sign_classes_4x17"
family = "astrolab_lab"
what = "A check of the cell row-by-last-sign-classes-4x17 (excluded), a narrowing of row-by-last-sign (open): the last written sign (carried across the space) selects one of K = 2, 3, 4 classes (34, 51, 68 cells = the size of 2-4 wheel pointers of 17 pieces each) instead of 25 rows (327 cells)."
question = "Does the last sign of the previous word select, among only 2-4 classes of 17 cells, the pieces that write the following word?"
measure = "Exact upper bound (HiGHS milp) of the number of the 637 clean words (f66r+f85r1) that the K-class table can write, for the rules K1_SINGLE, K2_Y_VS_REST, K3_Y_END_INT, K4_Y_END_VB_GAL, K4_START_Y_END_INT and K4_NOCARRY (no carry); transfer f85->f66 and f66->f85 and to all of B (ZL shuffled / IT)."
null = "Words shuffled within a line (shuf), and the free 34 pieces (607/637 from table_size)."
control = "PLANT_K4_CLASSES (637 words from a hidden 4-class 4x17 table): K4_CARRIED returned 637..637/637, on words shuffled in the line it fell to 389..425, without carry K4_NOCARRY to 491..504, under K1 to 288..313; round-trip 200/200 for all rules."
script = "data/results/2026-12-30_lab_last_sign_classes_4x17/machine.py"
verdict = "no"
result = "All K = 2, 3, 4 carried classes of the last sign have an exact upper bound (475 / 502 / 520 / 550 of 637) far under the free 34 pieces (607/637), lag behind the no-carry K4_NOCARRY (579; all of B 71.2% vs 68.4%), and on shuffled lines lose only 2.2 pp of the seam on all of B (vs 33 pp on PLANT_K4); row 17 is not selected by a class of the last sign; the cell is excluded."
facts = []
scripts = ["data/results/2026-12-30_lab_last_sign_classes_4x17/machine.py"]
files = ["data/results/2026-12-30_lab_last_sign_classes_4x17/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_last_sign_classes_4x17), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It also loads code of other lab runs by their lab paths (`runs/...`): `2026-12-30_reach_of_17`, `2026-12-30_table_size`; it does not run standalone from this folder.

**Cell:** `row-by-last-sign-classes-4x17` - excluded (`f66r.54`, `f85r1.9`, `f85r1.18`; the whole clean prose of `f66r`+`f85r1`); a narrowing of `row-by-last-sign` (**open**).

A continuation of `reach_of_17` (`fable_astrolab`): instead of 25 rows (327 cells) the last written sign (carried also across the space) selects one of `K = 2, 3, 4` classes (34, 51, 68 cells = the size of 2-4 wheel pointers of 17 pieces each). The same units and both returned rules as `table_size` / `reach_of_17`, 637 clean words (`f66r`+`f85r1`), HiGHS `milp`.

**Place.** `f66r.54` (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`, 6/8 left out under `K4`), `f85r1.9` (7/11 left out), `f85r1.18` (6/10 left out): inside the class of vowels/benches (`o, e, ch, sh`) and also after `-y` the needed beginnings and endings (`ee, eo, edy, eey, aiin, ar, al, ol, k, t, p, f, ch, sh`) do not fit into 17 cells.

| rule (rows x 17) | clean prose (637) | RT with / without spaces (200) | `f85->f66` / `f66->f85` | all of B `ZL` (shuf) / `IT` |
|---|---|---|---|---|
| `K1_SINGLE` (1x17) | `393..438` | 200 (142) / 200 (141) | - | - |
| `K2_Y_VS_REST` (2x17) | `405..475` | 200 (133) / 200 (132) | 60.2% / 57.4% | 63.0% (59.6%) / 62.3% |
| `K3_Y_END_INT` (3x17) | `305..502` | 200 (200) / 200 (200) | 52.0% / 45.2% | 50.3% (46.5%) / 49.6% |
| `K4_Y_END_VB_GAL` (4x17) | `477..550` | 200 (185) / 200 (185) | 61.6% / 70.8% | 68.4% (66.2%) / 68.1% |
| `K4_START_Y_END_INT` (4x17) | `369..520` | 200 (145) / 200 (103) | - | - |
| `K4_NOCARRY` (no carry) | `504..579` | 200 (141) / 0 | 69.7% / 67.3% | 71.2% (71.2%) / 70.7% |

**Calibration (`PLANT_K4_CLASSES`, 637 words from a hidden 4-class `4x17` table):** `K4_CARRIED` returned entirely **`637..637 / 637`**, on words shuffled in the line it fell to `389..425`, without carry `K4_NOCARRY` to `491..504`, under `K1` to `288..313`.

**Conclusion and new condition.** All `K = 2, 3, 4` carried classes of the last sign have an exact upper bound (`475 / 502 / 520 / 550`) **far under the free 34 pieces** (`607/637` from `table_size`), lag behind the no-carry `K4_NOCARRY` (`579`, all of B `71.2%` vs `68.4%`), and on shuffled lines lose on all of B only `2.2 pp` of the seam (against `33 pp` on `PLANT_K4`). Row 17 is therefore not selected by a class of the last sign.
