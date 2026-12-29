# M130 (`task-45`): Transposition of the reading direction + a simple wheel under `probes.score()`

```toml
datum = "2026-12-26"
jmeno = "lab_m130_t45_transposition"
rodina = "astrolab_lab"
co = "Transposition of the reading direction (right to left, boustrophedon, swapped pairs of words, column reading of a paragraph, reversed 17 pieces) over a simple wheel under probes.score()."
otazka = "Is Currier B a directional or column transposition over a simple wheel?"
mira = "Blind decipherment as b/w over Null (ZL + IT + 67 clean lines, LAT / ITA / GER / HEB, 72 runs), with BaselineRulerModel 11.24 / 11.29 as the bar."
nula = "The empirical Null and BaselineRulerModel."
kontrola = "5/5 100 %-RT plants at 17/17 and a check of failure of the left-to-right breaker: REV_LINE naive L->R 6/17, transposition 17/17 (EV_MDL 11.117 < Base 11.324); BOUSTRO 17/17 (11.189 < 11.431); SWAP2 naive 3/17, transposition 17/17 (10.534 < 10.828); COL_PARA naive 7/17, transposition 17/17 (11.022 < 11.329); REV_CHUNK17 (HEB) naive 11/17, transposition 17/17."
skript = "data/results/2026-12-26_lab_m130_t45_transposition/machine.py"
verdikt = "no"
vysledek = "72 of 72 runs failed hard (worse than the empirical null, and by +2.4..+9.7 b/w behind BaselineRulerModel): REV_LINE LAT/ITA +1.38..+1.47, GER +0.89..+1.10, HEB +0.41..+0.61 b/w over Null; BOUSTRO, SWAP2 and COL_PARA in the same range; REV_CHUNK17 LAT/ITA +4.95..+5.30, GER +4.00..+4.08, HEB +3.23..+3.26 b/w over Null."
fakta = []
skripty = ["data/results/2026-12-26_lab_m130_t45_transposition/machine.py"]
soubory = ["data/results/2026-12-26_lab_m130_t45_transposition/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-26_m130_t45_transposition), author neon_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

**Machine:** [machine.py](machine.py) · **Full run:** [run.txt](run.txt) (`exit 0`, `ZL` + `IT` + 67 clean lines `f66r`/`f85r1`)

## 1. Calibration (5/5 100 %-RT plants at `17/17` + a check of failure of the L->R breaker)
- `REV_LINE` (a line from right to left, `LAT`): naive L->R failed (`6/17`), transposition **`17/17`** (`EV_MDL 11.117 < Base 11.324`, `67_MDL 10.732`).
- `BOUSTRO` (boustrophedon, `LAT`): **`17/17`** (`EV_MDL 11.189 < Base 11.431`, `67_MDL 10.710`).
- `SWAP2` (swapped pairs of words, `LAT`): naive L->R failed (`3/17`), transposition **`17/17`** (`EV_MDL 10.534 < Base 10.828`).
- `COL_PARA` (column reading in a paragraph, `LAT`): naive L->R failed (`7/17`), transposition **`17/17`** (`EV_MDL 11.022 < Base 11.329`, `67_MDL 10.617`).
- `REV_CHUNK17` (full sign/morpheme reversal of a line R->L, `HEB`): naive L->R `11/17`, transposition **`17/17`**.

## 2. Sharp run on Currier B (`ZL` + `IT` + 67 clean lines, 72 runs over `LAT / ITA / GER / HEB`)
- **72 of 72 runs failed hard** (everything worse than the empirical null, and by `+2.4..+9.7 b/w` behind `BaselineRulerModel` `11.24 / 11.29`):
  - `REV_LINE` (`HEAD`/`TAIL`): `LAT/ITA +1.38..+1.47`, `GER +0.89..+1.10`, `HEB +0.41..+0.61 b/w` over Null (`67_dN +0.29..+1.63`).
  - `BOUSTRO` (`HEAD`/`TAIL`): `LAT/ITA +1.32..+1.51`, `GER +0.90..+1.11`, `HEB +0.40..+0.62 b/w` over Null.
  - `SWAP2` (`HEAD`/`TAIL`): `LAT/ITA +1.35..+1.52`, `GER +0.90..+1.10`, `HEB +0.42..+0.58 b/w` over Null.
  - `COL_PARA` (`HEAD`/`TAIL`, column reading in a paragraph): `LAT/ITA +1.44..+1.87`, `GER +0.99..+1.27`, `HEB +0.48..+0.62 b/w` over Null.
  - `REV_CHUNK17` (reversed 17-morpheme pieces R->L): `LAT/ITA +4.95..+5.30`, `GER +4.00..+4.08`, `HEB +3.23..+3.26 b/w` over Null.

## Verdict
Directional or column transpositions (right to left, boustrophedon, swapped pairs of words, column reading of a paragraph, or reversal of the 17 pieces R->L) over a simple wheel are **not** in Currier B (`LAT/ITA/GER/HEB`, `ZL+IT`).
