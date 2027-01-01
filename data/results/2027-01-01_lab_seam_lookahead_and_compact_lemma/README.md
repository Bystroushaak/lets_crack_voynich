# Audit of the 1-glyph seam / right lookahead (`LAG>=3 DE > EX`) and 3 reversible compact-lemma Latin encoders

```toml
date = "2027-01-01"
name = "lab_seam_lookahead_and_compact_lemma"
family = "astrolab_lab"
what = "A forensic audit of the pure 1-glyph seam plus anti-AA and of the right lookahead on BODY_ONLY LAG>=3 DE > EX in real Currier B (cell lag3-de-exceeds-ex-independent-of-right-neighbor-and-1g-seam-residual, open, signature), and three reversible compact-lemma Latin encoders (cell latin-compact-lemma-seam-lookahead-and-pos-e-wheel)."
question = "Is the LAG>=3 DE > EX excess in Currier B produced by a right lookahead E_t <-> first(w_{t+1}) or by the plain 1-glyph seam, and can a reversible compact-lemma Latin encoder reproduce Currier B?"
measure = "Share of R3 and TOP60 coreMI1_netLn carried by 1G_SEAM_NO_AA; V4_KEEP RIGHT/LEFT and ALL_CORES d, net, z, p against a 200x line-shuffle null; DE vs EX inside SAME_RFG; for the encoders TTR, H, OOV, h2, PB, IB, XFol, LAG>=3 V0/V4, PPMI-SVD d_diffM, EP, R3, coreMI1_netLn."
null = "Paired exact-multiset surrogate 1G_SEAM_NO_AA (also ALLOW_AA_FOL / NO_AA_PARA); 200x line-shuffle null; reversible plant COMPACT_LEMMA_LOOKAHEAD_E; Currier B (ZL / IT, CANON_A sh-intact) as reference."
control = "Encoders 200/200 RT, 0 SAT, 0 % CANON_A leak; plant COMPACT_LEMMA_LOOKAHEAD_E (200/200 RT) lights V4_KEEP RIGHT d=+23.7pp (z=+5.55, p=0/200), ALL_CORES +55.2pp (z=+22.50, p=0/200) and under SAME_RFG flips the ratio to EX=2.14x >> DE=0.77x."
script = "data/results/2027-01-01_lab_seam_lookahead_and_compact_lemma/machine.py"
verdict = "no"
result = "The pure 1-glyph seam explains only ~34-40 % of R3 (+2.29..+2.66pp vs B +6.68/+6.64pp) and ~22-30 % of TOP60 coreMI1_netLn (+19.9..+25.6mb vs B +92.8/+84.6mb). On V4_KEEP the right neighbour is a pure null (ZL 47.6% vs 48.4%, d=-0.8pp, p=122/200; IT 38.7% vs 48.1%, d=-9.4pp, p=164/200) and DE > EX holds inside SAME_RFG (ZL DE=1.68x > EX=1.47x, IT DE=1.61x > EX=1.17x), so it does not come from a right lookahead. All three compact-lemma encoders fail: COMPACT_LEMMA_FULL1G_NOAA on TTR=0.635, OOV=30.7%, PB=1.60x and inverted LAG>=3; COMPACT_LEMMA_LOOKAHEAD_E on the Part 1B explosion, PPMI-SVD d_diffM=+0.041/+0.053/+0.040 and OOV=29.4%; COMPACT_LEMMA_SEAM_AND_POS_E still has EX=1.32x > DE=1.22x and PPMI-SVD d_diffM=+0.072/+0.057/+0.048. The signature cell stays open: LAG>=3 DE > EX comes from the distribution of cores/endings in the paragraph, and ~60-75 % of the local residual (R3 +4.0-4.4pp, TOP60 coreMI1_netLn +60-67mb) stays unexplained."
facts = []
scripts = ["data/results/2027-01-01_lab_seam_lookahead_and_compact_lemma/machine.py"]
files = ["data/results/2027-01-01_lab_seam_lookahead_and_compact_lemma/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_seam_lookahead_and_compact_lemma), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `lag3-de-exceeds-ex-independent-of-right-neighbor-and-1g-seam-residual` (`open`, signature) + `latin-compact-lemma-seam-lookahead-and-pos-e-wheel` (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Part 1: Forensic audit on real Currier B (`ZL` & `IT`, `CANON_A` `sh`-intact)
1. **How much of `R3` and `TOP60 coreMI1_netLn` is carried by the pure 1-glyph seam + anti-`AA` (zero `M->M` table)?**
   - The paired exact-multiset surrogate **`1G_SEAM_NO_AA`** (`ZL` folia, 0 `M->M` bigrams; and also `ALLOW_AA_FOL` / `NO_AA_PARA`) hits exactly `P=='' head|E8=+240.8mb` (B `+230.0/+207.4`), `M|P,hd,E=0.0mb`, `M|M,E-E=0.0mb`, `EP=222/9` (B `249/17, 234/16`), `K3=1.00–1.27` (B `1.39/1.42`), `STEP4=0/4` and zero `PPMI-SVD` (`-0.019..-0.003`).
   - **But it explains ONLY ~34–40 % of `R3`** (`+2.29..+2.66pp` vs B `+6.68/+6.64pp`), **ONLY ~22–30 % of `TOP60 coreMI1_netLn`** (`+19.9..+25.6mb` vs B `+92.8/+84.6mb`), **~10 % of `core_Dir_opt`** (`+3.6mb` vs `+38.5/+33.8mb`) and **~15–25 % of `coreMI2`** (`+4.0..+6.0mb` vs `+25.7/+24.2mb`). Real B has a real **~60–75 % top-core residual** above the 1-glyph seam (incl. `dH(P_t|M_{t-1})=+57.7/+56.2mb` vs `1G_SEAM +16.0mb`), which, however, does not break through beyond `(P_t, head(M_t))` nor into `PPMI-SVD`!
2. **Right lookahead / two-sided seam on `BODY_ONLY LAG>=3` `DE > EX` (`200x` line-shuffle null + plant):**
   - **Calibration:** the reversible `200/200` RT plant **`COMPACT_LEMMA_LOOKAHEAD_E`** lights up on `V4_KEEP` **`RIGHT d=+23.7pp (z=+5.55, p=0/200)`**, `ALL_CORES +55.2pp (z=+22.50, p=0/200)` and under `SAME_RFG` flips the ratio to **`EX=2.14x >> DE=0.77x`**.
   - **Real Currier B (`ZL / IT`):** on **`V4_KEEP`** (the exact cores carrying `LAG>=3 V4 > V0`) the right neighbour is a **PURE NULL** (`ZL: 47.6% vs 48.4%, d=-0.8pp, net=-3.0pp, z=-0.31, p=122/200`; `IT: 38.7% vs 48.1%, d=-9.4pp, net=-10.0pp, z=-0.96, p=164/200`; `P=P only -4.4/-11.2pp`; left `LEFT -1.1/+4.9pp, p=120/55`), and **`DE > EX` holds even inside `SAME_RFG`** (`ZL DE=1.68x > EX=1.47x`, `IT DE=1.61x > EX=1.17x` vs plant `0.77x << 2.14x`)!
   - On `ALL_CORES` (top-30 cores) both the right (`+6.7/+7.0pp, S8 +8.2/+8.4pp, p=0/200`) and the left (`+11.5/+11.3pp, p=0/200`) effect is **pure Bayesian symmetry of the ordinary 1-glyph seam**, which `1G_SEAM_NO_AA` reproduces without any lookahead (`RIGHT +4.2pp / S8 +7.1pp`, `LEFT +11.4pp`, `p=0/200`). **`DE > EX` in B therefore does NOT come from a right lookahead!**

## Part 2: 3 reversible (`200/200` RT, 0 SAT, 0 % `CANON_A` leak) compact-lemma encoders of 15th-century Latin
- **Scope:** authentic bifolio-ordered 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, `folded17`) over **`717` (802 of 105k) 100 % real B cores** (`0` synthetic cores). The conclusion holds strictly for these 3 encoders (not generally about the literal `f57v`).
1. **`COMPACT_LEMMA_FULL1G_NOAA` (`7 485` types, `AA=0%`):** fixes `STEP4=0/6, K3=2.46, dH_w7(sm)=+89.7mb`, keeps `M|M,E-E=0.0mb`, zero `PPMI-SVD` (`-0.006..+0.011`) and smooth `S1..S6` — but **fails** on the 1-to-1 Latin floor of types/OOV (`TTR=0.635, H=11.09b, OOV=30.7%, h2=2.22b`), 3× clustering (`PB=1.60x, IB=1.25x, XFol=+21.1`), inverted `LAG>=3` (`V0=1.441x > V4=1.248x, d=-0.193x, p=25/25, EX=1.35x > DE=1.23x`), `P`-collision leak (`P!='' head|P,E-P=+38.8mb, dH(M|E8)=+6.5mb, EP=336/3`) and `R3=+2.88pp / coreMI1_netLn=+0.1mb`.
2. **`COMPACT_LEMMA_LOOKAHEAD_E` (`7 443` types, `AA=0%`):** passes `em-seam-strict-first-glyph-wall` cleanly (`M|P,hd,E=0.0mb, P!='' head|P,E-P=-0.5mb`), `H(E)=4.01b, I(P;E|M)=153mb, EP=246/3, K3=1.80, STEP4=0/1` — but **blows up in Part 1B** (`V4_KEEP RIGHT +23.7pp z=+5.55, SAME_RFG EX=2.14x >> DE=0.77x`), **still fails in `LAG>=3`** (`V0=1.417x > V4=1.248x, d=-0.169x, p=25/25, EX=1.50x > DE=1.25x`), **detonates `PPMI-SVD`** (`BOTH/LEFT/RIGHT d_diffM=+0.041/+0.053/+0.040`) and `M|M,E-E=+17.9mb`, and fails on `TTR=0.711, OOV=29.4%, Hap=58.4%, h2=2.25b, dH_w7(sm)=-79mb, PB=1.48x, R3=+2.75pp, coreMI1_netLn=-2.5mb`.
3. **`COMPACT_LEMMA_SEAM_AND_POS_E` (`8 100` types, `AA=0%`):** is the first Latin model to flip the sign of `ALL` (`d=+0.134x, p=0/25`) and of `LAG>=3` (`V0=1.210x < V4=1.248x, d=+0.039x, p=5/25`) and tames `PB=1.29x / XFol=+4.2` — but **still has `EX=1.32x > DE=1.22x` (`V0=1.21x >> 0.98x`)**, **detonates `PPMI-SVD`** (`d_diffM=+0.072/+0.057/+0.048, diffPE=+0.066` with periodic phase!), inflates `TTR=0.752, H=11.77b, OOV=32.0%, h2=2.26b`, `P!='' head|P,E-P=+31.0mb, EP=347/3, R3=+3.29pp, coreMI1_netLn=-1.3mb, K3=0.00`.

## Condition forced forward
- **Two sharp new bounds:** (1) `LAG>=3 DE > EX` in B is caused neither by the right lookahead `E_t <-> first(w_{t+1})` nor by a cyclic line phase (that one lights up `PPMI-SVD` and overshoots the vocabulary) — the cause lies in the distribution of cores/endings in the paragraph itself; (2) raw 1-to-1 Latin has an irreducible floor of types/OOV (`5 374` words -> `7 443–8 100` with `P/E` variation vs B `4 771` / `18.2%`), and the 1-glyph seam alone leaves in B a **~60–75 % unresolved local residual in `R3` (`+4.0–4.4pp`) and `TOP60 coreMI1_netLn` (`+60–67mb`)**.
