# M120 (Task 35): Ruler through the centre (`theta` + `theta+180°`) on the literal `f57v` and the asymmetry of the halves `f` (Q1–Q2) vs `p` (Q3–Q4) in clean prose `P*` (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m120_diameter_ruler_and_fp_halves"
rodina = "astrolab_lab"
co = "Two tests: a ruler through the centre of the literal `f57v` (`DiameterWheel`) on clean pages, and a switch of the halves `f` vs `p` in Currier B."
otazka = "Does a ruler through the centre (a piece at `theta` joined with a piece at `theta+180°`) read the clean pages, and does a half-switch `f` vs `p` separate paragraph bodies or the next words?"
mira = "Part 1: `CovGlob%`, `CovStep%`, `H_parse` against pure rotation. Part 2: `L2_diff` of the 5-component profile (`t/(k+t), q-, ee, -edy, -aiin`) after `f` vs `p` (`FIRST_LINE`, `BODY_WIN5`), z and p/300."
nula = "300x pure circular rotation of the rings (part 1); 300x within-folio permutation (part 2)."
kontrola = "`DiameterWheel` 100.0 % RT on `1 000` symbols of Latin; `PLANT_DIAM_100`; `PLANT_FP_SW` (100 % RT): `z = +5.71, 0/300`."
skript = "data/results/2026-12-26_lab_m120_diameter_ruler_and_fp_halves/machine.py"
verdikt = "no"
vysledek = "Both branches FAILED: the ruler through the centre on the literal `f57v` is worse than 300x pure rotation on `f58r/v` and `f66r` (`CovStep p = 288–300/300`, `H_parse 276–291/300`), and the `f` vs `p` half-switch in Currier B separates neither paragraph bodies after `FIRST_LINE` (`p = 97–161/300`) nor the next 5 words in `BODY` (`p = 146–177/300`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m120_diameter_ruler_and_fp_halves/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m120_diameter_ruler_and_fp_halves), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Part 1 (`DiameterWheel`, 100.0 % RT on `1 000` symbols of Latin):** composes a 1–4 sign piece from the side `theta` (`±14°`) with a 1–4 sign piece from the opposite side `theta + 180°` across `R1/R3/R4`, against `300x` pure circular rotation of the rings.
- **Part 2 (`f` vs `p` half switch):** compares the 5-component profile (`t/(k+t), q-, ee, -edy, -aiin`) of the paragraph body after an `f` vs `p` header (`FIRST_LINE`) and of 5 words after `f` vs `p` in the body (`BODY_WIN5`) against a `300x` within-folio permutation (calibration 100 % RT `PLANT_FP_SW`: `z = +5.71, 0/300`).

## 1. Literal `f57v` `DiameterWheel` vs `300x` pure circular rotation

| Corpus (`P*` prose) | `N` | `CovGlob% (ex, p/300)` | `CovStep% (ex, p/300)` | `H_parse (ex, p/300)` |
|---|---:|---:|---:|---:|
| **`PLANT_DIAM_100`** (100 % RT) | `753` | `100.0% (+3.27, 9)` | **`89.2% (+19.45, 0)`** | **`4.410 (-0.744, 0)`** |
| **`f58r+f58v (ZL / IT)`** | `753/732` | `48.1/46.0% (269/258)` | **`27.1/26.0% (-4.48/-3.89, 300/299)`** | `8.826/8.960 (291/289)` |
| **`f66r (ZL / IT)`** | `294/297` | `46.3/47.1% (263/236)` | **`23.1/23.9% (-4.02/-3.81, 288/292)`** | `9.034/8.967 (280/276)` |
| **`f85r1 (ZL)`** | `347` | `45.8% (+1.34, 36)` | `27.1% (-1.98, 259)` | `8.936 (-0.006, 134)` |

## 2. Half switch `f` vs `p` (`300x` within-folio permutation)

| Corpus / Scope | `n_f / n_p` | `L2_diff` | `z` | `p/300` | `d_kt / d_q / d_ee / d_edy / d_ai` |
|---|---:|---:|---:|---:|---|
| **`PLANT_FP_SW \| FIRST_LINE`** | `19 / 72` | **`0.2947`** | **`+5.71`** | **`0`** | `+28.1 / +2.6 / +4.9 / -4.4 / +5.5p` |
| **`CURRIER_B_ZL / IT \| FIRST_LINE`** | `19/72, 16/68` | `0.090 / 0.109` | **`-0.00 / +0.40`** | **`161 / 97`** | `-0.5 / -1.0p` (`k/t` null) |
| **`CURRIER_B_ZL / IT \| BODY_WIN5`** | `32/72, 39/89` | `0.084 / 0.084` | **`-0.01 / -0.39`** | **`146 / 177`** | `-0.5 / -5.7p` (`k/t` null) |

## Verdict
**BOTH BRANCHES FAILED:** (1) the ruler through the centre (`theta + theta+180°`) on the literal `f57v` is **worse than `300x` pure rotation** on `f58r/v` and on `f66r` (`CovStep p = 288–300/300`, `H_parse 276–291/300`); (2) the half switch `f` vs `p` in Currier B separates neither paragraph bodies after `FIRST_LINE` (`p = 97–161/300`) nor the following 5 words in `BODY` (`p = 146–177/300`).
