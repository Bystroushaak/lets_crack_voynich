# M115: Abbreviated medieval Latin, 2-state `TOGGLE` automata and an autopsy of the `k/t` wave

```toml
datum = "2026-12-26"
jmeno = "lab_m115_abbrev_toggle_ktwave"
rodina = "astrolab_lab"
co = "Abbreviated medieval Latin (LAT_ABBR, Cappelli's abbreviaturae), 2-state TOGGLE automata on the wheel (a switch until the next occurrence of a trigger) and a forensic autopsy of the live 1-2-line k/t wave of M112."
otazka = "Do abbreviated Latin or 2-state toggles of direction or tables over 1-3 slots / CHUNK17 describe Currier B, and is the k/t wave an artifact of line length or of an in-line k -> t clock?"
mira = "Blind decipherment as b/w over Null (ZL + IT + 67 clean lines); wave: correlation with line length, RESID_r after subtracting shared words and position in the line, in 300 deals of dealt_places_noself."
nula = "Null of the ruler; 300x dealt_places_noself for the wave."
kontrola = "Calibration 5/5 on 100 % RT: HEAD17 (17/17), DIGRAM_HT (17/17), CHUNK17_STREAM (17/17), CHUNK17_WORDS (17/17, dNull -1.729), 3SLOT_DIRECT (17/17/17, dNull -1.136); TOGGLE 2/2: TOGGLE_2PERM_H (hidden trigger end_y found blind, 17/17 + 17/17, EV_MDL 10.982 < Base 11.141) and TOGGLE_DIR (hidden has_sh, s=3 out of 49 combinations found blind, 17/17, EV_MDL 11.044 < Base 11.418)."
skript = "data/results/2026-12-26_lab_m115_abbrev_toggle_ktwave/machine.py"
verdikt = "partly"
vysledek = "Abbreviated Latin and the 2-state TOGGLE switches failed hard in Currier B (HEAD17 +0.85, DIGRAM_HT +1.38..+1.43, 3SLOT +2.10, CHUNK17_STREAM +3.68..+3.74, CHUNK17_WORDS +5.90..+6.07 b/w over Null; TOGGLE_2PERM +0.78..+5.62, all 4 TOGGLE_DIR fell to none:s0), whereas the 1-2-line wave k/t is a hard smooth local signal in BALNEO (1/300) and STARS (5/300): ALL_B +0.2325 (0/300 ZL) / +0.2300 (0/300 IT) after subtracting length and clock."
fakta = []
skripty = ["data/results/2026-12-26_lab_m115_abbrev_toggle_ktwave/machine.py"]
soubory = ["data/results/2026-12-26_lab_m115_abbrev_toggle_ktwave/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m115_abbrev_toggle_ktwave), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`ZL` + `IT` + 67 clean lines `f66r`/`f85r1`)

## 1. Abbreviated medieval Latin (`LAT_ABBR`, Cappelli's *abbreviaturae*)
- An authentic abbreviation of 15th-century Latin shortened the average word from `5.74 -> 4.31` signs (`-24.9 %`); `H3` rose to `3.19 b/sign` and in `ABBR_VAR14` the internal `MI` fell to `347 mbit` (still further from B `932 mbit`), although `Hapax 68.1 %` and `K4d +0.96` fit B exactly.
- **Calibration 5/5 on 100 % RT:** `HEAD17 (17/17)`, `DIGRAM_HT (17/17)`, `CHUNK17_STREAM (17/17)`, `CHUNK17_WORDS (17/17, dNull -1.729)`, `3SLOT_DIRECT (17/17/17, dNull -1.136)`.
- **Currier B (`ZL` + `IT` + 67 lines, 10 runs):** everything failed hard - `HEAD17 +0.85`, `DIGRAM_HT +1.38..+1.43`, `3SLOT +2.10`, `CHUNK17_STREAM +3.68..+3.74`, `CHUNK17_WORDS +5.90..+6.07 b/w` over Null.

## 2. 2-state `TOGGLE` automata on the wheel (a switch until the next occurrence of a trigger)
- **Calibration 2/2 on 100 % RT:**
  - `TOGGLE_2PERM_H` (switches 2 tables `perm_0 <-> perm_1`, hidden trigger `end_y`): `end_y` found blind, `17/17 + 17/17`, `EV_MDL 10.982 < Base 11.141` (`dNull -0.603`, `67-clean 11.012`).
  - `TOGGLE_DIR` (switches the direction of turning `+s <-> -s`, hidden `has_sh, s=3` out of 49 combinations): `has_sh, s=3, 17/17` found blind, `EV_MDL 11.044 < Base 11.418` (`dNull -0.994`, `67-clean 10.727`).
- **Currier B (`ZL` + `IT`, `LAT` + `LAT_ABBR`, 16 runs, line and paragraph carry, `HEAD17` and `CHUNK17`):** everything failed hard (`TOGGLE_2PERM` `+0.78..+5.62 b/w` over Null; all 4 `TOGGLE_DIR` fell to `none:s0`, `+0.86..+1.41 b/w`).

## 3. Forensic autopsy of the live 1-2-line `k/t` wave (`M112`, `300x dealt_places_noself`)
- **It is not an artifact of line length or of an in-line clock `k->t`:** the correlation with line length is zero (`Len_r = +0.011 ZL / +0.048 IT`), and after subtracting both shared words and the position in the line (`RESID_r`) the wave holds fully: **`ALL_B +0.2325 (0/300 ZL) / +0.2300 (0/300 IT)`**.
- **Where it lives:** it is carried by **`BALNEO` (`1/300` ZL & IT, `HAND_2` `2-4/300`)** and **`STARS` (`5/300` ZL & IT, `HAND_3` `7-14/300`)**; in `HERBAL` it is zero within a paragraph (`82-99/300`).
- **Shape and triggers:** a smooth unimodal distribution (`[33.7; 29.5; 19.4; 12.5; 4.9] %`, `mean_run = 1.97` lines) - **not** a jumping 1-bit `TOGGLE`; no edge or sign trigger (`-m`, `-y`, `w0`, `p/f`, `cXh`, length jump) switches the polarity of the change (`-1.3..+4.0 pp`).

## Verdict
Abbreviated medieval Latin (`LAT_ABBR`) and 2-state `TOGGLE` switches of direction or tables over 1-3 slots / `CHUNK17` do not work in Currier B. In contrast the 1-2-line wave `k/t` on entirely different words is, after subtracting length and clock, a **hard, smooth local signal** in `BALNEO` (`1/300`) and `STARS` (`5/300`).
