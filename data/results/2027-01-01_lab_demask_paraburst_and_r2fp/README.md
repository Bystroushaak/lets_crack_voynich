# Morphological demasking of ParaBurst & forensic audit of `r2-f-vs-p-splits-w0-sector`

```toml
date = "2027-01-01"
name = "lab_demask_paraburst_and_r2fp"
family = "astrolab_lab"
what = "Five reversible stateful P|M|E word/syllable encoders over 15th-century Latin (P_SEAM_PARITY, PE_SEAM_PARITY, MORPHEME_PME_REV, STEM_SPLIT_REV, SYL_STREAM_PME_REV) with a 6-level demasking of ParaBurst in real Currier B, and a forensic audit with the reversible half-wheel model R2HalfWheelMachine of the cell r2-f-vs-p-splits-w0-sector."
question = "Can a reversible stateful P/E Latin encoder bring ParaBurst down to B while keeping its vocabulary, does stripping P and E in B really raise ParaBurst, and is the R2 f-versus-p split of the w0 sector a genuine half-wheel switch?"
measure = "Forward wall on the 9 walls of Currier B (h2, TTR, Hap, H, R3, PB_ex, PB_bd, IB), ParaBurst dPB over V0_EXACT -> V5_STRIP_PE_RARE with p_hi out of 60, BODY_ONLY, DIFF_P / DIFF_E / DIFF_PE vs EXACT, XFol; for R2 the S2/S0 shares of f and p rows under WFOL_POS (p out of 500), idx splits, balneo/non-balneo and ODD/EVEN."
null = "60x paired within-folio paragraph permutation for the demasking; WFOL_POS null (500x) for R2, with PLANT_R2_HALF, PLANT_SEAM_IDX1_ONLY and PLANT_LINEPOS_ONLY plants."
control = "All 5 encoders 200/200 RT on authentic 15th-century Latin, no SAT; R2HalfWheelMachine with the literal R2[0:34]=f vs R2[34:68]=p is 200/200 RT; PLANT_R2_HALF passes under WFOL_POS (500x) on ALL, idx>=2, idx>=3, ODD, EVEN (p=0/500, S2(f)=59-65% vs S2(p)=0%); PLANT_SEAM_IDX1_ONLY passes only on idx=1 (p=0, idx>=2 p=115); PLANT_LINEPOS_ONLY is flat (p=254-302)."
script = "data/results/2027-01-01_lab_demask_paraburst_and_r2fp/machine.py"
verdict = "no"
result = "No reversible stateful P/E word encoder brings ParaBurst down to 1.20x while keeping TTR1k ~0.49 and Hap ~68% (P_SEAM_PARITY TTR=0.682, PB_ex=1.58x; PE_SEAM_PARITY TTR=0.823, Hap=75.9%); only SYL_STREAM_PME_REV reaches PB 1.25/1.20x but explodes R3=+33.9pp, TTR=0.745, Hapax=39.6%. In real Currier B, stripping both P and E raises ParaBurst in ZL from 1.144x to 1.280x / 1.282x (dPB=+0.135/+0.138x, p_hi=0/60) and in IT from 1.163x to 1.296x / 1.314x (dPB=+0.133/+0.151x, p_hi=1-2/60), the open cell core-demasking-raises-paraburst, still below the word-Latin plants (1.53-1.87x). The R2 half-wheel cell fails: it is not the w0->w1 seam or line length (p->S0 half was a pure (folio, pos_b) confound, p vs none ZL 11.9% vs 21.2%, p_lo=123/500), and it fails outside Balneo (ZL p=29/500, IT p=101/500) and on SPLIT=ODD (p=106/254)."
facts = []
scripts = ["data/results/2027-01-01_lab_demask_paraburst_and_r2fp/machine.py"]
files = ["data/results/2027-01-01_lab_demask_paraburst_and_r2fp/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2027-01-01_demask_paraburst_and_r2fp), author neon_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `wheel_vm.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `state-varied-pme-word-or-syllable-latin-encoder` (proposed for exclusion) + `core-demasking-raises-paraburst` (added, `open`) + `r2-f-vs-p-splits-w0-sector` (proposed for exclusion) — `f66r.51, f66r.67, f85r1.3, f85r1.8`

## Part 1: Stateful `P|M|E` encoders (15th-century Latin) and the 6-level demasking of `ParaBurst`
- **Reversibility (`200/200` RT on authentic 15th-century Latin, no SAT):** all 5 encoders (`P_SEAM_PARITY`, `PE_SEAM_PARITY`, `MORPHEME_PME_REV`, `STEM_SPLIT_REV`, `SYL_STREAM_PME_REV`) passed `200/200` RT.
- **Forward wall (9 walls of Currier B — `ZL/IT`: `h2=2.00b, TTR=0.493/0.502, Hap=67.9/67.1%, H=9.79/9.85, R3=+7.1/+6.9pp, PB_ex=1.14/1.16x, PB_bd=1.20/1.19x, IB=1.11/1.09x`):**
  - No reversible stateful `P`/`E` word encoder brings `ParaBurst` down to `1.20x` while keeping `TTR1k ~0.49, Hap ~68%`: `P_SEAM_PARITY` (`TTR=0.682, PB_ex=1.58x, PB_bd=1.52x`), `MORPHEME_PME_REV` (`TTR=0.669, PB=1.48/1.50x`), `STEM_SPLIT_REV` (`TTR=0.411, R3=+23.2pp, PB=1.52/1.60x`), `PE_SEAM_PARITY` (`TTR=0.823, H=12.45, Hap=75.9%, PB_ex=1.37x, PB_bd=1.48x`).
  - Only `SYL_STREAM_PME_REV` brings `PB` down to `1.25/1.20x`, but it explodes in `R3=+33.9pp` (5× above B), `TTR=0.745` and collapses in `Hapax=39.6%`.
