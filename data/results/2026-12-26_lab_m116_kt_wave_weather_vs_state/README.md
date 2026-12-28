# M116 (Task 32): Dissection of the smooth `k/t` wave (`RESID_r` in B) — independent of the 4 weather knobs and carried across different prefixes `qo-(r) → o-(r+1)`

```toml
datum = "2026-12-26"
jmeno = "lab_m116_kt_wave_weather_vs_state"
rodina = "astrolab_lab"
co = "Dissection of the smooth lag-1 `k/t` wave in clean prose of Currier B: is it an artefact of the four weather knobs, and is it carried across different prefixes."
otazka = "Is the smooth `k/t` wave in B (and especially in `BALNEO`) an artefact of the 4 weather knobs, and does it carry from `qo-` words of line r to `o-` words of line r+1?"
mira = "Lag-1 wave of all 5 knobs and the multivariate residual of `k/t` after the 4 knobs (`RESID_4KNOB`, `R2_4k`), and the transfer `qo-(r)→o-(r+1)`; `ex_r (z, p/300)`."
nula = "300x `probes.dealt_places_noself`."
kontrola = "2x 100 % RT plants: `PLANT_COUPLED` (`k/t` driven by `o-/qo- + -edy`: `RESID_4KNOB -0.002, 156/300` is a null) and `PLANT_INDEP_KT` (independent AR(1) `k/t` wave: `RESID_4KNOB +0.078, 2/300` survives)."
skript = "data/results/2026-12-26_lab_m116_kt_wave_weather_vs_state/machine.py"
verdikt = "holds"
vysledek = "In `BODY` paragraphs of B 3 of the 5 knobs wave (`k/t`, `ee`, `-edy`); the smooth `k/t` wave is not an artefact of the 4 knobs (`R2_4k = 0.017-0.020`, `RESID_4KNOB +0.105/+0.114, 0/300`; `BALNEO` `+0.141/+0.143, 0/300`; in `STARS` it falls to a null `43-59/300`) and `k/t` in `qo-` words of line `r` predicts `o-` words of line `r+1` (`+0.104/+0.108`, p = 5/300 ZL, 1/300 IT)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m116_kt_wave_weather_vs_state/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m116_kt_wave_weather_vs_state), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** clean prose blocks `P*` of Currier B (`BODY` lines `ri >= 1`, paragraphs with ≥ 4 body lines; `ZL` + `IT`, total + `BALNEO` + `STARS`). Null: `300x probes.dealt_places_noself`.
- **Calibration (2x 100 % RT plants):** `PLANT_COUPLED` (`k/t` driven by `o-/qo- + -edy`: `RAW +0.183, 0/300`, `R2_4k=0.278` → `RESID_4KNOB -0.002, 156/300` null); `PLANT_INDEP_KT` (independent AR(1) `k/t` wave: `R2_4k=0.009`, `RESID_4KNOB +0.078, 2/300` survives).

## 1. Lag-1 wave of all 5 weather knobs & multivariate residual of `k/t` (`ex_r (z, p/300)`)

| Corpus (`P*`) | `k/t RAW` | `o-/qo-` | `ee` | `-edy` | `R2_4k` | **`k/t RESID_4KNOB`** | **`qo-(r)→o-(r+1)`** |
|---|---:|---:|---:|---:|---:|---:|---:|
| `PLANT_INDEP_KT` | `+0.082 (2)` | `+0.032 (43)` | `+0.013 (99)` | `+0.036 (38)` | `0.009` | **`+0.078 (2)`** | `+0.074 (11)` |
| `PLANT_COUPLED` | `+0.183 (0)` | `+0.352 (0)` | `+0.033 (45)` | `+0.407 (0)` | `0.278` | `-0.002 (156)` | `+0.167 (0)` |
| **`CURRIER_B_ZL`** | **`+0.104 (1)`** | `-0.004 (158)` | **`+0.132 (0)`** | **`+0.078 (2)`** | `0.020` | **`+0.105 (+3.4, 0)`** | **`+0.104 (+2.4, 5)`** |
| **`CURRIER_B_IT`** | **`+0.114 (0)`** | `+0.020 (73)` | **`+0.144 (0)`** | **`+0.082 (3)`** | `0.017` | **`+0.114 (+3.8, 0)`** | **`+0.108 (+2.4, 1)`** |
| **`BALNEO_ZL / IT`** | `+0.128/+0.127 (0–1)` | `+0.016/+0.056` | `+0.147/+0.149 (0)` | `+0.084/+0.095 (6–7)` | `0.03` | **`+0.141/+0.143 (0)`** | `+0.087/+0.086 (24–35)` |
| `STARS_ZL / IT` | `+0.083/+0.109 (10–26)` | `-0.066/-0.077` | `+0.122/+0.173 (3–15)` | `+0.133/+0.088 (6–26)` | `0.07` | `+0.050/+0.063 (43–59)` | `+0.087/+0.052 (39–81)` |

## Verdict
1. **In `BODY` paragraphs of B 3 of the 5 knobs wave (`k/t`, `ee`, `-edy`), while `o-/qo-` and `-aiin` are zero at lag 1 throughout B.**
2. **The smooth `k/t` wave in B (and especially in `BALNEO`) is NOT an artefact of the 4 weather knobs:** `R2_4k = 0.017–0.020`, `RESID_4KNOB` unchanged (**`+0.105/+0.114, 0/300`**; `BALNEO` **`+0.141/+0.143, 0/300`**), whereas in `STARS` it falls to zero after subtracting the 4 knobs (`43–59/300`).
3. **Transfer across zero word overlap and different prefixes:** throughout B, `k/t` in `qo-` words of line `r` predicts the state of `k/t` in `o-` words of line `r+1` (**`+0.104/+0.108, p = 5/300 ZL, 1/300 IT`**; the other way `o-→qo-` `+0.052/+0.079, 31/8`).
