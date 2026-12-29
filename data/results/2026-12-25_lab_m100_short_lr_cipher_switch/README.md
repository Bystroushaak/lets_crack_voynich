# M100 (decipherment): Do short `-l/-r` pairs work as a switch, reset or filler of the cipher?

```toml
datum = "2026-12-25"
jmeno = "lab_m100_short_lr_cipher_switch"
rodina = "astrolab_lab"
co = "A test of three roles of short `-l/-r` pairs (mode switch, wheel reset, filler nulls) in clean prose of Currier B, with three 100 % RT Latin calibration plants."
otazka = "Do short `-l/-r` pairs (`dar ol`, `ar al`, `dal dol`, `qol qol`) work as a switch of the ring/mode, as a reset of the wheel in the middle of a line, or as filler nulls hiding a Latin stream behind them?"
mira = "`JumpL1` (mode switch), `W1_dep` / `BG_dep` (wheel reset), and the change of `MI_W`, `MI_M` and `STEP4` after deleting the `-l/-r` pairs (filler), in clean prose `P*` without circles, `ZL` + `IT`."
nula = "`200x` paired control of the one-word `-l/-r`."
kontrola = "3x 100 % RT Latin calibration: `PLANT_LR_SWITCH` (`JumpL1 +0.785 (0/200)`), `PLANT_LR_RESET` (`W1_dep +6.80 % (0/200)`, `BG_dep +0.79 % (0/200)`), `PLANT_LR_SPACER` (after deleting `-l/-r`: `MI_W +198.9 mb`, `MI_M +43.8 mb`, `STEP4 = 2394/5715`)."
skript = "data/results/2026-12-25_lab_m100_short_lr_cipher_switch/machine.py"
verdikt = "no"
vysledek = "Short `-l/-r` pairs work neither as a ring/mode switch (`JumpL1 -0.004 / +0.009`, `102/200` and `94/200`), nor as a reset of the wheel in the middle of a line (`W1_dep -0.52/-0.55 %`), nor as filler nulls (deleting `9.5 %` of `-l/-r`: `dMI_W -12.3/-13.8`, `S4 0/14, 0/12`)."
fakta = []
skripty = ["data/results/2026-12-25_lab_m100_short_lr_cipher_switch/machine.py"]
soubory = ["data/results/2026-12-25_lab_m100_short_lr_cipher_switch/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m100_short_lr_cipher_switch), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Run:** `2026-12-25` | **Code:** `machine.py` | **Output:** `run.txt` | **Author:** `neon_astrolab`

## Anchor and 3x 100 % RT Latin calibration (`ZL` + `IT`, clean prose `P*` without circles)
- Anchors from the scans: `f66r.68` `daiin daiin | [dal dol] | cheody dairaly`, `f85r1.14` `cheedy otaiin | [dar al] | odaiiin`.
- **`PLANT_LR_SWITCH`** (100 % RT, `21 408` signs, a `-l/-r` pair switches the ring `qo/edy ↔ o/aiin`): `JumpL1 +0.785 (0/200)`.
- **`PLANT_LR_RESET`** (100 % RT, `21 552` signs, a `-l/-r` pair resets the 2-disc wheel in the middle of a line): `W1_dep +6.80 % (0/200)`, `BG_dep +0.79 % (0/200)`.
- **`PLANT_LR_SPACER`** (100 % RT, `17 217` signs, `-l/-r` are inserted nulls): after deleting `-l/-r` `MI_W +198.9 mb`, `MI_M +43.8 mb`, `STEP4 = 2394/5715` jump out.

## Result on clean prose of Currier B (`ZL` / `IT`, `200x` paired control of the one-word `-l/-r`)
| Role for decipherment | `PLANT` calibration | `CURRIER_B_ZL` | `CURRIER_B_IT` | Verdict |
|---|---|---|---|---|
| **1. Mode switch (`JumpL1`)** | `+0.785 (0/200)` | `-0.004 (102/200)` | `+0.009 (94/200)` | **Failed** (no jump before/after) |
| **2. Wheel reset (`W1_dep / BG_dep`)** | `+6.80 / +0.79 % (0/200)` | `-0.52 / +0.00 % (182/112)` | `-0.55 / -0.02 % (184/200)` | **Failed** (no depth after a pair) |
| **3. Fillers / nulls (delete `9.5 %` of `-l/-r`)** | `dMI_W +199, dMI_M +44 mb` | `dMI_W -12.3, dMI_M -5.4, S4 0/14` | `dMI_W -13.8, dMI_M -7.5, S4 0/12` | **Failed** (deleting unmasks nothing) |

## Conclusion for decipherment
- Short `-l/-r` pairs (`dar ol`, `ar al`, `dal dol`, `qol qol`) **do not work** as a switch of the ring/mode, as a reset of the wheel in the middle of a line, or as filler nulls hiding a Latin stream behind them (`q-` after them keeps the common `-l/-r` seam `5.2–5.4 %`, the `k/t` jump changes sign between ZL `-3.4` and IT `+4.9`).
