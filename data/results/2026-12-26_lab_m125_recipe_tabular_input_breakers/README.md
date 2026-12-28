# M125 (Task 40): Non-prose / recipe and tabular input (`RECIPE_LAT`, `RECIPE_ITA`, `TABULAR_LIST`) on clean prose `Q20 Stars` (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m125_recipe_tabular_input_breakers"
rodina = "astrolab_lab"
co = "Replacement of the language model of the `HEAD17`/`TAIL17` breaker, from continuous prose to a 15th-century recipe book or a list of doses, tested on clean prose of the section `Q20 Stars`."
otazka = "Does a recipe or tabular input (instead of continuous prose) bring the `HEAD17`/`TAIL17` breaker closer to `Q20 Stars`?"
mira = "`K3`, `STEP4` and the `HEAD17` distance (`H17_PROSE`, `H17_RECLAT`, `H17_RECITA`, `H17_TAB`, with `d`) on `Q20 Stars` (`f103r–f116v`, `23` folios, `10 836` tokens `ZL`, `10 673` tokens `IT`), and `TAIL17`."
nula = "Folded-17 corpora from `data/period/`: `PROSE_LAT` (`80k`), `RECIPE_LAT` (`60k`), `RECIPE_ITA` (`60k`), `TABULAR_LIST` (`60k`)."
kontrola = "3x 100.0 % RT plants in the exact geometry of `Q20`: each plant is broken exactly on its own diagonal (`-0.03..-0.04` under its own model vs `+0.34..+0.67` under foreign ones)."
skript = "data/results/2026-12-26_lab_m125_recipe_tabular_input_breakers/machine.py"
verdikt = "no"
vysledek = "Switching the language model from continuous prose to an authentic 15th-century recipe book (`RECIPE_LAT`, `RECIPE_ITA`) or a list of doses (`TABULAR_LIST`) does not bring the `HEAD17`/`TAIL17` breaker closer to `Q20 Stars` but worsens the fit (`+0.70 → +1.07`), and repeated dose templates would immediately fire `K3=3.55×, STEP4=9/74` (against `Q20 Stars 1.10–1.17×, 0/4, 0/3`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m125_recipe_tabular_input_breakers/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m125_recipe_tabular_input_breakers), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Corpora (folded-17, from `data/period/`):** `PROSE_LAT` (`80k`), `RECIPE_LAT` (`60k`, recipe/dose sentences from *Egerton 747 / Trotula / Balneis*), `RECIPE_ITA` (`60k`, *Ricettario Fiorentino / Savonarola*), `TABULAR_LIST` (`60k`, short items `item <herba> <dosis>` without verbs).
- **Anchor:** clean prose `P*` of the section `Q20 Stars` (`f103r–f116v`, `23` folios, `10 836` tokens `ZL`, `10 673` tokens `IT`).
- **Calibration (3x 100.0 % RT plants in the exact geometry of `Q20`):** every plant is broken exactly on its own diagonal (`-0.03..-0.04` under its own model vs `+0.34..+0.67` under foreign ones).

| Corpus (`Q20 Stars`) | `K3` | `STEP4` | `H17_PROSE (d)` | `H17_RECLAT (d)` | `H17_RECITA (d)` | `H17_TAB (d)` |
|---|---:|---:|---:|---:|---:|---:|
| `PLANT_REC_LAT` | `1.51×` | `1/21` | `3.405 (-0.03)` | **`3.404 (-0.03)`** | `3.968 (+0.53)` | `3.977 (+0.54)` |
| `PLANT_REC_ITA` | `1.78×` | `1/14` | `3.642 (+0.34)` | `3.660 (+0.36)` | **`3.260 (-0.04)`** | `3.968 (+0.67)` |
| `PLANT_TABULAR` | **`3.55×`** | **`9/74`** | `3.550 (+0.47)` | `3.509 (+0.43)` | `3.747 (+0.67)` | **`3.051 (-0.03)`** |
| **`Q20_STARS_ZL`** | `1.17×` | **`0/4`** | `4.249 (+0.73)` | `4.271 (+0.75)` | `4.359 (+0.84)` | **`4.587 (+1.07)`** |
| **`Q20_STARS_IT`** | `1.10×` | **`0/3`** | `4.234 (+0.70)` | `4.241 (+0.70)` | `4.370 (+0.83)` | **`4.535 (+1.00)`** |

- **`TAIL17` on `Q20 Stars` (`ZL / IT`):** `PROSE_LAT +0.67/+0.65` < `RECIPE_LAT +0.69/+0.67` < `RECIPE_ITA +0.91/+0.87` < `TABULAR_LIST +1.05/+1.04`.

## Verdict
**FAILED:** switching the language model from continuous prose to an authentic 15th-century recipe book (`RECIPE_LAT`, `RECIPE_ITA`) or a list of doses (`TABULAR_LIST`) does not bring the `HEAD17`/`TAIL17` breaker closer to `Q20 Stars` — on the contrary it worsens the fit (`+0.70 → +1.07`), and repeated dose templates would immediately fire `K3=3.55×, STEP4=9/74` (against `Q20 Stars 1.10–1.17×, 0/4, 0/3`).
