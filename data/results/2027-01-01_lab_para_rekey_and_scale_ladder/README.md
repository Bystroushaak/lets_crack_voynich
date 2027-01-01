# Vertical directionality, the spatial ladder `S1–S6` and re-keyed 15th-century Latin encoders

```toml
date = "2027-01-01"
name = "lab_para_rekey_and_scale_ladder"
family = "astrolab_lab"
what = "A test of the cells core-demasking-raises-paraburst (updated, open: vertical null + spatial ladder S1-S6, ZL and IT, BODY_ONLY pl[1:]) and latin-per-para-and-per-folio-rekeyed-wheel (added, proposed for exclusion: 4 reversible per-paragraph and per-folio re-keyed 15th-century Latin encoders)."
question = "Is the LAG>=3 signal of Currier B an artefact of the vertical decay of -y/ee, where along the spatial ladder S1-S6 does the switching of P and E on the same core live, and can per-paragraph or per-folio re-keying of M cores over Latin reproduce it?"
measure = "Vertical direction counts (y-fam -> nony-rise, ee -> e, o -> qo, ey/edy -> y), LAG>=3 V0/V4/V5 with z and p, DPE/EX ratios per rung S1-S6, and for the encoders the 9 walls of Currier B (h2, TTR, Hap, H, R3, XFol, PB, IB, LAG>=3, S1-S6)."
null = "60x vertically paired null VERT_3BIN_WFOL (shuffle only within TOP/MID/BOT of the same folio, holds the -y drop +1.6/+1.4pp exactly); 60x within-section null normalised to S5_DIFF_BIF_SAME_SEC = 1.000x; real Currier B walls as reference (ZL/IT: h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, R3=+6.6pp, XFol=+3.3/+1.9, PB=1.14-1.20x, IB=1.06-1.10x)."
control = "All 4 encoders pass 200/200 EXACT RT (Egerton 747, Trotula, De Balneis, key (k1,k2) reversibly in the header pl[0][0], 0 % leak on morph_pme_split, including multi-paragraph folios for FOLIO_REKEY_CORE_SEAM)."
script = "data/results/2027-01-01_lab_para_rekey_and_scale_ladder/machine.py"
verdict = "no"
result = "All 4 re-keyed Latin encoders fail (proposed for exclusion): PARA_REKEY_CORE_SEAM explodes TTR=0.886, H=13.31, PB=2.99/3.01x (+60 sigma) and breaks the ladder at S1 13.84x -> S2 1.51x; PARA_REKEY_CYCLE_PE breaks 8/9 walls (TTR=0.945, PB_ex=0.06x, IB=2.03x); FOLIO_REKEY_CORE_SEAM has TTR=0.831, IB=1.41x and a 9x break at the folio edge (S2 11.01x -> S3 1.24x); PARA_REKEY_SUBWORD_PME has TTR=0.763, Hap=54.6%, PB=2.80/2.58x. In real B the LAG>=3 signal survives the vertical null (ZL V4=1.286x z=+3.3 p=0/60; IT V4=1.378x z=+4.5 p=0/60), the cores are shared smoothly across folio, leaf and bifolio (S2-S4 p=0/60), and switching P and E on the same core (DPE/EX > 1) is strictly a within-paragraph phenomenon."
facts = []
scripts = ["data/results/2027-01-01_lab_para_rekey_and_scale_ladder/machine.py"]
files = ["data/results/2027-01-01_lab_para_rekey_and_scale_ladder/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_para_rekey_and_scale_ladder), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `core-demasking-raises-paraburst` (updated, `open`, vertical null + spatial ladder `S1–S6`) + `latin-per-para-and-per-folio-rekeyed-wheel` (added, `proposed_exclude`) — `f66r.51, f66r.54, f85r1.3, f85r1.24`

## Part 1: Vertical directionality & the 6-level spatial ladder (`ZL` & `IT`, `BODY_ONLY pl[1:]`)
- **It is not an artefact of the known vertical decay of `-y`/`ee` (`para-body-vertical-y-and-ee-decay`):** on `LAG>=3 BODY_ONLY` pairs of the same `V4` core the direction `y-fam → nony-rise` is flat/slightly opposite (`ZL 10:14 p=0.54`, `IT 10:16 p=0.33`; narrow `5:7 / 5:8`; `DIFF_PE`-only `4:3 / 4:4`) and `ee → e` is rather opposite (`ZL 23:37 p=0.09`, `IT 18:36 p=0.020`). On the contrary an unexpected directionality emerged inside `P` (**`o → qo` from top to bottom:** `ZL 18:4`, `IT 17:2`, general skew `z=+3.98/+3.24, p=0–1/500`) and inside the `y`-family of `E` (**`ey/edy → y`:** `ZL 28:6`, `IT 26:4`, skew `z=+1.84/+1.63`).
- **Survival of the 60× vertically paired null (`VERT_3BIN_WFOL`, shuf only within `TOP/MID/BOT` of the same folio, holds the `-y` drop `+1.6/+1.4pp` exactly):** on **`LAG>=3`** the signal fully survives (even strengthens!): **`ZL`** `V0=1.007x (z=+0.2) → V4=1.286x (z=+3.3, d=+0.279x, p=0/60), V5=1.316x (z=+3.2, p=0/60)` (`EX=1.13 < DP=1.23 < DE=1.30 < DPE=1.46`); **`IT`** `V0=1.005x (z=+0.1) → V4=1.378x (z=+4.5, d=+0.374x, p=0/60), V5=1.368x (z=+3.6, p=0/60)` (`EX=1.26 < DP=1.30 < DE=1.37 < DPE=1.53`).
- **6-level spatial ladder (`S1–S6`, normalised to `S5_DIFF_BIF_SAME_SEC = 1.000x`, 60× within-section null `ZL` / `IT`):**
  - `S1_SAME_PARA_LAG3`: `V0=1.715/1.753x`, `V4=2.091/1.993x`, `V5=1.778/1.696x`, **`DPE/EX = 1.09 / 1.15`** (`DPE=2.32/2.23x > EX=2.13/1.93x`).
  - `S2_SAME_FOL_DIFF_PARA`: **`V0=1.573/1.594x (z=+15.5/+18.4, p=0/60)`**, **`V4=1.462/1.404x (z=+8.2/+10.6, p=0/60)`**, `V5=1.556/1.462x`, but **`DPE/EX` immediately drops to `0.76 / 0.78`** (`EX=1.70/1.64x > DPE=1.30/1.28x`)!
  - `S3_SAME_LEAF_RV`: `V0=1.264/1.273x (z=+4.3/+4.5, p=0/60)`, `V4=1.247/1.223x (z=+3.4, p=0/60)`, `DPE/EX = 0.83 / 0.87`.
  - `S4_SAME_BIFOLIO_DIFF_LEAF`: `V0=1.150/1.152x (z=+3.8/+4.2, p=0/60)`, **`V4=1.285/1.263x (z=+6.2/+6.3, p=0/60)`**, `DPE/EX = 0.87 / 0.85`.
  - `S6_DIFF_SECTION`: `V0=0.768/0.765x`, `V4=0.760/0.769x`. The same smooth descent and the turn of `DPE/EX` (`S1 1.31/1.11 → S2 0.50/0.45` in `BALNEO`, `S1 1.09/1.25 → S2 0.88/0.91` in `STARS`) holds in purely single-hand sections!
- **Physical consequence:** Currier B has no key break at the edge of a paragraph or folio (cores are shared smoothly across the folio, the leaf and the opposite leaf of the same bifolio, `p=0/60`), but **the switching of `P` and `E` on the same core (`DPE/EX > 1`) is strictly a within-paragraph phenomenon**.

## Part 2: 4 reversible (`200/200` RT) per-paragraph and per-folio re-keyed Latin encoders (without SAT, scope = `P8×M×FINE_ENDS`)
- **Calibration (`Egerton 747`, `Trotula`, `De Balneis`, key `(k1,k2)` reversibly in the header `pl[0][0]`, 0 % leak on `morph_pme_split`):** all 4 encoders passed **`200/200 EXACT RT`** (including multi-paragraph folios for `FOLIO_REKEY_CORE_SEAM`).
- **9 walls of Currier B (`ZL/IT`: `h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, R3=+6.6pp, XFol=+3.3/+1.9, PB=1.14–1.20x, IB=1.06–1.10x`):**
  - `PARA_REKEY_CORE_SEAM`: tames `XFol=+4.7`, `IB=1.05x`, but **explodes `TTR=0.886`, `H=13.31`, `PB=2.99/3.01x (+60σ)`**, `R3=+2.33pp`; `LAG>=3` has the opposite `V4=1.169 < V0=1.525x (p=30/30)` and a break on the ladder **`S1 13.84x → S2 1.51x`**.
  - `PARA_REKEY_CYCLE_PE`: the cyclic rotation of `P,E` produces `LAG>=3 V4=1.169 > V0=0.109x (p=0/30, DPE=1.29 > EX=0.18)`, but **breaks 8/9 walls** (`TTR=0.945`, `Hap=79.1%`, `H=13.55`, `R3=+0.87pp`, **`PB_ex=0.06x (-11σ)`, `PB_bd=0.52x (-7σ)`, `IB=2.03x (+66σ)`**) and inverts `S1 V0=0.096x << S2 1.559x`.
  - `FOLIO_REKEY_CORE_SEAM`: tames `XFol=+2.8`, but fails on `TTR=0.831`, `H=13.21`, `PB=1.61/1.65x`, `IB=1.41x`, a flat `LAG>=3` (`d=+0.044x, p=5/30`) and a **9× break at the folio edge (`S2 11.01x → S3 1.24x`, `S4=0.77x`)**.
  - `PARA_REKEY_SUBWORD_PME` (510 2–4-char pieces, `0.516` Latin words/token): hits `h2=2.06b`, `R3=+7.07pp`, `XFol=-0.3`, `IB=1.08x`, but fails on `TTR=0.763`, `Hap=54.6%`, `H=11.99`, **`PB=2.80/2.58x (+55σ)`**, the opposite `LAG>=3` (`V4=1.44 < V0=1.95x, p=30/30`) and flat `S2–S4=1.05–1.06x`.

## Conclusion and the next step
- **Fails (`proposed_exclude`):** per-paragraph and per-folio re-keying of `M` cores over 15th-century Latin (word-level, cyclic `P/E` and 2–4-char sub-word) — it breaks the triangle `TTR1k–H(W)–ParaBurst` and creates a sharp 9× key break that does not exist in real Currier B.
- **The sharpest trace onward:** why does the vocabulary of cores stay shared across folio/leaf/bifolio in B (`S2–S4 p=0/60`), while **only within the same paragraph** does the core change both `P` and `E` on return (including the strong shift `o → qo` `18:4 / 17:2` and `ey/edy → y` `28:6 / 26:4` from top to bottom)?
