# Anatomy of the seam `E_{t-1} → M_t` and 4 reversible continuous Markov-screened `(P|M|E)` Latin encoders

```toml
date = "2027-01-01"
name = "lab_em_seam_anatomy_and_chain_pme"
family = "astrolab_lab"
what = "Forensic dissection of dH(M_t | E_{t-1}) in real Currier B (cell em-seam-strict-first-glyph-wall, added, open, signature) and 4 reversible continuous (P|M|E) Latin encoders cut from authentic 15th-century Latin (cell latin-continuous-chain-pme-and-ebifdrift-wheel, proposed_exclude)."
question = "Does the seam E_{t-1} -> M_t in B penetrate into the core of the word, or is it only a 1-glyph edge E_{t-1} -> first_atomic_glyph(w_t) that continuous Latin cut into (P|M|E) tokens cannot reproduce?"
measure = "dH(M|E8), fineE22, dH(M|M,E-E), dH(M|P,E-P), head(M)|E8, M|head(M),E8, head(M)|P,E-P, M|P,hd,E-P,hd, top PMI seam pairs, FWD vs BWD asymmetry; for the encoders h2, TTR, Hap, H, R3, PB, IB, EP, coreMI1, coreMI2, K3, STEP4, XFol, OOV, dH_w7 core, S4, LAG>=3, PPMI-SVD BOTH/LEFT/RIGHT."
null = "Currier B (ZL / IT, CANON_A sh-intact) as reference; E_TO_P_ONLY_NULL; B values S4 = 1.21-1.26x and PPMI-SVD reference; the 4 continuous encoders against the clamp."
control = "All 4 encoders are strictly reversible: 200/200 RT, 0 SAT, 0 % CANON_A leak."
script = "data/results/2027-01-01_lab_em_seam_anatomy_and_chain_pme/machine.py"
verdict = "no"
result = "In B the seam E_{t-1} -> M_t (dH(M|E8) = +77.2/+69.0mb) does not penetrate into the core: on P_t == \"\" M_t | head(M_t), E8 = -2.6/-0.2mb (exact null) and over the whole corpus M|P,hd,E-P,hd = -0.2/-0.3mb, so the seam is 100 % a 1-glyph edge E_{t-1} -> first_atomic_glyph(w_t). All 4 continuous encoders (CHAIN_3CHAR_PME, CHAIN_VAR_BOUNDARY_PME, CHAIN_2PART_STEM_BRIDGE, CHAIN_VAR_BIFDRIFT_E) break the seam 83-318x more strongly (M|M,E-E = +407.5..+1016.5mb) and fail on R3, TTR, Hap, coreMI, K3, STEP4 and PPMI-SVD; the E-only bifolio drift does not restore S4 (1.049x vs B 1.21-1.26x) and lights up PPMI-SVD (d_top1 = +0.127/+0.145/+0.099). The open signature cell is the strict 1-glyph wall em-seam-strict-first-glyph-wall."
facts = []
scripts = ["data/results/2027-01-01_lab_em_seam_anatomy_and_chain_pme/machine.py"]
files = ["data/results/2027-01-01_lab_em_seam_anatomy_and_chain_pme/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_em_seam_anatomy_and_chain_pme), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `em-seam-strict-first-glyph-wall` — added (`open`, `signature`, `f66r.51, f66r.54, f85r1.3, f85r1.24`); `latin-continuous-chain-pme-and-ebifdrift-wheel` — proposed for exclusion (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Part 1: Forensic dissection of `dH(M_t | E_{t-1}) = +77.2 / +69.0 mbit` (`ZL` & `IT`, `CANON_A` `sh`-intact)
- **100% one-glyph barrier (`E_{t-1} → first_atomic_glyph(w_t)`):**
  - **`ALL` (`ZL / IT`):** `dH(M|E8)=+77.2/+69.0mb` (`fineE22=+69.9/+63.0mb`), `dH(M|M,E-E)=+4.9/+3.2mb`, `dH(M|P,E-P)=+55.2/+46.8mb`.
  - **`P_t == ""` (`53.5/52.2%` of words, where `head(M_t)` IS the first glyph of `w_t`):** `dH(M|E8)=+141.6/+120.0mb` (`fineE22=+145.7/+126.3mb`), `dH(M|M,E-E)=+2.8/−0.6mb`. Decomposition into head vs remainder: **`head(M_t)|E8 = +230.0/+207.4mb`**, but **`M_t | head(M_t), E8 = −2.6/−0.2mb` (EXACT NULL)**.
  - **`P_t != ""` (`46.5/47.8%` of words):** unconditionally `+14.0/+13.6mb` (pure mediation `E→P→M`, cf. `E_TO_P_ONLY_NULL +8.6mb → +0.0mb`), but **conditioned on the exact `P_t` exactly `+0.0/+0.0mb` (`fineE22 +0.4/+0.5mb`)**, `head(M)|P,E-P = +1.0/+1.0mb`, `M|P,hd,E-P,hd = +0.0/+0.0mb`. Per-`P`: `BARE +141.6/+120.0`, `l +23.8/+41.1` (torn `l-ch/k`), `qo +10.6/+7.9`, `o +5.4/+4.5`, `d/s 0.0`, `y −21.5/−6.1`.
  - **Whole corpus `ALL` (`head` vs interior):** **`head(M)|P,E-P = +118.9/+105.9mb`**, **`M|P,hd,E-P,hd = −0.2/−0.3mb`!**
- **Top PMI pullers & forward/backward asymmetry (`ZL / IT`):**
  - For `P==""`: a single-symbol surface seam `ms/r→aiin` (`2.8–7.2×, +20..+27mb`), `l→k/sh/ch`, `y→d/r/qo/s/t`, `n→ch`, `r→ar/al/ain`, `oth→l`; for `P!=""`: only weak noise (`1.05×`, `cMI ≤ +9mb`, blind `+0.0mb`).
  - **FWD vs BWD:** `FWD M_t|E=+77.2/+69.0, P_t|E=+108.0/+108.5, P_t|M=+57.7/+56.2, P_t|M,E-E=+9.4/+9.9mb`; `BWD M_{t-1}|P=+35.5/+33.1, E|P=+108.1/+109.2, E|M=+126.4/+115.4, M_{t-1}|M_t,E-E=+10.0/+7.8mb` — a purely 1-glyph contact at the seam, no penetrating stream.

## Part 2: 4 strictly reversible (`200/200` RT, 0 SAT, 0% `CANON_A` leak) continuous `(P|M|E)` Latin encoders vs the clamp
- **Scope:** continuous authentic 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, `folded17 + ' '`) cut into compositional `CANON_A` `(P|M|E)` tokens without `K=4` `M`-homophones. The conclusion holds strictly for these 4 models (not as a general statement about the literal `f57v`).
1. **`CHAIN_3CHAR_PME`** (`3.83 ch/tok`, `5 010` types, `822` cores): Latin phonotactics massively breaks through the seam (**`M|M,E-E=+698.4mb`, `P!='' M|P,E-P=+365.9mb`, `M|P,hd,E=+330.2mb`, `BWD M_{t-1}|M_t,E=+702.3mb`**) and breaks **`h2=2.42b, TTR=0.724, Hap=36.7%, H=11.35b, R3=+33.25pp, PB=1.30/1.29x, EP=120/4, coreMI1=+183mb, K3=2.56, STEP4=95/237, dH_w7 core=+535mb, S4=0.976x, PPMI-SVD BOTH/LEFT/RIGHT d_diffM=+0.089/+0.100/+0.065`**.
2. **`CHAIN_VAR_BOUNDARY_PME`** (`2.93 ch/tok`, `1 800` types, `179` cores): breaks through the seam (**`M|M,E-E=+462.1mb`, `P!='' M|P,E-P=+150.5mb`, `M|P,hd,E=+82.8mb`**) and breaks **`TTR=0.396, Hap=30.3%, H=8.98b, I(M;E)=698, R3=+47.32pp, XFol=+6.1, PB=1.27/1.23x, IB=0.97x, EP=119/14, coreMI1=+344mb, coreMI2=+99mb, K3=2.34, STEP4=493/1139, OOV=5.7%, dH_w7 core=+278mb, S4=0.923x, LEFT/RIGHT PPMI-SVD +0.067/+0.028`**.
3. **`CHAIN_2PART_STEM_BRIDGE`** (`5.69 ch/tok`, `7 210` types, `3 656` cores): breaks through the seam (**`M|M,E-E=+1016.5mb`, `P!='' fineE22=+60.9mb`, `M|P,hd,E=+147.3mb`, `BWD +1081.9mb`**) and breaks **`h2=2.40b, TTR=0.684, Hap=52.7%, H=11.61b, I(M;E)=3003, R3=+29.97pp, XFol=+40.2, PB=1.56/1.61x, IB=1.20x, EP=51/9, K3=2.05, STEP4=93/300, OOV=27.9%, dH_w7 core=+1249mb, S4=1.049x, BOTH/LEFT PPMI-SVD +0.032/+0.022`**.
4. **`CHAIN_VAR_BIFDRIFT_E`** (`2.49 ch/tok`, `2 145` types, `186` cores, AR(1) bifolio drift on `K=2` `E` variants): it does hit `PB=1.17/1.15x, EP=325/18, LAG>=3 d=+0.175x (p=1/25)`, but **the `E`-only drift does NOT restore `S4` (`1.049x` vs B `1.21–1.26x`; `S3=0.996x`)**, **sets off `BOTH/LEFT/RIGHT PPMI-SVD` (`d_top1=+0.127/+0.145/+0.099`, `RIGHT d_diffM=+0.022`)**, and breaks through all the chain walls (**`M|M,E-E=+407.5mb`, `P!='' M|P,E-P=+87.8mb`, `M|P,hd,E=+43.1mb`, `R3=+37.00pp`, `TTR=0.419, Hap=34.2%, coreMI1=+388mb, coreMI2=+111mb, K3=2.65, STEP4=99/349, OOV=6.9%, dH_w7 core=+295mb`**).

## Conclusion and the condition forced forward
- **A new hard barrier from B:** `E_{t-1} → M_t` (`+77/+69mb`) **DOES NOT PENETRATE** into the core — it is 100 % only a 1-glyph edge `E_{t-1} → first_atomic_glyph(w_t)` (`M|P,hd,E = −0.2/−0.3mb`, `P!='' M|P,E-P = +0.0/+0.0mb`). Continuous 15th-century Latin cut into `(P|M|E)`, on the contrary, breaks through the seam 83–318× more strongly (`+408..+1017mb`), and the `E`-only bifolio drift does not make the core `S4` and lights up `PPMI-SVD`.
- **What survives further:** either a sub-word nonlinear scatter/grid with a purely 1-glyph surface rule at the seam, or a compact table/domain notation (~150–400 concepts without a fixed sentence `LAG_1` chain) with a smooth core bifolio shift `S4=1.21–1.26x` and a 1-glyph seam `E_{t-1} → first_glyph(w_t)`.