- **Backward demasking (`V0_EXACT → V5_STRIP_PE_RARE`, 60× paired within-folio permutation of paragraphs):**
  - **Real morphological masking in Currier B (`core-demasking-raises-paraburst`):** deferring *both* slots `P` and `E` (after unpacking `bench_state`) raises `ParaBurst` in `ZL` from `1.144x` to **`1.280x / 1.282x` (`dPB=+0.135/+0.138x, p_hi=0/60`)** and in `IT` from `1.163x` to **`1.296x / 1.314x` (`dPB=+0.133/+0.151x, p_hi=1–2/60`)**; `SEAM_ONLY` (`dPB=-0.01..-0.07x`) and `H1_1TO1` (`-0.08/+0.02x`) do not jump. It survives in pure paragraph bodies without `FIRST(0)` (`BODY_ONLY pl[1:]`: `ZL 1.287x, IT 1.302x`) and is driven by *different* `P`/`E` over rare compound cores (`ted, keo, kech, hkch, ol, hek, checkh`): `DIFF_P 1.32–1.41x`, `DIFF_E 1.33x`, `DIFF_PE 1.31–1.32x` vs `EXACT 1.18–1.19x`. (`CLEAN_f66r_f85r1` has only 5–16 pairs, below the power threshold.)
  - **The ceiling is still below word Latin:** even after fully stripping both `P` and `E`, B lies at `1.28–1.31x` (`IT XFol +0.5..+1.8`), far below all word/stem Latin plants (`1.53–1.87x`, `XFol +8.7..+14.9`).

## Part 2: Forensic audit & reversible `R2` half-wheel model for `r2-f-vs-p-splits-w0-sector`
- **Calibration (`R2HalfWheelMachine`, literal `R2[0:34]=f` vs `R2[34:68]=p`, `200/200` RT):** `PLANT_R2_HALF` passes under `WFOL_POS` (500×) on `ALL, idx>=2, idx>=3, ODD, EVEN` (`p=0/500`, `S2(f)=59–65% vs S2(p)=0%`); `PLANT_SEAM_IDX1_ONLY` passes only on `idx=1` (`p=0`, `idx>=2 p=115`); `PLANT_LINEPOS_ONLY` is flat (`p=254–302`).
- **Currier B (`ZL` & `IT`, `pl[1:]` and `pl[1:-1]`):**
  - **It is neither the `w0→w1` seam nor line length:** on `idx==1` lie only `Nf=3–4, Np=7` (`IT 0% vs 0%`), `len(f)=9.4–9.5 < len(p)=10.3`; >93 % of occurrences sit deep at `idx>=2..3` (`pl[1:-1] idx>=2`: `ZL 48.0% vs 11.7% p=2/500`, `IT 40.7% vs 13.1% p=14/500`).
  - **The `p→S0` half was a pure `(folio, pos_b)` confound:** the 3-way split of `idx>=2` under `WFOL_POS` shows **`p vs none` fully at zero** (`ZL 11.9% vs 21.2%, d=-9.3pp vs null -6.2pp, p_lo=123/500`; `IT 11.9% vs 21.6%, p_lo=94/500`), and `f vs none` alone does not pass on `IT` (`p_hi=29/500`).
  - **Unbalanced concentration in Balneo & failure outside Balneo / ODD:** `NON-BALNEO` (`Nf=22–24, Np=51`) fails on `ZL (p=29/500)` and `IT (p=101/500)`; `SPLIT=ODD` fails (`p=106/254`), because 5/6 of the `BALNEO` `f`-rows lie on verso leaves (`f77v..f84v`, `83.3% S2`, `p=4–11/500`). Unlike the `R2` half-wheel, `f` has `25–32%` on `S0` and `p` has `12–14%` on `S2`; `0/4` rest-of-line channels (`qo/o, -ol, k/t, sh/ch`) fail in both `ZL` and `IT`.

## Conclusion and the next step
- Proposed for exclusion: stateful `P|M|E` word/syllable Latin encoders and the universal `R2` half-wheel switch `r2-f-vs-p-splits-w0-sector`.
- The surviving positive trace to verify further: `core-demasking-raises-paraburst` — test whether the raising of `ParaBurst` at `V4_CORE_ONLY` comes from subword/compression stems or from local thematic cores across sections and hands.
