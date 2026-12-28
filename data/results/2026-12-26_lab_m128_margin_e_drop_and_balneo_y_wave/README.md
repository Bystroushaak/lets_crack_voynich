# M128: Whole-manuscript (A+B) drop of the `e` run before an obstacle and outside `-y` (`E_NON_Y`) + collapse of the `-y` wave without `k/t` on `DIFF_WORD` (`ZL` + `IT`)

```toml
datum = "2026-12-26"
jmeno = "lab_m128_margin_e_drop_and_balneo_y_wave"
rodina = "astrolab_lab"
co = "Two parts: a length-matched comparison of the line end and the position before a drawing against the line interior, split by `-y` and non-`-y` words; and a dissection of the `-y` wave on words without `k/t` in `BALNEO`."
otazka = "Is the drop of `e` before an obstacle limited to words in `-y` and to the `-y→q-` seam, and is the `-y` wave without `k/t` in `BALNEO` more than a repetition of the same word?"
mira = "Part 1: `E_ALL`, `E_IN_Y` (`-edy/-ey/-eody`) and `E_NON_Y` (`keol/teor/cheol/chedar…`) observed against expected at `END` and `BRK` (`<->`) vs `MID`, z. Part 2: the lag-1 `-y` wave on `ALL_NONKT` and `DIFF_WORD` and the transfer `ch/sh → non-bench`, p/300."
nula = "Part 1: length-matched `MID`. Part 2: `300x dealt_places_noself`."
kontrola = "Part 1 calibration 100 % RT: `PLANT_DROP_ALL_E` (`E_IN_Y -15.6, E_NON_Y -7.6`) vs `PLANT_DROP_Y_ONLY` (`E_IN_Y -15.6, E_NON_Y -1.8`)."
skript = "data/results/2026-12-26_lab_m128_margin_e_drop_and_balneo_y_wave/machine.py"
verdikt = "partly"
vysledek = "The drop of `e` before an obstacle is whole-manuscript (A and B) and not only a `-y→q-` seam effect (in Currier A `E_NON_Y z = -6.5/-6.7` at `END`, `-3.9/-3.6` before `<->`); the `-y` wave without `k/t` in `BALNEO` is only a repetition of the same word (`DIFF_WORD` `p = 39–66/300`, transfer `ch/sh → non-bench` `132–237/300`)."
fakta = []
skripty = ["data/results/2026-12-26_lab_m128_margin_e_drop_and_balneo_y_wave/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-26_m128_margin_e_drop_and_balneo_y_wave), author neon2, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-25_lab_m80_two_layer_clock_cipher`.

- **Part 1 (follows `2026-12-26_lab_margin_ledger`):** a length-matched comparison of the line end (`END`) and the position before a drawing (`BRK`, `<->`) against the line interior (`MID`), split into `E_IN_Y` (`-edy/-ey/-eody`) vs `E_NON_Y` (`keol/teor/cheol/chedar…`, without `-y`). Calibration 100 % RT: `PLANT_DROP_ALL_E` (`E_IN_Y -15.6, E_NON_Y -7.6`) vs `PLANT_DROP_Y_ONLY` (`E_IN_Y -15.6, E_NON_Y -1.8`).

| Corpus / Hand / Position | `N` | `E_ALL obs/exp (z)` | `E_IN_Y obs/exp (z)` | `E_NON_Y obs/exp (z)` |
|---|---:|---:|---:|---:|
| `CURRIER_B_ZL / IT \| END` | `1982/1958` | `20.3/36.9 (-18.6)` / `19.6/35.7 (-18.1)` | `13.3/28.0 (-16.5)` / `-16.1` | **`7.1/9.0 (-3.1)` / `6.6/8.5 (-3.1)`** |
| `CURRIER_B_ZL / IT \| BRK` | `214/213` | `19.2/32.4 (-5.2)` / `19.2/31.8 (-4.8)` | `14.0/24.3 (-4.1)` / `-4.0` | `5.1/8.1 (-1.7)` / `5.2/7.4 (-1.3)` |
| `HAND2_B / HAND3_B \| END` | `1049/815` | `21.0/35.2 (-11.9)` / `18.3/38.4 (-14.2)` | `-11.6` / `-12.0` | `5.7/6.1 (-0.5)` / **`8.2/11.5 (-3.0)`** |
| **`CURRIER_A_ZL / IT \| END`** | `1314/1297` | **`11.5/26.0 (-13.1)` / `11.1/25.2 (-12.8)`** | `4.8/13.6 (-9.7)` / `-9.2` | **`6.7/12.4 (-6.5)` / `6.5/12.4 (-6.7)`** |
| **`CURRIER_A_ZL / IT \| BRK`** | `518/555` | **`12.2/22.7 (-6.3)` / `15.1/22.1 (-4.4)`** | `6.6/12.1 (-4.0)` / `-1.9` | **`5.6/10.7 (-3.9)` / `6.3/10.8 (-3.6)`** |

- **Part 2 (dissection of the `-y` wave on words without `k/t` in `BALNEO` from M122, `300x dealt_places_noself`):**
  - `ALL_NONKT` replicates M122 (`BALNEO_ZL +0.109, 3/300`, `B_ZL +0.072, 3/300`), **BUT** on **`DIFF_WORD`** it falls to zero (`BALNEO +0.29/+0.40 pp, p=39–66/300`; `B +0.13/+0.24, 46–83/300`) and the cross transfer across different prefixes **`ch/sh → non-bench`** is negative/zero (`BALNEO -0.042/+0.008, 132–237/300`; `B -0.049/-0.023, 225–279/300`).

## Verdict
1. **The drop of `e` before an obstacle (`END` and `<->`) is whole-manuscript (A and B) and does not belong only to the `-y→q-` seam:** in Currier A (`H1`, where the `-y→q-` seam is missing) half of the non-`-y` words with `e` fall before `END` and `<->` (`E_NON_Y z = -6.5/-6.7` at `END`, `-3.9/-3.6` before `<->`), likewise in B `H3` (`-3.0`).
2. **Unlike the `k/t` wave (M116), the `-y` wave without `k/t` (M122) is only a repetition of the same word:** it vanishes on `DIFF_WORD` and on cross prefixes (`p = 39–279/300`). The only true cross-prefix wave in B remains `k/t`.
