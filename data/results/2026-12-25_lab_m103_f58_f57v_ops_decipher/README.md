# M103 (Task 27): Direct reading of clean prose of `f58r/f58v` (neighbour of `f57v`) and of `f66r`/`f85r1` through the 4 rings of `f57v` and a table of operations of unwritten signs

```toml
datum = "2026-12-25"
jmeno = "lab_m103_f58_f57v_ops_decipher"
rodina = "astrolab_lab"
co = "Direct reading of clean prose of `f58r+f58v`, `f66r` and `f85r1` through the literal 4 rings of `f57v` and a table of operations of unwritten signs, against a pure circular rotation of the rings."
otazka = "Does the literal `f57v` machine with its four rings, zero mark and table of operations of unwritten signs read the neighbouring `f58r/f58v` or the clean pages `f66r`/`f85r1`?"
mira = "`CovGlob%`, `CovStep%`, `H_parse` and `H2_steps` of the clean prose through `F57vOpsWheelMachine` (`M3_FULL_OPS`), plus an ablation of the table of operations across the modes `M0..M3`."
nula = "300x pure circular rotation of the rings `R1, R3, R4` (keeps the exact uneven gaps of `R4` without the `DEALT` distortion)."
kontrola = "`assert read(write(x)) == x` on 1 000 symbols of medieval Latin (`probes.load_latin_stream`) for all 4 modes of operations (`M0_STATIC`, `M1_V_FLIP`, `M2_V_SWITCH`, `M3_FULL_OPS`), 100.0 % RT; `PLANT_F57V_100` and `PLANT_F57V_35` at 0/300."
skript = "data/results/2026-12-25_lab_m103_f58_f57v_ops_decipher/machine.py"
verdikt = "no"
vysledek = "The literal 4 rings of `f57v` (zero mark `308.55°`, slicing of 1-4 signs, table of operations) read neither `f58r/f58v` (`H_parse p = 131–148/300`, `CovStep` worse than the rotated wheel, `296–299/300`) nor `f66r`/`f85r1` (`p = 136–179/300`); the plant is caught at 0/300 already at 35 % strength."
fakta = []
skripty = ["data/results/2026-12-25_lab_m103_f58_f57v_ops_decipher/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m103_f58_f57v_ops_decipher), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** clean prose blocks `P*` on `f58r+f58v` (`753/732` words), `f66r` (`294/297`) and `f85r1` (`347`), `ZL` + `IT`; the literal 4 rings of `f57v` (`data/f57v_wheel.json`, zero mark `Q0 = 308.55°`, 10 `v`-beaks, slicing of `1–4` signs in a window of `±14°`).
- **Machine (`F57vOpsWheelMachine`, 100.0 % RT across `M0..M3`):** verified `assert read(write(x)) == x` on `1 000` symbols of medieval Latin (`probes.load_latin_stream`) for all 4 modes of operations (`M0_STATIC`, `M1_V_FLIP`, `M2_V_SWITCH`, `M3_FULL_OPS`).
- **Null:** `300x` **pure circular rotation** of the rings `R1, R3, R4` (keeps the exact uneven gaps of `R4` without the `DEALT` distortion!).

## 1. Literal `f57v` (`M3_FULL_OPS`) vs `300x` pure circular rotation (`ZL` + `IT`)

| Corpus (`P*` prose) | `N` | `CovGlob% (ex, p/300)` | `CovStep% (ex, p/300)` | `H_parse (ex, p/300)` | `H2_steps (ex, p/300)` |
|---|---:|---:|---:|---:|---:|
| **`PLANT_F57V_100`** (100 % RT) | `753` | **`100.0% (+29.20, 0)`** | **`70.3% (+32.61, 0)`** | **`5.480 (-2.267, 0)`** | `3.202 (+0.351, 299)` |
| **`PLANT_F57V_35`** (35 % RT) | `753` | **`60.2% (+11.62, 0)`** | **`34.8% (+7.57, 0)`** | **`8.302 (-0.740, 0)`** | `2.874 (+0.266, 293)` |
| **`f58r+f58v (ZL)`** | `753` | `40.6% (+2.53, 15)` | **`18.9% (-4.02, 299)`** | **`9.641 (+0.009, 148)`** | `2.309 (-0.075, 88)` |
| **`f58r+f58v (IT)`** | `732` | `38.4% (+2.28, 21)` | **`18.0% (-3.28, 296)`** | **`9.765 (-0.002, 131)`** | `2.113 (-0.223, 22)` |
| **`f66r (ZL / IT)`** | `294/297` | `34.4/36.0% (176/136)` | `18.4/19.9% (194/161)` | `9.933/9.814 (179/139)` | `1.858/1.867 (195/157)` |
| **`f85r1 (ZL)`** | `347` | `34.0% (-0.42, 192)` | `22.8% (+0.88, 104)` | `9.816 (-0.008, 136)` | `1.984 (+0.033, 181)` |

## 2. Ablation of the table of operations of unwritten signs (`H_parse / H2_steps`)
- `PLANT_F57V_100`: `M0_STATIC 5.635` → **`M3_FULL_OPS 5.480` (`CovStep 65.1 → 70.3 %`)** — the operations shorten the code length.
- `f58r+f58v (ZL / IT)` & `f66r (ZL)`: `M0_STATIC 9.522 / 9.667 / 9.851` → **`M3_FULL_OPS 9.641 / 9.765 / 9.933`** (adding the operations of unwritten signs `v, @169;v, @170;..@172;` makes the reading **worse**!).

## Verdict
**FAILED (calibrated to `0/300` already at 35 % strength):** the literal 4 rings of `f57v` with the zero mark `308.55°`, slicing of `1–4` signs and the table of operations of unwritten signs read neither the immediate neighbour `f58r/f58v` (`H_parse p = 131–148/300`, `CovStep` worse than the rotated wheel `296–299/300`), nor `f66r`/`f85r1` (`p = 136–179/300`).
