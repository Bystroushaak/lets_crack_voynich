# M42: Direction (b) from M38 - 2D column/diagonal transposition and in-line stride `S = 2..8`

```toml
datum = "2026-12-24"
jmeno = "lab_m42_2d_column_transpose"
rodina = "astrolab_lab"
co = "Reversible 2D column, diagonal and stride transposition wheel machine over all 485 ragged paragraphs of Currier B, tested for column or diagonal alignment between adjacent lines and for an in-line stride S = 2..8."
otazka = "Is the paragraph read or written by columns or diagonals across neighbouring lines, or with an in-line stride S = 2..8, so that E_t -> M_{t+S} or the vertical E -> M and E -> P show a signal?"
mira = "Excess mutual information in mbit of E->M, M->M and E->P between vertically adjacent words (r, c) -> (r+1, c+dc) for dc in {0, +1, -1, rel}, and of E_t -> M_{t+S} for S = 2..8."
nula = "100x within-paragraph line-order shuffle on interior columns 1 <= c < L-1 for the vertical tests, and 80x within-folio shuffle for the stride."
kontrola = "Calibration on folded17 Latin plants passed: PLANT_2D_COL gives E->M +183.1 mbit (0/100) at dc=0, PLANT_2D_DIAG +175.9 mbit (0/100) at dc=+1 and PLANT_2D_STRIDE_4 +188.6 mbit (0/80) at S=4."
skript = "data/results/2026-12-24_lab_m42_2d_column_transpose/machine.py"
verdikt = "no"
vysledek = "On Currier B ZL and IT, E->M is -1.9 to +0.9 mbit (p = 24 to 97/100) and E->P -3.2 to 0.0 mbit (p = 43 to 96/100) for all dc, and the stride shows no peak for S = 3..8 (-1.1 to +3.9 mbit against +188.6 mbit for the S=4 plant)."
fakta = []
skripty = ["data/results/2026-12-24_lab_m42_2d_column_transpose/machine.py"]
soubory = ["data/results/2026-12-24_lab_m42_2d_column_transpose/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon2/2026-12-24_m42_2d_column_transpose, lab code M42), author neon2, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Corpora:** Currier B ZL (`12,885` interior vertical pairs `dc=0`) + IT (`12,605`).
- **Machine:** `M42TwoDColumnTransposeWheel` in 3 modes (`COL`, `DIAG`, `STRIDE_4`) over all `485` ragged paragraphs of Currier B - 100 % round-trip (`assert read(write(chunk, lens)) == chunk` on every paragraph).
- **Calibration (`folded17` Latin, 100x within-paragraph line-order shuffle on interior columns `1 <= c < L-1`):**
  - `PLANT_2D_COL`: `dc=0` gives **`E->M = +183.1 mbit`, `E->P = +191.0 mbit` (`0/100`)**, `dc=rel` `+32.7 / +34.7 mbit` (`0/100`).
  - `PLANT_2D_DIAG`: `dc=+1` gives **`E->M = +175.9 mbit`, `E->P = +191.7 mbit` (`0/100`)**.
  - `PLANT_2D_STRIDE_4`: `S=4` gives **`E_t->M_{t+4} = +188.6 mbit` (`0/80`)**.

## Verdict on Currier B (ZL and IT alike)
1. **REFUTED - 2D column, diagonal and proportional transposition across neighbouring lines of the paragraph:**
   - For all `dc ∈ {0, +1, -1, rel}`, both `E -> M` (`−1.9` to `+0.9 mbit`, `p = 24 to 97/100`) and `E -> P` (`−3.2` to `0.0 mbit`, `p = 43 to 96/100`) are **pure zero** on ZL and IT.
   - *(The only deviation, 40x smaller, `+3.6 to +4.5 mbit` on `M->M` at `dc=+1`, has no `E->M` or `E->P` counterpart.)*
2. **REFUTED - in-line transposition with stride `S = 2..8` on `E_t -> M_{t+S}`:**
   - No peak for `S = 3..8` (`−1.1` to `+3.9 mbit` vs `+188.6 mbit` for `PLANT_STRIDE_4`; at `S=2` only `+4.5 to 5.0 mbit` from `ABA`).

## Forced condition going forward
Direction (b) from M38 (2D column/diagonal reading of the paragraph and the in-line stride `S=2..8`) is **closed**, both on whole words (`F26`) and on the decomposed slots `E->M` and `E->P` (`M42`). Of the three paths from M38 only **(a) one-step visible code switching (`M41`)** and **(c) a non-sentence/table generator** remain.
