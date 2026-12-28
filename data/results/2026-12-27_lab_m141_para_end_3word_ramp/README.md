# M141: Geometric and 9-feature analysis of the 3-word end of a paragraph (`ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m141_para_end_3word_ramp"
rodina = "astrolab_lab"
co = "A geometric check and a 9-feature profile of the last words of a paragraph in Currier B, cleanly on long last lines (LAST_LN_COL2+, without w0 and without the line break)."
otazka = "Is the end of a paragraph in B an abrupt cut of the stream, or a cadence over several words that is not an artifact of short last lines or of w0?"
mira = "Per position -5..-1 from the end of the paragraph: q%, ol/al%, core%, ch/sh%, -m%, word length with z against the null."
nula = "100x (folio, prev_end4, prev_bench) interior null; for the profile 100x folio+seam null."
kontrola = "100 % RT calibration PLANT_LAST1_ONLY vs PLANT_RAMP_3W: PLANT_LAST1_ONLY gives z = -7.83 on -1 and a clean zero on -2/-3/-4 (-0.55 / -0.61 / -0.25); PLANT_RAMP_3W passes on -1/-2/-3 (-7.85 / -4.09 / -3.69, 0/100)."
skript = "data/results/2026-12-27_lab_m141_para_end_3word_ramp/machine.py"
verdikt = "holds"
vysledek = "The end of a paragraph in B is a two-stage 4-word cadence (cleanly inside long last lines col >= 2, ZL = IT, across STARS and BALNEO): q falls from -4 (-4: 15.6/16.8 %, -3: 16.1/15.1 %, -2: 13.2/13.8 %, -1: 6.6/6.2 %, z -8.1/-8.1, 0/100), at -1 the ending -m jumps (+24/+25), ch/sh 45 % (+3.6/+2.9), ol/al 17-18 % (+6) and the word lengthens to 5.5 signs (+6.1/+3.6)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m141_para_end_3word_ramp/machine.py"]
soubory = ["data/results/2026-12-27_lab_m141_para_end_3word_ramp/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m141_para_end_3word_ramp), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 100 % RT calibration `PLANT_LAST1_ONLY` vs `PLANT_RAMP_3W`, `100x` `(folio, prev_end4, prev_bench)` interior null)

## 1. Check of the geometric confound (`LAST_LN_COL2+` without `w0` and without the line break)
- **Calibration (`LAST_LN_COL2+`):** `PLANT_LAST1_ONLY` gives `z = -7.83` on `-1`, a clean zero on `-2/-3/-4` (`-0.55 / -0.61 / -0.25`); `PLANT_RAMP_3W` passes on `-1/-2/-3` (`-7.85 / -4.09 / -3.69`, `0/100`).
- **Currier B (`ZL / IT`, cleanly `LAST_LN_COL2+`, i.e. long last lines outside `w0` and the penultimate line):**
  - `q%` falls smoothly already from `-4`: `-5: 19.1/19.4 % (-0.4/-1.1)` -> `-4: 15.6/16.8 % (-2.8/-2.0)` -> `-3: 16.1/15.1 % (-3.3/-3.3)` -> `-2: 13.2/13.8 % (-4.2/-4.2)` -> **`-1: 6.6/6.2 % (-8.1/-8.1)`** (`0/100`).
  - It is not an artifact of short last lines or of `w0`! It holds across sections (`STARS -2.3/-2.9/-6.5`, `BALNEO -2.2/-2.3/-4.3` IT / `-1.1/-1.8/-4.5` ZL, on `-1` also `HERBAL -2.0` and `ASTRO_PHARMA -2.3/-2.7`).

## 2. Full 9-feature profile cleanly on `LAST_LINE (col >= 2)` (`ZL / IT`, `z` against the `100x` folio+seam null)

| Position (`N ZL/IT`) | `q% (z)` | `ol/al% (z)` | `core% (z)` | `ch/sh% (z)` | `-m% (z)` | `len (z)` |
|---|---:|---:|---:|---:|---:|---:|
| `-5` (`235 / 258`) | `19.1 / 19.4 (-0.4/-1.1)` | `9.8 / 10.5 (+0.5/+0.9)` | `76.6 / 79.5 (-0.2/+0.3)` | `38.7 / 41.5 (+0.1/+1.3)` | `0.0 / 0.4` | `5.0 / 5.1 (-1.0/-0.7)` |
| `-4` (`314 / 322`) | `15.6 / 16.8 (-2.8/-2.0)` | `11.5 / 11.8 (+2.3/+1.7)` | `74.2 / 74.2 (-1.7/-2.2)` | `40.8 / 38.2 (+1.3/-0.1)` | `1.0 / 0.9` | `5.0 / 5.1 (-2.4/-1.6)` |
| **`-3`** (`392 / 398`) | **`16.1 / 15.1 (-3.3/-3.3)`** | **`13.8 / 13.8 (+3.9/+3.6)`** | **`71.9 / 73.1 (-3.1/-3.3)`** | `32.1 / 34.9 (-2.4/-1.8)` | `1.0 / 1.0` | **`4.9 / 5.0 (-2.6/-3.5)`** |
| **`-2`** (`447 / 457`) | **`13.2 / 13.8 (-4.2/-4.2)`** | **`11.9 / 12.7 (+2.5/+2.5)`** | **`70.5 / 71.3 (-4.4/-4.5)`** | `38.7 / 37.2 (0.0/-0.7)` | `0.9 / 1.1` | `5.1 / 5.2 (-0.8/-0.6)` |
| **`-1`** (`473 / 484`) | **`6.6 / 6.2 (-8.1/-8.1)`** | **`16.9 / 18.0 (+5.7/+6.1)`** | `75.9 / 75.2 (-1.5/-3.1)` | **`45.7 / 44.8 (+3.6/+2.9)`** | **`8.7 / 9.3 (+24/+25)`** | **`5.5 / 5.5 (+6.1/+3.6)`** |

## Verdict (two-stage closing of a paragraph in B)
The end of a paragraph in Currier B is not an abrupt cut of the stream, but a **two-stage 4-word cadence** (cleanly inside long last lines `col >= 2`, `ZL = IT`, across `STARS` and `BALNEO`):
1. **Run-up (`-4, -3, -2`):** `q` falls (`-2.8 -> -4.2`), `ol/al/or/ar` grows (`+3.9/+3.6`), the share of cores falls (`77 -> 70.5 %`, `z -4.4/-4.5`) and words get shorter (`4.9`, `-2.6/-3.5`).
2. **Close (`-1`):** `q` at the bottom (`6.4 %`, `-8.1`), `-m` jumps (`+25`), **`ch/sh` (`45 %`, `+3.6/+2.9`)**, `ol/al` (`17-18 %`, `+6`) and the word on the contrary **lengthens** (`5.5` signs, `+6.1/+3.6`). A pure stream codec without knowledge of the end of the paragraph does not produce this.
