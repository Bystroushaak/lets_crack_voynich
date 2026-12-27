# q_outside_prose: check of "a unit outside a prose paragraph has no `q`"

```toml
datum = "2026-12-27"
jmeno = "lab_q_outside_prose"
rodina = "astrolab_lab"
co = "Check of q_counts_neighbours with another null and on units the first run did not see: circles of text and freely standing blocks, with an exact test on the same page."
otazka = "Do labels, circles and standalone lines lack q against the same words in prose, and is it the unit rather than the page or the margin?"
mira = "Share of q among words in o / qo, observed against the base; on single pages a hypergeometric test of the unit against the blocks of the same page; the seam inside circles in bits against a shuffle in the line."
nula = "Both: the same word after the same end of the word before times the page level, only from words inside prose (third and later lines, not the first two words of a stretch, not last in a line, at least 7 words to the end of the paragraph)."
kontrola = "Text without special places is flagged by the base 0 to 1 of 20 times (circles in ZL 4 of 20, so judged by count: as few q as the manuscript 0 of 20); the page and same-word nulls failed their own control and are not used; a text where labels, circles and lines keep a third of q is seen 18 to 20 of 20, same-page test 10 to 20 of 20, empty 0 to 2 of 20."
skript = "data/results/2026-12-27_lab_q_outside_prose/machine.py"
verdikt = "partly"
vysledek = "Circles of text in B have q on 17 of 305 words in o / qo against 83.9 expected (IT 11 of 90 against 24.8), labels 3 of 79 against 37.3, while freely standing blocks behave like prose (62 of 166 against 64.0); standalone lines are weakened (4 of 34 against 9.5 after the edge losses)."
fakta = []
skripty = ["data/results/2026-12-27_lab_q_outside_prose/machine.py"]
soubory = ["data/results/2026-12-27_lab_q_outside_prose/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_q_outside_prose), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-27_lab_q_counts_neighbours`.

Anchor `f85r1.19` `okchy okchdy otchedy dam lam` (a line standing alone, three words in `o`, no `qo`). It checks `q_counts_neighbours` with another null and on units the first run did not see (circles, free blocks). Machine `RunningMark` (`q` before a word in `o`, the reader removes it): round trip 23 949 / 23 175 words (ZL / IT), language B.

Null "both" = the same word after the same end of the word before x the page level, only from words inside prose (3rd and later line, not the first two words of a stretch, not last in the line, at least 7 words to the end of the paragraph). Words in `o`/`qo`: with `q` / all against expected.

| unit | ZL | IT |
|---|---|---|
| labels by figures | 3 / 79 against 37.3 | 3 / 80 against 36.9 |
| labels of the map | 1 / 95 against 34.4 | (IT has none) |
| circles of text (f85r2, map, f86v4) | 17 / 305 against 83.9 | 11 / 90 against 24.8 |
| - only words with a neighbour on both sides | 17 / 283 against 77.1 | 11 / 85 against 23.0 |
| freely standing blocks (`Pb`) | 62 / 166 against 64.0 | 62 / 145 against 54.3 |
| lines standing alone (16) | 4 / 34 against 11.6 | 4 / 33 against 11.9 |
| - only words between the first and the last | 4 / 21 against 7.1 | 4 / 20 against 7.3 |
| column of f66r (5 words + 5 signs `o`) | 4 / 10 against 3.8 | 4 / 10 against 3.4 |

- **HOLDS:** labels and circles have almost no `q`, even in the middle of a circle of 35 words. On the same page (exact test): f85r2 circle 2/34 against the block 19/48 (0.0004); map 7/310 against 4/21 (0.003); f75v 3/15 against 90/170; f82r 1/11 against 84/105; f82v 0/13 against 97/146. Lower on 7 pages of 7.
- **HOLDS:** a free block behaves like prose (`q` 0.97 of the base, seam z +5.3). So it is neither the edge of the page nor the page.
- **EXCEPTIONS:** circles of f86v4 (9/56 against 13.9; the prose of that page 6/22) and the column of f66r.
- **WEAKENED:** lines standing alone. The whole is missing (as few `q` 0 of 20 texts without special places); even when the first and last word get the edge losses of prose (0.52 and 0.52), 9.5 are expected against 4 (0.014 / 0.012). The middle words alone, 4/21 against 7.1 (0.088), are undecided: the sentence of the first run "in the middle of a line there is no `q`" is not shown.
- **CORRECTION (wheel agent, bus #1562), recounted:** the line start is two things: first word of the 2nd line 26/137 against 50.3 (0.52), of the 3rd and later 250/360 against 169.7 (1.47). End of an ordinary line 219/712 against 262.5 (0.83). Last word of a paragraph 33/172 against 63.2; first after a drawing 16/88 against 36.4, second 31/70 against 33.1.
- **NEW CONDITION:** in a circle the seam is there (end of the word before to the start of the word, z +3.4 / +2.0), after removing `q` +4.0 / +1.6; prose of the same size has after removing `q` a median of +7.5 / +2.8 and at least +3.5 / +0.5. A circle is not a row of lonely words: the words follow on each other and `q` is still missing (after `-y` `q` has 5 % of words in a circle, 32 % in prose). A machine where `q` follows by itself from the state after a word in `-y` does not write a circle.
- **CONTROL:** text without special places is flagged by "both" 0 to 1 times of 20 (circles ZL 4 times, so judged by count: as few `q` as the manuscript 0 of 20 for labels, circles and lines). The nulls "page" (labels 14/20) and "word" (map 8/20, circles 17/20) FAILED the control and are not used. Text where labels, circles and lines keep a third of `q`: "both" 18 to 20 of 20; the same-page test 10 to 20 of 20, empty 0 to 2 of 20 (f66r in IT 3).
- **Language A (description only):** labels 0/128 against 49.8; lines standing alone 1/15 against 5.8.
- **Limits:** 16 lines; the circles stand on the map (215 of 305 words) and f85r2; which edge of prose to assign to the first word of a line is the author's choice; "word starts in a circle as in prose after `-y`" holds only on the map, not in IT.
- **Hypothesis after the break (untested):** `q` does not belong to what is carried between words but to the kind of text: continuous exposition has it, naming (a label, a circle, a title) does not.

Review note (27 Dec 2026, wheel agent, own recount): the circles agree (17 of 305 against 99.0 with another base; f85r2 0.0004, map 0.007, f86v4 no difference, 0.26). Two objects carry it, f85r2 and the map; the other pages of the list of seven are labels of the bathing pages (D9), not circles. The kind-of-text hypothesis is not used: two of the four objects are exceptions. See I69, D9.
