# Decomposition of the residual above `1G_SEAM_NO_AA` (`L0–L3`), anatomy of `V4_KEEP LAG>=3` and 3 encoders of abbreviated/recipe Latin

```toml
date = "2027-01-01"
name = "lab_residual_anatomy_and_abbrev_latin"
family = "astrolab_lab"
what = "A test of the cells l3-seam-zone-particle-residual-and-lag3-independent-e-profile (open, signature: cumulative decomposition L0 -> L1 -> L2 -> L3 in ZL and IT, forensic anatomy of V4_KEEP LAG>=3) and latin-abbrev-2k-anti-ex-and-low-ttr-recipe-wheel (proposed for exclusion: 3 encoders of authentic 15th-century abbreviated/recipe Latin)."
question = "How much of the residual of real Currier B does the cumulative null L0-L3 explain, does B actively avoid repeating E at LAG>=3, and can abbreviated or low-TTR recipe Latin encoders reproduce the walls of B?"
measure = "R3, TOP60 coreMI1_netLn, dH(P|M-1), core_Dir, coreMI2, dH_w7(sm) per level L0-L3; P(E_a==E_b) at LAG>=3 (279 ZL / 226 IT pairs) with z and p_lo; for the encoders OOV, types, TTR, Hap, H, h2, PPMI-SVD, PB, IB, XFol, LAG>=3, R3, EP, K3."
null = "Cumulative exact-multiset ladder L0 -> L1 -> L2 -> L3 (CANON_A, 0 M->M table) against REAL B; 200x null DIFF_PARA_SAME_FOL, DIFF_PARA_P_MATCHED, MATCHED_ROW/ZONE; plant PLANT_ABBREV_ANTI_EX_E and control CTRL_ABBREV_FULLSEAM."
control = "0 SAT, 0 % CANON_A leak, 200/200 RT of the encoders on their own input; the active-avoidance plant PLANT_ABBREV_ANTI_EX_E falls to P(E=E)=9.7% (DIFF_PARA_SAME_FOL -25.3pp z=-24.6 p_lo=0/200; P_MATCHED -26.9pp p_lo=0/200), the Latin control CTRL_ABBREV_FULLSEAM has 60.0% (+9.0pp z=+9.5 p_lo=200/200)."
script = "data/results/2027-01-01_lab_residual_anatomy_and_abbrev_latin/machine.py"
verdict = "no"
result = "L3 explains 71.6/59.7% of R3 (+4.87/+4.06pp), 62.4/52.5% of TOP60 coreMI1_netLn and 76/72% of dH(P|M-1), but leaves 80-85 % of core_Dir_opt (+6.0/+6.8 vs B +38.5/+33.8mb) and of coreMI2 (+8.7/-3.3 vs +26.6/+25.4mb); the top residual is the cores (t,t) +117/+111 (1.65/1.59x), (k,k) +77/+64 and the ch/sh <-> qok- alternation. Real B does not actively avoid repeating E: P(E_a==E_b) = 44.8 / 43.8% sits on DIFF_PARA_SAME_FOL 45.3 / 45.0%. All 3 abbreviated/recipe Latin encoders fail: ABBREV_2K_FULLSEAM_LOSSY_BOUND TTR=0.705, Hap=41.6%, flat LAG>=3 (d=+0.011x); ABBREV_2K_ANTI_EX_E_REV PB_ex=0.27x (-14.9 sigma), IB=1.62x, P(E=E)=9.7%; LOW_TTR_RECIPE_LATIN_RT 8 103 types (TTR=0.772), IB=1.92x (+90.5 sigma)."
facts = []
scripts = ["data/results/2027-01-01_lab_residual_anatomy_and_abbrev_latin/machine.py"]
files = ["data/results/2027-01-01_lab_residual_anatomy_and_abbrev_latin/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_residual_anatomy_and_abbrev_latin), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `l3-seam-zone-particle-residual-and-lag3-independent-e-profile` (`open`, signature) + `latin-abbrev-2k-anti-ex-and-low-ttr-recipe-wheel` (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Part 1A: Cumulative decomposition `L0 -> L1 -> L2 -> L3` (`ZL` & `IT`, `CANON_A`, 0 `M->M` table)
- Exact-multiset ladder (`ZL / IT`): **`L0`** (`E8->fg`, anti-`AA`): `R3 +1.84/+1.48pp (27/22%)`, `TOP60 coreMI1_netLn +24.3/+19.8mb (27/24%)`, `dH(P|M-1) +17.2/+16.3mb (30/29%)`, `core_Dir +2.6/+3.5mb (7/10%)`.
- **`L1`** (`+ fineE22 × bench {sh,ch,cXh,none}`): doubles `dH(P|M-1)` to **`+35.0/+35.4mb (61/63%)`** and raises `coreMI1_netLn` to **`+37.2/+35.9mb (41/43%)`** (`R3 +3.13/+2.84pp`, `core_Dir +7.0/+6.7mb`).
- **`L2`** (`+ LINE_ZONE w0/early/mid/late/w_last`): raises `R3` to **`+4.96/+4.65pp (73/68%)`** (`coreMI1_netLn +34.7/+37.3mb`, `dH(P|M-1) +36.5/+39.0mb`).
- **`L3`** (`+ SOFT_SPACE_PARTICLES`, frozen `len<=3` pairs): in total explains **`71.6/59.7%` of `R3` (`+4.87/+4.06pp`)**, **`62.4/52.5%` of `TOP60 coreMI1_netLn` (`+56.4/+44.1mb`)** and **`76/72%` of `dH(P|M-1)` (`+43.9/+40.4mb`)**, but leaves **80–85 % of `core_Dir_opt`** (`+6.0/+6.8` vs B `+38.5/+33.8mb`) and of **`coreMI2`** (`+8.7/-3.3` vs `+26.6/+25.4mb`) and of `dH_w7(sm)` (`+23.8/+4.8` vs `+83.7/+63.4mb`).
- **Top residual above `L3` (`ZL` & `IT`):** cores **`(t,t)` (`+117/+111, 1.65/1.59x`)**, `(k,k)` (`+77/+64`), `(k,ch)/(ch,k)/(k,sh)/(sh,k)/(ch,ch)/(pch,pch)` (`5.0/3.1x`); words: the real **`AA=0.92%`** (`qokeedy/qokedy/qokeey/chedy/shedy` doubling) and the within-line/paragraph `ch/sh <-> qok-` alternation (`chedy qokeey`, `shedy qokaiin`, `shey qokain`, `qokar shedy`).

## Part 1B: Forensic anatomy of `V4_KEEP LAG>=3` (`279 ZL / 226 IT`, 200× null + plant)
- **Calibration:** the active avoidance **`PLANT_ABBREV_ANTI_EX_E`** falls to **`P(E=E)=9.7%`** (`DIFF_PARA_SAME_FOL -25.3pp z=-24.6 p_lo=0/200`; `P_MATCHED -26.9pp p_lo=0/200`), while the Latin **`CTRL_ABBREV_FULLSEAM`** has **`60.0%`** (`+9.0pp z=+9.5 p_lo=200/200`).
- **Real Currier B (`ZL / IT`) does NOT actively avoid repeating `E`:** `P(E_a==E_b) = 44.8 / 43.8%` sits exactly on independent inter-paragraph draws of the same folio **`DIFF_PARA_SAME_FOL 45.3 / 45.0%`** (`d=-0.5/-1.1pp, z=-0.29/-0.59, p_lo=96/64`), and on the subgroup `P_a==P_b` (`189/163`) it is `53.4 / 50.9%` vs `DIFF_PARA_P_MATCHED 52.2 / 50.1%` (`d=+1.2/+0.8pp, p_lo=165/142`)! (`MATCHED_ROW/ZONE` only `10–13%` on the same folio: `ZL p_lo=15/28`, `P=P 138/66`; `IT p_lo=6/0`.)
- **Predictors of `E_a==E_b` in B (`ZL / IT`):** correlates strongly with `same_P` (`53.4/50.9%` vs `diff_P 26.7/25.4%`), falls with the vertical distance **`lag>=8` (`38.7/36.6%` vs `lag 3..7: 49.7/48.9%`)** and in the section/hand **`STARS/H3` (`38.3/38.7%` vs `BALNEO/H2 56.1/51.6%`)**; the `same_zone` effect (`+7.9/+6.6pp`) is purely marginal (`interior +0.1/-5.2pp`).

## Part 2: 3 encoders of authentic 15th-century Latin (0 SAT, 0% `CANON_A` leak, `200/200` RT on their own input)
- **Scope:** authentic 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, `folded17`) over `100%` real B cores. The conclusion holds strictly for these 3 encoders (not in general about the literal `f57v`).
1. **`ABBREV_2K_FULLSEAM_LOSSY_BOUND`** (*explicitly `LOSSY_ABBREV_BOUND` on raw Latin*, `200/200` RT on `1 757` stems in 23k, `761` M): for the first time **hits `OOV=18.1%` and `5 184` types** (vs B `18.2% / 4 771`), holds the null `PPMI-SVD` (`-0.006..+0.004`), `M|M,E-E=-0.2mb`, `I(M;E)=1582 / I(P;E|M)=180`, `dH(P|M-1)=+31.0mb`, smooth `S1..S6` — but **fails** on `TTR=0.705, Hap=41.6%, H=11.33b, h2=2.25b`, `PB=1.50/1.55x, IB=1.32x, XFol=+8.1`, a flat `LAG>=3` (`V0=1.332x vs V4=1.343x, d=+0.011x, p=10/25`, Part 1B `+9.0pp`), `R3=+0.77pp, coreMI1_netLn=+3.8mb, core_Dir=+1.4mb, dH_w7(sm)=-72.6mb, EP=168/3, K3=0`.
2. **`ABBREV_2K_ANTI_EX_E_REV`** (*`LOSSY_ABBREV_BOUND`*, `200/200` RT on `1 757` stems, reversible rotation of the non-repeated `E_t` in a paragraph, 0 hidden state): keeps `OOV=18.6%` (`5 589` types) and a **null `PPMI-SVD` (`-0.005..+0.011`, without a cyclic leak!)**, turns `LAG>=3 DE=1.57x >> EX=0.53x` — but **catastrophically overshoots the repeat suppression**: `PB_ex=0.27x (-14.9σ), PB_bd=0.35x, V0=0.395x, S1 V0=0.425x, IB=1.62x (+34.6σ), Part 1B P(E=E)=9.7% (-25.3pp, p_lo=0/200)` and further fails on `TTR=0.749, Hap=43.5%, H=11.50b, h2=2.25b, XFol=+13.1, R3=+0.59pp, coreMI1_netLn=+1.5mb, dH_w7(sm)=-58.8mb, EP=166/2, K3=0`.
3. **`LOW_TTR_RECIPE_LATIN_RT`** (**lossless `200/200` RT** on raw low-TTR recipe blocks: `4 926` raw types, `raw TTR1k=0.490`, `660` M): despite `raw TTR1k=0.490` the pigeonhole floor + `P/E` variation **drives the vocabulary out to `8 103` types (`TTR=0.772, H=12.06b, OOV=33.1%, Hap=55.6%, h2=2.30b`)** and the recipe repetition sets off `IB=1.92x (+90.5σ), XFol=+15.2, V4=1.636x (z=+37.9), S1/S2 V4=11.90/4.53x`, with `PB_ex=0.87x, R3=+0.31pp, coreMI1_netLn=-0.7mb, dH_w7(sm)=-112.0mb, EP=186/2, K3=0` (only `RIGHT/BOTH PPMI-SVD ~ 0`, `LEFT +0.022`).

## The condition forced forward
- **Two decisive limits:** (1) In real B `P(E_a==E_b)` at `LAG>=3` sits exactly on independent inter-paragraph draws (`44.8% vs 45.3%`) — real B lies exactly *between* the fixed binding of Latin (`+9pp`) and active avoidance (`-25pp`), with a drop only for `lag>=8` and in `STARS/H3`; (2) even when Latin is compressed to `1 757` abbreviated concepts (`OOV=18.1%`), any random/seam `P/E` modulation destroys the steep Zipf head and the hapax tail (`TTR=0.705`, `Hap=41.6%` vs B `0.493 / 67.9%`), while above `L3` what remains in B is precisely the within-paragraph `k`/`t` regime and the `ch/sh <-> qok-` alternation.
