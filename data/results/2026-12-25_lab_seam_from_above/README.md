# Is the order of line starts a seam turned vertically? No: a line goes by the start of the word above, not by its end

```toml
datum = "2026-12-25"
jmeno = "lab_seam_from_above"
rodina = "astrolab_lab"
co = "Two machines on pairs of lines, SeamFromAbove (the start of a line goes by the end of the first word above it) and GlyphAbove (the eye sees the sign the line above starts with and the hand starts otherwise, the next sign on the wheel), written both ways as (first word above, start below) and read back."
otazka = "Is the order of line starts the seam seen from the side, that is, does the start of a line go by the end of the first word of the line above, as inside a line the start of a word depends on the end of the word before it?"
mira = "Over pairs of lines of paragraph bodies (a = first sign of the first word above, e = its last sign, b = first sign of the line below): what e says about b when a is known, what a says about b when e is known, and the correlation of the moves (e, b) on the margin with the moves (end of a word, start of the next) along the line; z against the null."
nula = "b dealt among pairs with the same a and the same place in the paragraph (from the top and from the bottom, in three degrees), 300 deals."
kontrola = "Plants of strength 0.3 in 15 texts: SeamFromAbove is seen in B in 15/15 and 14/15 texts (z +3.4 / +2.9), GlyphAbove in B and A in 15/15 (z +18.2 / +17.8 in B), but in A the plant of the seam passes in only 2-4 of 15 texts, so the 'end' in A cannot be evaluated."
skript = "data/results/2026-12-25_lab_seam_from_above/machine.py"
verdikt = "no"
vysledek = "In B the end of the first word above says nothing extra about the start of the line (z −1.1 / −1.2, reach 261 / 266 of 300) and the vertical table does not resemble the seam (−1.1 / −1.3), while the start of the word above says much even when the end is known (z +7.0 / +6.9 in B, +12.7 / +11.3 in A)."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_seam_from_above/machine.py"]
soubory = ["data/results/2026-12-25_lab_seam_from_above/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_seam_from_above), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** inside a line the start of a word depends on the end of the word before it (the seam, `-y` before `q`). At the start of a line there is no word before it; the nearest written word is the first word of the line above (`dshedy` above `qokeedy`).
- **Forced question, two machines:** `SeamFromAbove`: what the seam does takes the word above as its predecessor, so the start of a line goes by the **end** of the first word above it and the order on the margin is the seam seen from the side. `GlyphAbove`: the eye sees the sign the line above **starts** with and the hand starts otherwise (the next sign on the wheel).
- **Machines both ways:** a pair of lines is written as (first word above, start below) and read back; verified.
- **Counts over pairs of lines of the body** (`a` = the first sign of the first word above, `e` = its last sign, `b` = the first sign of the line below): `the end beyond the start` = what `e` says about `b` when I know `a` (null: `b` dealt among pairs with the same `a` and the same place in the paragraph); `the start beyond the end` the other way round; `like the seam` = the correlation of the moves `(e, b)` on the margin with the moves (end of a word, start of the next) along the line.
- **Plants** (strength 0.3, 15 texts): starts dealt with the place kept, then written by each machine.

## Result (z against the null, reach of 300; for plants the mean z and how many texts under 2.5 %; ZL / IT)
| text | the end beyond the start | the start beyond the end | like the seam |
|---|---|---|---|
| **B, manuscript** (1487 / 1468 pairs) | **`−1.1 / −1.2`** (261, 266) | **`+7.0 / +6.9`** (0, 0) | `−1.1 / −1.3` (269, 269) |
| B, `SeamFromAbove` | `+3.4 / +2.9` (15/15, 14/15) | `−0.1 / +0.2` | `+3.5 / +3.2` (15/15) |
| B, `GlyphAbove` | `−0.2 / 0.0` | `+18.2 / +17.8` (15/15) | `+0.1 / +1.0` |
| **A, manuscript** (1048 / 1031) | `+1.5 / +1.4` (22, 30) | **`+12.7 / +11.3`** (0, 0) | `−2.4 / −2.2` (298, 297) |
| A, `SeamFromAbove` | `+0.8 / +0.8` (4/15, 2/15) | `−0.1 / +0.3` | `+1.7 / +1.5` (5/15, 6/15) |
| A, `GlyphAbove` | `+0.8 / −0.2` | `+14.1 / +13.3` (15/15) | `+1.0 / +0.6` |

## Verdict
1. **FELL in B (calibrated): `SeamFromAbove`.** The end of the first word above says nothing beyond its start about the start of the line (`z −1.1 / −1.2`) and the vertical table does not resemble the seam; the plant is seen in 15 and 14 of 15 texts.
2. **HOLDS (B and A): `GlyphAbove`.** The start of the word above says a lot about the start of the line even when the end is known (`z +7` in B, `+11` to `+13` in A).
3. **In A the "end" cannot be evaluated** (the plant of the seam passes in only 2–4 of 15, the seam itself is weak in A); the vertical table there is rather the opposite of the seam (`−2.4 / −2.2`).

## Forced condition onward
What the seam does inside a line does **not work** at the start of a line: the start of a line has no "word before it" even in the word above it. It is decided by the sign the line above begins with. Together with `E1` (the tie across the end of a line disappears) this says: the seam is a tie between neighbouring words on a line and nothing else replaces it; the start of a line is a second, separate rule. A machine should have two different things: the seam (end → start, along the line) and the margin (start → start, down).

## Limits
Only the first and last sign of the first word; signs under 30 occurrences merged into `other`. Place in the paragraph in three degrees from the top and from the bottom. ZL and IT are not independent.
