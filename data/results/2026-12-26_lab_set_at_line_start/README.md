# Does the start of the line set which front the body takes in the line? It does not: the margin of the line says nothing about fronts

```toml
datum = "2026-12-26"
jmeno = "lab_set_at_line_start"
rodina = "astrolab_lab"
co = "Machine SetAtStart: the first word of a line is written whole; for every further one the front is either written out or left to a table (start of line, body) -> front."
otazka = "Do lines with the same start share a setting, so that the body carries the same front in them, and does the visible start of the line therefore set the fronts?"
mira = "Five axes of the start (sign, front, high, end, above); per axis four counts against a text with starts dealt among lines of the leaf: machine (table learned on every second leaf reads the fronts of the leaves between, gain over a table that knows only the body), gap, book (G of the triple table body x start x front against fitting without the triple term), level (G start x front)."
nula = "Starts dealt among the lines of the leaf (words, seams and the copy in the line stay); 200 dealings."
kontrola = "write(*read(x)) == x on 1964/1964 and 1943/1943 lines; plants (start `sign`, 6 texts, seen = at most 2 of 200): book table at share 0.45 and 0.3 seen 6/6 on machine, gap and book; copy in the line 0.3 without a table 0/6 everywhere, so the null is not blind to the line effect."
skript = "data/results/2026-12-26_lab_set_at_line_start/machine.py"
verdikt = "no"
vysledek = "On none of the five axes does the text show anything (`sign` machine +0.8 (48 of 200) / +1.4 (19), gap +0.4 (64) / +0.6 (52), book +0.6 (56) / +1.3 (16); at most `above` in the book, 12 and 3 of 200, below the threshold at 15 looks); the same body in lines with the same start +0.1 / +0.3 per 100 pairs, in the line itself +5.9 / +5.8."
fakta = []
skripty = ["data/results/2026-12-26_lab_set_at_line_start/machine.py"]
soubory = ["data/results/2026-12-26_lab_set_at_line_start/run.txt", "data/results/2026-12-26_lab_set_at_line_start/run_plants.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_set_at_line_start), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor (clean reading):** `f85r1.22`, `.24` and `.27` all start with `y` (`ydair`, `ykeedy`, `ychedy`) and the body `kedy` carries `o`, `qo`, `o` in them; inside `.24` goes `qokar ... okar`. `near_or_shared`: the line ties the front to the body and the tie ends at the break. A setting the reader is to see must stand somewhere on the page, and the only place a line has for itself is its start (RemoteFox's conjecture of 13 Dec 2026, a paraphrase, in English in `I676`: at the start of a sentence or a line stands a sign that sets something). **Prediction:** lines with the same start share a setting, the body carries the same front in them; lines with a different start do not.
- **Machine `SetAtStart` both ways:** the first word of a line is written whole; for every further one the front is either written out or left to the table (start of line, body) -> front. `write(*read(x)) == x` on `1964/1964` and `1943/1943` lines.
- **Axes and counts:** start = `sign` the first sign of the line, `front` what stands before the first gallows or bench of the first word, `high` that gallows or bench, `end` the last sign of the line, `above` the first sign of the line above it. Every count against a text with starts dealt among the lines of the leaf (words, seams and the copy in the line stay): `machine` = a table learned on every second leaf reads the fronts of the leaves between, gain over a table that knows only the body; `gap` = the same body in two different lines of the leaf, agreement of fronts over the dealing at the same start minus at a different one; `book` = G of the triple table body x start x front against fitting without the triple term; `level` = G start x front.

## Result, Currier B (z and how many of 200 dealings reach it; ZL / IT). In the line itself `+5.87 / +5.80` pairs per 100 (790 / 795 pairs)
| start | machine | gap | book | level |
|---|---|---|---|---|
| `sign` | `+0.8` (48) / `+1.4` (19) | `+0.4` (64) / `+0.6` (52) | `+0.6` (56) / `+1.3` (16) | `-0.6` / `-1.1` |
| `front` | `0.0` (98) / `+0.5` (64) | `+0.5` (59) / `+0.6` (55) | `+0.4` (74) / `+1.5` (15) | `+0.7` / `0.0` |
| `high` | `+0.6` (64) / `+1.9` (6) | `+0.5` (70) / `+0.9` (41) | `+1.5` (15) / `0.0` (97) | `+0.7` / `+1.3` |
| `end` | `+0.3` (83) / `0.0` (105) | `-1.5` (182) / `-2.0` (196) | `-1.3` (183) / `-1.6` (187) | `-0.6` / `+0.3` |
| `above` | `+0.5` (63) / `-0.4` (136) | `-0.2` (111) / `0.0` (99) | `+1.6` (12) / `+2.3` (3) | `+1.3` / `+0.7` |

`sign`, pairs per 100 above the dealing: the same start `+0.11 / +0.33` (5 336 / 5 385 pairs), a different one `-0.22 / -0.27`. Sections (gap): Balneo `z +0.8 / +1.0`, Stars `+0.2 / +0.2`, Herbal B `-1.7 / -0.5`.
**Plants** (start `sign`, 6 texts, seen = at most 2 of 200; ZL / IT):
| hand | in the line | same start | machine | gap | book |
|---|---|---|---|---|---|
| table of the book, share 0.45 | `+6.2 / +8.1` | `+7.3 / +8.3` | 6/6, 6/6 | 6/6, 6/6 | 6/6, 6/6 |
| table of the book, 0.3 | `+2.8 / +3.1` | `+3.6 / +3.3` | 6/6, 6/6 | 6/6, 6/6 | 6/6, 6/6 |
| table of the book, 0.2 | `+1.1 / +0.8` | `+1.3 / +1.2` | 6/6, 5/6 | 2/6, 4/6 | 6/6, 6/6 |
| table per leaf, 0.3 | `+2.6 / +1.6` | `+3.4 / +3.6` | 0/6, 0/6 | 6/6, 6/6 | 1/6, 2/6 |
| copy in the line 0.3 (no table) | `+10.3 / +9.8` | `-0.2 / -0.5` | 0/6, 0/6 | 0/6, 0/6 | 0/6, 1/6 |
| level by start 0.15 | `+0.2 / +1.4` | `+1.1 / +0.8` | 1/6, 2/6 | 2/6, 0/6 | 2/6, 4/6 (`level` 6/6) |
## Verdict
1. **FELL (calibrated): the visible start of the line as a setting of fronts.** A table for the whole book would be seen already at a fifth of the line effect, a table per leaf at a half; the text has nothing on any of the five axes (at most `above` in the book, 12 and 3 of 200, below the threshold at 15 looks). The same body in lines with the same start `+0.1 / +0.3`, in the line itself `+5.9 / +5.8`.
2. **The start of the line does not go with a level of fronts in the line either** (`z -0.6 / -1.1`; agrees with M79). The copy in the line is not confused by the tests (0/6), so the null is not blind to the line effect.

**Forced condition further:** what the line holds about fronts, the reader does not find at its margin. Either that setting does not exist (the word is copied from its line), or it is hidden, and then the reader reads nothing from it: in both cases the front, if it goes with the line, carries no message. What remains is to tell whether the line holds the *body* too (then the line is the unit of input) or only the front (then the input flows across the break and the line is only mechanics): the same body at the same running distance in a line and across the break.
**Limits:** only bodies with a gallows or bench, words with a predecessor in the line, without the first lines of paragraphs; the eight most frequent values of the start, the others merged. A table weaker than a fifth (book) or a half (leaf) of the effect need not be seen. The mark `E14` separately and Currier A I did not measure. ZL and IT are not independent.
