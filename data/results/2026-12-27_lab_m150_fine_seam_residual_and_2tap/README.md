# M150: Peeling off the fine seam and near repetitions - separating a hidden pair coupling from a fine seam (`R17_2TAP_SEED`, `ZIPF_HUFF_STATE`, Currier B `ZL` + `IT`)

```toml
datum = "2026-12-27"
jmeno = "lab_m150_fine_seam_residual_and_2tap"
rodina = "astrolab_lab"
co = "Peeling off the fine seam (18 fine endings + section + length + bench) and near repetitions sharing a >= 3-sign piece, to separate a hidden pair coupling from a fine seam for R17_2TAP_SEED and ZIPF_HUFF_STATE in Currier B."
otazka = "Is the pair structure of B from M149 a hidden 2-tap coupling (R17_2TAP_SEED), or a finer seam plus near repetitions of words?"
mira = "Level 2: OffDiag χ² against the null (z, p/60), TopSing s_max (z) and the diffuse residue resid3 (z, p/60)."
nula = "An exact permutation null without repetition inside every group of endings, 60x; the null model ZIPF_HUFF_STATE calibrated at z = -0.25..+0.90."
kontrola = "PLANT R17_2TAP_SEED in LAT / ITA / GER keeps a clear diffuse excess on Level 2 (OffDiag z = +4.21 / +7.46 / +9.15, 0/60; resid3 z = +3.63 / +6.76 / +8.17, 0/60), the null plant PLANT ZIPF_HUFF_STATE gives z = +0.90 (9/60) and resid3 z = +0.27 (22/60)."
skript = "data/results/2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py"
verdikt = "no"
vysledek = "The pair coupling of B from M149 was in the overwhelming majority a finer seam plus near repetitions: after locking 18 fine endings, bench and sections and throwing out near repetitions OffDiag χ² in B falls from +17σ (M149) to +1.60 / +1.41σ and the diffuse residue resid3 to +0.92σ (12/60) in ZL and +1.67σ (4/60) in IT (only the word sar -> ain / al / aiin remains, +3.0..+3.3σ), whereas R17_2TAP_SEED keeps +4.2..+9.2σ (0/60) in all 3 languages; R17_2TAP_SEED (M136) refuted."
fakta = []
skripty = ["data/results/2026-12-27_lab_m150_fine_seam_residual_and_2tap/machine.py"]
soubory = ["data/results/2026-12-27_lab_m150_fine_seam_residual_and_2tap/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m150_fine_seam_residual_and_2tap), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`, `2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec`, `2026-12-27_lab_m139_autokey_and_2tap_whole_word_breaker`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 13 s, an exact permutation null without repetition inside every group of endings; the null model `ZIPF_HUFF_STATE` calibrated at `z = -0.25..+0.90`)

## Result (`Level 2`: 18 fine endings + section + length + `bench` + throwing out near repetitions sharing a `>=3`-sign piece, `60x` permutation null)

| Corpus | `OffDiag χ²` vs null (`z`, `p/60`) | `TopSing s_max` (`z`) | Diffuse residue `resid3` (`z`, `p/60`) |
|---|---|---|---|
| **`PLANT R17_2TAP_SEED (LAT)`** | **`2140 / 1994` (`z = +4.21`, `0/60`)** | `8.4 / 8.2` (`+0.91`) | **`995 / 925` (`z = +3.63`, `0/60`)** |
| **`PLANT R17_2TAP_SEED (ITA)`** | **`2391 / 2152` (`z = +7.46`, `0/60`)** | `8.7 / 8.3` (`+1.43`) | **`1095 / 968` (`z = +6.76`, `0/60`)** |
| **`PLANT R17_2TAP_SEED (GER)`** | **`2365 / 2062` (`z = +9.15`, `0/60`)** | `9.3 / 8.1` (`+3.23`) | **`1111 / 951` (`z = +8.17`, `0/60`)** |
| **`PLANT ZIPF_HUFF_STATE`** (null calibration) | `2066 / 2038` (`z = +0.90`, `9/60`) | `8.6 / 8.6` (`-0.18`) | `1067 / 1061` (`z = +0.27`, `22/60`) |
| **`REAL CURRIER B (ZL)`** | `1990 / 1940` (`z = +1.60`, `3/60`) | `9.2 / 8.5` (`+2.47`) | **`1008 / 985` (`z = +0.92`, `12/60`)** |
| **`REAL CURRIER B (IT)`** | `1988 / 1945` (`z = +1.41`, `6/60`) | `8.9 / 8.5` (`+1.64`) | **`1046 / 1010` (`z = +1.67`, `4/60`)** |

## What exactly came out
1. **The pair coupling from `M149` in real B was in the overwhelming majority a finer seam + near repetitions:** once the 18 fine endings (mainly the split `-or/-ar/-r` vs `-ol/-al/-l`, `-dy/-ey/-aiin`), `bench` and sections are locked and near repetitions of words thrown out, in B `OffDiag χ²` falls from `+17σ` (`M149`) to **`+1.60 / +1.41σ`** and the diffuse residue `resid3` to **`+0.92σ` (`12/60`) in `ZL`** / `+1.67σ` (`4/60`) in `IT`. The only minor exception remained the word **`sar -> ain / al / aiin`** (`+3.0..+3.3σ`).
2. **`R17_2TAP_SEED` (`M136`) definitively refuted:** on the same `Level 2` filter the 2-digit 2-tap keeps in all 3 languages a clear diffuse excess **`+4.2..+9.2σ` (`0/60`, `resid3 +3.6..+8.2σ`, `0/60`)**, which is not in real Currier B.

## Verdict
**`R17_2TAP_SEED` (`M136`) REFUTED** (`+4.2..+9.2σ` vs B `+1.4..+1.6σ`, `resid3 +0.92 / +1.67σ`); the whole pair structure of B from `M149` dissolved almost to zero after peeling off the 18 fine endings, `bench` and near repetitions (apart from the isolated `sar -> al/ain/aiin`).
