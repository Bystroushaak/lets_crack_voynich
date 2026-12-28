# M101: Splitting the 2-line `k/t` setting in B and the 4-line one in A, and a 1-step cross-line carry of `e/ee` (`w_{-1}→w_0`) in clean prose `P*`

```toml
datum = "2026-12-25"
jmeno = "lab_m101_two_line_kt_setting_vs_word_copy"
rodina = "astrolab_lab"
co = "Test of a 2-line `k/t` setting in B and a 4-line one in A, and of a 1-step carry of `e/ee` across the line break, in clean prose, with three 100 % RT plants as calibration."
otazka = "Does a 2-line (B) or 4-line (A) `k/t` setting live in the prose, and does a 1-step carry of `e/ee` from the last word of a line to the first word of the next one?"
mira = "Differences of `k/t` (and `ee`) between neighbouring lines at distance `dr`: `NB_ALL`, `NB_DIFF_W`, `NB_DIFF_CORE`, and the 1-step break `w_{-1}→w_0` (`FWD_DIFF_W`, `ADV_DIFF_W`), z and p/200."
nula = "200x shuffle of body lines inside the paragraph (keeps the within-line clock, the seam and the vocabulary of the paragraph)."
kontrola = "Three 100 % RT plants (`assert read(write(x)) == x`): `PLANT_SET_2LINE`, `PLANT_COPY_BND`, `PLANT_A_SET4`."
skript = "data/results/2026-12-25_lab_m101_two_line_kt_setting_vs_word_copy/machine.py"
verdikt = "partly"
vysledek = "`k/t` setting over 2 lines in B (`NB_DIFF_W +0.26/+0.25`, p = 50-64/200 against plant `+3.31`, 0/200) and over 4 lines in A (`dr=1 +0.20/+0.05`, `dr=2 -0.50/-0.45`) FAILED (calibrated); the 1-step carry of `ee` across the line break `w_{-1}→w_0` lives in B (`ADV +2.68/+3.40`, 0/200) and in A (`+1.08/+1.25`, 2-3/200) and survives removing all lines ending in `-m`."
fakta = []
skripty = ["data/results/2026-12-25_lab_m101_two_line_kt_setting_vs_word_copy/machine.py"]
soubory = []
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-25_m101_two_line_kt_setting_vs_word_copy), author neon2, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** clean prose blocks `P*` (body lines `ri >= 1`, without `FIRST_LINE`) of Currier B (`ZL`+`IT`, `H2`, `H3`, anchors `f66r/f85r1`) and Currier A (`ZL`+`IT`), `200x` within-paragraph shuffle of body lines (keeps the within-line clock, the seam and the vocabulary of the paragraph).
- **3x 100 % RT calibration machines (`assert read(write(x)) == x`):** `PLANT_SET_2LINE` (2-line setting `0.45` in B: `NB_DIFF_W +3.31 pp, z=+4.8, 0/200`), `PLANT_COPY_BND` (1-step `CopyLast` across the break `0.22`: `NB -0.70`, `FWD_DIFF_W +8.15, ADV_DIFF_W +9.60, 0/200`), `PLANT_A_SET4` (4-line setting `0.32` in A: `dr=1 +2.36, 2/200`, `dr=2 +2.19, 3/200`).

| Dataset (`dr=1` unless stated) | `NB_ALL` (`z, p/200`) | `NB_DIFF_W` (`z, p`) | `NB_DIFF_CORE` (`z, p`) | `FWD_DIFF_W` (`z, p`) | `ADV_DIFF_W` (`z, p`) |
|---|---:|---:|---:|---:|---:|
| **`PLANT_SET_2LINE` (B, `k/t`)** | **`+3.31 (+4.9, 0)`** | **`+3.31 (+4.8, 0)`** | **`+3.27 (+4.8, 0)`** | `+2.99 (+2.5, 2)` | `+0.16 (+0.1, 96)` |
| **`PLANT_COPY_BND` (B, `k/t`)** | `-0.70 (-1.6, 187)` | `-0.70 (-1.5, 187)` | `-0.70 (-1.5, 188)` | **`+8.15 (+7.3, 0)`** | **`+9.60 (+5.5, 0)`** |
| **`CURRIER_B_ZL / IT` (`k/t`)** | `+0.25 / +0.24 (55–62)` | **`+0.26 / +0.25 (50–64)`** | **`+0.36 / +0.37 (40–44)`** | `+1.79 / +1.26 (12–29)` | `+2.52 / +1.97 (13–28)` |
| `HAND3_B_ZL / IT` (`k/t`) | `-0.07 / -0.21 (109–131)` | `-0.02 / -0.16 (103–126)` | `+0.05 / -0.07 (91–116)` | `+3.54 / +2.58 (6–23)` | **`+5.81 / +5.71 (4–8)`** |
| **`PLANT_A_SET4` (A `k/t`, `dr=1 / 2`)** | **`+2.41 / +2.11 (2–3)`** | **`+2.36 / +2.19 (2–3)`** | **`+2.39 / +2.36 (2)`** | `+0.58 / +3.56` | `-2.67 / +1.92` |
| **`CURRIER_A_ZL / IT` (`k/t`, `dr=1`)** | `+0.23 / +0.08 (80–92)` | **`+0.20 / +0.05 (85–93)`** | **`+0.28 / +0.14 (74–86)`** | `+1.59 / +1.68 (24)` | `+0.59 / +1.11 (59–73)` |
| **`CURRIER_A_ZL / IT` (`k/t`, `dr=2`)** | `-0.35 / -0.40 (121–134)` | **`-0.50 / -0.45 (135–140)`** | **`-0.59 / -0.58 (143–149)`** | `+1.06 / +1.48 (44–55)` | `+1.24 / +1.64 (55–62)` |
| **`CURRIER_B_ZL / IT` (`ee`, `dr=1`)** | `+0.16 / +0.19 (30–33)` | `+0.15 / +0.17 (38–40)` | `+0.16 / +0.19 (31–34)` | **`+1.83 / +2.05 (0/200)`** | **`+2.68 / +3.40 (0/200)`** |
| **`CURRIER_B NO_M` (`ee`, `dr=1`)** | `+0.26 / +0.29 (19–25)` | `+0.24 / +0.26 (21–28)` | `+0.26 / +0.28 (21–26)` | **`+1.37 / +1.48 (5–6)`** | **`+2.01 / +2.84 (7, 0)`** |
| **`CURRIER_A_ZL / IT` (`ee`, `dr=1`)** | `-0.27 / -0.25 (172–177)` | `-0.28 / -0.26 (173–180)` | `-0.27 / -0.26 (171–181)` | **`+1.08 / +1.25 (2–3)`** | **`+1.83 / +2.35 (2, 0)`** |
| **`CURRIER_A NO_M` (`ee`, `dr=1`)** | `-0.17 (158)` | `-0.18 (161)` | `-0.18 (160)` | **`+1.82 (+3.5, 0/200)`** | **`+2.60 (+3.1, 2/200)`** |

- **Verdict (closes the open point of section C):**
  1. **FAILED (calibrated):** the 2-line `k/t` setting in B (`NB_DIFF_W +0.26/+0.25, p=50–64/200` against plant `+3.31, 0/200`, `f66r/f85r1 -0.77`) and the 4-line one in A (`dr=1 +0.20/+0.05`, `dr=2 -0.50/-0.45, p=85–140/200` against plant `2–3/200`). In `H3` only the directional 1-step break `last→first` survives (`ADV +5.81/+5.71, 4–8/200`) with `NB` at zero (`-0.02/-0.16`).
  2. **A live 1-step carry of `e/ee` across the line break `w_{-1}(r) → w_0(r+1)` (B and A):** while the non-edge `NB` is zero in both languages, the 1-step break `w_{-1}→w_0` alone has a strong directional agreement of `ee` between different words in B (`+1.83/+2.05, ADV +2.68/+3.40, 0/200`) and in A (`+1.08/+1.25, 2–3/200`) — and **it survives after removing all lines ending in `-m`** (`B NO_M ADV +2.01/+2.84`, `A NO_M FWD +1.82, 0/200`). No state is carried across the end of a line, only a 1-step contact of the last and the first word.
