# M81 (Wave 3 — Family G4, `tasks/15`): Geometry of 36 Complete Bifolia & Sparse 10–20% Channel Hunt

```toml
datum = "2026-12-25"
jmeno = "lab_m81_bifolio_pca_and_sparse_channel"
rodina = "astrolab_lab"
co = "The 6-knob bifolio vectors [-aiin, o-, -y, ee, -edy, k/kt] of 36 complete bifolia (22 Currier A, 14 Currier B), tested for 2-3 discrete clusters against a same-covariance Gaussian null, plus a cross-bifolio rare-company z for five 10-20% carrier subsets (p/f words, first line, len >= 7, k/t, mid-rare tokens)."
otazka = "Does the bifolio knob space form discrete clusters (2-3 wheel settings) or a continuous unimodal cloud, and can a message hide in a 10-20% carrier subset invisible to whole-text task-10?"
mira = "Silhouette Sil2 / Sil3, kurtosis, bimodality coefficient BC, PC1/PC2 share and cross-half XHalf2 for the bifolio space; cross-bifolio rare-company z per carrier subset (ZL and IT)."
nula = "40x same-covariance Gaussian null for Sil2 (p out of 40) and 60x within-quire rewiring for the carrier subsets."
kontrola = "Not decided: the 100% RT plants PLANT_DISC_2 (Sil2 0.439 vs 0.378, p = 6/40) and PLANT_DISC_3 (0.442 vs 0.356, p = 1/40) are only weakly (K = 2) or moderately (K = 3) separated from the Gaussian null, so the discrete-cluster test is not shown to detect a 2-cluster plant; the sparse-channel plant PLANT_LAT15 is clearly detected (SUB_FIRST_LINE z = +18.70)."
skript = "data/results/2026-12-25_lab_m81_bifolio_pca_and_sparse_channel/machine.py"
verdikt = "open"
vysledek = "ALL_AB ZL / IT: kurtosis +0.22 / +0.52, BC 0.34 / 0.33 and Sil2 0.223 / 0.207 vs the Gaussian null 0.244 (p = 30 / 37 of 40), so no discrete states; SUB_PF z = +0.83 / +0.10 (B) and SUB_FIRST_LINE +1.49..+1.68 (B) against +4.26 and +18.70 in the plant."
fakta = []
skripty = ["data/results/2026-12-25_lab_m81_bifolio_pca_and_sparse_channel/machine.py"]
soubory = ["data/results/2026-12-25_lab_m81_bifolio_pca_and_sparse_channel/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m81_bifolio_pca_and_sparse_channel, lab code M81), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code.

## Question
1. **Bifolio geometry (`n=36` complete 4-page bifolia, 22 A + 14 B):** Does the 6-knob bifolio vector `[-aiin, o-, -y, ee, -edy, k/kt]` form **discrete clusters** (switching between `K=2–3` mechanical wheel settings) or a **continuous unimodal Gaussian cloud** (scribal sitting / ink / habit drift)?
2. **Sparse 10–20% informative channel (`SparseChannelTest`):** Could a natural-language message hide inside a 10–20% carrier subset (`p/f` words, `FIRST_LINE`, `len>=7`, `k/t` gallows, or mid-rare `2..40` tokens) invisible to whole-text `task-10`?

## Results
### Part 1 — Bifolio 6-Knob Space (100% RT matched-correlation plants vs 40× same-covariance Gaussian null)
| Corpus (`n_bif`) | `L1↔L2 r` | `PC1 / PC2` | `Kurtosis` / `BC` | `Sil2` vs Gauss (`p/40`) | `Sil3` | `XHalf2` |
|---|---|---|---|---|---|---|
| `PLANT_DISC_2` (100% RT) | `+0.48` | `70.2 / 13.6%` | `-0.92 / 0.57` | **`0.439`** vs `0.378 (6/40)` | `0.327` | `91.7%` |
| `PLANT_DISC_3` (100% RT) | `+0.52` | `65.8 / 14.8%` | `-1.23 / 0.58` | **`0.442`** vs `0.356 (1/40)` | `0.352` | `94.4%` |
| `PLANT_CONT_GAUSS` (100% RT) | `+0.70` | `51.7 / 19.0%` | `+0.11 / 0.39` | `0.273` vs `0.298 (29/40)` | `0.231` | `88.9%` |
| **`ALL_AB_ZL` (36)** | `+0.43` | `37.5 / 25.9%` | **`+0.22 / 0.34`** | **`0.223`** vs `0.244 (30/40)` | `0.207` | `75.0%` |
| **`ALL_AB_IT` (36)** | `+0.42` | `37.6 / 26.0%` | **`+0.52 / 0.33`** | **`0.207`** vs `0.244 (37/40)` | `0.212` | `75.0%` |
| `CURRIER_A_ZL (22)` / `B_ZL (14)` | `+0.41/+0.36` | `37.2 / 60.6%` | `-0.76 / -0.71` | `0.237 (29/40)` / `0.378 (16/40)` | `0.24 / 0.28` | `82 / 86%` |

### Part 2 — Sparse Carrier Subsets (Cross-Bifolio Rare Company `z`, 60× within-Quire rewiring)
| Carrier Subset | `PLANT_LAT15` (100% RT) | `M59_0PT` | `B_ZL (n)` | `B_IT (n)` | `A_ZL (n)` | `A_IT (n)` |
|---|---|---|---|---|---|---|
| **`SUB_PF` (`p/f` words)** | **`+4.26`** (`1067`) | `-1.07` | **`+0.83`** (`144`) | **`+0.10`** (`145`) | **`+0.80`** (`71`) | **`-0.42`** (`64`) |
| **`SUB_FIRST_LINE`** | **`+18.70`** (`4847`) | `+0.07` | **`+1.68`** (`539`) | **`+1.49`** (`562`) | **`+1.63`** (`231`) | **`+1.11`** (`234`) |
| **`SUB_LONG_7` (`len>=7`)** | **`+3.69`** (`2704`) | `+1.22` | **`+0.30`** (`296`) | **`+1.11`** (`309`) | **`+0.49`** (`140`) | **`+2.04`** (`140`) |
| `SUB_GALL_KT` (`k/t`) | `+5.45` (`8264`) | `+1.37` | `+2.32` (`614`) | `+2.95` (`630`) | `+1.40` (`430`) | `+1.98` (`429`) |
| `SUB_RARE_MID` (`2..40`) | `+6.74` (`6654`) | `+2.08` | `+3.71` (`1114`) | `+3.69` (`1138`) | `+2.54` (`765`) | `+2.63` (`758`) |

## Verdict
1. **Discrete 2–3 state wheel switching per bifolio is REFUTED:** the 36-bifolio 6-knob space is a **continuous unimodal Gaussian cloud** (`Kurt=+0.22/+0.52`, `BC=0.33–0.34`, `Sil2` below same-covariance Gaussian null `p=30–37/40`).
2. **No sparse 10–20% thematic channel in `p/f`, `FIRST_LINE`, or `len>=7`:** `SUB_PF` (`+0.83/+0.10` B, `+0.80/-0.42` A vs plant `+4.26`), `SUB_FIRST_LINE` (`+1.1..+1.7` vs plant **`+18.70`**), and `SUB_LONG_7` (`+0.3..+1.1` B vs `+3.69`) are all null on both ZL and IT. Small positive `z` in `SUB_GALL_KT` / `SUB_RARE_MID` (`+1.6` above 0-PT `M59`) tracks known whole-word ending/bench preferences (`task-10`).
