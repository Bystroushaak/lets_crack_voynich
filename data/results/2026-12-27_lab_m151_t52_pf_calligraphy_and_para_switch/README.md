# M151 (Task 52): Calligraphic collapse of `p/f` on the first line vs a switch of the halves of `f57v` in the body of a paragraph (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m151_t52_pf_calligraphy_and_para_switch"
rodina = "astrolab_lab"
co = "Two simple hypotheses about p/f on the first line of a paragraph: a calligraphic collapse p -> t, f -> k on FIRST_LINE (+2..+5 without w0, and +1), and a switch of p vs f between the halves of f57v in the body of the paragraph (P-para vs F-para)."
otazka = "Are p/f on the first line a calligraphic replacement of t/k, and does p vs f on the first line switch the half of the wheel f57v or the statistics of the rest of the paragraph on the same page?"
mira = "Collapse: OOV%, TTR100, H b/w, shares t% / k% / p% / f% and k/(k+t) before and after the collapse against BODY; switch: p-half share, qo%, ch/sh%, k/(k+t), -y%, word length and whole-word JSD of P-para against F-para."
nula = "(folio, col) pairing for FIRST_LINE vs BODY_LINE; 200x inner-folio permutation for P-para vs F-para; ZL + IT and the sections STARS / BALNEO / HERBAL_B."
kontrola = "100 % RT calibration: PLANT_CALLIGRAPHIC_PF (+2..+5: OOV 23.9 -> 16.0 %, k/(k+t) 80.5 -> 72.4 %) and PLANT_PF_HALF_SWITCH (30 % preference of the p-lower vs f-upper half of f57v: p-half diff = +38.1 %, z = +6.11, 0/200, JSD = +13.7σ, 0/200)."
skript = "data/results/2026-12-27_lab_m151_t52_pf_calligraphy_and_para_switch/machine.py"
verdikt = "no"
vysledek = "Both simple hypotheses about p/f on the first line failed: p/f are not a calligraphic replacement of t/k (they come in addition, t = 16.1 % on FIRST_LINE is higher than in BODY, k = 34.7 % the same; after the collapse ~88 % of the TTR100 excess and ~60 % of the OOV excess remain on +2..+5, k/(k+t) falls 68 -> 59 %), and p vs f on the first line does not switch the half of the wheel f57v or the statistics of the rest of the paragraph on the same page (clean zero in everything: f57v p-half share P 62.4 % vs F 63.0 %, z = -0.27 ZL / -1.09 IT; JSD z = -0.58 / -2.03)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m151_t52_pf_calligraphy_and_para_switch/machine.py"]
soubory = ["data/results/2026-12-27_lab_m151_t52_pf_calligraphy_and_para_switch/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m151_t52_pf_calligraphy_and_para_switch), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 10 s, 100 % RT calibration `PLANT_CALLIGRAPHIC_PF` and `PLANT_PF_HALF_SWITCH`, `(folio, col)` pairing for `FIRST_LINE` vs `BODY_LINE`, `200x` inner-folio permutation for `P-para` vs `F-para`, `ZL` + `IT` + sections `STARS/BALNEO/HERBAL_B`)

## 1. Calligraphic collapse `p -> t, f -> k` on `FIRST_LINE` (`+2..+5` without `w0`, and `+1`)

| Sample (`CURRIER_B_ZL`, `IT` identical) | Mode | `OOV%` (Body) | `TTR100` (Body) | `H b/w` (Body) | `t% / k% / p% / f%` | `k/(k+t)` (Body) |
|---|---|---:|---:|---:|---|---:|
| **`PLANT_CALLIGRAPHIC_PF` (`+2..+5`)** | `none -> pt_fk` | `23.9 -> 16.0 %` (`17.9`) | `0.794 -> 0.780` (`0.780`) | `9.70 -> 9.33` (`8.91`) | `8/34/6/4 -> 14/37` | `80.5 -> 72.4 %` (`71.9`) |
| **`REAL FIRST_LINE +2..+5`** (`n=1896`) | `none` | `32.6 %` (`21.8 %`) | `0.865` (`0.782`) | `10.74` (`9.58`) | **`16.1 / 34.7 / 11.0 / 4.5`** | `68.3 %` (`72.9 %`) |
| **`REAL FIRST_LINE +2..+5`** | `pt_fk` / `pk_ft` | **`28.2 / 28.4 %`** (`21.4`) | **`0.855 / 0.856`** (`0.781`) | **`10.53 / 10.52`** (`9.55`) | `27/39` / `21/46` | **`59.1 / 68.8 %`** (`72.0`) |
| **`REAL FIRST_LINE +1 (w0)`** (`n=477`) | `none -> pt_fk` | `75.9 -> 68.1 %` (`21.4`) | `0.856 -> 0.829` (`0.741`) | `13.42 -> 13.15` (`10.58`) | **`26/20/56/4 -> 82/25`** | **`43.9 -> 23.1 %`** (`61.6`) |

- **Key finding 1:** on `FIRST_LINE` **`t` and `k` do NOT decrease** (`t = 16.1 %` is higher than in `BODY`, `k = 34.7 %` the same) - `p` and `f` are there **in addition** (`106 %` gallows/word on `w0`!). The collapse `p->t, f->k` therefore **breaks `k/(k+t)`** (`68 -> 59 %` on `+2..+5`, `44 -> 23 %` on `w0`) and explains only a fraction of the vocabulary variety (`TTR 0.865 -> 0.855` vs `BODY 0.781` = `88 %` remains; `OOV 32.6 -> 28.2 %` vs `21.4 %` = `60 %` remains). It holds the same in `ZL`, `IT` and in all 3 sections (`STARS`, `BALNEO`, `HERBAL_B`).

## 2. Does `p` vs `f` on the first line switch the paragraph body (`BODY_LINE`, lines 2+) or the half of `f57v`?
- **`PLANT_PF_HALF_SWITCH` (`30 %` preference of the `p`-lower vs `f`-upper half of `f57v`, 100 % RT):** `p-half diff = +38.1 %` (`z = +6.11`, `0/200`), `JSD = +13.7σ` (`0/200`).
- **`REAL CURRIER B` (`ZL` and `IT`, inner-folio, `11-16` paired folios, `P=60-76`, `F=15-17`):** **a clean zero in everything** - `f57v p-half share` (`P 62.4 %` vs `F 63.0 %`, `z = -0.27` ZL / `-1.09` IT), `qo%`, `ch/sh%`, `k/(k+t)`, `-y%`, word length and whole-word `JSD` (`z = -0.58 / -2.03`, below zero). *(Currier A has too few multi-line paragraphs in `P0`.)*

## Verdict
Both simple hypotheses about `p/f` on the first line of a paragraph failed: (1) `p/f` are not a calligraphic replacement of `t/k` (they come *in addition* and after the collapse `~88 %` of the excess `TTR100` and `~60 %` of the excess `OOV` on `+2..+5` remain), and (2) `p` vs `f` on the first line does not switch the half of the wheel `f57v` or the statistics of the rest of the paragraph on the same page.
