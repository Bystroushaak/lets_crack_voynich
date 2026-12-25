# M61: Strict Within-Line (`line_id` FE) Audit of the Gallows-Only Clock

```toml
datum = "2026-12-24"
jmeno = "lab_m61_gallows_clock_within_line_audit"
rodina = "astrolab_lab"
co = "A strict within-line (line_id fixed-effects) audit of M60's gallows-only clock for t/(k+t), has_ee and end_edy on Currier B and A, with the 100 % reversible M61GallowsClockWheel (2,333 lines each) and a 300x within-line permutation."
otazka = "Did M60's 9-sigma gallows-only clock reflect a genuine within-line ratchet ticking on prior gallows, or a between-line total_gal composition confound?"
mira = "b_G and b_O (z) for t/(k+t), has_ee and end_edy under LINE_FE on w1..w_{-2} and on the pure interior w2..w_{-3}, ZL / IT, plus the fixed total_gal = 5 curve."
nula = "Strict 300x within-line permutation (pG, pDiff)."
kontrola = "Calibration wheel M61GallowsClockWheel, 100 % RT on 2,333 lines each: PLANT_PURE_GAL recovered under LINE_FE (t b_G +4.80, z +10.7), and the confound plant PLANT_LINE_COMP gives LINE_FE b_G -0.04 (z -0.1), i.e. 0.0; passed."
skript = "data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/machine.py"
verdikt = "holds"
vysledek = "Under LINE_FE t/(k+t) b_G +2.80 / +2.73 (z +7.2) and has_ee b_G -2.81 / -2.72 (z -8.1) on ZL / IT, pG = 0/300, has_ee and end_edy pDiff = 0 / 0; the author calls it CONFIRMED, not a between-line total_gal confound."
fakta = ["I680"]
skripty = ["data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/machine.py"]
soubory = ["data/results/2026-12-24_lab_m61_gallows_clock_within_line_audit/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m61_gallows_clock_within_line_audit, lab code M61), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Question
Did M60's 9-sigma gallows-only clock (`t/(k+t)` `b_gal=+3.23 pp, z=+8.87`; `has_ee` `b_gal=-2.00 pp, z=-6.23`, demeaned within `(folio, L)`) reflect a genuine **within-line** ratchet ticking on prior gallows, or a between-line `total_gal` composition confound?

## Calibration (`M61GallowsClockWheel`, 100% RT on 2,333 lines each)
| Dataset (`margin=1: w1..w_{-2}`) | M60 `(f,L)` `t`: `bG / bO` | `LINE_FE` `t`: `bG (z) / bO (z)` | `LINE_FE` `ee`: `bG (z) / bO (z)` |
|---|---|---|---|
| `PLANT_PURE_GAL` | `+4.83 / +0.12` | **`+4.80 (+10.7)`** `/ +0.23 (+0.4)` | **`-5.42 (-12.6)`** `/ -0.01 (-0.0)` |
| `PLANT_WORD_POS` | `+1.85 / +2.35` | `+1.59 (+3.5) / +2.45 (+3.9)` | `-2.83 (-6.4) / -1.75 (-2.8)` |
| `PLANT_LINE_COMP` (confound) | `+2.38 / -2.88` | **`-0.04 (-0.1) / +0.15 (+0.2)`** | **`-0.03 (-0.1) / -0.87 (-1.6)`** |
| **`CURRIER_B_ZL`** | `+3.16 / +0.60` | **`+2.80 (+7.2)`** `/ +0.67 (+1.1)` | **`-2.81 (-8.1)`** `/ +1.21 (+2.3)` |
| **`CURRIER_B_IT`** | `+3.26 / +0.53` | **`+2.73 (+7.1)`** `/ +0.99 (+1.6)` | **`-2.72 (-8.0)`** `/ +1.35 (+2.5)` |
| `CURRIER_A_ZL / IT` | `+2.35 / +1.44` | `+1.49/+1.26 (1.6/1.4) / +2.10/+2.52` | `-1.15/-1.12 (-1.9/-1.8) / +0.86/+1.14` |

## Strict 300× Within-Line Permutation (`w1..w_{-2}` | Pure Interior `w2..w_{-3}`, ZL / IT)
- **`t/(k+t)`**: `w1..w-2`: `bG = +2.80 / +2.73`, `bO = +0.67 / +0.99` (`pG = 0/300`, `pDiff = 4 / 19`); `w2..w-3`: `bG = +2.59 / +2.42`, `bO = +0.68 / +0.75` (`pG = 0/300`, `pDiff = 34 / 59`).
- **`has_ee`**: `w1..w-2`: `bG = -2.81 / -2.72`, `bO = +1.21 / +1.35` (`pG = 0/300`, **`pDiff = 0 / 0`**); `w2..w-3`: `bG = -2.61 / -2.60`, `bO = +1.50 / +1.82` (`pG = 0/300`, **`pDiff = 0 / 0`**). Independently replicates `fable_astrolab` (`drift_clock`, `#81`).
- **`end_edy` (NEW!)**: `w1..w-2`: `bG = -1.39 / -1.24`, `bO = +2.17 / +2.01` (`pDiff = 0 / 0`); `w2..w-3`: `bG = -2.03 / -1.74`, `bO = +2.80 / +2.67` (`pG = 0/300`, **`pDiff = 0 / 0`**).
- **`is_qo`**: weak/null (`pDiff = 92–152/300`).
- **Fixed `total_gal = 5` curve (`g = 0..4`, incl. edges, ZL / IT):** `t%` dips from left edge `g0` (`33.7/33.3%`) to `g1` (`29.5/29.2%`) → `g2` (`26.0/26.4%`) then surges at `g3` (`32.4/32.9%`) → `g4` (`42.1/40.5%`); `ee%` drops `33.2/33.1% → 22.6/22.8% → ... → 19.3/18.9%`.

## Verdict & Next Forced Constraint
1. **CONFIRMED (`0/300` ZL+IT):** The within-line gallows clock is NOT a between-line `total_gal` confound (`PLANT_LINE_COMP = 0.0`). Both **`t/(k+t)` (`z = +7.2`)** and **`has_ee` (`z = -8.1`)** plus **`end_edy` (`pDiff = 0/300`)** survive strict `line_id` FE even on pure interior `w2..w_{-3}` (and are absent/word-driven in Currier A).
2. **Next (M62):** Test whether the 0-plaintext closure `M59FullCodexPMEWheel` misses this signal (making it the 19th hard fingerprint), and test whether `bG < 0, bO > 0` (`has_ee`, `end_edy`) and `bG > 0` (`t/(k+t)`) come from a **cumulative gallows counter** vs **1-step local seam / gap-since-previous-gallows** (`prev_is_gal`, `prev_E/P`, `dist_right`).
