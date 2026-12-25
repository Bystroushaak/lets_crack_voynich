# M62: Causal Dissection of Within-Line Gallows Clock & `M59` Audit

```toml
datum = "2026-12-24"
jmeno = "lab_m62_gallows_clock_mechanism"
rodina = "astrolab_lab"
co = "A causal dissection of the within-line gallows clock under a simultaneous 7-predictor LINE_FE (n_gal, n_oth, prev_is_gal, prev_is_bench, prev_ends_y, g==0, g==last), plus an audit of the 18/18 0-plaintext closure M59FullCodexPMEWheel (3 seeds, n=24,546) with the 100 % reversible M62MechanismWheel (22,921 words each)."
otazka = "Does the 0-plaintext closure M59FullCodexPMEWheel (no gallows clock) miss M61's signals, making them genuine 19th/20th hard fingerprints, and what drives t/(k+t), has_ee and end_edy under the simultaneous 7-predictor LINE_FE?"
mira = "Baseline and full LINE_FE coefficients (bG, bO, nG, nO, pG, pY, g0, gL) for t/(k+t), has_ee and end_edy, edge-free int_gal=4 curves, and within-line transition P(t|t)-P(t|k) and ee->ee against a 200x null."
nula = "200x within-line null for the transition stickiness (p = 0/200 on Currier B, 151/200 and 192/200 on M59)."
kontrola = "Calibration plants PLANT_CUMUL, PLANT_TANK, PLANT_SEAM_ONLY, PLANT_EDGE_ONLY recover their own mechanism under the full LINE_FE; M59_0PT_3SEEDS is flat (t +0.03 / +0.05, ee -0.16 / +0.36); passed."
skript = "data/results/2026-12-24_lab_m62_gallows_clock_mechanism/machine.py"
verdikt = "holds"
vysledek = "M59 is flat while Currier B edge-free int_gal=4 climbs t 23.4/25.2% -> 38.9/40.5% (+15.4 pp) and drops ee 25.8/26.3% -> 19.4/18.2% (-7.2 pp), with t->t/k->k stickiness +6.3 pp (0/200); the author isolates a 19th and a 20th hard fingerprint of Currier B."
fakta = ["I680"]
skripty = ["data/results/2026-12-24_lab_m62_gallows_clock_mechanism/machine.py"]
soubory = ["data/results/2026-12-24_lab_m62_gallows_clock_mechanism/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m62_gallows_clock_mechanism, lab code M62), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
1. Does the 18/18 0-plaintext closure `M59FullCodexPMEWheel` (no gallows clock) miss M61's signals, making them genuine 19th/20th hard fingerprints?
2. Under simultaneous 7-predictor `LINE_FE` (`n_gal`, `n_oth`, `prev_is_gal`, `prev_is_bench`, `prev_ends_y`, `g==0`, `g==last`), what drives `t/(k+t)`, `has_ee`, and `end_edy`?

## Calibration (`M62MechanismWheel`, 100% RT on 22,921 words each) & `M59` Audit (3 seeds, `n=24,546`)
| Dataset (`w1..w_{-2}`) | Baseline `t`: `bG/bO` | Baseline `ee`: `bG/bO` | Full `LINE_FE` `t`: `nG / pG / pY` | Full `LINE_FE` `ee`: `nG / nO / g0` |
|---|---|---|---|---|
| `PLANT_CUMUL` | `+4.01 / +0.53` | `-4.51 / +0.57` | **`+4.27(+8.2)`** `/ -1.5 / -0.1` | **`-4.43(-9.4)`** `/ +0.7 / +0.8` |
| `PLANT_TANK` | `+3.81 / +0.31` | `-4.96 / +1.66` | **`+3.57(+6.8)`** `/ +0.6 / +0.4` | **`-4.79(-9.8)` / `+1.16`** `/ -2.6` |
| `PLANT_SEAM_ONLY` | `+1.46 / -2.10` | `-1.94 / +1.32` | `-0.28(-0.5)` / **`+10.6 / -7.4`** | `+0.02(+0.0)` / `-1.4 / -1.4` |
| `PLANT_EDGE_ONLY` | `+1.80 / +0.37` | `-2.06 / -0.69` | `-0.16(-0.3)` / `g0=-8.5,gL=+12.3` | `-0.47(-1.0)` / **`g0=+10.3,gL=-7.0`** |
| **`M59_0PT_3SEEDS`** | **`+0.03 / +0.05`** | **`-0.16 / +0.36`** | `+0.26(+0.9)` / `-2.2 / -2.6` | `+0.15(+0.6)` / `+0.5 / +1.0` |
| **`CURRIER_B_ZL`** | **`+2.76 / +0.67`** | **`-2.76 / +1.14`** | **`+2.45(+5.5)` / `+4.55` / `-3.62`** | **`-2.22(-5.6)` / `+1.22` / `+4.79`** |
| **`CURRIER_B_IT`** | **`+2.73 / +0.98`** | **`-2.71 / +1.33`** | **`+2.41(+5.5)` / `+4.20` / `-3.52`** | **`-2.12(-5.5)` / `+1.64` / `+5.76`** |

## Key Findings (ZL / IT)
1. **`M59` misses BOTH new fingerprints cleanly:** `M59` is flat (`t`: `+0.03`, `ee`: `-0.16`; edge-free `int_gal=4`: `t 35.9→35.8%`, `ee 22.2→21.3%`; within-line transition `P(t|t)-P(t|k)` `p=151/200`, `ee` `p=192/200`). Currier B edge-free `int_gal=4` climbs **`t: 23.4/25.2% → 38.9/40.5% (+15.4 pp)`** and drops **`ee: 25.8/26.3% → 19.4/18.2% (-7.2 pp)`**, plus within-line gallows stickiness **`P(t|t)-P(t|k) = +19.5/+19.3%` vs null `+13.2%` (`+6.3 pp, 0/200`)** and **`ee->ee` (`+2.6 pp, 0–1/200`)**.
2. **`end_edy` was a seam+edge artifact caught by `M59`:** `M59` itself generates `bG=-0.80, bO=+1.17, gL=-5.05`, and in the full 7-predictor model on Currier B, `end_edy`'s `n_gal` collapses to noise (`-0.43/-0.28, z=-1.1/-0.7`).
3. **Sharp prefix split between `has_ee` and `t/(k+t)` (Table 5):**
   - **`has_ee`** is a true **replenishing tank + `g==0` boost** (`nG=-2.2, nO=+1.2..1.6, g0=+4.8..5.8, prevGal=0`, survives `w2..w-3 BODY`), concentrated **exclusively in `qo-` (`nG=-4.85/-4.63, z=-5.2`) and `bench-` (`-3.71/-2.20`)**, while **`o-` (`ok-/ot-`) is exact zero (`-0.14/-0.20`)**!
   - **`t/(k+t)`** splits into cumulative line drift (`nG=+2.45, nO=+1.68` — strongest in **`o-`: `+3.78/+3.23, z=+3.8/+3.3`**) + 1-step `prevGal` jump (`+4.55..+6.16 pp, z=+3.0..+3.6`, `prevY=-3.6..-4.5`) + within-line `t->t/k->k` stickiness (`+6.3 pp, 0/200`).

## Verdict
**19th & 20th hard fingerprints of Currier B isolated beyond `M59`:** (19) prefix-stratified within-line gallows clocks (`qo-` `ee`-tank depletion vs `o-` `k->t` drift + `prevGal` jump) and (20) within-line gallows stickiness (`t->t/k->k` `+6.3 pp, 0/200`). Next: compare vertical margin character columns (`f66r`, `f49v`, `f76r` vs `f57v R2`) & dissect `FIRST_LINE` non-`p/f` hapaxes (M63), and integrate the 20/20 gallows-clock extension into `M59`.
