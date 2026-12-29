# M136 (`task-49`): Medieval 3-ring `P|M|E` and base-17 Zipf codecs (`6.3-6.7 b/w`, no PRNG) + blind breakers

```toml
datum = "2026-12-27"
jmeno = "lab_m136_t49_medieval_3ring_zipf_codec"
rodina = "astrolab_lab"
co = "Medieval 3-ring P|M|E codecs and base-17 Zipf codecs (6.3-6.7 b/w, no binary Huffman, no PRNG), 9 medieval machines run against the 11-wall battery of B, plus blind decipherment attacks."
otazka = "Does a medieval 3-ring P|M|E codec or a base-17 tree over P(w | seam) with SET on w0 pass all 11 walls of Currier B, and do blind breakers see them?"
mira = "The 11-wall battery (b/w, inMI, asym, TTR, s1, MI68, K3, STEP4, known, ColNo0) for each machine; blind attacks as dIntNull in b/w and Lag/Period + ColNo0 in mbit."
nula = "REAL_B_ZL / IT as the reference row; the interior null dIntNull without w0 / END for attack B."
kontrola = "100 % RT assert on all 9 medieval machines (64 s run, zero binary Huffman, zero PRNG); attack B calibration: it breaks PLANT_3R_STAT (dIntNull -0.85 b/w) and PLANT_3R_PROG1 (-1.21 b/w); for PLANT_3R_AUTOKEY the SA is blind (-0.004 b/w, error propagation)."
skript = "data/results/2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/machine.py"
verdikt = "partly"
vysledek = "Independent 3-ring P|M|E codecs fail on the within-word M<->E harmony (inMI 740), the seam (asym 2-3x), TTR (0.66) and under the blind breaker; the medieval base-17 tree over P(w | seam) with SET on w0 and a 2-step sum on the wheel (R17_2TAP_SEED, 6.63 b/w ~ 2.1 signs/word, no Huffman, no PRNG) passes ALL 11 walls of B (TTR 0.49, s1 0.47, MI68 307, STEP4 0/4, known 9.12), while a shared reset on w0 always blows up on STEP4 (16/41-23/65)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/machine.py"]
soubory = ["data/results/2026-12-27_lab_m136_t49_medieval_3ring_zipf_codec/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m136_t49_medieval_3ring_zipf_codec), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 64 s, 100 % RT `assert` on all 9 medieval machines, zero binary Huffman, zero PRNG)

## 1. The 11-wall battery (3-ring `P|M|E` vs a purely 17-ary tree over `P(w | seam)`)

| Machine (`100 % RT`) | `PT b/w` | `b/w` | `inMI` | `asym` | `TTR` | `s1` | `MI68` | `K3` | `STEP4` | `known` | `ColNo0` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `REAL_B_ZL / IT` | `?` | `8.5-8.6` | `923-932` | `9.3-9.6x` | `0.50` | `0.49` | `306-309` | `1.40` | `0/15` | `9.08-9.15` | `24-25` |
| `MED_3R_*` (4 variants) | `6.30` | `10.0-10.7` | `727-782` | `2.2-3.4x` | `0.60-0.69` | `0.26-0.37` | `280-612` | `2.8-6.0` | `0/1-6/25` | `10.6-11.2` | `3-209` |
| `R17_ALB_P5 / PROG1 / AUTO` | `6.6` | `8.2-8.4` | `948-958` | `7.4-8.8x` | `0.46-0.49` | `0.38-0.46` | `322-336` | `3.9-4.6` | **`16/41-23/65`** | `9.1-9.15` | `5-7` |
| `R17_AUTO_SEED` (`SET`, 1-tap) | `6.65` | `8.35` | `952` | `8.4x` | `0.48` | `0.43` | `338` | `3.42` | `6/31` | `9.24` | `4.4` |
| **`R17_2TAP_SEED`** (`SET`, 2-tap) | **`6.63`** | **`8.41`** | **`952`** | **`10.0x`** | **`0.49`** | **`0.47`** | **`307`** | **`0.74`** | **`0/4`** | **`9.12`** | **`3.5`** |

## 2. Blind decipherment attacks (calibration -> Currier B `ZL` + `IT`, `LAT/ITA/GER`)
- **Attack A (`Lag/Period` + `ColNo0`):** catches `MED_3R_ALB_P5` (`ColNo0 209 mbit`) and `MED_3R_PROG1` (`153 mbit`), but is blind to `R17_*` (`3.5-7.3 mbit`, `P5/bg 0.73-0.84x`) (a variable number of symbols/word breaks the column synchronization).
- **Attack B (3-ring `M, E` SA breaker, interior null `dIntNull` without `w0`/`END`):**
  - Calibration: it breaks `PLANT_3R_STAT` (`dIntNull -0.85 b/w`) and `PLANT_3R_PROG1` (`-1.21 b/w`); for `PLANT_3R_AUTOKEY` the SA is blind (`-0.004 b/w`, error propagation), but `MED_3R_AUTOKEY` already fell on 7 of 11 walls above.
  - Currier B (`ZL` + `IT`, `LAT/ITA/GER`): everything falls (`STAT -0.07`, `PROG1 -0.12/-0.07` at `EVEN 9.59-9.64`, `AUTOKEY +0.02..-0.07`).

## Verdict
1. **Independent 3-ring `P|M|E` codecs (`2` letters into `M` and `E`) fail** on the within-word `M<->E` harmony (`inMI 740`), the seam (`asym 2-3x`), `TTR` (`0.66`) and under the blind breaker.
2. **A medieval 17-ary tree over `P(w|seam)` with `SET` on `w0` and a 2-step sum on the wheel (`R17_2TAP_SEED`, `6.63 b/w` ~ 2.1 signs/word, without Huffman and PRNG) passes ALL 11 walls of B** (`TTR 0.49`, `s1 0.47`, `MI68 307`, `STEP4 0/4`, `known 9.12`). A shared reset on `w0` always blows up on `STEP4` (`16/41-23/65`).
