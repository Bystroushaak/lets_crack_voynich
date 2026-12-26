# Which ending does `am` at the right margin stand for? For no single one: for the whole family `a`, and what `am` adds is missing from its other members at the margin

```toml
datum = "2026-12-26"
jmeno = "lab_margin_form"
rodina = "astrolab_lab"
co = "Machine MarginForm(ending), in which the last word of a line may be written with am instead of a given ending (one flag per line) and the reader puts the ending back, read both ways on 2449/2449 (ZL) and 2437/2437 (IT) lines for 9 endings."
otazka = "Which ending inside the lines does am at the right margin stand for: a single one, or a family of endings?"
mira = "The stems of the last words in -am as a mixture (EM) of the stem profiles that each candidate ending takes inside the lines, and the share of words with each ending inside the lines, at the margin and at the end of a paragraph."
nula = "Plants: the last words in -am replaced by words from inside the lines with one ending (or two halves, or the whole family in its inside shares), the ending turned into am, in 8 texts; the mixture has to return the planted ending."
kontrola = "The plants return the planted ending with weight 0.98-1.00 for all nine endings, halves 0.48-0.51, and the whole family 0.52 / 0.49 for aiin, ain, air and 0.48 / 0.50 for ar, al with nothing outside the family."
skript = "data/results/2026-12-26_lab_margin_form/machine.py"
verdikt = "partly"
vysledek = "In Currier B (376 last words in -am, ZL / IT) no single ending carries am (none above 0.25 / 0.17), the stems are those of the family a (0.705 +- 0.039 / 0.697 +- 0.048), and the family is missing 12.0 / 12.5 points at the margin against 12.1 points that am adds there."
fakta = ["I685"]
skripty = ["data/results/2026-12-26_lab_margin_form/machine.py"]
soubory = ["data/results/2026-12-26_lab_margin_form/run.txt", "data/results/2026-12-26_lab_margin_form/run_a.txt"]
data_v_gitu = true
vyplneno = "26 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_margin_form), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor (clean reading):** the lines of `f85r1` end `otam` (.2), `otedam` (.3), `tdam` (.5), `oram` (.8), `opakam` (.11), `dam` (.18), `dam lam` (.19), `okam` (.29), `olkam` (.32). `-m` stands at the right margin (`A32`), the lines closed by it are no longer, and the word is not cut out of its own line (`closed_at_margin`). What is left: the hand writes the same word as inside a line, only its ending takes another form at the margin. **What was done before:** only the swap of the last sign (`m` for `r`, `l`; `A28` warning, `A30` warning, `A31`). A whole ending (`am` for `aiin`) nobody tried.
- **Machine `MarginForm(ending)` both ways:** the last word of a line may be written with `am` in place of a given ending, one flag per line; the reader puts the ending back. `read(write(x, flag)) == (x, flag)` and `write(*read(line)) == line` for 9 endings on `2449/2449` and `2437/2437` lines.
- **Count 1, stems:** the stem of every last word in `-am` (the word without `am`) against the stems that each candidate (`aiin ain air ar al y dy ol or`) takes inside the lines (words that are neither first nor last). A mixture of the candidates' profiles fitted to the stems of the margin (EM); `own` is what none of them explains.
- **Count 2, room at the margin:** the share of words with a given ending inside the lines, at the margin (the last word of a line inside a paragraph) and at the end of a paragraph.

## Result, Currier B (ZL / IT; 376 / 376 last words in `-am`)
| group of endings | weight in the mixture (+- spread over resampling) | share of words inside -> at the margin, in % |
|---|---|---|
| `aiin`, `ain`, `air` | `0.419 +- 0.062` / `0.449 +- 0.071` | `17.33 -> 9.11` / `17.72 -> 9.01` |
| `ar`, `al` | `0.287 +- 0.079` / `0.248 +- 0.078` | `14.42 -> 10.64` / `14.38 -> 10.55` |
| **family `a` together** | **`0.705 +- 0.039` / `0.697 +- 0.048`** | **`-12.00` / `-12.54` points** |
| `or`, `ol` | `0.077 +- 0.031` / `0.107 +- 0.037` | `10.82 -> 7.38` / `11.51 -> 7.36` |
| `y`, `dy` | `0.042 +- 0.020` / `0.036 +- 0.019` | `46.47 -> 40.38` / `47.05 -> 40.45` |
| own stems | `0.176 +- 0.020` / `0.161 +- 0.019` | – |

`am` itself: inside `0.49 / 0.51 %`, at the margin **`17.21 / 17.34 %`**, at the end of a paragraph `7.84 / 7.89 %`. The share of the family in `am` by stems: `0.705 x 17.21 = 12.1` points (IT `12.1`); the other members of the family are missing `12.0 / 12.5` points at the margin (`aiin -5.2 / -5.5`, `ar -4.1 / -4.0`, `ain -2.0 / -2.1`, `air -1.1 / -1.1`, `al +0.3 / +0.2`). At the end of a paragraph `aiin` is not missing (`10.72 / 10.93`).

**Plants** (last words in `-am` replaced by words from inside the lines with one ending, the ending turned into `am`; 8 texts): the mixture returns the planted ending with weight `0.98-1.00` for all nine; half and half `aiin + ar` `0.49 / 0.51`, `ar + al` `0.48 / 0.50`, `aiin + y` `0.49 / 0.49`; the whole family in the proportion it has inside the lines: `aiin, ain, air` `0.52 / 0.49`, `ar, al` `0.48 / 0.50`, nothing outside the family.

## Verdict
1. **FELL (calibrated): `am` at the margin as the form of a single ending.** No candidate is above `0.25 / 0.17`. The trace from `closed_at_margin`, that it could be `-y`, falls too (`0.04 +- 0.02`).
2. **HOLDS: the stems of the words in `-am` are stems of the family `a`** (`0.70`), within the family roughly in the proportion it has inside the lines (the members with commas `0.59 / 0.64` of the family, the plant "family as inside" `0.52 / 0.49`, spread `0.06-0.08`).
3. **HOLDS (two independent counts meet within half a point):** what `am` adds at the margin from the stems of the family (`12.1` points), that is missing there from its other members (`12.0 / 12.5`).
4. **UNSTABLE:** the split between the individual members (`aiin` `0.25 / 0.17`, `al` `0.16 / 0.09`); ZL and IT read commas and `r`/`l` differently (`A31`).
5. **Currier A differently** (107 words, `run_a.txt`): `am` `0.97 -> 7.42 %`, `aiin` is not missing at the margin (`10.5 -> 14.4`), `ol` and `or` vanish (`16.1 -> 4.2`, `10.0 -> 2.7`); the family in the mixture `0.66 +- 0.08`.

**Forced condition onward:** at the right margin of B almost half of the words of the family `a` carry the ending `am` (`17.2` out of `37.0 %`), inside a line `1.5 %`. Which member of the family the hand writes is therefore partly decided by the place on the page, not by the input; the reader at the margin cannot tell which member stood there otherwise (`A31`). It fits the canon (the family `a` as one sign, `remotefox_abeceda.md`). New hypothesis: also inside a line the member of the family is chosen by the surroundings (the seam to the next word), not by the message.
**Limits:** the counts cannot tell "the ending is rewritten at the margin" from "the words in `am` like the margin and push out the other members"; the agreement of the stems and the loss is for the first. The shares at the margin move elsewhere too (`dy -7.5`, `ol -2.2` points). The stem is by EVA signs. ZL and IT are not independent.

Note at import (26 Dec 2026): the growth of the a family along the line is I95 (and lab run M35), as the author noted after measuring.
