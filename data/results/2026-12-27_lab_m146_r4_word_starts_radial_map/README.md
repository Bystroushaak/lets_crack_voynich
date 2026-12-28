# M146: Analysis of the ring `R4` on `f57v` - word starts and radial mapping outward to `R3`/`R2`/`R1`

```toml
datum = "2026-12-27"
jmeno = "lab_m146_r4_word_starts_radial_map"
rodina = "astrolab_lab"
co = "An analysis of the ring R4 on f57v: counts of copies of its 25 single-sign marks against word starts and ends, and a radial mapping of the start c on R4 to the rest of the word on R3/R1 (±20°)."
otazka = "Do the counts of copies on R4 follow word starts and ends, and does the radial rotation of R4 against R3/R1 pair word starts with their real remainders better than a randomly rotated or shuffled R4?"
mira = "Correlation r of copy counts on R4 (12 signs lying on R4 / all 18 signs) with word starts and ends; share Lit 3+% of the radial match at 0° against the rotation mean, z and p out of 300, BestRot% against ShufBest% (p out of 60)."
nula = "300x pure rotation of R4 + 60x shuffled R4."
kontrola = "Calibration PLANT_R4_RADIAL -> R1+R3: Lit 3+% 56.55 % vs rotation mean 47.25 %, z +1.93, p 5/300, BestRot 57.98 % vs ShufBest 54.00 % (2/60)."
skript = "data/results/2026-12-27_lab_m146_r4_word_starts_radial_map/machine.py"
verdikt = "no"
vysledek = "Copy counts on R4 correlate best with word starts of f66r (r = +0.52) and word ends of B (+0.40), but the radial rotation of R4 against R3/R1 does not pair word starts with their real remainders in B or on f66r better than a randomly rotated or shuffled R4 (p = 44-219/300, pShuf = 12-28/60; the plant passed 5/300, 2/60)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m146_r4_word_starts_radial_map/machine.py"]
soubory = ["data/results/2026-12-27_lab_m146_r4_word_starts_radial_map/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m146_r4_word_starts_radial_map), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 36 s, `300x` pure rotation of `R4` + `60x` shuffled `R4`, calibration `PLANT_R4_RADIAL`, `ZL` + `IT` + `f66r`)

## 1. Counts of copies on `R4` (`25` single-sign marks) vs word starts and ends
- **Distribution of copies on `R4`:** `l` (`5x`), `s` (`4x`), `d` (`3x`), `y` (`3x`), `o` (`2x`), `r` (`2x`), `x` (`2x`), `1x` each `k, t, f, e, m` (+ `aiin, ar, as` and 4 words in Q3).
- **Correlation of the count of copies on `R4` (12 signs lying on `R4` / all 18 signs):**
  - `f66r` word starts: **`r = +0.518`** (`+0.276` over 18) - on `f66r` `s (17.9 %)`, `d (15.4 %)` and `o (13.5 %)` dominate.
  - Currier B word ends: **`r = +0.400`** (`+0.385` over 18) - `l (14.1 %)`, `y (45.1 %)`, `r (14.0 %)` sit at the top of `R4`.
  - Currier B word starts: `r = +0.364` (`+0.097` over 18; after peeling off `q-`: `+0.193`, because `o` has `40.1 %` of starts but only `2` copies on `R4`).
- **Curious alignment `R4` <-> `R2`:** `R4:2 l -> R2 l`, `R4:3 r -> R2 r`, `R4:11 y -> R2 y`, `R4:25 d -> R2 d`, and 3 of the 4 copies of `s` on `R4` (`24°, 106°, 282°`) sit right under `@170;/@171;` on `R2` (right after `s?`).

## 2. Radial mapping `R4` start `c` -> remainder of the word on `R3`/`R1` (`±20°`, `300x` rotation + `60x` shuffle)

| Corpus -> target ring | `Lit 3+%` (`0°`) | `Rot mean` | `z (Rot)` | `p / 300` | `BestRot%` vs `ShufBest%` (`p/60`) |
|---|---:|---:|---:|---:|---:|
| **`PLANT_R4_RADIAL` -> `R1+R3`** | **`56.55 %`** | `47.25 %` | **`+1.93`** | **`5/300`** | `57.98 %` vs `54.00 %` (**`2/60`**) |
| `REAL_B_ZL` -> `R3` / `R1` | `31.4 / 22.2 %` | `27.3 / 24.4 %` | `+0.98 / -0.59` | `64 / 219` | `18/60`, `12/60` |
| `REAL_B_ZL` / `IT` -> `R1+R3` | `40.97 / 41.05 %` | `38.91 / 38.88 %` | `+0.50 / +0.53` | `92 / 89` | `47.0 %` vs `45.8 %` (`20-23/60`) |
| `REAL_B_ZL / IT (-q)` -> `R1+R3` | `36.22 / 36.23 %` | `37.91 / 37.82 %` | `-0.36 / -0.35` | `194 / 192` | `47.0 %` vs `45.9 %` (`22-28/60`) |
| `f66r` -> `R1+R3` | `43.15 %` | `38.81 %` | `+1.13` | `44/300` | `48.0 %` vs `46.0 %` (`13/60`) |

## Verdict
The counts of copies of signs on `R4` correlate best with the word starts of `f66r` (`r = +0.52`) and the word ends of B (`+0.40`), but **the radial rotation of `R4` against `R3`/`R1` itself does not pair word starts with their real remainders in B or on `f66r` any better than a randomly rotated or shuffled `R4`** (`p = 44-219/300`, `pShuf = 12-28/60`; `PLANT` passed `5/300`, `2/60`). *(Note: `f58r/v` and `Hand 4` were not present in `currier_b_zl.json`.)*
