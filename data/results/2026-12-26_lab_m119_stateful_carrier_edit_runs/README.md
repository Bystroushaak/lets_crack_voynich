# M119 (Task 39): Stateful `Carrier + Edit` in runs of the same carrier stem (`e`-count, `i`-count, `-eody ↔ -edy`) in clean prose `P*` (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m119_stateful_carrier_edit_runs"
rodina = "astrolab_lab"
co = "Test of a stateful `Carrier + Edit` along runs of the same carrier stem in clean prose of Currier B, on three axes (`e`-count, `i`-count, the `o` insert `-eody ↔ -edy`)."
otazka = "Does the edit value (`e`, `i`, `o` insert) of a carrier stem stick, drift or carry information from one occurrence of the same stem to the next in a paragraph?"
mira = "`T1_STICK`, `T2_DRIFT` and `T3_MI_mb` (z, p/200) along runs of the same carrier stem (`same_carrier`) and across different stems (`diff_carrier`)."
nula = "200x permutation of the edit values inside every paragraph and carrier stem (keeps the exact count of `e=1/2/3`, `i=1/2/3`, `-edy/-eody` for every stem in the paragraph)."
kontrola = "2x 100.0 % RT plants: `PLANT_MARKOV` (memory `0.45`: `e` `T1 +4.85, z=+9.8, 0/200`, `T3 +96.05 mbit, 0/200`; `o` `T1 +0.51, z=+2.5, 1/200`) and `PLANT_DECAY` (decay `3→2→1`: `T2_DRIFT +5.32, z=+5.3, 0/200`)."
skript = "data/results/2026-12-26_lab_m119_stateful_carrier_edit_runs/machine.py"
verdikt = "no"
vysledek = "A stateful `Carrier + Edit` in runs of the same carrier stem is a clean zero on all three axes in Currier B (`ZL`+`IT` and the anchors `f66r/f85r1/f57r`; `p = 9–197/200`); the only significant trend lives between different stems across the line/paragraph (`diff_carrier` `T2_DRIFT`: decrease of `ee` `+0.73, 1/200` and of `-eody → -edy` `+0.98/+1.00, 0/200` with `T3_MI` zero)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m119_stateful_carrier_edit_runs/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m119_stateful_carrier_edit_runs), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** clean prose blocks `P*` of Currier B (`BODY` lines `ri >= 1`; `ZL` + `IT` + anchors `f66r/f85r1/f57r`). Null: `200x` permutation of the edit values inside every paragraph and carrier stem (keeps the exact count of `e=1/2/3`, `i=1/2/3`, `-edy/-eody` for every stem in the paragraph).
- **Calibration (2x 100.0 % RT plants):** `PLANT_MARKOV` (memory `0.45`: `e` `T1 +4.85, z=+9.8, 0/200`, `T3 +96.05 mbit, 0/200`; `o` `T1 +0.51, z=+2.5, 1/200`) and `PLANT_DECAY` (decay `3→2→1`: `T2_DRIFT +5.32, z=+5.3, 0/200`).

| Corpus / Axis / Scope | `N_pr` | `T1_STICK (z, p/200)` | `T2_DRIFT (z, p/200)` | `T3_MI_mb (z, p/200)` |
|---|---:|---:|---:|---:|
| **`PLANT_MARKOV` (`e` / `o` same)** | `1925/1227` | **`+4.85 (0)` / `+0.51 (1)`** | `+0.27 / -0.51` | **`+96.05 (0)` / `+12.58 (7)`** |
| **`PLANT_DECAY` (`e` same)** | `1901` | `-4.19 (200)` | **`+5.32 (+5.3, 0)`** | `+2.63 (31)` |
| **`CURRIER_B_ZL / IT` (`e` same)** | `1901/1863` | `+0.88/+0.84 (11–12)` | `+0.12/+0.41 (138–184)` | `+8.46/+8.76 (14–15)` |
| **`CURRIER_B_ZL / IT` (`i` same)** | `957/949` | `-0.44/-0.20 (115–149)` | `-0.08/+0.05 (197)` | `-3.91/-1.69 (113–131)` |
| **`CURRIER_B_ZL / IT` (`o` same)** | `1227/1207` | `+0.06/+0.38 (12–97)` | `-0.05/-0.30 (125–191)` | `+0.24/+4.09 (9–92)` |
| `CURRIER_B_ZL / IT` (`e` diff) | `6937/6934` | `+0.83/+1.05 (5–10)` | **`+0.73/+0.73 (1)`** | `+2.23/+2.56 (4)` |
| `CURRIER_B_ZL / IT` (`o` diff) | `2585/2575` | `+0.61/+0.54 (5)` | **`+0.98/+1.00 (0)`** | `+1.73/-0.30 (64–97)` |
| `ANCH f66/85/57` (`e` same / `o` diff) | `33 / 92` | `-2.14 (169) / +2.52 (44)` | `-13.05 (42) / +3.22 (54)` | `+5.21 (75) / +24.6 (41)` |

## Verdict
**FAILED:** a stateful `Carrier + Edit` in runs of the same carrier stem (`same_carrier`) is a **clean zero** on all three axes (`e`-count, `i`-count and the `o` insert `-eody ↔ -edy`) in Currier B (`ZL`+`IT` and on the anchors `f66r/f85r1/f57r`; `p = 9–197/200`). The only significant trend lives between *different* stems across the line/paragraph (`diff_carrier` `T2_DRIFT`: the known decrease of `ee` `+0.73, 1/200` and a mild decrease of `-eody → -edy` `+0.98/+1.00, 0/200` with `T3_MI` zero).
