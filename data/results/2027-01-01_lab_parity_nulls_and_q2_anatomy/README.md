# Positional parity nulls, fixed two-word pairs and anatomy of the Q2 quadrant in Currier B

```toml
date = "2027-01-01"
name = "lab_parity_nulls_and_q2_anatomy"
family = "astrolab_lab"
what = "A test of the cell positional-parity-unmarked-nulls-and-two-word-pairs: positional/parity unmarked nulls (even, odd, period 3) and fixed two-word pairs (w_{2k}, w_{2k+1}) in Currier B (ZL and IT), plus a forensic anatomy of the last surviving quadrant Q2 (-y -> non-y)."
question = "Does Currier B contain unmarked positional/parity nulls or a fixed two-word pairing within a line, and is the last surviving quadrant Q2 a skippable null or something else?"
measure = "Four strictly interior detectors (without w0 and w_last): interior lag-2 M17 CMI (even vs odd), interior d=1 IN_PAIR (2k,2k+1) vs ACROSS_PAIR (2k+1,2k+2), interior ParaBurst (even vs odd), period-3 bridging over i % 3 == 0; for Q2 an ablation ladder (interior, drop len<=3, drop top-10, drop top-20, BOTH len>=5), top-15 PMI x count pairs and a lag=1 vs lag=2,3 control."
null = "Real Currier B (ZL / IT) against the 4 Latin plants as positive references; the Q2 ablation ladder against the unablated quadrant."
control = "4/4 calibration Latin plants, all 200/200 exact RT: PLANT_PARITY_EVEN_NULL Lag2 OD=+37.2 (z=+8.8) vs EV=-30.1 (-7.5), PB OD=2.77x vs EV=1.00x; PLANT_PARITY_ODD_NULL Lag2 EV=+24.9 (z=+4.7) vs OD=-19.8 (-6.0), PB EV=3.33x vs OD=1.12x; PLANT_2WORD_PAIR d1 IN_PAIR=+56.0 (z=+13.2) vs ACROSS=+11.4 (+3.2); PLANT_K3_POS0_NULL K3_br0=+36.6 (z=+5.4) vs oth=+9.7."
script = "data/results/2027-01-01_lab_parity_nulls_and_q2_anatomy/machine.py"
verdict = "no"
result = "Currier B (ZL / IT) is a clean null on all 4 detectors: Lag2 EV=-2.5/+0.9 (z=-0.6/+0.2), OD=+7.4/+3.9 (+1.6/+1.2); d1 IN=+12.4/+12.9 vs AC=+17.5/+11.0 (no parity asymmetry); PB EV=1.26/1.35x vs OD=1.19/1.11x; K3_br0=-2.3/-1.0 (z=-0.4/-0.2). The quadrant Q2 survives all ablations (interior +15.8/+18.0 mbit, BOTH len>=5 +10.7/+10.1 with R3 +6.20/+6.49pp) but is explained as a 1-step alternation ch/sh-y -> qo- vs qo-y -> d-/l-, not as a skippable null; the cell is proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_parity_nulls_and_q2_anatomy/machine.py"]
files = ["data/results/2027-01-01_lab_parity_nulls_and_q2_anatomy/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_parity_nulls_and_q2_anatomy), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `positional-parity-unmarked-nulls-and-two-word-pairs` — proposed for exclusion (`f66r.51`, `f66r.54`, `f85r1.3`, `f85r1.8`)

**What was measured (without SAT, 100 % authentic 15th-century Latin `Egerton 747 + Trotula + De Balneis`, everything `200/200` exact RT):**
1. **Part 1 — Positional/parity unmarked nulls and fixed two-word pairs `(w_{2k}, w_{2k+1})`:**
   - 4 calibration `200/200` RT Latin plants: `PLANT_PARITY_EVEN_NULL` (even positions unmarked nulls), `PLANT_PARITY_ODD_NULL` (odd positions nulls), `PLANT_2WORD_PAIR` (1 Latin word = a fixed pair `(w_{2k}, w_{2k+1})`), `PLANT_K3_POS0_NULL` (every 3rd word `i % 3 == 0` an unmarked null).
   - 4 strictly interior detectors (without `w0` and `w_last`, so that line edges cannot mimic parity): interior `lag-2` `M17` CMI (even vs odd), interior `d=1` `IN_PAIR (2k,2k+1)` vs `ACROSS_PAIR (2k+1,2k+2)`, interior `ParaBurst` (even vs odd) and period-3 bridging over `i % 3 == 0`.
2. **Part 2 — Forensic anatomy of the last surviving quadrant `Q2 (-y -> non-y)` (`ZL` & `IT`):** an ablation ladder (`interior`, `drop len<=3`, `drop top-10`, `drop top-20`, `BOTH len>=5`), top-15 PMI×count pairs and a `lag=1` vs `lag=2,3` control.

**Results:**
- **Part 1 (calibration of 4/4 plants `200/200` RT vs real Currier B `ZL` & `IT`):**
  - `PLANT_PARITY_EVEN_NULL`: `Lag2 OD=+37.2 (z=+8.8)` vs `EV=-30.1 (-7.5)`, **`PB OD=2.77×` vs `EV=1.00×`**.
  - `PLANT_PARITY_ODD_NULL`: `Lag2 EV=+24.9 (z=+4.7)` vs `OD=-19.8 (-6.0)`, **`PB EV=3.33×` vs `OD=1.12×`**.
  - `PLANT_2WORD_PAIR`: **`d1 IN_PAIR=+56.0 (z=+13.2)`** vs `ACROSS=+11.4 (+3.2)`.
  - `PLANT_K3_POS0_NULL`: **`K3_br0=+36.6 (z=+5.4)`** vs `oth=+9.7`.
  - **Currier B (`ZL` / `IT`) a clean null on all 4 detectors:** `Lag2 EV=-2.5/+0.9 (z=-0.6/+0.2)`, `OD=+7.4/+3.9 (+1.6/+1.2)`; `d1 IN=+12.4/+12.9` vs `AC=+17.5/+11.0` (no parity asymmetry); `PB EV=1.26/1.35×` vs `OD=1.19/1.11×`; `K3_br0=-2.3/-1.0 (z=-0.4/-0.2)`.
- **Part 2 (anatomy of `Q2: -y -> non-y`):**
  - Unlike `Q4`, `Q2` survives all ablations in `ZL` and `IT`: `interior` **`+15.8/+18.0 mbit`**, `drop len<=3` **`+10.0/+12.4`**, `BOTH len>=5` **`+10.7/+10.1` (`R3 +6.20/+6.49pp`)**, strongest after `-dy/-edy/-eedy` (`+19.1/+19.2 mbit`, `z=+4.8/+5.0`).
  - The top-15 PMI drivers in both transcriptions form a single pattern: **`ch/sh + -y → qo-`** (`shey qokain 17/18×`, `shedy qokaiin 17/18×`, `chedy qol 13/14×`, `chedy qokain 18/18×`, `chedy qokar 10/10×`, `shedy qokal 10×`) against **`qo + -y → d-/l-`** (`qoky daiin 7/6×`, `qokedy dal 7/6×`, `qokeedy lol 4×`).
  - The `lag=1` vs `lag=2,3` control separated the two components: the difference `ain|ey` vs `ain|dy` is the same at `lag=1` (`+7.2/+6.9pp`) and at `lag=3` (`+9.2/+6.4pp` = the leaf regime), whereas **`ch/sh-y → qo-`** jumps exclusively at `lag=1` by **`+18.1pp`** (`15.6% → 33.7%` ZL, `15.8% → 34.2%` IT) against `qo-y → qo-` (`+11.5pp`, difference of differences **`+6.6pp`** = a 1-step alternation of the predecessor `ch/sh ↔ qo` across `-y`, agrees with `I609`).

**Conclusion and limits:**
- It closes unmarked positional/parity nulls (even, odd, period 3) and fixed two-word pairing within a line; at the same time it explains the last surviving quadrant `Q2` as a 1-step alternation `ch/sh-y → qo-` vs `qo-y → d-/l-` (not as a skippable null).
- Limits: it tests fixed periods 2 and 3 from the start of the line; it does not test aperiodic unmarked nulls driven by a hidden key nor two-word pairs across line boundaries.

**Files:** `machine.py`, `run.txt` (run of 43 s, clean output without SAT).
