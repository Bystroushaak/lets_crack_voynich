# form_or_filler: a word in `-am` at the margin is a word of the text in another form, not a word added to the end of a line

```toml
datum = "2026-12-26"
jmeno = "lab_form_or_filler"
rodina = "astrolab_lab"
co = "Two machines, MarginForm(form) (the ending of the last word rewritten to am) and MarginFiller (one word in -am added after the last word, the reader drops it), both read both ways on 2449/2449 (ZL) and 2437/2437 (IT) lines."
otazka = "Is a word in -am at the margin a word of the text in another form, or a word added to the end of the line?"
mira = "Three counts on the 376 / 376 lines of Currier B that end in -am: before (the family a on the word before, z against a label dealt within the page), seam (bits from the word before about the first sign, z against words dealt among closed lines), room (points of the family that are missing from the last words of the other lines)."
nula = "A label dealt within the page for before, words dealt among the closed lines for seam, the last words of the other lines for room."
kontrola = "Plants in 8 texts each on a text without the last words: the plant form is seen as written (seam 8/8), and the three fillers (anywhere, the margin avoiding the family at 0.25 and 0.4, behind the family) give their own signature; before alone does not separate form from a filler anywhere (+1.8 against +1.5)."
skript = "data/results/2026-12-26_lab_form_or_filler/machine.py"
verdikt = "partly"
vysledek = "In Currier B (ZL / IT) the seam into the word in -am is +0.177 / +0.178 bit (0/500 deals, z +9.1 / +8.4), which a filler anywhere (z -0.2 / -0.5) and behind the family (0.0 / +0.7) do not give, while the last place holds the family with am together at 37.8 against 39.3 of the penultimate (IT 37.6 against 40.2); an added word with a seam is not excluded (it needs three set values)."
fakta = ["I685"]
skripty = ["data/results/2026-12-26_lab_form_or_filler/machine.py"]
soubory = ["data/results/2026-12-26_lab_form_or_filler/run.txt"]
data_v_gitu = true
vyplneno = "26 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_form_or_filler), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor (clean reading):** f85r1.19 `okchy okchdy otchedy dam lam`, f85r1.3 `... cheol saiin otedam`, f85r1.11 `raiin aiin opakam`. It follows `margin_form`: the same counts left room for the old reading of `-am` as a filler of the line.
- **Machines:** `MarginForm(form)` (the ending of the last word rewritten to `am`) and `MarginFiller` (one word in `-am` added after the last word, the reader drops it). Both ways `2449/2449` (ZL) and `2437/2437` (IT) lines.
- **Run:** `timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_form_or_filler/machine.py --reading zl|it` (`run.txt`, 2 x about 15 s).

## Counts (Currier B, ZL / IT; 376 / 376 lines end in `-am`; plants in 8 texts each on a text without the last words)
| count | text | plant `form` | filler anywhere | filler, the margin avoids the family `0.25` and `0.4` | filler behind the family |
|---|---|---|---|---|---|
| `before`: the family `a` on the word before; z against a label dealt within the page | `+1.8 / +1.1` (`44.4 / 43.9 %`) | `-0.5 / -1.2` (below 0/8, 2/8) | `+1.5 / +1.3` | `-3.5 / -2.7` (7/8, 6/8) and `-5.8 / -5.1` (8/8, 8/8) | `+23.7 / +23.9` (`100 %`, 8/8) |
| `seam`: bits from the word before about the first sign; z against words dealt among closed lines | `+9.1 / +8.4` (0/500) | `+12.1 / +12.0` (8/8) | `-0.2 / -0.5` (0/8) | `-0.9 / +0.3` and `+0.4 / 0.0` (0-1/8) | `0.0 / +0.7` (0/8) |
| `room`: points of the family that are missing from the last words of the other lines | `7.0 / 7.3` | `7.7 / 7.2` | `-5.8 / -7.0` | `3.8 / 3.1` and `10.4 / 10.2` | `9.8 / 9.2` |

- The seam into a word in `-am` is `+0.177 / +0.178` bit, for the last words of the other lines `+0.152 / +0.145`, after dealing `-0.34 / -0.32`.
- The lines inside paragraphs closed in `-am` are not longer: `10.60` words against `10.54 +- 0.07` (z `+0.8 / +0.7`), the width in signs z `+0.7 / +1.2`. Over all lines z `+5.2` comes out; the short last lines of paragraphs do it.
- **The family `a` by place in the line** (1832 / 1817 lines of 7 or more words inside paragraphs), family + `am` in %: first `35.6 + 0.2`, second `27.3 + 0.2`, third `29.7 + 0.3`, third from the end `34.4 + 0.5`, penultimate `37.7 + 1.6 = 39.3` (IT `40.2`), last `19.7 + 18.1 = 37.8` (IT `19.4 + 18.2 = 37.6`).
- The last lines of paragraphs (465) by width against the other lines of the paragraph: below `0.5` end in `-am` `12` of `124` (IT `9` of `118`), `0.5-0.9` `15` of `301` (IT `19` of `297`), `0.9-1.05` `7` of `35` (IT `6` of `39`); the width of the closed ones as after dealing (z `+0.2 / +0.1`). No plant, description only; it fits `A32` (`89` per mille at the end of a paragraph).

## Verdict
- **FELL (calibrated):** a word in `-am` as a word added to the end of a line, in three planted forms. One added at random has no seam and does not take from the family of the other last words; one added after a word of the family has `100 %` of the family before it (text `44 %`); one added at a margin that avoids the family has less family before it (the text is on the opposite side).
- **HOLDS:** `MarginForm`. A word in `-am` follows the word before it like any other last word, and the line with it is not longer. At the last place the family with `am` together holds the share of the penultimate place (`37.8` against `39.3`, IT `37.6` against `40.2`), and `am` is less than half of that.
- **NOT EXCLUDED:** an added word that has a seam, after a word of the family in `25 %` and otherwise in `12 %`, at a margin that avoids the family by `10` points. It gives all three counts, but needs three set values; `form` needs none. `before` alone does not separate `form` from a filler anywhere (`+1.8` against `+1.5`).
- **CORRECTION of `margin_form`:** the loss of `-y` at the margin (`46.5 -> 40.4 %`) is not a swap; the family `a` grows along the line (`27 -> 38 %`) already before the last word. In the facts I did not find this growth under three queries.
- **Forced condition:** `am` is not an extra word; it is a member of the family `a` at a word after which nothing follows in the line. A short end of a paragraph is enough for `5-10 %` (inside `0.5 %`), a full margin gives `18 %`, a drawing in the middle of a line `2.3 %` (I679).
- **New hypothesis:** the member of the family is determined also inside a line by how the hand continues to the next word (the first sign of that word it is not, M110), and `am` is the form for "does not continue". Test: how the words of the family that got `am` differ at the margin from those that stayed (`al` is not missing at all).

Note at import (26 Dec 2026): readings of an added word or a filler run against the project's axiom that nothing is added to the ciphertext (every sign is output of the procedure with the wheel); they stand here as the author's reading, not as a finding. The growth of the a family along the line, said here not to be in the facts, is I95 (and lab run M35); the author corrected this herself.
