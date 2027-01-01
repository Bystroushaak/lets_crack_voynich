# Leaf setting (cXh, ain, air) inside hand and section, and the within-line agreement of cXh

```toml
date = "2026-12-30"
name = "lab_leaf_setting_hand_section"
family = "astrolab_lab"
what = "A check of the cell free-cxh-held-for-the-line (proposed for exclusion) and a refinement of leaf-setting-couples-single-i-and-gallows-inside, continuing contract_flag (fable_astrolab); a reversible 1-bit LeafSettingMachine (Xch <-> cXh, aiin <-> ain, air <-> aiir)."
question = "(1) Does the leaf coupling of the three non-wheel forms (cXh, ain, air) survive after separating Davis's hand and the section, and do ain and air really go against each other? (2) Does the within-line agreement of free k/t + bench (333/458) survive after removing repeated words and its own right remainder?"
measure = "z of the leaf coupling cXh x ain, r(ain, air) (unweighted folio correlation) and the weighted agreement(ain, air) inside (hand, section); within-line agreement of free k/t + bench after removing identical words and controlling (folio, rest)."
null = "400x shuffle inside (hand, section); for the line agreement (folio, rest) shuffle."
control = "LeafSettingMachine round-trips 200/200 with and without spaces; PLANT_HAND_ONLY is a clean null inside (hand, section) (z=-1.21..+0.88); PLANT_TRUE_LEAF (50% noise) passes z=+68.9 (0/200); PLANT_LINE_DISTINCT passes z=+6.73 (0/200)."
script = "data/results/2026-12-30_lab_leaf_setting_hand_section/machine.py"
verdict = "no"
result = "No line switch for the free cXh exists (the within-line agreement falls from 333/458 to 317/442 vs 312.6 +- 7.7, z=+0.58, p=119/400 ZL, and 329/461 vs 326.2 +- 8.5, z=+0.34, p=151/400 IT); the leaf axis cXh + ain survives inside one hand and section (z=+15.02 / +13.94, p=0/400; strongest in H=3 STARS) and ain with air go the same direction (unweighted r(ain, air) = +0.616 ZL / +0.383 IT; the negative weighted agreement is a Simpson paradox), but it is not a clean 0/1 switch; the free-cXh cell is proposed for exclusion."
facts = []
scripts = ["data/results/2026-12-30_lab_leaf_setting_hand_section/machine.py"]
files = ["data/results/2026-12-30_lab_leaf_setting_hand_section/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_leaf_setting_hand_section), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It also loads code of other lab runs by their lab paths (`runs/...`): `2026-12-30_contract_flag`; it does not run standalone from this folder. Mixed result: the first cell is proposed for exclusion (verdict `no`), the refined leaf-setting cell is positive and stays open.

**Cell:** free-cxh-held-for-the-line - proposed for exclusion (`f85r1.2`, `f85r1.8`); leaf-setting-couples-single-i-and-gallows-inside - refined (`f85r1.12`)

**Question.** A continuation of `contract_flag` (`fable_astrolab`): (1) does the leaf coupling of three non-wheel forms (`cXh`, `ain`, `air`) survive after separating Davis's hand and the section, and do `ain` and `air` really go against each other? (2) does the within-line agreement of free `k/t+bench` (`333/458`) survive after removing repeated words and its own right remainder?

**Machine and calibration.** A reversible 1-bit `LeafSettingMachine` (`Xch<->cXh`, `aiin<->ain`, `air<->aiir`; 200/200 RT with and without spaces). `PLANT_HAND_ONLY` is a clean null inside `(hand, section)` (`z=-1.21..+0.88`); `PLANT_TRUE_LEAF` (50% noise) passes `z=+68.9` (`0/200`); `PLANT_LINE_DISTINCT` passes `z=+6.73` (`0/200`).

**Numbers (Currier B without clean pages, ZL / IT, 400x shuffling inside `(hand, section)`):**
- **Inside `(hand, section)` the coupling `cXh x ain` survives:** `z = +15.02 / +13.94` (`p = 0/400`), also in `H=2 BALNEO` alone (`+3.58 / +2.65`, `p = 0/1`) and `H=3 STARS` (`+15.00 / +17.12`, `p = 0/0`). Physical leaf `recto <-> verso`: `ain r = +0.557 / +0.557`, `cXh r = +0.182 / +0.336` (cross `cXh<->ain` weak `+0.066 / +0.127`; unweighted folio `r(cXh, ain) = +0.206 / +0.205`, `p = 55/58` of 1000).
- **Simpson's paradox on `air`:** the negative weighted `agreement(ain, air)` (`z = -8.93 / -10.53`) **does not mean the opposite direction** - the unweighted folio correlation inside `(hand, section)` is **strongly positive `r(ain, air) = +0.616` (`p = 0/1000`) ZL / `+0.383` (`p = 2/1000`) IT**! In `H=3 STARS` all three forms grow together (`f105r`: `19% cXh / 2% ain / 62% air` -> `f111v, f116r`: `62-64% / 73-78% / 100%`), but leaves with many words in `-air/-aiir` have a lower mean `p(ain)` (`26.6%` weighted vs `37.5%` overall), which reversed the weighted agreement.
- **The within-line agreement of free `k/t+bench` falls:** after removing identical words and controlling `(folio, rest)` it drops from `333/458` to **`317/442` vs `312.6 +- 7.7` (`z = +0.58, p = 119/400`) ZL** and **`329/461` vs `326.2 +- 8.5` (`z = +0.34, p = 151/400`) IT**.

**Conclusion.** (1) No line switch for the free `cXh` exists (proposed for exclusion). (2) The leaf axis `cXh + ain` survives even inside one hand and section (strongest in `H=3 STARS`), and `ain` with `air` go in the **same** direction (real shortening `ii -> i` by leaves); but it is not a clean 0/1 switch (e.g. `f115v` has `6% cXh` at `57% ain`).
