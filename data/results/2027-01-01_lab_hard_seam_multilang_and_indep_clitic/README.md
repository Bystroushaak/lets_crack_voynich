# Hard seam after `REGLUE_LRS`, a multilingual benchmark of 38 corpora and 3 reversible independent-clitic encoders

```toml
date = "2027-01-01"
name = "lab_hard_seam_multilang_and_indep_clitic"
family = "astrolab_lab"
what = "A 2x2 matrix of the hard seam in REGLUE_LRS(B) with an in-vocab test, and a multilingual benchmark of 38 historical corpora (cell reglue-lrs-hard-seam-2x2-invocab-and-multilang-gap, open, signature), plus 3 reversible independent-clitic encoders over raw Latin and 15th-century Hungarian (cell indep-clitic-latin-and-nonlatin-productive-pme-wheel, proposed_exclude)."
question = "Where does the hard seam in REGLUE_LRS(B) live, does any of 38 historical corpora give Hap >= 65 %, PB_ex <= 1.25x and OOV <= 23 % at once, and can an E-conditioned independent clitic with a deterministic 1-to-1 (M,E) encoder reproduce B?"
measure = "BWD E|M, hd|E8, dH(P|E8), M|P,E8-P in the 2x2 length matrix LL/LS/SL/SS; in_B_tok, in_B_typ, CANON_A_clean, M_in_B, PME_full; Hap, PB_ex, TTR, OOV, R3, KN_w7, Dir in 38 corpora; for the encoders M|M,E-E, M|P,hd,E, dH_w7(bg), dH_w7(sm), PPMI-SVD BOTH/LEFT/RIGHT, I(M;E), I(P;E|M), LAG>=3, Part 1B, Hap, TTR, OOV, PB_ex, XFol, EP, STEP4, K3 (19-metric scorecard)."
null = "100x line-paired nulls (RAND_ADJ_SAME_LINE, LINE_SHUF_REGLUE), 38 historical corpora (28 languages of the 88-language data/period/), Currier B (ZL & IT, REGLUE_LRS, anchors f66r and f85r1) and W16 as references."
control = "All 3 encoders are reversible: 200/200 RT, 0 SAT, 0 homophones, 0 % CANON_A leak; PPMI-SVD BOTH/LEFT/RIGHT at pure null (d_diffM = -0.010..+0.008)."
script = "data/results/2027-01-01_lab_hard_seam_multilang_and_indep_clitic/machine.py"
verdict = "no"
result = "All 3 encoders (INDEP_CLITIC_ABBREV_RT, INDEP_CLITIC_COMPOUND_LATIN_RT, INDEP_CLITIC_BEST_NONLATIN_RT) bring M|M,E-E to +0.6 / +2.8 / +0.0mb (vs W16 +27..+46mb) with null PPMI-SVD, but fail on the remaining walls: I(M;E) = 2665 / 2673 / 2593mb (vs B 1497mb), Part 1B +5.5..+16.4pp, EX > DE and the OOV/PB trade-off (OOV=19.6 %, 29.1 %, 34.4 %; PB_ex=1.51x, 1.62x, 1.26x). The open signature cell finds that REGLUE_LRS recovers 30-50 % of existing whole words of B (in_B_tok = 36.6/29.7 %, z=+48.0/+44.5 vs RAND_ADJ_SAME_LINE, p=0/100), that the hard seam lives purely between long full words (LL_NO_FAM M|P,E8-P = -1.0/-0.1mb), and that 0 / 38 historical corpora fall into the window Hap >= 65 % & PB_ex <= 1.25x & TTR in [0.50; 0.56]."
facts = []
scripts = ["data/results/2027-01-01_lab_hard_seam_multilang_and_indep_clitic/machine.py"]
files = ["data/results/2027-01-01_lab_hard_seam_multilang_and_indep_clitic/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_hard_seam_multilang_and_indep_clitic), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `reglue-lrs-hard-seam-2x2-invocab-and-multilang-gap` (`open`, signature) + `indep-clitic-latin-and-nonlatin-productive-pme-wheel` (`proposed_exclude`, `f66r.51, f66r.64, f66r.68, f85r1.2, f85r1.3, f85r1.24`)

## Part 1A: 2×2 matrix of the hard seam in `REGLUE_LRS(B)` + in-vocab test (`ZL` & `IT`, anchors `f66r`, `f85r1`)
- **2×2 matrix of lengths inside `REGLUE_LRS(Currier B)` (`ZL / IT`, `18 449 / 18 447` pairs):**
  - **`LL (>=4, >=4)` (`83.2/84.3 %`):** `BWD E|M = +51.7/+51.2`, `P=='' hd|E8 = +99.1/+100.5`, `dH(P|E8) = +115.8/+112.3`, `M|P,E8-P = +1.0/+2.3mb`. **After removing the families `daiin/aiin/ol/al/ar/or` on both sides (`LL_NO_FAM`, `76.3/77.2 %`):** `BWD = +46.5/+46.3`, `hd|E8 = +85.4/+84.5`, `dH(P|E8) = +115.1/+111.7`, **`M|P,E8-P = −1.0/−0.1mb`** — the hard seam lives purely between long full words (`(edy,qokeedy 154/+91)`, `(edy,qokedy 137/+80)`, `(n,chey 80/+48)`, `(l,chedy 83/+46)`, `(y,qokain 97/+41)`, `(n,chckhy 42/+24)`).
  - **`LS (>=4, <=3)` (`8.5/8.2 %`):** carries the whole remaining `M|P,E8-P = +116.8/+113.8mb` (`BWD=+124.7/+115.1, hd=+190.9/+181.6`; remainders `(n,y), (edy,qol), (n,ol), (y,ral)`); `SL` (`7.1/6.6 %`) weak (`+17.8/+26.9`); `SS` (`1.1/1.0 %`) negligible.
- **In-vocab & morphology of `REGLUE_LRS` (`2 143 / 1 871` joins, `100×` line-paired nulls):**
  - `TOTAL`: **`in_B_tok = 36.6/29.7 %`** (`in_B_typ = 19.6/15.2 %`) vs `RAND_ADJ_SAME_LINE 7.84/5.75 % (z=+48.0/+44.5, p=0/100)` and **`LINE_SHUF_REGLUE 17.75/14.76 % (z=+27.0/+21.0, p=0/100)`** (`REGLUE_A 29.4/24.9 %` vs `12.3/10.3 %`, `REGLUE_LRS_HD 49.9/40.7 %` vs `25.2/22.2 %`; `oraiin 45×, saiin 36×, olshedy 23×, olchedy 19×`). Morphology: `CANON_A_clean = 100.0 %`, `M_in_B = 64.7/59.1 %`, `PME_full = 63.6/58.4 %`.
  - **Clean anchors:** `f66r` (`33` lines): `11` joins (`3.7 %`), `4/11 (36.4 %)` in B (`f66r.75 ol+ar→olar[COMMA]`, `f66r.78 dor+aiin→doraiin`, `f66r.64 l+lor→llor`, `f66r.68 ol+daiin→oldaiin`); `f85r1` (`35` lines): `30` joins (`8.7 %`), `13/30 (43.3 %)` in ZL / `16/30 (53.3 %)` in IT (`f85r1.2 dol+ar→dolar`, `f85r1.6 ol+shedy→olshedy`, `f85r1.9 qo+ar→qoar[COMMA]`, `f85r1.13 s+aiin→saiin[COMMA]`, `f85r1.15 ol+keeo→olkeeo`), `7` hits sit directly on the comma gaps of the scan.

## Part 1B: Multilingual benchmark of 38 historical corpora (28 languages of the 88-language `data/period/`)
- **Window `Hapax >= 65 %` & `PB_ex <= 1.25×` & `TTR ∈ [0.50; 0.56]`: `0 / 38` historical corpora** (`REGLUE_LRS(B)` `TTR=0.545/0.548, Hap=71.1/70.8 %, OOV=23.4 %, PB_ex=1.17×, R3=+5.7/+5.6pp, KN_w7=−117/−112mb, Dir=+14.5/+15.5mb` lies outside the range of all local languages).
- Latin (`Egerton/Trotula/3TR/Gordon`): `Hap 53.6–59.4 %, PB_ex 1.55–1.78×` (the glossary `LAT_ALPHITA` `Hap=70.7 %`, but `PB_ex=2.86×, OOV=37.2 %`); low `PB_ex` (`CAST_VILLENA 1.17×, CAT_TIRANT 1.25×, OCC_FLAMENCA 1.25×`) has a low `Hap (54.6–63.3 %)` and `TTR (0.42–0.49)`; agglutinative/inflectional ones with `Hap >= 65 %` (`HUNG_JOKAI 72.6 %/1.30×/OOV 29.7 %`, `HUNG_BECSI 72.5 %/1.32×/31.9 %`, `POLISH_ZOFII 69.6 %/1.41×/27.8 %`, `GREEK_DIOSCORID NAT 65.9 %/1.46×/25.9 %`, `ARABIC_BAYTAR 66.0 %/1.66×/30.5 %`, `SANSKRIT_CARAKA NAT 82.6 %/1.52×/62.9 %`) always have higher `PB_ex` and `OOV`, and 37/38 (all except Sanskrit) a massive word bigram (`KN_w7 +154..+1254mb, Dir +139..+1301mb`).

## Part 2: 3 reversible (`200/200` RT, 0 SAT, 0 homophones, 0 % `CANON_A` leak) independent-clitic encoders
- **Scope:** a purely `E_{t-1}`-determined deterministic reversible clitic (`CLITIC_BY_FE`, `~10 %` of tokens, independent of `M_{t-1}`) + a calibrated `B↔G` oscillation (`pair_frac=0.36`). Holds strictly for these 3 encoders (not in general about the literal `f57v`).
- **Common breakthrough of all 3 machines:** `M|M,E-E` falls to **`+0.6 / +2.8 / +0.0mb`** (vs W16 `+27..+46mb`), `M|P,hd,E = 0.0mb`, `dH_w7(bg) = −43.2 / −0.8 / +4.9mb` at `dH_w7(sm) = +171/+133/+134mb`, and **`BOTH/LEFT/RIGHT PPMI-SVD` at pure null** (`d_diffM = −0.010..+0.008`).
- **But all 3 fail on the remaining walls of the 19-metric scorecard:**
  1. **`INDEP_CLITIC_ABBREV_RT`** (*`LOSSY_ABBREV_BOUND` on raw Latin; `200/200` RT on `~1 750` stems + 1-bit `E` + `E`-clitic*, `5 137` types): hits `OOV=19.6 %, dH_w7(bg)=−43.2mb, R3=+5.21pp, EP=210/5, STEP4=0/1, H(E)=4.20b, I(P;E|M)=168mb, BG_netCen L1/L2=−0.162/+0.167, S1..S6` — but falls on **`I(M;E)=2665mb`** (vs B `1497mb`), the Latin ceiling (`TTR=0.594, Hap=50.2 %, H=10.48, h2=2.32b, PB_ex=1.51×, XFol=+7.2`), **`LAG>=3` (`d=−0.038×, EX=1.47>DE=1.28`, Part 1B `+5.5pp p_lo=150/150`)**, `P=='' hd|E=+483mb, P!='' hd=+29mb, coreMI2=+4.8mb, K3=0.24, AA=0.29 %, L4=−0.044`.
  2. **`INDEP_CLITIC_COMPOUND_LATIN_RT`** (*100 % lossless `200/200` RT raw Latin*, `7 050` types): for the first time losslessly hits **`Hap=67.5 %`**, `dH_w7(bg)=−0.8mb, core_Dir=+35.3mb, EP=224/6, IB=1.07×, S1..S6` — but falls on type inflation (`OOV=29.1 %, TTR=0.578, h2=2.35b`), `PB_ex=1.62×, XFol=+17.7`, **`LAG>=3` (`d=−0.176×, p=20/20`, Part 1B `59.2 %/+16.4pp`)**, `I(M;E)=2673mb, I(P;E|M)=258mb, STEP4=9/36, R3=+3.88pp, hd|E=+461mb, L2=+0.053`.
  3. **`INDEP_CLITIC_BEST_NONLATIN_RT`** (*100 % lossless `200/200` RT 15th-century Hungarian `HUNG_JOKAI`, `FIXED_PARA_LEN`*, `8 285` types): hits **`PB_ex=1.26×, IB=1.07×, XFol=+3.8, H(E)=4.03b, STEP4=0/2, BG_netCen L1/L2=−0.169/+0.142`** — but blows up in **`OOV=34.4 %, Hap=77.0 %, TTR=0.608, H=10.71, h2=2.38b`**, a flat bifolio (`S4=1.019×, DE=0.99..1.06×`), `LAG>=3 EX=1.25>DE=1.13`, Part 1B `64.7 %/+10.3pp`, `I(M;E)=2593mb, I(P;E|M)=323mb, R3=+3.82pp, dH_w7(bg)=+4.9mb, hd|E=+428mb, K3=0.31`.

## Condition forced forward
- **(1)** `REGLUE_LRS` really recovers `30–50 %` of existing whole words of B (`z=+21..+48, p=0/100`), but the remaining 50 % of the seam lives purely in long `LL` pairs (`M|P,E-P=0`) and none of the 38 local natural languages gives `Hap>=65 %`, `PB_ex<=1.25×` and `OOV<=23 %` at the same time.
- **(2)** An `E`-conditioned independent clitic cleanly solves `M|M,E-E ~ 0`, `dH_w7(bg) <= 0` and null `PPMI-SVD`, but any deterministic 1-to-1 `(M,E)` encoder (Latin and 15th-century Hungarian) stays clamped by the wall **`I(M;E) ~ 2590–2670mb` (vs B `1500mb`) + `Part 1B +5.5..+16.4pp` + `EX > DE` + the `OOV/PB` trade-off** — `E` in B must carry, in part, variation independent of `M` with `N_eff ~ 2.2`, not a 1:1 identification of the word.
