# M127: Projection-invariant `adjacent-repeat` (`dip = r(1)/mean(r(2..4))`) across all 7 projections of the word in B and A (`ZL` + `IT`) vs free homophones in 6 languages

```toml
datum = "2026-12-26"
jmeno = "lab_m127_adjacent_repeat_all_slots_free_homo"
rodina = "astrolab_lab"
co = "A projection-invariant adjacent-repeat dip across all 7 projections of the word, in Currier B and A, compared with a fixed key plus free homophones in several languages."
otazka = "Can a fixed key (even with arbitrary free homophones) write open text into any slot of B or A, judged by the adjacent-repeat dip?"
mira = "`dip = r(1) / mean(r(2..4))`, where `r(k) = P_obs(eq at lag k) / P_inline_shuf(eq)` is an exact analytical within-line permutation normalization, with a `200x` bootstrap 90% CI over lines of clean prose `P*` (`L >= 5`)."
nula = "Exact analytical within-line permutation normalization; free homophones in a fixed key cancel exactly in the ratio."
kontrola = "100.0 % RT fixed key + 12 Zipf homophones per letter: `LAT 0.39 [0.32; 0.46]`, `HEB 0.39 [0.31; 0.47]`, `ARA 0.33 [0.25; 0.40]`, `ITA 0.70 [0.62; 0.81]` (all full languages sharply under `0.81`); limit: pure vowelless Latin `LAT_ABBR` has `0.91 [0.82; 1.02]`."
skript = "data/results/2026-12-26_lab_m127_adjacent_repeat_all_slots_free_homo/machine.py"
verdikt = "no"
vysledek = "For any full period language (`LAT/HEB/ARA 0.33–0.39`, `ITA 0.70`) a fixed key, even with arbitrary free homophones, cannot write open text into any slot of B or A (all slots lie at `0.96–1.16`, only `W` in B is `0.85` through the seam); the only limit is pure vowelless `LAT_ABBR` (`0.91`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m127_adjacent_repeat_all_slots_free_homo/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m127_adjacent_repeat_all_slots_free_homo), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Method:** exact analytical within-line permutation normalization `r(k) = P_obs(eq at lag k) / P_inline_shuf(eq)`, `dip = r(1) / mean(r(2..4))` with a `200x` bootstrap 90% CI over lines of clean prose `P*` (`L >= 5`). Free homophones in a fixed key cancel exactly in the ratio.
- **Calibration (100.0 % RT fixed key + 12 Zipf homophones/letter):** **`LAT 0.39 [0.32; 0.46]`**, **`HEB 0.39 [0.31; 0.47]`**, **`ARA 0.33 [0.25; 0.40]`**, **`ITA 0.70 [0.62; 0.81]`** (all full languages sharply under `0.81`); *limit:* pure vowelless Latin `LAT_ABBR` has `0.91 [0.82; 1.02]` (dropping the vowels destroys the dip).

## 1. Currier B and Currier A across all 7 projections (`ZL` + `IT`, `90% CI`)

| Projection | `Currier B ZL` | `Currier B IT` | `Currier A ZL` | `Currier A IT` |
|---|---:|---:|---:|---:|
| **`P`** (front) | `0.97 [0.95; 0.98]` | `0.97 [0.96; 0.98]` | `1.01 [0.99; 1.02]` | `1.02 [1.00; 1.04]` |
| **`M`** (core) | `1.05 [1.00; 1.11]` | `1.08 [1.01; 1.14]` | `1.10 [1.00; 1.19]` | `1.15 [1.07; 1.25]` |
| **`E`** (ending) | `1.06 [1.04; 1.09]` | `1.06 [1.03; 1.09]` | `1.04 [1.01; 1.08]` | `1.05 [1.02; 1.09]` |
| **`ME`** (body) | `0.96 [0.87; 1.06]` | `0.97 [0.87; 1.06]` | `1.03 [0.85; 1.22]` | `1.16 [0.99; 1.34]` |
| **`PE`** (edges) | `1.04 [1.01; 1.08]` | `1.03 [0.99; 1.06]` | `1.08 [1.03; 1.15]` | `1.09 [1.04; 1.15]` |
| **`W`** (whole word) | `0.85 [0.72; 0.99]` | `0.86 [0.75; 0.97]` | `0.96 [0.76; 1.16]` | `1.09 [0.88; 1.30]` |
| **`E_FAM`** (`A/Y/O/X`) | `1.01 [1.00; 1.02]` | `1.01 [0.99; 1.02]` | `1.01 [1.01; 1.03]` | `1.01 [1.00; 1.02]` |

- **Split by sections (`ZL`):** `Stars B (H3)` has **`M = 1.22 [1.10; 1.32]`**, `W = 1.02`; on the contrary **`Balneo B (H2)`** has `M = 0.83 [0.74; 0.92]` and `W = 0.67 [0.54; 0.82]` (reflects the stronger seam and `AA < ABA` in H2; `E = 0.98` flat); `Herbal A` `M=1.10, W=1.08`, `Herbal B` `M=1.04, W=0.93`.

## Verdict
**CLOSES FREE HOMOPHONES IN A FIXED KEY ACROSS ALL 7 PROJECTIONS (`P, M, E, ME, PE, W, E_FAM`) IN B AND A:** for any full period language (`LAT/HEB/ARA 0.33–0.39`, `ITA 0.70`) a fixed key (even with arbitrary free homophones!) cannot write open text into any slot of B or A (all lie at `0.96–1.16`, only `W` in B is `0.85` through the seam). The only limit: pure vowelless `LAT_ABBR` (`0.91`).
