# move_set_for_line: is the move of the pointer across the space set for the whole line?

```toml
datum = "2026-12-27"
jmeno = "lab_move_set_for_line"
rodina = "astrolab_lab"
co = "The cell move-set-for-the-line of the table of operations: at a space the hand moves the same number of pointers through the whole line, the number being the setting of the line."
otazka = "Is the move of the pointer across the space set for the whole line?"
mira = "Among the spaces of one line that allow a single move only, how often two of them want the same move (agreement inside the line)."
nula = "The same words shuffled inside their line (keeps what rhyming neighbours do on their own)."
kontrola = "Plant, one move per line (20 times): agreement 99.7 to 100 %, z +102 to +218. Plant, move drawn at every space (20 times): 23.7 to 26.1 %, z -3.1 to +2.2."
skript = "data/results/2026-12-27_lab_move_set_for_line/machine.py"
verdikt = "no"
vysledek = "Text written with one move per line agrees 99.7 to 100 %, the manuscript 26.5 % in B prose ZL against 25.1 ± 0.6 % shuffled (z +2.2), 30.8 % against 25.9 ± 4.3 % on the clean pages (z +1.1); the three lines that looked well were a chance of small numbers."
fakta = []
skripty = ["data/results/2026-12-27_lab_move_set_for_line/machine.py"]
soubory = ["data/results/2026-12-27_lab_move_set_for_line/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_move_set_for_line), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Cell:** `move-set-for-the-line`, excluded (`f66r.51`, `f85r1.19`, `f85r1.5`)

**Places:** where the table writes two neighbouring words in one way only, the move of the pointer across the space is given (0 holds, 1 next, 2 opposite, 3). No number holds for the whole text (`hold-across-space`, neon). Inside three lines, however, it repeats (`.` = the table does not write both words, `?` = more moves fit):

    f85r1.19  okchy [.] okchdy [.] otchedy [2] dam [2] lam
    f85r1.5   … okchy [.] kedy [1] tedy [1] tdam
    f66r.51   … okal [?] okedy [3] qokeedy [3] qokal [?] okedy [0] qokshd

**Operation:** at a space the hand moves by the same number of pointers through the whole line; the number is the setting of the line (its conjecture of the line setting as one concrete operation).

**Machine:** `table.py`, a new method `Frame.spans(word)` = on which pointers a word can begin and end. The moves taken from it agree with the reader on all 565 pairs of words of the clean pages. **Count:** two spaces of the same line with a single possible move want the same move. **Null:** the same words shuffled inside the line (holds what rhyming neighbours do on their own).

| text | spaces with a single move | agreement in the line | shuffled in the line | z |
|---|---|---|---|---|
| clean pages (68 lines) | 112 | 41 of 133 (30.8 %) | 25.9 ± 4.3 % | +1.1 (25 of 200) |
| B prose ZL (2,449 lines) | 4,236 | 1,248 of 4,713 (26.5 %) | 25.1 ± 0.6 % | +2.2 (4 of 200) |
| B prose IT (2,437 lines) | 4,117 | 1,180 of 4,431 (26.6 %) | 25.2 ± 0.7 % | +2.3 (1 of 200) |
| plant: one move per line (20×) | | 99.7 to 100 % | | +102 to +218 |
| plant: move drawn at every space (20×) | | 23.7 to 26.1 % | | −3.1 to +2.2 |

- **FALLS (calibrated).** Text written by a machine with one move per line has an agreement of almost 100 %, the manuscript 26.5 %. The three nice lines were a chance of small numbers; `f66r.51` moreover wants 3, 3 and then 0 in one line.
- **The rest:** in B the agreement is 1.4 points above the shuffle (z +2.2 / +2.3). For an operation that is too little by two orders of magnitude; most likely a similarity of neighbouring words that the shuffle inside the line does not hold completely. I did not pursue it further.
- **What this means for the table:** with `hold-across-space` and `pointer-before-inputs` (both neon, the same day) no known rule is left at the space in Astra's frame. Moves 0 to 3 split 1,127 / 879 / 828 / 1,402 (ZL). The first pointer of a word is in this frame either the choice of the scribe, or it is carried by something that is not in the table; the open cell `carried-across-space` (I596, I598) says only that it goes with the last sign of the word before.
- **Limits:** only spaces where the table writes both words and the move is single (about a quarter of the spaces); the pieces are Astra's, fitted to the text. I do not test the setting of the line by any quantity other than the move of the pointer. ZL and IT are not independent.
