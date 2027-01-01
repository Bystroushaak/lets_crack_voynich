# `E_{t-1}`-driven seam-disjoint `K=4` and polygraphic (`2L` / 3-coordinate) Latin encoders + split `PPMI-SVD` (`LEFT/RIGHT/BOTH`)

```toml
date = "2027-01-01"
name = "lab_seam_disjoint_and_polygraph"
family = "astrolab_lab"
what = "A test of the cell latin-seam-disjoint-k4-and-polygraph-shift-wheel: four strictly reversible Latin encoders (two seam-disjoint K=4 homophone models driven by E_{t-1}, two polygraphic models 2L seam-shift and 3-coordinate) against Currier B, with a split PPMI-SVD (LEFT/RIGHT/BOTH)."
question = "Can an E_{t-1}-gated K=4 homophone or polygraph encoder break the syntactic bigram (PPMI-SVD, ODD->EVEN core_dH) without destroying the spatial stability of the core M in Currier B?"
measure = "Split PPMI-SVD (rank-16 top-200 vs 5x CHAIN_WORDS; d_top1, d_diffM, d_diffPE; LEFT/RIGHT/BOTH), ODD->EVEN and spatial profile (OOV, dH(seam), dH(bg-uni), core_dH, PB, IB, K3, STEP4, LAG>=3 V4, S1..S6), R3, coreMI1/2, TTR, H, Hap, h2, EP."
null = "Currier B (ZL / IT, CANON_A sh-intact) as the reference; 5x CHAIN_WORDS for PPMI-SVD; random chance for the homophone recall (diffM_hom@1/@3)."
control = "All 4 encoders strictly reversible: 200/200 EXACT RT, 0 SAT, 0 hidden state, 0 % leak on CANON_A."
script = "data/results/2027-01-01_lab_seam_disjoint_and_polygraph/machine.py"
verdict = "no"
result = "E_{t-1}-gated K=4 homophones break only the LEFT side of PPMI-SVD: RIGHT PPMI-SVD still exposes them 19-26x above chance (diffM_hom@1=28.7%/@3=40.6% vs 1.1%, d_diffM=+0.021 for SEAM_DISJOINT_SYL_K4), and the deterministic seam explodes R3=+38.93pp, coreMI1/2=+700/+176mb, STEP4=128/382. E_{t-1}-shifted polygraphs break ODD->EVEN core_dH below zero for the first time (POLYGRAPH_2L_SEAM_SHIFT core_dH=-106.1mb), but the rotation of the core M erases all spatial locality (PB=1.00/1.01x, S1..S6 V4 1.07->1.03->1.00->1.00->1.00->0.99x) and overshoots TTR=0.775 (TTR=0.872 for POLYGRAPH_3COORD_LLULL). The cell is proposed for exclusion; no open signature cell."
facts = []
scripts = ["data/results/2027-01-01_lab_seam_disjoint_and_polygraph/machine.py"]
files = ["data/results/2027-01-01_lab_seam_disjoint_and_polygraph/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_seam_disjoint_and_polygraph), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `latin-seam-disjoint-k4-and-polygraph-shift-wheel` — proposed for exclusion (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Task and reference Currier B (`ZL / IT`, `CANON_A` `sh`-intact)
- **Scope:** 4 strictly reversible (`200/200 EXACT RT`, 0 SAT, 0 hidden state, 0 % leak on `CANON_A`) encoders over authentic 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, polygraphs via `box.plaintext.latin17`, 17 letters `R2`), with empirical `P ↔ E | M` templates and a fine AR(1) bifolio drift on the secondary realization. The conclusion holds strictly for these 4 models (not as a general statement about the literal `f57v`).
- **Currier B (`ZL / IT`) — improved split `PPMI-SVD` (rank-16 top-200 vs 5× `CHAIN_WORDS`):**
  - `BOTH`: `d_top1=+0.003/+0.003`, **`d_diffM=+0.001/-0.002`**, `d_diffPE=-0.006/-0.009`.
  - `LEFT`: `d_top1=+0.010/+0.017`, **`d_diffM=+0.008/+0.006`**, `d_diffPE=-0.012/-0.007`.
  - `RIGHT`: `d_top1=-0.011/-0.005`, **`d_diffM=-0.018/-0.015`** (below zero!), `d_diffPE=-0.011/-0.009`.
- **Currier B (`ZL / IT`) — `ODD→EVEN` & spatial profile:** `OOV=18.2/18.7%`, `dH(seam)=+83.7/+63.4mb`, **`dH(bg-uni)=-59.3/-73.5mb`**, **`core_dH=-64.4/-65.2mb`**; `PB=1.15–1.17x, IB=1.07–1.08x, K3=1.39/1.42, STEP4=0/15 & 0/13`; `LAG>=3 V4=1.187/1.207x (d=+0.201/+0.228x, p=0/30)`; `S1..S6 (V4)`: `2.05/1.78→1.49/1.46→1.27/1.28→1.26/1.21→1.00→0.76/0.78x`.

## Results of the 4 models (all `200/200` RT, 0 SAT; two-sided clamp of diffusion vs locality)
1. **`SEAM_DISJOINT_SYL_K4`** (`296` cores, `3 070` types, `q_t = f(E_{t-1})`): **kills `LEFT` `PPMI-SVD`** (`d_diffM=-0.001, diffM_hom@1=0.0%/@3=0.0%`) and knocks down `BOTH` (`diffM_hom@1=1.9%`), but **`RIGHT` `PPMI-SVD` exposes the `K=4` homophones 26× above chance (`diffM_hom@1=28.7%/@3=40.6%` vs `1.1%`, `d_diffM=+0.021`, `d_diffPE=+0.046`)**, and the deterministic `E_{t-1}→Q_t` detonates **`R3=+38.93pp, coreMI1/2=+700/+176mb, STEP4=128/382, ODD→EVEN dH(bg-uni)=+1118.8mb / core_dH=+736.1mb`**, `Hap=39.8%, IB=1.02x, LAG>=3 V4<V0 (d=-0.111x, p=30/30)`.
2. **`SEAM_DISJOINT_MORPHEME_K4`** (`1 352` cores, `4 413` types, `q_t = f(E_{t-1})`): kills `LEFT` recall (`0.0%/0.0%`), but **`RIGHT` `PPMI-SVD` catches the homophones 19× above chance (`diffM_hom@1=23.1%/@3=38.8%`, `d_diffM=+0.066`)**, and blows up on **`R3=+34.64pp, coreMI1/2=+738/+199mb, STEP4=213/547, ODD→EVEN dH(bg-uni)=+912.6mb / core_dH=+875.9mb`**, `Hap=48.4%, TTR=0.596, XFol=+7.6, IB=1.01x, S4=0.958x<S5, LAG>=3 V4<V0 (d=-0.024x)`.
3. **`POLYGRAPH_2L_SEAM_SHIFT`** (`306` cores, `5 564` types, `17×17` `latin17` rotated by `E_{t-1}`): **for the first time breaks `ODD→EVEN` to negative (`dH(bg-uni)=-175.8mb, core_dH=-106.1mb, dH(seam)=+120.9mb, OOV=19.5%`)** and hits `R3=+4.64pp, XFol=+3.1, STEP4=0/5`, **but the `E_{t-1}`-rotation of the core `M` completely erases spatial locality (`PB=1.00/1.01x, IB=1.02x, LAG>=3 V4=1.055x p=10/30`, flat `S1..S6 V4: 1.07→1.03→1.00→1.00→1.00→0.99x` including `S6=0.986x`!)**, overshoots `TTR=0.775, H=11.49b, Hap=44.5%, h2=2.42b, K3=11.55`, squashes `EP=69/3` and leaves `RIGHT PPMI-SVD d_diffM=+0.034` (`+0.05` above B).
4. **`POLYGRAPH_3COORD_LLULL`** (`171` cores, `7 379` types, 3 characters `R2+space` into `P|M|E`): reaches a negative **`core_dH=-22.0mb`**, but `dH(bg-uni)=+204.0mb, OOV=25.7%`, completely destroys locality (**`PB=0.99/1.02x, IB=0.99x, LAG>=3 V4=0.978x, S1..S6 V4: 0.98→1.03→0.99→0.99→1.00→1.00x`**), leaks in **`PPMI-SVD` (`BOTH d_diffM=+0.098, RIGHT +0.062`)** and breaks `TTR=0.872, H=12.27b, Hap=40.7%, EP=73/5, K3=3.29, STEP4=7/29, I(M;E)=433mb`.

## Conclusion — two-sided clamp of diffusion vs locality
- **`E_{t-1}`-gated `K=4` homophones** break only the left side of `PPMI-SVD`, but the right side (`RIGHT`) still exposes them `19–26×` above chance and the deterministic seam detonates `R3/coreMI/STEP4/core_dH`. **`E_{t-1}`-shifted polygraphs** do break `ODD→EVEN core_dH < 0` for the first time, but the rotation of the core `M` destroys all locality (`PB=1.00x`, `S1..S6=1.00x` including the section `S6=0.99x`!).
- **Condition forced forward:** the core `M` in Currier B is **spatially stable across paragraph/folio/bifolio/section** (this excludes between-word rotation of `M`), but at the same time it has **zero `LEFT/RIGHT PPMI-SVD`** and **negative `ODD→EVEN core_dH`**. The next direction must test mechanisms that break the syntactic bigram without breaking the stability of `M` (transposition/column grid inside a paragraph, or a non-sequential/catalogue 15th-century cleartext).
