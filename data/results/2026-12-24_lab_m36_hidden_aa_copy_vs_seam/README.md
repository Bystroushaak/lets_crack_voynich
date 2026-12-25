# M36: Dissection of the 2x hidden `ME_col` matches from M33 - `copy-and-mutate` vs the seam and within-line clustering

```toml
datum = "2026-12-24"
jmeno = "lab_m36_hidden_aa_copy_vs_seam"
rodina = "astrolab_lab"
co = "Dissection of the doubled hidden ME_col matches found in M33 on Currier B, testing whether one-step copy-and-mutate of the neighbouring word (Timm) or a seam artifact explains them."
otazka = "Is the hidden ME_col match from M33 a one-step copy-and-mutate of the neighbouring word, or a seam artifact plus within-line vocabulary clustering?"
mira = "Within-line ME_col match rate by lag against a within-folio shuffle, with lag +1 controlled by folio, E_t and P_{t+1}, with and without literal AA repeats (w1 != w2)."
nula = "Within-group shuffle repeated 150 times, within the folio and within the group fixed by the control."
kontrola = "Calibration on two plants (zero copying, and +2.5 % local copy and mutate) with 150 shuffles passed: copy-and-mutate gives a sharp lag +1 peak that survives the controls, the seam-only plant does not."
skript = "data/results/2026-12-24_lab_m36_hidden_aa_copy_vs_seam/machine.py"
verdikt = "no"
vysledek = "After fixing (folio, E_t, P_{t+1}) the lag +1 excess falls to +0.07 pp (p=29/150 ZL) and +0.10 pp (p=22/150 IT), against +0.97 pp (0/150) for the copy-and-mutate plant; the real signal is a lag +2 peak (+0.95 / +1.01 pp) on flat within-line clustering."
fakta = []
skripty = ["data/results/2026-12-24_lab_m36_hidden_aa_copy_vs_seam/machine.py"]
soubory = ["data/results/2026-12-24_lab_m36_hidden_aa_copy_vs_seam/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m36_hidden_aa_copy_vs_seam, lab code M36), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchors:** `f66r_clean.txt` (`33/33` RT), `f85r1_clean.txt` (`35/35` RT), Currier B ZL (`20,696` transitions) + IT (`20,344`).
- **Machine:** `M36DeltaMutateCodec` (100 % reversible `assert read(write(line)) == line` on `68/68` clean lines).
- **Calibration (150x within-group shuffle):**
  - `PLANT_SEAM_ONLY` (zero copying): `ME_col | (f, P_{t+1}) = −0.39 pp` (`150/150`), `w1!=w2 = −0.80 pp`.
  - `PLANT_COPY_MUTATE` (+2.5 % local copy+mutate): sharp peak at **`lag +1` (`+1.63 pp`, `0/150`)**, drop at `lag +2` (`+0.12`), survives fixing `(f, E_t, P_{t+1})` (`+0.97 pp`, `0/150`) and excluding `AA` (`w1!=w2`: `+0.44 pp`, `0/150`).

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - one-step copy and mutation of the neighbour (`copy-and-mutate` / Timm) does NOT explain the `ME_col` matches from M33:**
   - Three quarters of the excess from M33 (`3.98 % vs 2.37 %`) was cross-page clustering: against the **within-page** null (`3.37 to 3.45 %`), `lag +1` has only `+0.45 / +0.40 pp`.
   - After fixing **`(folio, E_t, P_{t+1})`**, `lag +1` falls to **zero** (`+0.07 pp`, `p=29/150` ZL; `+0.10 pp`, `p=22/150` IT) - against `+0.97 pp` (`0/150`) for `PLANT_COPY_MUTATE`!
   - After excluding literal `AA` (`w1 != w2`), the hidden one-step mutation `ME_col | (folio, P_{t+1})` is **negative** (`−0.13 / −0.12 pp`, `p=133 to 136/150`; the same for `ME_raw`: `−0.60 / −0.59 pp`, `150/150`)!
2. **REAL SHAPE OF THE SIGNAL - peak at `lag +2` (`ABA`) + flat within-line clustering of `ME_col`:**
   - Within-line `ME_col` excess (ZL / IT): `lag +1: +0.45 / +0.40 pp` → **`lag +2: +0.95 / +1.01 pp` (`0/150`, more than 2x `lag +1`!)** → `lag +3: +0.53 / +0.47` → `lag +4: +0.48 / +0.42` → `lag +6: +0.45 / +0.43 pp` (`0/150`), whereas **across the line break (`w_last -> w0`) it falls to zero** (`+0.16 pp`, `p=40 to 42/150`).

## Forced condition going forward
The hidden `ME_col` match from M33 is not neighbour copy+mutate (`lag +1` at fixed `(E_t, P_{t+1})` is zero and without `AA` it is negative). It is a combination of **within-line vocabulary clustering** (it holds a flat `+0.45 pp` up to `lag +6` and breaks at the end of the line!) and a **`lag +2` `ABA` peak (`+1.0 pp`)**.
