# Distance anatomy of `core-demasking-raises-paraburst` & fusion of 15th-century Latin `P(func)+M(stem)+E(infl)`

```toml
date = "2027-01-01"
name = "lab_core_lag_and_latin_fusion"
family = "astrolab_lab"
what = "A distance (lag), section, hand and core anatomy of core-demasking-raises-paraburst in real Currier B (ZL and IT, 60x within-folio null), and three reversible fusion encoders plus two lossy upper-bound contractions of 15th-century Latin P(func)+M(stem)+E(infl) (FUSE_PREP_STEM_END, FUSE_SEAM_GATED, FUSE_ABBREV_REV, LOSSY_ABBREV_BOUND, LOSSY_ABBREV_TIGHT), cells core-demasking-raises-paraburst and latin-func-stem-infl-fusion-and-contraction-wheel."
question = "Is the demasking ParaBurst signal of B a local echo of the hand or does it grow deep into the paragraph, and can a Latin func+stem+infl fusion or a lossy stem contraction reproduce the 9 walls of Currier B and the V4 > V0 jump at lag>=2/3?"
measure = "LAG1, LAG>=2, LAG>=3 V0_EXACT vs V4/V5 (d, z, p out of 60), the 4-way split EXACT / DIFF_P / DIFF_E / DIFF_PE on BODY_ONLY, stratification by section and hand and ODD/EVEN, core diversity and XFolComp; for the Latin models the 9-wall card h2, TTR, Hap, H, R3, XFol, PB_ex, PB_bd, IB and the V0-to-V4 lag profile (dPB, p out of 30)."
null = "60x paired within-folio null on real Currier B (ZL / IT); Currier B 9-wall reference (h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, R3=+6.6pp, XFol=+4.7/+2.7, PB_ex=1.16x, PB_bd=1.20x, IB=1.11/1.08x)."
control = "Calibration on authentic 15th-century Latin (Egerton 747, Trotula, De Balneis; 0 % leak to morph_pme_split): all 3 reversible encoders passed 200/200 EXACT RT (FUSE_PREP_STEM_END, FUSE_SEAM_GATED with the E->P/P->E seam 612/5 = 113.4x, FUSE_ABBREV_REV with 2.38 stems/core disambiguated in E); the 2 lossy LOSSY_UPPER_BOUND contractions are non-RT with reversible P/E."
script = "data/results/2027-01-01_lab_core_lag_and_latin_fusion/machine.py"
verdict = "no"
result = "In real Currier B the core-demasking signal is not a local echo: it grows into the paragraph (ZL ALL LAG>=3 V0=1.006x (z=+0.1) -> V4=1.228x (d=+0.223x, p=1/60); BODY_ONLY LAG>=3 ZL V4=1.292x (d=+0.288x, p=0/60), IT V4=1.368x (d=+0.393x, p=0/60); 4-way split EXACT 1.04/1.14x < DIFF_P 1.30/1.36x < DIFF_E 1.36/1.46x < DIFF_PE 1.52/1.49x), and the open cell core-demasking-raises-paraburst was updated with this deep lag>=2/3 imprint. All Latin fusion models fail: FUSE_PREP_STEM_END and FUSE_SEAM_GATED fail 7/9 walls, FUSE_ABBREV_REV 8/9 (R3=+19.87pp, PB=1.61/1.64x), the lossy LOSSY_ABBREV_BOUND and LOSSY_ABBREV_TIGHT cannot drop R3=+18.76pp / +19.42pp, and in 5/5 Latin models V4 falls below V0 (dPB=-0.03..-0.13x, p=27-30/30) - the opposite of B; the cell latin-func-stem-infl-fusion-and-contraction-wheel is proposed for exclusion."
facts = []
scripts = ["data/results/2027-01-01_lab_core_lag_and_latin_fusion/machine.py"]
files = ["data/results/2027-01-01_lab_core_lag_and_latin_fusion/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_core_lag_and_latin_fusion), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `core-demasking-raises-paraburst` (updated, `open`, deep `lag>=2/3` imprint) + `latin-func-stem-infl-fusion-and-contraction-wheel` (added, `proposed_exclude`) — `f66r.51, f66r.54, f85r1.3, f85r1.24`

## Part 1: Distance (`lag`), sections, hands & cores of `core-demasking-raises-paraburst` (`ZL` & `IT`, 60× within-folio null)
- **It is not a local echo of the hand — the signal grows into the depth of the paragraph (`lag>=2`, `lag>=3`), while `V0_EXACT` vanishes to zero there:**
  - `ZL ALL`: `LAG1` `V0=1.306x > V4=1.151x (d=-0.155x, p=58/60)`, but **`LAG>=2`** `V0=1.045x (z=+1.5) → V4=1.205x (d=+0.160x, p=3/60) / V5=1.232x (p=1/60)` and **`LAG>=3`** `V0=1.006x (z=+0.1) → V4=1.228x (d=+0.223x, p=1/60) / V5=1.243x (p=1/60)`.
  - `IT ALL`: `LAG1` `V0=1.309x > V4=1.226x`, but **`LAG>=2`** `V0=1.045x → V4=1.188x (p=4/60) / V5=1.214x (p=2/60)` and **`LAG>=3`** `V0=0.993x (z=-0.2) → V4=1.219x (p=2/60) / V5=1.229x (p=1/60)`.
  - **`BODY_ONLY pl[1:]` (without `FIRST(0)`):** even sharper! On **`LAG>=3`**: `ZL` `V0=1.004x → V4=1.292x (d=+0.288x, p=0/60) / V5=1.316x (p=0/60)` and `IT` `V0=0.975x → V4=1.368x (d=+0.393x, p=0/60) / V5=1.386x (p=0/60)`. 4-way split on `LAG>=3 BODY_ONLY`: **`EXACT 1.04/1.14x < DIFF_P 1.30/1.36x < DIFF_E 1.36/1.46x < DIFF_PE 1.52/1.49x`**.
- **Stratification (`LAG>=2`):** replicates in both long-paragraph sections (**`STARS`:** `ZL V4 1.32x p=0/60`, `IT 1.31x p=1/60`; **`BALNEO`:** `ZL V5 1.27x p=1/60`, `IT V4 1.20x / V5 1.30x p=1/60`), in both main hands (**`H2`:** `ZL V5 1.22x p=1/60`, `IT V4 1.14x / V5 1.18x p=3/60`; **`H3`:** `ZL V4 1.33x / V5 1.27x p=3/60`, `IT 1.26x p=6-7/60`), and across the blind split (**`ODD`:** `ZL V4 1.19x p=0/60, IT 1.18x p=4/60`; **`EVEN`:** `ZL V4 1.23x z=+2.2 p=9/60, IT 1.29x z=+2.7 p=4/60`). The short-paragraph `HERBAL_B` (24–25 pairs), `PHARMA_COSMO` (19–24 pairs) and `H5` (7–11 pairs) are flat/below the power threshold.
- **Core diversity & `XFolComp` (20× 2-opt):** `LAG>=2` pulls `75/80` different rare cores (`66/68` in `BODY_ONLY`, `74–75 %` different surface forms, `34/41` collapsed subroots — e.g. `ted, keo, kech, ol, hkch, chtch, hek, hed, ksh, lch, keod`); across different folios `V4 XFolComp` is only mild (`ZL +2.73, IT +1.41`, `V5 +3.35/+2.58`).

## Part 2: 15th-century Latin fusion `P(func)+M(stem)+E(infl)` & medieval contraction (no SAT, scope = encoders over `P8×M×FINE_ENDS`, not general `f57v`)
- **Calibration on authentic 15th-century Latin (`Egerton 747`, `Trotula`, `De Balneis`, 0 % leak to `morph_pme_split`):** all 3 reversible encoders passed **`200/200 EXACT RT`** (`FUSE_PREP_STEM_END`, `FUSE_SEAM_GATED` with the seam `E→P/P→E = 612/5 = 113.4×`, `FUSE_ABBREV_REV` with `2.38` stems/core disambiguated in `E`). Added 2 explicit **`LOSSY_UPPER_BOUND` (non-RT)** contractions with reversible `P`/`E`: `LOSSY_ABBREV_BOUND` (`init+2cons`, `4.41` stems/core) and `LOSSY_ABBREV_TIGHT` (`tight2`, `21.2` stems/core).
- **9 walls of Currier B (`ZL/IT`: `h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, R3=+6.6pp, XFol=+4.7/+2.7, PB_ex=1.16x, PB_bd=1.20x, IB=1.11/1.08x`):**
  - `FUSE_PREP_STEM_END`: `h2=2.29b, TTR=0.693, Hap=63.5%, H=11.62, R3=+18.17pp, XFol=+15.4, PB=1.67/1.70x, IB=1.37x` (fails 7/9).
  - `FUSE_SEAM_GATED`: `h2=2.24b, TTR=0.763, Hap=66.2%, H=12.13, R3=+15.79pp, XFol=+16.6, PB=1.60/1.69x, IB=1.34x` (fails 7/9).
  - `FUSE_ABBREV_REV`: `h2=2.19b, TTR=0.644, Hap=61.2%, H=11.26, R3=+19.87pp, XFol=+13.2, PB=1.61/1.64x, IB=1.26x` (fails 8/9).
  - `LOSSY_ABBREV_BOUND` (`LOSSY_UPPER_BOUND`): `TTR=0.653, Hap=53.1%, R3=+18.76pp, XFol=+9.5, PB=1.63/1.64x, IB=1.30x`.
  - `LOSSY_ABBREV_TIGHT` (`LOSSY_UPPER_BOUND`): not even a 21× unreadable stem collision brings down `R3=+19.42pp, PB=1.46/1.47x, XFol=+6.0`, and it destroys `Hap=43.9%`.
- **Opposite `V0→V4` and lag profile compared to Currier B:** in 5/5 Latin models **`V4` falls below `V0`** (`dPB=-0.03..-0.13x`, `p=27–30/30`; only `FUSE_SEAM_GATED` gives `+0.021x`, purely from `L0`), `PB` peaks at `LAG1` (`2.15–2.62x`, `V4 < V0` by `-0.22..-0.40x`) and at **`LAG>=2`** `V4` falls below `V0` in **5/5 models (`d=-0.07..-0.11x, p=29–30/30`)**, at `LAG>=3` `DIFF_PE = 0.93–0.99x` (below zero; note: the shorter `Egerton 747` recipes dampen `lag>=3`, but the opposite direction `V4 < V0` already holds on `ALL` and `LAG1`!).

## Conclusion and the next step
- **Fails (`proposed_exclude`):** the whole class of `P(func)+M(stem)+E(infl)` Latin fusions and lossy 2–3-consonant stem contractions — it explains neither the 9 walls nor the opposite deep-paragraph jump `V4 > V0` at `lag>=2/3`.
- **The sharp question remains:** what physical/encoding mechanism can, in `Balneo` and `Stars`, hold a rare compound core `M` across `>= 3` lines of the same paragraph with differing `P` and `E` (`DIFF_PE = 1.49–1.52x`), while the exact match `V0` drops to `1.00x` and `XFolComp` stays only `+1.4..+2.7σ`?
