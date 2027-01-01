# M capacity profile (B1..Hapax), 2x2 anatomy of core_Dir / head|E and 3 balanced lossless ~1,700-M machines

```toml
date = "2027-01-01"
name = "lab_balanced_m1700_packing_and_soft_head_seam"
family = "astrolab_lab"
what = "Part 1: forensic measurements in Currier B (B_ZL, B_IT, REGLUE_ZL, anchors f66r, f85r1): a 6-band profile of M filling and a 2x2 decomposition of core_Dir_opt and P=='' head|E (cell banded-m-capacity-curve-and-b1xb1-core-dir-dissection, open, signature). Part 2: 3 100% lossless (200/200 RT, zero SAT, zero P-load, 0 sh-split) balanced ~1,700-M machines (cell balanced-m1700-multilemma-packing-and-b1-head-seam-lossless-wheel, proposed for exclusion)."
question = "How is the capacity of the stem M filled in Currier B, which M x M block carries core_Dir_opt and head|E, and does a balanced ~1,700-M encoder (23 B1 hybrid ENDS_23 + 85 pure + 50 paired + 390 2-4-lemma B2..B5 + 1,150 Hapax compositional M_a+M_b) over ITAMED_3SEC or LAT_3TR, or with a 2-3-head choice for the 16 top B1 words, reproduce B?"
measure = "Part 1: per-band types, W/M, suppW, med_suppE, med_Neff, and the share of B1xB1, B1xnonB1, nonB1xB1, nonB1xnonB1 pairs in core_Dir_opt and head|E8. Part 2: the walls TypM, HapM, bare_P, h2, H(E), I(M;E), dH, XFol, N_eff, S4_M, S6, LAG>=3, PPMI-SVD, Part 1B, Top30M, TypW/OOV, PB_M, EP, core_Dir against Currier B."
null = "DIFF_PARA_SAME_FOL (inter-paragraph null of the same folio) for Part 1B; 15-40x permutations for LAG>=3."
control = "All 3 machines 200/200 RT, zero SAT, zero P-load, 0 sh-split."
script = "data/results/2027-01-01_lab_balanced_m1700_packing_and_soft_head_seam/machine.py"
verdict = "no"
result = "Part 1: B1 (>=100) covers 29/28 M with 72.17/71.48% of tokens and the pair block B1xB1 (54.9/54.1% of pairs) carries more than 100% of the net gain of core_Dir_opt (+58.5/+58.1 mb global contribution = 151.9/171.5%) and 62.6/62.3% of P=='' head|E8; Part 2: grouping 2-4 independent lemmata under one shared stem M squeezes TypM from 3,012 to ~1,615 but necessarily crushes the inter-paragraph null DIFF_PARA_SAME_FOL (41% -> 25-29%), so all 3 machines break on Part 1B (+13.0..+19.2 pp, z=+6.99..+11.0); LAT_3TR also inverts LAG>=3; the encoder cell is proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_balanced_m1700_packing_and_soft_head_seam/machine.py"]
files = ["data/results/2027-01-01_lab_balanced_m1700_packing_and_soft_head_seam/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_balanced_m1700_packing_and_soft_head_seam), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It also loads code of other lab runs by their lab paths (`runs/...`): `2027-01-01_bare_other_seam_and_resegmentation`, `2027-01-01_bench_gallows_oscillation_and_narrow_e`, `2027-01-01_bench_gallows_pos_classes`, `2027-01-01_bifolio_me_orthogonality_and_compact_smooth_e`, `2027-01-01_core160_lemma_grouped_and_3sec_italian`, `2027-01-01_e_drift_pca_codicology_and_func_flex`, `2027-01-01_em_paradigm_and_stateful_suffix_wheel`, `2027-01-01_em_seam_anatomy_and_chain_pme`, `2027-01-01_f57v_beak_quadrants_and_func_absorbed_e`, `2027-01-01_f57v_sector_audit_and_folio_e_drift`, `2027-01-01_hard_seam_multilang_and_indep_clitic`, `2027-01-01_residual_anatomy_and_abbrev_latin`, `2027-01-01_small_core_m_anatomy_and_compositional_wheel`; it does not run standalone from this folder. Mixed result: the encoder cell is proposed for exclusion (verdict `no`); the forensic profile cell stays open.

**Cell:** `banded-m-capacity-curve-and-b1xb1-core-dir-dissection` (`open`, signature) + `balanced-m1700-multilemma-packing-and-b1-head-seam-lossless-wheel` (`proposed_exclude`, `f66r.51, f66r.54, f66r.64, f66r.67, f85r1.2, f85r1.3, f85r1.11, f85r1.19`)

## Part 1: Forensic measurements in Currier B (`B_ZL`, `B_IT`, `REGLUE_ZL`, anchors `f66r`, `f85r1`)
- **6-band profile of `M` filling (`B_ZL / B_IT`, `0` `sh`-split):**
  - `B1 (>=100)`: `29/28` M (`72.17/71.48 %` of tokens), `TypW=1,026/1,038`, `W/M=35.38/37.07`, `suppW>=2=100 %`, `med_suppE=14.0`, **`med_Neff=4.61/4.97`** (`REGLUE_ZL: 25 M, 65.76 %, W/M=36.92, Neff=5.11`).
  - `B2 (30..99)`: `44/44` M (`10.29/10.54 %`), `TypW=668/682`, `W/M=15.18/15.50`, `suppW>=2=100/97.7 %`, `med_suppE=9.0`, **`med_Neff=3.89/3.95`**.
  - `B3 (10..29)`: `87/89` M (`6.36/6.66 %`), `TypW=774/810`, `W/M=8.90/9.10`, `suppW>=2=98.9/100 %`, `med_suppE=6.0`, **`med_Neff=3.38/3.90`**.
  - `B4 (4..9)`: `152/150` M (`3.67/3.72 %`), `TypW=633/614`, `W/M=4.16/4.09`, `suppW>=2=96.7/96.0 %`, `med_suppE=3.0`, **`med_Neff=2.67/2.67`**.
  - `B5 (2..3)`: `249/249` M (`2.46/2.51 %`), `TypW=506/497`, `W/M=2.03/2.00`, `suppW>=2=85.1/82.3 %`, `med_suppE=2.0`, **`med_Neff=2.00/2.00`**.
  - `Hapax (1)`: `1,164/1,158` M (`67.5/67.4 %` of M, `5.05/5.09 %` of tokens), `W/M=1.00`, `med_Neff=1.00`. In total `1,725/1,718` M -> `4,771/4,799` W (`W/M=2.77/2.79`).
- **2x2 decomposition of `core_Dir_opt (+38.5/+33.8 mb)` & `P=='' head|E (+230.0/+207.4 mb)` (`B_ZL / B_IT`):**
  - **`B1xB1` (`54.9/54.1 %` of pairs, `REGLUE 46.4 %`) carries >100 % of the net gain of `core_Dir_opt`:** its own **`+84.7/+81.7 mb` (`b=150`, `REGLUE +60.8 mb`)**, global contribution **`+58.5/+58.1 mb` (`151.9/171.5 %` of the total)**, while `B1xnonB1` (`-21.4/-25.6 mb`, own `+16.0/+7.7`), `nonB1xB1` (`+1.4/+1.2 mb`, own `+20.9/+13.5`) and `nonB1xnonB1` (`0.0/+0.2 mb`, own `+5.0/0.0`) are weak/null.
  - In `B1xB1` most is carried by the direct 1-glyph seam **`ALL M|E8 = +148.8/+143.0 mb`, `ALL hd|E8 = +153.3/+147.7 mb`** with a small residual `M|M,E-E = +12.0/+13.6 mb` (all of B `+4.9/+3.2 mb`). For **`P=='' hd|E8`** `B1xB1` carries **`62.6/62.3 %`** (`+267.3/+240.6 mb`), `nonB1xB1` `20.5/19.6 %` (`+251.9/+216.1`), `B1xnonB1` `16.7/16.6 %` (`+181.3/+186.0`), `nonB1xnonB1` `0.3/1.5 %`.
  - **Anchors:** `f66r` (`TypM=129, TypW=230, B1_tok=59.2 %, B1xB1=96/261 [36.8 %, bare=55]`: `f66r.52:okchody->chekeey->chedy`, `f66r.57:qopaiin->dair`); `f85r1` (`TypM=130, TypW=243, B1_tok=65.0 %, B1xB1=146/308 [47.4 %, bare=74]`: `f85r1.1:sair->shedy`, `f85r1.2:otedy->dol->ar->aiin`).

## Part 2: 3 **100 % LOSSLESS** (`200/200` RT, ZERO SAT, ZERO `P`-load, `0` `sh`-split) balanced `~1,700 M` machines
- **Scope:** holds strictly for these 3 statelessly reversible balanced `~1,700 M` encoders (`23 B1` hybrid `ENDS_23` + `85` pure + `50` paired + `390` `2-4`-lemma `B2..B5` + `1,150` `Hapax` compositional `M_a+M_b`), not generally about the drawn `f57v`.
  1. **`BALANCED_M1700_ITAMED3SEC_LOSSLESS_RT`** (`ITAMED_3SEC`): hits `TypM=1,615`, `HapM=65.6 %`, `bare_P=53.1 %`, `h2=1.99b`, `H(E)=4.07b`, `I(M;E)=1321mb (tail 71.2 %)`, `M|M,E-E=0.0mb`, `dH(P|E)=+112.5mb`, `dH_w7(bg)=-74.5mb`, `XFol=+4.4`, `N_eff(>=20)=4.31`, `S4_M=1.18x`, `S6=0.567x`, `LAG>=3 V4=1.448>V0=1.188x (p=0/15)` and **ZERO `BOTH/LEFT/RIGHT PPMI-SVD (-0.001/+0.002/0.000)`**, but breaks on **`Part 1B=43.2 % vs null 29.0 % (d=+14.2pp, z=+6.99, p_lo=40/40)`**, `EX=1.51>DE=1.34`, `N_eff(>=50)=9.23`, `Top30M=65.2 %`, `TypW=6,306 (OOV=25.0 %)`, `PB_M=1.56x (WS 3.02x)`, `EP=184`, `P=='' hd|E=+360mb`, `core_Dir=+6.4mb`.
  2. **`BALANCED_M1700_LAT3TR_LOSSLESS_RT`** (`LAT_3TR`, identical architecture): keeps `TypM=1,619`, `HapM=65.5 %`, `M|M,E-E=0.0mb`, `S6=0.854x` and `PPMI-SVD (+0.009/+0.012/-0.008)`, but falls harder than Italian: **`LAG>=3` inverted (`V0=1.340>V4=1.291x, EX=1.45>DE=1.26`)**, **`Part 1B=30.2 % vs 17.2 % (+13.0pp, z=+10.99)`**, `Top30M=51.2 %`, `TypW=8,164 (OOV=33.6 %)`, `N_eff(>=50)=8.95`, `PB_W/M=1.54/1.55x`, `core_Dir=+5.7mb`.
  3. **`BALANCED_M1700_CORE_SEAM_ITAMED_RT`** (`ITAMED_3SEC` + **a statelessly reversible 2-3-head choice for the `16` top `B1` words driven by `E_{t-1}` + an extended clitic `9.6 %`**): raises **`B1xB1 core_Dir` to `+60.5 mb (b=150)`**, `coreMI1_fol=+59.4mb`, `R3=+6.26pp`, keeps `M|M,E-E=+1.2mb`, `dH_w7(bg)=-21.8mb` and **ZERO `BOTH/LEFT/RIGHT PPMI-SVD (-0.002/-0.001/-0.015)`**, but breaks on **`Part 1B=44.4 % vs 25.2 % (+19.2pp, z=+10.08)`**, `EX=1.93>DE=1.27`, `N_eff(>=50)=9.26`, `Top30M=64.1 %`, `TypW=6,411 (OOV=25.0 %)`, `global core_Dir=+9.1mb` (`B1xB1` only `41.3 %`), `P=='' hd|E=+420mb` (`bare_P=63.2 %`), `EP=180`.

## Forced condition onward
- **(1) The structural vise `multi-lemma-per-M` vs `Part 1B`:** grouping `2-4` independent lemmata under 1 shared stem `M` squeezes `TypM` from `3,012` to `~1,615`, but **necessarily crushes the inter-paragraph null `DIFF_PARA_SAME_FOL` (`41 % -> 25-29 %`)**, because a different paragraph of the same folio occupies the same `M` with a different lemma on a different `E` slot -> a hard break `Part 1B (+13..+19pp)`!
- **(2) A stateless 2-3-head seam `E_{t-1} -> head(M_t)` for the top `B1` words generates `B1xB1 core_Dir = +60.5 mb` at ZERO `BOTH/LEFT/RIGHT PPMI-SVD`:** the global `core_Dir_opt (+38.5mb)` requires `B1 >= 72 %` of tokens (`B1xB1 ~ 55 %`) without stretching `N_eff(>=50) > 5` - that is, a direct compression of the source dictionary/lemmata before the mapping to `M`.
