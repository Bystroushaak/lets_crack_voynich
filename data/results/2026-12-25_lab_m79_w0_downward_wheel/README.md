# M79 (Wave 3 — Family G1): Directional flow of line starts `y → d → q → bench` in B and A, and a test of its coupling to the line interior (`col >= 2`)

```toml
datum = "2026-12-25"
jmeno = "lab_m79_w0_downward_wheel"
rodina = "astrolab_lab"
co = "A reversible line-step wheel (M79LineStepWheel, 100% RT over 1,510 decoded steps between lines) stepping along RING9 = (y, d, q, ch, sh, t, s, o, l) in three variants (AUTONOMOUS, COUPLED_CLOCK, COUPLED_CORE), used with a confounder audit of the downward w0 flow in Currier B and A and a coupling test of w0 and step direction to the line interior col >= 2."
otazka = "Does the directional flow of line starts y -> d -> q -> bench survive the confounder controls in Currier B and A, and is it coupled to the line interior (col >= 2)?"
mira = "Part 1: T_asym and S_cor with z-scores zT / zS under confounder controls N1_in, N2_top, N3_T+B, N4_End and NO_M (250x stratified permutations). Part 2: z and p of k/t, ee, sh/ch, len, endM, MI_core and Fwd-Bwd on col >= 2 (80x within-folio permutation)."
nula = "The live 0-PT baseline M66_0PT_CODEX (Part 1 and Part 2) and the stratified / within-folio permutations."
kontrola = "Passed as the author writes it: M66_0PT_CODEX falls exactly to zero under N2_top / N3_T+B / N4_End (zT = -0.7..-0.3, zS = +0.4..+0.1); plants PLANT_CPL_CLK (k/t z = +142.7 0/80, Fwd-Bwd +15.3 pp) and PLANT_CPL_CORE (sh/ch z = +129.7 0/80, MI_core +23.13 mbit 0/80) detected, PLANT_AUTON_W0 zero on the interior."
skript = "data/results/2026-12-25_lab_m79_w0_downward_wheel/machine.py"
verdikt = "partly"
vysledek = "Downward w0 flow survives N4_End in Currier B (zT = +6.8 / +6.4, zS = +4.3 / +3.7, 0/250) and in Currier A (zT = +6.5 / +7.2, 0/250), while its coupling to the line interior col >= 2 in B is null in all 6 properties."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_m79_w0_downward_wheel/machine.py"]
soubory = ["data/results/2026-12-25_lab_m79_w0_downward_wheel/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m79_w0_downward_wheel, lab code M79), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** body lines (`r >= 1`) of all 83 folios of Currier B and 114 folios of Currier A (`ZL` + `IT`), following `fable_astrolab #143`. At the same time the Wave 3 families were founded (`BRIEF.md` + `tasks/12..15`).
- **Machine (`M79LineStepWheel`, 100% RT over 1,510 decoded steps between lines):** a reversible line-stepping wheel along `RING9 = (y, d, q, ch, sh, t, s, o, l)` in 3 variants: `AUTONOMOUS` (left margin only), `COUPLED_CLOCK` (the class of `w0` shifts `k→t` on `col >= 2`), `COUPLED_CORE` (the class of `w0` shifts `sh/ch` on `col >= 2`), against the live 0-PT baseline `M66`.
- **Result Part 1 — Confounders of the `w0` directional flow (`250×` stratified permutations):**
  - `M66_0PT_CODEX` under `N2_top / N3_T+B / N4_End` falls exactly to zero (`zT = -0.7..-0.3`, `zS = +0.4..+0.1`).
  - **Currier B (`ZL` / `IT`):** the `w0` directional flow **survives and strengthens** even with simultaneous control of the order from the top, the last line of the paragraph (`N3_T+B: zT=+5.7/+5.5, zS=+4.0/+3.3`) AND the final character of the previous line `w_{-1}` (**`N4_End: zT=+6.8/+6.4, zS=+4.3/+3.7, both 0/250`**; also on the clean subset without `-m`: `NO_M zT=+4.8/+5.1, zS=+3.4/+3.0`). Concrete pairs: `y→d 67:45 / 65:43`, `d→q 80:44 / 81:45`, `q→ch 29:12 / 26:10`, `q→sh 30:13 / 31:13`.
  - **NEW FINDING — Currier A (`ZL` / `IT`):** the same downward directional flow on `w0` **exists at full strength in Currier A too!** Under `N4_End` it gives **`zT = +6.5 / +7.2 (0/250)`** (`NO_M = +6.8 / +7.0`), with the same core `y→d (44:28), d→q (41:24), q→ch (28:13)` and further directional pairs in A (`T_asym = 79.7 / 82.6` already on 968 pairs!).
- **Result Part 2 — Coupling of `w0` and step direction to the line interior `col >= 2` (`80×` within-folio perm):**
  - **Calibration:** `PLANT_CPL_CLK` (`k/t z=+142.7 0/80, Fwd-Bwd +15.3 pp`), `PLANT_CPL_CORE` (`sh/ch z=+129.7 0/80, MI_core +23.13 mbit 0/80`), `PLANT_AUTON_W0` zero everywhere.
  - **Currier B (`ZL` / `IT`):** **NULL COUPLING** in all 6 properties of the interior `col >= 2` — `k/t (+0.3/+0.4)`, `ee (+0.4/0.0)`, `sh/ch (-0.9/-0.7)`, `len (-0.9/-0.6)`, `endM (+0.2/+0.9)`, `MI_core (+1.73/+0.37 mbit, p=11–30/80)`, `Fwd-Bwd kt = -0.2/-0.5 pp`.
- **Forced condition going on:** The downward flow of line starts (`N4_End z = +6.4..+7.2, 0/250`) is a **whole-manuscript (Currier B and A!) left-margin mechanic independent of `-m` and of the end of the paragraph** — and in B it is strictly separated from the in-line clocks `k→t`/`ee` and the cores on `col >= 2` (the 22nd live fingerprint that `M66` cannot do!).
