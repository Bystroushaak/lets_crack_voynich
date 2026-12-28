# M123 (Task 36): One beak sets the letter, the other 3 write `P/M/E` (`ThreeBeakReadWheel`, 100 % RT) under a model-free profile and `probes.score()`

```toml
datum = "2026-12-26"
jmeno = "lab_m123_one_beak_set_three_beaks_read"
rodina = "astrolab_lab"
co = "A machine in which one beak sets the letter and the remaining three write `P/M/E` from three concentric 17-piece rings, tested against a model-free profile and a blind SA breaker on a common ruler."
otazka = "Does `ThreeBeakReadWheel` reproduce the within-word mutual information, the seam and `K3/STEP4` of Currier B, and does a blind breaker find it in B?"
mira = "Model-free within-word `MI` (`I(P;M)`, `I(M;E)`, `I(P;E)`), seam `E→P/P→E`, `SH→q`, `Hap%`, `TTR1k`, `K3`, `STEP4`; blind SA breaker on `probes.score()` (`EVEN` + 67 clean lines): `EVEN MDL` against `BaselineRulerModel`."
nula = "`BaselineRulerModel` (`8.345`) as the baseline of the ruler."
kontrola = "`ThreeBeakReadWheel` 100.0 % RT over 15th-century Latin; `PLANT_3BEAK_2DISK_STEP` (100 % RT): `EVEN MDL = 6.535 b/w` beats `BaselineRulerModel` (`8.345`) by `-1.810 b/w`."
skript = "data/results/2026-12-26_lab_m123_one_beak_set_three_beaks_read/machine.py"
verdikt = "no"
vysledek = "All 3 variants of `ThreeBeakReadWheel` break the profile of Currier B (`I(P;E)` overshot 2–6x, `668–1776` mbit vs `276` mbit in B, symmetric seam `0.9–1.1×`, `Hapax 0–15.6 %`, `STEP4 = 90/206..3652/8822`), and the blind breaker on B loses by `+0.42..+0.72 b/w` against the calibration `-1.81 b/w`."
fakta = []
skripty = ["data/results/2026-12-26_lab_m123_one_beak_set_three_beaks_read/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m123_one_beak_set_three_beaks_read), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Machine (`ThreeBeakReadWheel`, 100.0 % RT over 15th-century Latin):** 4 beaks at `90°` over 3 concentric 17-piece rings of real `P, M, E` pieces of B (`1DISK` fixed shift, `2DISK_STEP` shifting `P` ring, `3DISK_AUTO` shifting `P` and autokey `E`).

## 1. Model-free within-word `MI` vs between-word seam and `K3/STEP4`

| Corpus | `I(P;M)` | `I(M;E)` | `I(P;E)` | `E→P/P→E` | `SH→q` | `Hap%` | `TTR1k` | `K3` | `STEP4` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `3BEAK_1DISK` | `1776m` | `2451m` | `1776m` | `49 (1.1×)` | `-2.2p` | `0.0%` | `0.017` | `1.76×` | `3652/8822` |
| `3BEAK_2DISK_STEP` | `928m` | `2536m` | `885m` | `17 (1.0×)` | `-0.9p` | `5.9%` | `0.193` | `1.70×` | `245/669` |
| `3BEAK_3DISK_AUTO` | `887m` | `932m` | `668m` | `11 (0.9×)` | `+0.2p` | `15.6%` | `0.733` | `1.98×` | `90/206` |
| `CURRIER_B_ZL / IT` | `847/874m` | `1548/1582m` | `276/310m` | `249/234 (15×)` | `+16.5/+16.1p` | `67.9/67.1%` | `0.494/0.502` | `1.38×` | `0/15, 0/13` |

## 2. Blind SA breaker on the common ruler `probes.score()` (`EVEN` + 67 clean lines)
- **Calibration (`PLANT_3BEAK_2DISK_STEP`, 100 % RT):** `ThreeBeak` `EVEN MDL = 6.535 b/w` **beats `BaselineRulerModel` (`8.345`) by `-1.810 b/w`!**
- **Currier B (`ZL` + `IT`, `LAT` + `ITA`):** loses hard to `BaselineRulerModel` on `EVEN` (**`+0.421..+0.456 b/w`**) and on the 67 clean lines (**`+0.678..+0.718 b/w`**).

## Verdict
**FAILED:** all 3 variants of `ThreeBeakReadWheel` break the profile of Currier B (`I(P;E)` overshot 2–6x, `668–1776` mbit vs B `276` mbit, symmetric seam `0.9–1.1×`, `Hapax 0–15.6 %`, `STEP4 = 90/206..3652/8822`), and the blind breaker on B loses by `+0.42..+0.72 b/w` against the calibration `-1.81 b/w`.
