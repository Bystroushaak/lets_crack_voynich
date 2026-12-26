# Is the last word of a line that ends in `-m` a word of its own line, closed with `am`? As a rule no; the line holds only as much of it as it holds of other words

```toml
datum = "2026-12-26"
jmeno = "lab_closed_at_margin"
rodina = "astrolab_lab"
co = "Machine ClosedAtMargin, in which the last word of a line is written out or given as the word at place i, cut after n signs and closed with am, om or m, read both ways on 2449/2449 (ZL) and 2437/2437 (IT) lines."
otazka = "Is the last word of a line that ends in -m a word that already stands in its own line, cut and closed with am?"
mira = "For the last words in -m, the count of lines where the word without its closing is the start (stem of at least 2 signs) of a longer earlier word of the line, and the count of lines where an earlier word starts with the same two or three signs (head 2, head 3)."
nula = "The last words dealt among the lines of the same page that end in the same kind of word (500 deals), so that the last word keeps its place at the margin and its page and loses only its own line."
kontrola = "Plants on a text with dealt last words: plain 0/8 seen, last word of an m line made as an earlier word of the line cut before -y and closed with am at 0.1 of the lines seen 8/8 (z +31.8 / +28.9), from -ar at 0.1 seen 4/8 and at 0.2 8/8."
skript = "data/results/2026-12-26_lab_closed_at_margin/machine.py"
verdikt = "no"
vysledek = "In Currier B (ZL / IT) the last word in -m has a stem in its line in 86 of 446 lines against 69.5 +- 5.1 dealt (z +3.2, 1 of 500; IT 82 / 70.9, z +2.2, 10 of 500), which is +16.5 / +11.1 lines against +29 to +32 of a plant of a tenth, and the penultimate word in -y shares its start with the line as much (235 / 189.0, z +4.8)."
fakta = ["I685"]
skripty = ["data/results/2026-12-26_lab_closed_at_margin/machine.py"]
soubory = ["data/results/2026-12-26_lab_closed_at_margin/run.txt", "data/results/2026-12-26_lab_closed_at_margin/run_body.txt"]
data_v_gitu = true
vyplneno = "26 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_closed_at_margin), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor (clean reading):** `f85r1.3` `tarar otedy opcheey ykdair chy qotedy qokchdy otedy cheol saiin otedam`, `f85r1.2` `… otedy … otedy chckhdy otam`, `f85r1.29` `… okar otar otchy okam`, `f85r1.30` `… otal otchdy otalom`, `f66r.74` `… otchedy oteochey … otam`. Words in `-m` stand mainly at the right margin (`A32`) and the lines that end in them are not longer (`A32`: 0.99 against 1.01), so it is not a word squeezed into the rest of the room. The line looks as if the hand took a word that already stands in it, cut it and closed it with `am`.
- **What was done before:** the swap of the last sign only (`m` for `r`, `l`) in the whole book: `A28` warning, `A30` warning, `A31` (it cannot be guessed whether `r` or `l`); the theory `konec_radku_am` not tried. The tie to its own line nobody measured.
- **Machine `ClosedAtMargin` both ways:** the words of the line before the last are written out; the last is written out, or given as "the word at place *i*, cut after *n* signs, closed with `am` / `om` / `m`". `write(*read(x)) == x` on `2449/2449` and `2437/2437` lines (105 and 106 last words can be given as a word of the line).
- **Count:** `stem` = the word without the closing is the start of a longer earlier word of the same line (stem of at least 2 signs); `head 2 / 3` = an earlier word of the line starts with the same two / three signs. Against the last words dealt among the lines of the same page that end in the same kind of word (the word keeps its margin and its page, loses only its own line). The same for the penultimate word, as a measure of how alike the words of a line are anyway.

## Result, Currier B (seen / dealt, z, how many of 500 deals reach it; ZL / IT)
| word | lines | `stem` | `head 3` |
|---|---|---|---|
| **last in `-m`**, all lines | 446 / 467 | **86 / 69.5 +- 5.1, `z +3.2` (1)** / 82 / 70.9, `z +2.2` (10) | `+2.7` (2) / `+1.7` (26) |
| last in `-m`, without the first lines of paragraphs | 343 / 361 | 74 / 62.7, `z +2.4` (5) / 71 / 65.5, `z +1.1` (72) | `+1.6` (34) / `+0.6` (164) |
| last in `-y`, all | 1028 / 1024 | – | `+2.3` (9) / `+1.8` (25) |
| **penultimate in `-y`**, all | 1098 / 1084 | – | 235 / 189.0, `z +4.8` (0) / `z +4.2` (0) |
| penultimate in `-n`, all | 490 / 512 | – | `+2.8` (3) / `+2.9` (2) |

Where the stem finds a longer word of the line, that word goes on (seen / dealt): `y` **13 / 6.0** (IT 14 / 6.1), `edy` 6 / 3.8, `ar` 5 / 5.5, `aiin` 5 / 5.4, `ain` 5 / 5.2, `ol` 4 / 1.4.

**Plants** (last words dealt, then with a share of the last word of an `-m` line being an earlier word of the line, cut before its ending and closed with `am`; 8 texts, seen = at most 2 of 200; ZL / IT, all lines): no intervention 0/8; from `-y`, share 0.1 (41 words): `stem` `+31.8 / +28.9`, **8/8, 8/8**; from `-y` 0.2: 8/8; from `-ar` 0.1 (20 words): `+12.2 / +10.5`, 4/8, 4/8; from `-ar` 0.2 (40 words): 8/8, 8/8.

## Verdict
1. **FELL (calibrated for `-y` from a tenth, for `-ar` from a fifth of the lines): the last word in `-m` is not, as a rule, a word of its own line closed with `am`.** The text has `+16.5 / +11.1` lines more of 446 / 467; a plant of a tenth gives `+29` to `+32`.
2. **WEAK: a word in `-m` at the margin belongs to its line about as much as any other word** (ZL 1 of 500, IT 10 of 500; without the first lines of paragraphs 5 and 72). The penultimate word in `-y` shares its start with the line to the same degree (`+46` lines of 1098, 0 of 500). The anchor `f85r1.2-.3` is thus a general similarity of the words of a line, not a peculiarity of the margin; but it is not a foreign filler from another source either.
3. **TRACE (a count after the result, 13 and 14 lines):** where the `-m` word has its longer twin in the line, the twin ends in `-y` twice as often as after dealing, in `-ar` equally often. The shape of the anchor `otedy -> otedam`; the swap of `m` for `r` (`A28`) has no support from the line.

**Forced condition onward:** `-m` at the margin does not arise by a visible cut of a word from the line. Closing from `-ar` below a fifth of the lines cannot be evaluated. Open: is `X+am` at the margin the form `X+y` from inside the lines (`otam` / `oty`, `dam` / `dy`, `chdam` / `chdy`)? Only the swap of one sign was tried in the book, not of the whole ending.
**Limits:** lines of 3 words or more; the stem by EVA signs, the heads by signs with a bench as one. The kind of the last word by its last sign. ZL and IT are not independent. Currier A not measured.

Note at import (26 Dec 2026): readings of an added word or a filler run against the project's axiom that nothing is added to the ciphertext (every sign is output of the procedure with the wheel); they stand here as the author's reading, not as a finding.
