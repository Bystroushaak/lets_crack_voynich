# Compact `K=4` bifolio-drift Latin encoders with a `P ↔ E | M` coupling + `PPMI-SVD` & `ODD→EVEN` stress tests

```toml
date = "2027-01-01"
name = "lab_compact_k4_bifolio_drift"
family = "astrolab_lab"
what = "Four reversible compact K=4 smoothly bifolio-drifting encoders over authentic 15th-century Latin with an empirical per-core P <-> E | M coupling from B and an E_{t-1}->P_t seam (COMPACT_SYL_K4_BIFDRIFT, COMPACT_2CONS_K4_BIFDRIFT, COMPACT_MORPHEME_K4_BIFDRIFT, FREQ_WEIGHTED_K4_BIFDRIFT_PEM), cell latin-compact-k4-bifolio-drift-pem-wheel."
question = "Can a context-independent, slowly bifolio-drifting K=4 homophonic Latin encoder reproduce Currier B including the PPMI-SVD homophone test and the blind ODD->EVEN bigram test?"
measure = "TTR, H, h2, Hap, inMI, R3, XFol, PB, IB, EP, coreMI1/2, K3, STEP4, LAG>=3 V4 vs V0, the S1..S6 (V4) ladder, Test A PPMI-SVD rank-16 top-200 (top1, d, diffM, diffPE, diffM_hom@1/@3) and Test B blind ODD->EVEN bigram CE (OOV, dH(seam), dH(bg-uni), dH(bg-seam), core_dH)."
null = "Reference Currier B (ZL / IT) with the reference stress tests on B; Test A against 5x CHAIN_WORDS."
control = "All 4 models are reversible 200/200 EXACT RT with 0 SAT and 0 % leak to CANON_A sh-intact; the smooth S1..S6 ladder holds for all of them; on B itself Test A gives d=+0.003/+0.003 and diffM d=-0.001/-0.004 (null), Test B gives dH(bg-uni)=-59.3/-73.5mb and core_dH=-64.4/-65.2mb."
script = "data/results/2027-01-01_lab_compact_k4_bifolio_drift/machine.py"
verdict = "no"
result = "All 4 compact K=4 models fail. COMPACT_SYL_K4_BIFDRIFT fails on Hap=42.0%, R3=+20.45pp, STEP4=19/125, reversed LAG>=3 V4<V0 (d=-0.049x, p=26/30), Test A d_diffM=+0.147 (diffM_hom@1=84.8% vs 1.3% chance = 65x) and Test B dH(bg-uni)=+282.7mb; COMPACT_2CONS_K4_BIFDRIFT on TTR=0.806, H=12.44, flat LAG>=3 V4=0.999x and Test A d_diffM=+0.121 (42x); COMPACT_MORPHEME_K4_BIFDRIFT on Hap=50.2%, R3=+17.20pp, STEP4=30/139 and Test A d_diffM=+0.141 (50x); FREQ_WEIGHTED_K4_BIFDRIFT_PEM on TTR=0.708, PB=1.47/1.41x and Test A d_diffM=+0.077 (29x). Two new walls close the class of context-independent K=4 homophonic Latin encoders: PPMI-SVD reveals the homophones in 50-85 % of cases (B has diffM -0.001/-0.004), and the blind ODD->EVEN core bigram is negative in B (-64/-65 mb) while all 4 Latin models leak +33..+311 mb."
facts = []
scripts = ["data/results/2027-01-01_lab_compact_k4_bifolio_drift/machine.py"]
files = ["data/results/2027-01-01_lab_compact_k4_bifolio_drift/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_compact_k4_bifolio_drift), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `latin-compact-k4-bifolio-drift-pem-wheel` — proposed for exclusion (`proposed_exclude`, `f66r.51, f66r.54, f85r1.3, f85r1.24`)

## Task and scope
- **Scope:** 4 reversible (`200/200 EXACT RT`, 0 SAT, 0 % leak to `CANON_A` `sh`-intact) compact `K=4` smoothly bifolio-drifting encoders over authentic 15th-century Latin (`Egerton 747 + Trotula + De Balneis`, sections/bifolios paired with Currier B), all with the empirical per-core `P ↔ E | M` coupling from B (`H(E)=3.57–4.16b`, `inMI=3563–4095`, `I(P;E|M)=120–396mb`) and the seam `E_{t-1}→P_t`. The conclusion holds strictly for these 4 models (not as a general statement about the literal `f57v`).
- **Reference Currier B (`ZL / IT`):** `h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, inMI=3510/3521, R3=+6.72/+7.14pp, XFol=+3.7/+3.1, PB=1.15–1.17x, IB=1.07x, EP=249/17(15.0x) & 234/16(14.5x), coreMI1=+109/+102mb, coreMI2=+26/+23mb, K3=1.39/1.42, STEP4=0/15 & 0/13`; `LAG>=3 V4=1.200/1.238x > V0=1.003/0.991x (p=0/30)`; `S1..S6 (V4)`: `2.05/1.78→1.49/1.46→1.27/1.28→1.26/1.21→1.00→0.76/0.78x`.
- **Reference stress tests on Currier B (`ZL / IT`):**
  - **Test A (`PPMI-SVD` rank-16 top-200 vs 5× `CHAIN_WORDS`):** **null excess of homophonic clustering** (`top1=0.745/0.741` vs `CHAIN 0.741/0.738`, **`d=+0.003/+0.003`**, `p90 d=+0.005/-0.011`, **`diffM d=-0.001/-0.004`**, **`diffPE d=-0.006/-0.011`**).
  - **Test B (blind `ODD→EVEN` bigram CE):** `OOV=18.2/18.7%`, the seam helps (`dH(seam)=+83.7/+63.4mb`), but **both the word and the core bigram are NEGATIVE on unseen leaves**: **`dH(bg-uni)=-59.3/-73.5mb`**, **`dH(bg-seam)=-143.0/-137.0mb`**, **`core_dH=-64.4/-65.2mb`**.

## Results of the 4 models in the middle of the W5 bracket (all `200/200` RT, smooth ladder `S1..S6`)
1. **`COMPACT_SYL_K4_BIFDRIFT`** (`296` cores, `3 333` types, `2.91` tok/word): hits `TTR=0.530, H=10.18, XFol=+2.3, PB=1.12/1.15x` and `S1..S6` (`1.58→1.55→1.53→1.33→1.00→0.63x`), but fails on **`Hap=42.0%, R3=+20.45pp, IB=1.01x, coreMI1/2=+256/+82mb, K3=2.16, STEP4=19/125`**, the reversed **`LAG>=3 V4<V0 (d=-0.049x, p=26/30)`**, **Test A `d_top1=+0.159, d_diffM=+0.147` (`diffM_hom@1=84.8%/@3=93.1%` vs `1.3%` chance = 65×!)** and **Test B `dH(bg-uni)=+282.7mb, core_dH=+176.0mb`**.
2. **`COMPACT_2CONS_K4_BIFDRIFT`** (`2 556` cores, `10 026` types, `1.96` tok/word): hits `Hap=64.5%, XFol=+4.6, PB=1.12/1.15x, R3=+8.75pp, coreMI1/2=+79/+19mb` and `S2..S6` (`1.51→1.39→1.22→1.00→0.69x`), but fails on **`TTR=0.806, H=12.44, h2=2.46b, IB=0.99x, K3=2.06, STEP4=3/23`**, the flat **`LAG>=3 V4=0.999x (z=0.0)`**, **Test A `d_top1=+0.128, d_diffM=+0.121` (`diffM_hom@1=50.4%/@3=67.5%` vs `1.2%` = 42×!)** and **Test B `OOV=40.0%, dH(bg-uni)=+110.4mb, core_dH=+32.8mb`**.
3. **`COMPACT_MORPHEME_K4_BIFDRIFT`** (`1 352` cores, `4 748` types ≈ B `4 771`, `2.28` tok/word): hits `XFol=+3.6, PB=1.12/1.16x, OOV=17.0%, I(P;E|M)=168.5mb` and `S2..S6` (`1.60→1.39→1.18→1.00→0.60x`), but fails on **`Hap=50.2%, TTR=0.579, h2=2.32b, R3=+17.20pp, IB=1.01x, coreMI1/2=+446/+131mb, K3=3.02, STEP4=30/139`**, **Test A `d_top1=+0.150, d_diffM=+0.141` (`diffM_hom@1=64.9%/@3=77.7%` vs `1.3%` = 50×!)** and **Test B `dH(bg-uni)=+144.1mb, core_dH=+311.2mb`**.
4. **`FREQ_WEIGHTED_K4_BIFDRIFT_PEM`** (top-250 `K=4`, 250–999 `K=2`, rare `K=1`; `9 802` cores, `9 357` types): hits `Hap=65.9%, inMI=3563, R3=+6.17pp, coreMI2=+28.1mb, STEP4=0/20` and `S1..S6` (`2.76→2.09→1.55→1.14→1.00→0.44x`), but fails on **`TTR=0.708, H=11.89, h2=2.43b, XFol=+17.6, PB=1.47/1.41x, IB=1.37x, K3=5.84`**, the reversed **`LAG>=3 V4<V0 (d=-0.016x)`**, **Test A `d_top1=+0.085, d_diffM=+0.077` (`diffM_hom@1=54.8%/@3=65.1%` vs `1.9%` = 29×!)** and **Test B `OOV=38.8%, dH(bg-uni)=+7.5mb, core_dH=+183.0mb`**.

## Conclusion and the condition forced forward
- **Two new cryptanalytic walls close the whole class of context-independent (even smoothly bifolio-drifting) `K=4` homophonic Latin encoders:** (1) `PPMI-SVD` reveals the `K=4` homophones from the left/right context in `50–85 %` of cases (`d_diffM = +0.077..+0.147`, whereas Currier B has `-0.001/-0.004`); (2) the blind `ODD→EVEN` bigram of the core `M` is negative in B (`-64/-65 mb`), whereas all 4 Latin models leak `+33..+311 mb`.
- **The sharpest next direction:** if real 15th-century Latin is to lie under B, the choice of homophone/core **must not** be just a slow bifolio drift — it must be either **state-bound to the surface of the past word** (`q_t = f(E_{t-1}, ...)`, breaking both the contextual agreement of homophones and the direct bigrams), or it must be a **compositional/multi-coordinate system** (not plain 1→4 homophones of syllables/stems).
