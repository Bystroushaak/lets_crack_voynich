# M118 (Task 38): Blind `ODD ↔ EVEN` Viterbi unglueing of hapaxes and long words into 2 moves of the wheel + unmasking of the cipher (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m118_viterbi_unglue_hapax_unmask"
rodina = "astrolab_lab"
co = "Strictly blind 2-fold Bayesian (MAP) unglueing of hapaxes and long words into 2 elementary moves, followed by the `HEAD17` breaker, calibrated on a 100 % RT glued plant."
otazka = "Does a blind Bayesian unglueing of hapaxes and long words into 2 elementary moves unmask a hidden cipher in Currier B?"
mira = "Types, `Hap%`, `TTR1k`, `K3`, `STEP4`, `PF5r` and the `HEAD17` breaker distance (`H17_LAT`, `H17_ITA`, `dEmp`) of the raw and the unglued corpus."
nula = "`emp_B` as the empirical reference of the `HEAD17` breaker; the clean and the 25 % glued plant."
kontrola = "`PLANT_GLUED_H17` (100.0 % RT): 1-letter Latin over `HEAD17` buckets of B with 25 % glued neighbouring pairs (`4 155` glues → `Hapax 2.8 → 77.1 %`, types `254 → 3 483`); the unglueing recovers `3 069` splits (`73.9 %`) and unmasks the breaker (`H17_LAT: 3.947 (+0.276) → 3.549 (+0.030)`)."
skript = "data/results/2026-12-26_lab_m118_viterbi_unglue_hapax_unmask/machine.py"
verdikt = "no"
vysledek = "Blind Bayesian unglueing of hapaxes and long words (`580/491` splits) unmasks no hidden cipher in Currier B: `STEP4` stays `0/18` (`ZL`) / `0/15` (`IT`), `ParaF5_rare` falls (`+0.37 / +0.01p`) and the `HEAD17` breaker does not move (`+0.71 / +0.70` above `emp_B`), while the 25 % glued Latin is unglued from `73.9 %` and immediately unmasked."
fakta = []
skripty = ["data/results/2026-12-26_lab_m118_viterbi_unglue_hapax_unmask/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m118_viterbi_unglue_hapax_unmask), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Method:** strictly blind 2-fold Bayesian (MAP) unglueer (`ODD` trains `V_core` + `CharTrigramModel` for `EVEN`, and vice versa), comparing `p_glue * P(u) * P(v)` against the whole-word model `(1 - p_oov)*P_train(w) + p_oov*P_char3(w)` over clean prose `P*` of Currier B (`ZL` + `IT`).
- **Calibration (100.0 % RT `PLANT_GLUED_H17`):** 1-letter Latin over `HEAD17` buckets of B with `25 %` glued neighbouring pairs (`4 155` glues → `Hapax 2.8 → 77.1 %`, types `254 → 3 483`). The blind Viterbi unglueer recovers **`3 069` splits (`73.9 %`)**, reduces types `3 483 → 694`, `Hapax 77.1 → 18.2 %` and fully unmasks the `HEAD17` breaker (**`H17_LAT: 3.947 (+0.276) → 3.549 (+0.030)`**).

| Corpus (`P*` prose) | `N_tok` | `Types` | `Hap%` | `TTR1k` | `K3` | `STEP4` | `PF5r` | `H17_LAT (dEmp)` | `H17_ITA (dEmp)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `PLANT_H17_CLEAN` | `23 084` | `254` | `2.8%` | `0.197` | `1.88×` | `3/35` | `-3.62p` | **`3.414 (-0.005)`** | `3.968 (+0.548)` |
| `PLANT_H17_GLUED25` | `18 929` | `3 483` | `77.1%` | `0.397` | `1.00×` | `0/3` | `-0.41p` | `3.947 (+0.276)` | `4.473 (+0.803)` |
| **`PLANT_H17_UNGLUED`** | `21 998` | **`694`** | **`18.2%`** | `0.242` | `1.04×` | `1/9` | `+0.17p` | **`3.549 (+0.030)`** | `4.104 (+0.584)` |
| `CURRIER_B_ZL_RAW` | `23 084` | `4 785` | `67.9%` | `0.494` | `1.38×` | `0/15` | `+0.45p` | `4.176 (+0.704)` | `4.291 (+0.819)` |
| **`CURRIER_B_ZL_UNGL`** (`580` sp.) | `23 664` | `4 260` | `65.1%` | `0.472` | `1.50×` | **`0/18`** | `+0.37p` | **`4.184 (+0.712)`** | `4.285 (+0.812)` |
| `CURRIER_B_IT_RAW` | `22 797` | `4 813` | `67.1%` | `0.502` | `1.41×` | `0/13` | `+0.28p` | `4.210 (+0.711)` | `4.276 (+0.778)` |
| **`CURRIER_B_IT_UNGL`** (`491` sp.) | `23 288` | `4 371` | `64.7%` | `0.483` | `1.47×` | **`0/15`** | `+0.01p` | **`4.202 (+0.701)`** | `4.300 (+0.800)` |

## Verdict
**FAILED:** neither a general blind Bayesian unglueing of hapaxes and long words into 2 elementary moves (`580/491` splits, beyond the soft spaces `l/r/s` of M104) unmasks any hidden cipher in Currier B — `STEP4` stays at **`0/18` (`ZL`) / `0/15` (`IT`)**, `ParaF5_rare` falls (`+0.37 / +0.01p`) and the `HEAD17` breaker does not move (`+0.71 / +0.70` above `emp_B`), whereas the 25 % glued Latin is unglued from `73.9 %` and immediately unmasked.
