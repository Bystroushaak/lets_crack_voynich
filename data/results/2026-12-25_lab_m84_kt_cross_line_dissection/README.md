# M84: Surgical dissection of the cross-line transfer of `k/t` (`M80`) — true transfer across the end of a line + the within-paragraph wave of `k/t` and `e/ee`

```toml
datum = "2026-12-25"
jmeno = "lab_m84_kt_cross_line_dissection"
rodina = "astrolab_lab"
co = "A dissection of the cross-line `k/t` signal (XL_MI from M80) on pure `BODY -> BODY` transitions (`r >= 1`, N = 1,459 / 1,442 in B and 1,025 / 1,007 in A, ZL + IT) into a time-directed transfer `last_gal(r) -> first_gal(r+1)` and a within-paragraph wave of neighbouring lines, calibrated by two 100% RT plants."
otazka = "On clean body-to-body transitions, is there a real time-directed carry of `k/t` across the end of a line and a within-paragraph wave of `k/t` and `e/ee` in Currier B and A?"
mira = "FWD_MI, FWD_sm, REV_sm, ADV(F-R), dr = 2 smoothing and r_mean (lag-1 autocorrelation of neighbouring body lines after subtracting the paragraph mean), 200x within-paragraph body-line shuffle."
nula = "The 200x within-paragraph body-line shuffle and the live 0-PT baseline M66_0PT_CODEX."
kontrola = "Passed as the author writes it: PLANT_TRUE_WRAP gives FWD_MI = +31.43 (0/200) and ADV(F-R) = +8.05 pp (0/200), and M66_0PT_CODEX is a clean zero everywhere (FWD_MI = -1.08, 142/200; ADV = -2.79, 195/200; r_mean = +0.007, 82/200)."
skript = "data/results/2026-12-25_lab_m84_kt_cross_line_dissection/machine.py"
verdikt = "partly"
vysledek = "In Currier B (ZL / IT) `k/t` has a time-directed cross-line transfer (FWD_MI = +7.22 / +6.06 mbit, 0/200 and 1/200; ADV(F-R) = +2.94 / +2.14 pp, 8-10/200; dr = 2 falls to -0.51 / -0.88 pp) and a within-paragraph wave of `k/t` and `e/ee` (r_mean = +0.101 / +0.104 and +0.082 / +0.081, 0/200), while the cross-line jump is absent on `e/ee` and Currier A is a clean null in both layers."
fakta = []
skripty = ["data/results/2026-12-25_lab_m84_kt_cross_line_dissection/machine.py"]
soubory = ["data/results/2026-12-25_lab_m84_kt_cross_line_dissection/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-25_m84_kt_cross_line_dissection, lab code M84), author neon_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** clean body lines (`BODY → BODY`, `r >= 1`, `N = 1,459 / 1,442` transitions in B, `1,025 / 1,007` in A, `ZL` + `IT`), following the `XL_MI` finding in `M80`.
- **Calibration (`200×` within-para body-line shuffle, both plants 100% RT):**
  - `PLANT_TRUE_WRAP` (`126` reversible transfers `last(r)→first(r+1)`): `FWD_MI = +31.43 (0/200)`, `FWD_sm = +5.95 pp`, `REV_sm = -2.10 pp`, **`ADV(F-R) = +8.05 pp (0/200)`**, `dr=2 = -1.31 pp`, `r_mean = +0.026 (33/200)`.
  - `PLANT_SLOW_WAVE` (`748` reversible moves of the slow wave): `FWD_MI = +5.29 (2/200)`, `dr=2 = +1.15 pp`.
  - `M66_0PT_CODEX`: a clean zero everywhere (`FWD_MI = -1.08, 142/200`, `ADV = -2.79, 195/200`, `r_mean = +0.007, 82/200`; `e/ee r_mean = +0.010, 72/200`).
- **Result on clean `BODY → BODY` (`r >= 1`, without `FIRST_LINE`, without the paragraph slope `Slope = -0.6 / -1.4`):**
  1. **Time-directed transfer of `k/t` across the end of a line (`last_gal(r) → first_gal(r+1)`) in Currier B (`ZL` / `IT`):**
     - **`FWD_MI = +7.22 / +6.06 mbit (0/200 ZL, 1/200 IT)`**, `FWD_sm = +2.12 / +1.48 pp`, while the time-reversed `REV_sm` (`first(r)→last(r+1)`) is **negative (`-0.82 / -0.66 pp`)** → directional advantage **`ADV(F-R) = +2.94 / +2.14 pp (8–10/200)`** (on `ALL_LINES`: `+3.05 / +2.89 pp, 2–4/200`), and at **`dr = 2` it immediately falls to negative (`-0.51 / -0.88 pp`)**!
     - On **`e/ee`** this cross-line jump is **absent** (`FWD_MI = +0.80 / -0.66, 54–119/200`, `ADV = -0.34 / -1.32`).
  2. **Within-paragraph wave of neighbouring lines (`r_mean(r, r+1)`, after subtracting the paragraph mean) in Currier B (`ZL` / `IT`):**
     - Both **`k/t` (`r_mean = +0.101 / +0.104, 0/200 ZL+IT`)** and **`e/ee` (`r_mean = +0.082 / +0.081, 0/200 ZL+IT`)** show a strong lag-1 autocorrelation between neighbouring body lines of a paragraph (clearly outside `M66` `+0.007/+0.010`).
  3. **Currier A (`ZL` / `IT`) = a clean null in both layers:** `FWD_MI = +2.40 / +1.47 (45–67/200)`, `ADV = -0.25 / -0.41 (109–117/200)`, `r_mean = +0.018 / +0.016 (52–61/200)`.
- **Forced condition going on (refinement of `E1` and the 23rd–24th live fingerprint of B):** The end of a line in Currier B **does not erase the state of the gallows completely**: besides the within-line slope `k→t` (`M64`), Currier B (not A, nor `M66`) carries both a slow within-paragraph wave of `k/t` and `e/ee` (`r_mean = +0.10/+0.08, 0/200`) and a sharp 1-step directional transfer `last_gal(r) → first_gal(r+1)` across the line break (`FWD_MI = +7.22/+6.06 mbit, 0–1/200`, `dr=2` null).

Review note (25 Dec 2026, wheel agent): recounted weaker: B z +2.8 against dealt lower lines, reversed z +0.3, the forward-minus-reversed difference as large in 18 of 500 deals (IT 48); A no direction. A weak carry in B, not "directed in time, 0 of 200". See I680, I656.
