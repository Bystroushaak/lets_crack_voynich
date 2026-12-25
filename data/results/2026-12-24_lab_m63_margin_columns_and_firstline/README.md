# M63: Vertical Margin Columns (`f49v`, `f66r`, `f76r` vs `f57v R2`) & `FIRST_LINE` Non-`p/f` Hapax Dissection

```toml
datum = "2026-12-24"
jmeno = "lab_m63_margin_columns_and_firstline"
rodina = "astrolab_lab"
co = "All single-glyph vertical margin columns (f49v, f66r, f76r, f75v) compared with f57v R2 (ZL), a calibrated 100 % RT row-pairing with M63MarginKeyWheel, and a dissection of the FIRST_LINE non-p/f hapax excess (ZL / IT, Currier B and A)."
otazka = "Are the vertical margin columns of f49v, f66r and f76r coupled row by row to their adjacent text lines, and why does FIRST_LINE have 1.7x more non-p/f hapaxes than BODY?"
mira = "Internal repeat counts rep_bg / rep_tg (2000x shuffle), shared directed bigrams with R2, row-pairing MI_w0 / 1stCh / inLn / MI_q against a 2000x permutation, and no-p/f interior ME_col same-folio overlap by FIRST, OTHER_FIRST, OWN_BODY and DIFF_BODY."
nula = "2000x shuffle / permutation."
kontrola = "Calibrated 100 % RT row-pairing wheel M63MarginKeyWheel: PLANT_f49v hits MI_w0 = 2255 vs 1236 (p = 0/2000); passed."
skript = "data/results/2026-12-24_lab_m63_margin_columns_and_firstline/machine.py"
verdikt = "no"
vysledek = "REAL_f49v (MI_w0 1687 vs 1484, p = 118/2000) and REAL_f76r (MI_w0 p = 2000) are statistically uncoupled from their adjacent lines, and FIRST_LINE shares its own paragraph's topic (+0.34 / +0.44 pp over DIFF_BODY) with its lower raw match rate (3.01% < 3.15%) put down to hapax/glue dilution."
fakta = []
skripty = ["data/results/2026-12-24_lab_m63_margin_columns_and_firstline/machine.py"]
soubory = ["data/results/2026-12-24_lab_m63_margin_columns_and_firstline/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-24_m63_margin_columns_and_firstline, lab code M63), author neon_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## Part 1: All Single-Glyph Vertical Margin Columns vs `f57v R2` (ZL)
| Sequence | `n` (`uniq`) | In `f57v R2` | Internal `rep_bg` / `rep_tg` (`2000×` shuf) | Shared dir bigrams w/ `R2` |
|---|---|---|---|---|
| `f57v_R2` | `68 (18)` | `68/68` | `46 / 43` (`p = 0 / 0`) | — |
| `f49v_col` | `26 (12)` | `15/26` (missing `@140;@164;@192;e,s`) | **`8 / 5` (`p = 0 / 0`, repeats `p o @192; y e @140;`!)** | `0` (`p=2000`) |
| `f66r_col` | `34 (16)` | `27/34` (`30/34` incl. `@169;`) | `3 / 0` (`p = 530 / 2000`) | `1` (`p=1062`) |
| `f76r_col` | `9 (7)` | `5/9` (`q, s` missing) | `0 / 0` (`p = 2000`) | `1` (`p=619`) |
| `f75v_col` | `6 (4)` | `4/6` (`s` missing) | — | — |

- **Cross-column bigrams (`f49v × f66r`, `f49v × f76r`, `f66r × f76r`):** `0` directed shared bigrams (`p = 2000/2000`).
- **Calibrated 100% RT Row-Pairing (`M63MarginKeyWheel`, `2000×` perm):** `PLANT_f49v` hits `MI_w0 = 2255 vs 1236 (p = 0/2000)`. Both **`REAL_f49v`** (`1stCh p=1369`, `inLn p=1524`, `MI_w0 1687 vs 1484 p=118/2000`, `MI_q p=1024`) and **`REAL_f76r`** (`1stCh p=1504`, `inLn p=1549`, `MI_w0 p=2000`) are **statistically uncoupled** from their adjacent text lines (matching M55 on `f66r`).

## Part 2: `FIRST_LINE` Non-`p/f` Hapax Excess & Dilution Resolution (ZL / IT, Currier B & A)
- **Identical interior morphology (`FIRST_NOPF.INT` vs `BODY_NOPF.INT`, Currier B ZL / IT):** `qo = 21.2/21.3%` vs `19.1/19.5%`, `o = 22.8/23.1%` vs `23.2/23.5%`, `bench = 36.9/37.8%` vs `36.8/37.4%` — indistinguishable!
- **Why `1.7×` more hapaxes (`14.7/14.6%` vs `8.4/8.7%` interior; `51.7/50.6%` vs `18.4/18.9%` on `W0`)?** Longer words (`mean_len 5.17/5.24` vs `4.96/5.05`; `W0 6.16/6.08` vs `5.30/5.40`) driven primarily by **`GLUED_2 + GLUED_3` (`57.7/54.9%` of interior non-`p/f` hapaxes; `GLUED_3` is `2×` higher)** + `EDIT1/KNOWN_PME` (`26–28%`), NOT an alien vocabulary (`TRUE_ALIEN` share inside hapaxes is nearly flat: `15.7/16.5%` vs `13.0/14.5%`).
- **Resolution of the M39/M53 `FIRST < DIFF < BODY` paradox (no-`p/f` interior `ME_col` same-folio overlap, ZL / IT):**
  - **Currier B:** `FIRST<->OTHER_FIRST` (`2.64/2.71%`) `==` `FIRST<->DIFF_BODY` (`2.67/2.71%`) **`<` `FIRST<->OWN_BODY` (`3.01/3.15%`, `+0.34/+0.44 pp`!)** `<` `BODY<->DIFF_BODY` (`3.15/3.19%`) `<` `BODY<->OWN_BODY` (`3.72/3.71%`).
  - **Currier A:** exact same ordering (`1.40/1.53% < 1.57/1.72% < 1.78/1.78% < 2.27/2.17% < 2.35/2.28%`).

## Verdict
1. **All 3 vertical margin columns (`f49v`, `f66r`, `f76r`) are row-uncoupled from their adjacent prose** (`f49v` has a strong `0/2000` internal 6-glyph repeat `p o @192; y e @140;` unrelated to `f57v R2`, while `f66r` shares `f57v R2` glyphs in non-`R2` order).
2. **`FIRST_LINE` is NOT a separate header lexicon and DOES share its own paragraph's topic (`+0.34/+0.44 pp` over `DIFF_BODY`):** its lower raw match rate (`3.01% < 3.15%`) is pure **hapax/glue dilution** (`1.7×` longer/glued forms + `p/f` ornaments) on the exact same `P+M+E` grammar.

Review note (25 Dec 2026, wheel agent): m53 reads the first line of a paragraph the other way (outside the topic after taking out p/f, 3.69 / 3.91 %). Both numbers can hold at once, the readings not. See I396.
