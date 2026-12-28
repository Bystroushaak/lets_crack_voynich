# M112: Abjad / Semitic languages (`HEB`, `ARA`, `LAT_ABJ`) under `probes.score` + forensic autopsy of the live wave `r_mean` (`M106`)

```toml
datum = "2026-12-26"
jmeno = "lab_m112_abjad_and_wave"
rodina = "astrolab_lab"
co = "Blind decipherment against period abjads (HEB, ARA, LAT_ABJ) under probes.score and a forensic autopsy of the live wave r_mean (k/t and e/ee) of M106."
otazka = "Is the text written as an abjad / Semitic language, and is the wave r_mean a repetition of the same words, a slope of the paragraph, or a signal on different words?"
mira = "Autopsy: slope_r, lag 1-3 autocorrelation, detrended, and DIFF_W without shared words, with p out of 300 deals; decipherment: bits per sign against the empirical 3-gram of reduced B and EVEN / 67-CLN dNull, dBase in b/w."
nula = "300x places_noself for the wave; the empirical 3-gram of reduced B (2.31 b/sign), the null and the baseline of the ruler for the decipherment."
kontrola = "PLANT HEB RF16_DIRECT (16/16), PLANT HEB RF16_WHEEL (16/16 + exact sh=(0,3,9,13)), PLANT ARA DIGRAM_DIRECT (17/17 + 17/17, EVEN dNull = -0.142, dBase = -0.058), all 100 % RT."
skript = "data/results/2026-12-26_lab_m112_abjad_and_wave/machine.py"
verdikt = "no"
vysledek = "Abjad decipherment failed hard (sign by sign +1.30 to +1.79 b/sign worse than the empirical 3-gram of reduced B; 1 and 2 letters per word EVEN dNull = +0.72..+1.99 b/w, dBase = +2.02..+3.74 b/w); in the autopsy the wave e/ee is only a one-line repetition of the same words (DIFF_W 13-26/300) while the wave k/t is no vertical slope of the paragraph, reaches 1-2 lines and in the whole of B survives even on entirely different words (DIFF_W p = 3/300 ZL, 2/300 IT)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m112_abjad_and_wave/machine.py"]
soubory = ["data/results/2026-12-26_lab_m112_abjad_and_wave/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m112_abjad_and_wave), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m109_digram_multilang`, `2026-12-26_lab_m110_rings_and_families`.

- **Anchor:** clean prose of Currier B (`ZL` + `IT`) + 67 clean lines (`f66r`, `f85r1`). Period abjads from `data/period/`: medieval Hebrew (`HEB`: Maimonides + Rashi), medical Arabic (`ARA`: Ibn Sina *Qanun* + Razi) and vowelless 15th-century Latin (`LAT_ABJ`, 13 consonants).

## 1. Forensic autopsy of the live wave `r_mean` (`k/t` and `e/ee`, M106, `300x places_noself`)
| Trace (`ZL / IT`, paragraph bodies `>= 4` l.) | Slope `slope_r` | `Lag 1` (`p`) | `Lag 2` (`p`) | `Lag 3` (`p`) | After detrend (`p`) | **`DIFF_W` without shared words (`p`)** |
|---|---:|---:|---:|---:|---:|---:|
| **Currier B `k/t`** | `-0.05 / -0.06` | `+0.060 / +0.061` (`0/0`) | `+0.042 / +0.040` (`8/12`) | `+0.008 / +0.010` (`115/113`) | `+0.060 / +0.061` (`0/0`) | **`+0.046 / +0.047` (`3 / 2`)** |
| **Hand 2 `k/t`** | `-0.00 / -0.01` | `+0.065 / +0.062` (`0/2`) | `+0.057 / +0.051` (`6/4`) | `+0.004 / +0.007` (`132/124`) | `+0.065 / +0.062` (`0/2`) | `+0.048 / +0.044` (`7 / 19`) |
| **Currier B `e/ee`** | `-0.06 / -0.05` | `+0.072 / +0.078` (`0/0`) | `+0.005 / +0.020` (`118/50`) | `+0.035 / +0.053` (`25/4`) | `+0.069 / +0.075` (`0/0`) | **`+0.027 / +0.034` (`21 / 13`)** |
| **Hand 2 `e/ee`** | `-0.08 / -0.08` | `+0.102 / +0.107` (`0/0`) | `+0.031 / +0.032` (`39/39`) | `+0.038 / +0.070` (`38/5`) | `+0.096 / +0.100` (`0/0`) | **`+0.036 / +0.046` (`26 / 21`)** |

- **Verdict of the autopsy:** (a) The wave `e/ee` is only a **1-line repetition of the same words** between neighbouring lines (`L2` zero, `DIFF_W` falls below the threshold `13-26/300`). (b) The wave `k/t` is **not** a vertical slope of the paragraph (`slope ~ 0`), reaches **1-2 lines** (`L3` zero) and in the whole of B survives even on **entirely different words** (`DIFF_W`: `p = 3/300` ZL, `2/300` IT).

## 2. Blind decipherment against `HEB`, `ARA` and `LAT_ABJ` (100 % RT calibrated)
- **Calibration:** `PLANT HEB RF16_DIRECT` (`16/16`), `PLANT HEB RF16_WHEEL` (`16/16` + exact `sh=(0,3,9,13)`), `PLANT ARA DIGRAM_DIRECT` (`17/17 + 17/17`, `EVEN dNull = -0.142`, `dBase = -0.058`).
- **Sign by sign (`RF16_DIRECT` + `RF16_WHEEL`, 12 runs `ZL`/`IT`):** everything failed - `+1.30` to `+1.79 b/sign` worse than the empirical 3-gram of reduced B (`2.31 b/sign`), all `WHEEL` shifts fell to `sh=(0,0,0,0)`.
- **1 and 2 letters/word (`HEAD17`, `TAIL17`, `DIGRAM_HT`, 12 runs `ZL`/`IT`):** everything failed hard under `probes.score` (`EVEN dNull = +0.72..+1.99 b/w`, `dBase = +2.02..+3.74 b/w`, `67-CLN dNull = +0.56..+2.23 b/w`).
