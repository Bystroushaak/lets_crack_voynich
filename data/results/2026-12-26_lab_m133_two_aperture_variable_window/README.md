# M133 (Task 43) — Two independent rotating apertures (`θ₁, θ₂`) as a variable slice of the wheel (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m133_two_aperture_variable_window"
rodina = "astrolab_lab"
co = "Three 100 % RT machines with two independent edges `(θ₁, θ₂)` on a 68-/17-element wheel (inspired by the geometry of `f57v`), tested against the 8 hard walls of Currier B and a calibrated blind breaker."
otazka = "Does a 100 % reversible cipher machine with two independent edges `(θ₁, θ₂)` on a 68-/17-element wheel (inspired by the geometry of `f57v`: quarter widths `97.7°, 88.95°, 84.65°, 88.7°`) pass all 8 hard walls of Currier B and a calibrated blind breaker under `probes.score()`?"
mira = "8 walls of B (`ZL+IT`: `E→P/P→E`, `inMI`, `Hapax`, `TTR1k`, `AA/ABA`, `AdjR`, `K3`, `STEP4`, `SortR`) and a calibrated blind differential SA breaker (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`, `probes.score()`, MDL `68.7` b)."
nula = "`probes.score()` with `alpha=0` as the null of the breaker."
kontrola = "Three 100 % RT machines over 15th-century Latin (`assert dec == enc_pt`); `PLANT_B1_DIFF` (100 % RT) is BROKEN by the breaker (`train_gain = +0.6669 b`, `EVEN 5.660 (-0.431 b/w)`)."
skript = "data/results/2026-12-26_lab_m133_two_aperture_variable_window/machine.py"
verdikt = "no"
vysledek = "The two independent rotating apertures (`A1`, `A2`, `B1`) as a variable slice of the wheel or a 2-state differential machine fail on 7/8, 8/8 and 6/8 of the local walls of B, and in the calibrated blind breaker Currier B is a clean null (`train_gain = -0.4940 / -0.5328 b`, `EVEN 11.241 / 11.287 (+0.000)`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m133_two_aperture_variable_window/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m133_two_aperture_variable_window), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Question:** Does a 100 % reversible cipher machine with two independent edges `(θ₁, θ₂)` on a 68-/17-element wheel (inspired by the geometry of `f57v`: quarter widths `97.7°, 88.95°, 84.65°, 88.7°`) pass all 8 hard walls of Currier B and a calibrated blind breaker under `probes.score()`?

**Method:** Three 100 % RT machines over 15th-century Latin (`assert dec == enc_pt`):
- `A1_VAR_SLICE_STEP`: a 68-element prefix-free ring, left step `Δa = x//4`, window width `L = 1+(x%4)` (`1–4` pieces), then `a ← b`.
- `A2_VAR_SLICE_PME`: a 68-element morphological ring (`P|M|E`), `θ₁` step by the input, `θ₂` right edge → authentic shape of words.
- `B1_DIFF_WINDOW`: a 2-state differential machine (`θ₁` moved by the ending of the previous word `step_out(E)`, `θ₂` by the input `1+x_t`, core from the opening `d=(θ₂−θ₁)%17` + the seam vocabulary of B).
Against the 8 walls of B (`ZL+IT`) + a calibrated blind differential SA breaker (`ODD→EVEN` + 67 clean lines of `f66r/f85r1`, `probes.score()`, MDL `68.7` b).

**Result (Part 1 — 8 walls of B):**
- `CURRIER_B (ZL / IT)`: `E→P/P→E 15.0×/14.5×`, `inMI 276/310`, `Hapax 67.9/67.1%`, `TTR1k 0.494/0.502`, `AA/ABA 0.92/1.02`, `AdjR 1.11/1.15`, `K3 1.38/1.41×`, `STEP4 0/15, 0/13`, `SortR 2.07/1.99`.
- `A1_VAR_SLICE_STEP`: `E→P/P→E 0.3×`, `inMI 0`, `Hapax 5.5%`, `TTR1k 0.171`, `AA=ABA=0`, `AdjR 0.00`, `STEP4 135/409` → **fails on 7/8 walls**.
- `A2_VAR_SLICE_PME`: `E→P/P→E 0.9×`, `Hapax 0.3%`, `TTR1k 0.237`, `AA=ABA=0`, `AdjR 0.24`, `K3 2.02×`, `STEP4 102/303`, `SortR 4.95` → **fails on 8/8 walls**.
- `B1_DIFF_WINDOW`: `Hapax 6.8%`, `TTR1k 0.106`, `AA 4.39 >> ABA 1.39%`, `AdjR 2.16`, `STEP4 13/141`, `SortR 4.60` → **fails on 6/8 walls**.

**Result (Part 2 — calibrated blind breaker, `probes.score()`):**
- `PLANT_B1_DIFF` (100 % RT): `train_gain = +0.6669 b`, `EVEN 5.660 (-0.431 b/w)`, `67 l. 5.667 (-0.432 b/w)` → **BROKEN**.
- `CURRIER_B_ZL / IT`: `train_gain = -0.4940 / -0.5328 b` (`alpha=0`), `EVEN 11.241 / 11.287 (+0.000)`, `67 l. 12.505 / 12.420 (+0.000)` → **CLEAN NULL**.

**Verdict:** **REFUTED.** Two independent rotating apertures (`A1`, `A2`, `B1`) as a variable slice of the wheel or a 2-state differential machine fail on the local walls of B and in the calibrated blind breaker under `probes.score()`.

**Code:** [machine.py](machine.py)
