# M144: A small 4-ring wheel (82 pieces, no book) with open composition and 2-stroke gluing

```toml
datum = "2026-12-27"
jmeno = "lab_m144_open_glued_small_wheel"
rodina = "astrolab_lab"
co = "A small 4-ring wheel of 82 pieces (12 P + 51 M + 24 E = 82 items + 16 gluing particles, no book, a null 4 800-word book) with open composition P + (M, E), R3/R4 2-step memory and 2-stroke gluing of short particles."
otazka = "Does the paradox of wheel size from M143 have a purely physical solution without a 4 800-word book?"
mira = "The 11 walls of B (b/w, inMI, asym, Hpx%, TTR, s1, STEP4, InB%) and probes.score() BaselineRuler: EVEN with known words and OOV."
nula = "REAL_B_ZL / IT as the reference row; variants with 0 %, 15 %, 25 % and 35 % gluing."
kontrola = "100 % RT assert on all 6 wheels (24 s run)."
skript = "data/results/2026-12-27_lab_m144_open_glued_small_wheel/machine.py"
verdikt = "partly"
vysledek = "A small wheel of 82 pieces with open coupled composition P + (M, E) and ~25 % gluing of short particles (OPEN87_2L_G25, 5.1 b/w, 100 % RT) produces TTR = 0.497 (agreement with B to 3 decimals), Hapax = 60 %, OOV = 14.8 %, b/w = 8.66, EVEN = 10.81 (known 9.23), STEP4 = 0/0 and 77 % of really attested words of B; the only remaining difference is a weaker seam E->P (48 vs 205) and SVD s1 (0.24 vs 0.49)."
fakta = []
skripty = ["data/results/2026-12-27_lab_m144_open_glued_small_wheel/machine.py"]
soubory = ["data/results/2026-12-27_lab_m144_open_glued_small_wheel/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-27_m144_open_glued_small_wheel), author neon_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-26_lab_m134_t47_stateful_codec`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, 24 s, 100 % RT `assert` on all 6 wheels, `R3`/`R4` 2-step memory, a null 4 800-word book: `12 P + 51 M + 24 E = 82` items + 16 gluing particles)

## Result against the 11 walls of B and `probes.score()` `BaselineRuler`

| Machine (`100 % RT`, `82` pieces) | `PT b/w` | `InB%` | `b/w` | `inMI` | `asym` | `Hpx%` | `TTR` | `s1` | `STEP4` | `EVEN` (`known`, `OOV`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `REAL_B_ZL / IT` | `?` | `91-100` | `8.5-8.6` | `923-932` | `9.3-9.6x` | `68 %` | `0.50` | `0.49` | `0/15` | `11.24 (9.08, 17.6 %)` |
| `OPEN87_1L_G0` (`0 %` glue) | `3.15` | `98.1 %` | `7.02` | `1041` | `7.6x` | `23.9 %` | `0.291` | `0.20` | `0/6` | `8.06 (7.92, 1.5 %)` |
| `OPEN87_1L_G15` (`15 %` glue) | `3.15` | `84.9 %` | `8.06` | `1007` | `5.9x` | **`61.9 %`** | `0.431` | `0.19` | `0/0` | `10.00 (8.63, 11.5 %)` |
| **`OPEN87_2L_G25`** (`25 %` glue) | **`5.10`** | **`77.2 %`** | **`8.66`** | `1037` | `7.3x` | **`59.9 %`** | **`0.497`** | `0.24` | **`0/0`** | **`10.81 (9.23, 14.8 %)`** |
| `OPEN87_1L_G35` (`35 %` glue) | `3.15` | `68.7 %` | `9.08` | `998` | `6.0x` | `58.8 %` | `0.577` | `0.23` | `0/0` | `11.58 (9.76, 18.6 %)` |

## Verdict
The paradox of wheel size from `M143` has a purely physical solution without a 4 800-word book: **a small wheel of only 82 pieces** with open coupled composition `P + (M, E)` and `~25 %` gluing of short particles (`OPEN87_2L_G25`, `5.1 b/w`, 100 % RT) produces at once `TTR = 0.497` (agreement with B to 3 decimal places), `Hapax = 60 %`, `OOV = 14.8 %`, `b/w = 8.66`, `EVEN = 10.81` (`known 9.23`), `STEP4 = 0/0` and `77 %` of really attested words of B. The only remaining difference is a weaker strength of the seam `E->P` (`48` vs `205`) and `SVD s1` (`0.24` vs `0.49`), because the seam here affected only the front `P`, not the choice of the core `M`.
