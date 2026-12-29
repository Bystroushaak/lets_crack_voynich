# next_pointer_direction: the direction of the pointers inside a word and the choice of the mark 17.5°

```toml
datum = "2026-12-27"
jmeno = "lab_next_pointer_direction"
rodina = "astrolab_lab"
co = "The cell next-pointer of the table of operations: inside a word the hand goes to the next pointer against the clock; the four moves inside a word and the choice of the mark 17.5 degrees tested on the clean pages f66r and f85r1."
otazka = "Has each of the four quarter steps a witness of its own, and would any order of the same words on the ring give a mark and a direction that write the clean pages as well?"
mira = "Clean words that no single piece writes, written alone, by each of the four moves; words of the clean page written alone at the drawn wheel against dealt wheels."
nula = "The four pieces of every input dealt among the pointers; the six orders in which a round can visit the four rows; the 51 words of ring 1 dealt in another order onto the same places, the best setting taken for every dealt wheel (100 wheels)."
kontrola = "Text written by the machine with each of the four moves is named correctly by the test. Plant of the selection null: a page written by the machine entirely 343 against 154 ± 22, 0 of 100 (direction 146 against 44 ± 7, 0 of 100); written half 171 against 136 ± 17, 4 of 100 (direction 56 against 42 ± 7, 4 of 100). The direction cannot be evaluated."
skript = "data/results/2026-12-27_lab_next_pointer_direction/machine.py"
verdikt = "open"
vysledek = "Inside the frame the move next pointer against the clock leads (122 / 143 words written, 37 / 36 witnesses of its own), but a zigzag order of rows writes 120 / 122 and the mark 17.5 degrees is not beaten by dealt wheels (f66r: 157 against 172 ± 18, 80 of 100 at least as many; f85r1: 168 against 166 ± 22, 34 of 100); the cell stays open, not forced."
fakta = ["I689"]
skripty = ["data/results/2026-12-27_lab_next_pointer_direction/machine.py", "data/results/2026-12-27_lab_next_pointer_direction/selection.py"]
soubory = ["data/results/2026-12-27_lab_next_pointer_direction/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_next_pointer_direction), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Cell:** `next-pointer` stays open, not forced (`f66r.51`); a note added to `[frame]` that the choice of the mark does not beat a dealt wheel.

**Place.** `f66r.51` `qokeedy` = `3:q 2:ok 1:e 4:e 3:d 2:y`: a wheel and a half, a single reading, written only by the move "next pointer against the clock". The pieces are the shortest distinguishing prefixes of the contacts (I586, model `short`), not fitted to the text. Astra left `f66r` out when she chose the mark.

**Inside the frame the move leads.** Clean words that no single piece writes, written alone:

| move inside the word | f66r (308) | f85r1 (318) | witnesses of this move only |
|---|---|---|---|
| next pointer against the clock (the cell) | 122 | 143 | 37 / 36 |
| next pointer with the clock | 56 | 61 | 9 / 5 |
| opposite pointer | 77 | 77 | 11 / 8 |
| same pointer | 95 | 79 | 6 / 6 |

Every quarter step has witnesses of its own (12 to 15 different joins): 4→3 `e+d`, 3→2 `d+y` `d+ai`, 2→1 `ai+i`, 1→4 `i+n` `ch+e`. Pieces of every input dealt among the pointers: the difference of the two directions 15 ± 12 and 20 ± 15 against +66 and +82 (0 of 100). Text written by the machine with each of the four moves is named correctly by the test. Scale B: 9,583 / 4,345 / 5,596 / 6,072 of 21,622 (IT 9,539 / 4,310 / 5,601 / 6,020).

**It does not stand up to two nulls.** The zigzag order of rows 1-3-2-4 writes 120 on `f66r` (the cell 122), on `f85r1` 122 (143). And the choice: the mark 17.5° is the best of 5,574 settings in two directions (I585, I586). Null `selection.py`: 51 words of ring 1 dealt in another order onto the same places, the best setting for every dealt wheel (100 wheels):

| words of 343 written alone | drawn wheel, 17.5° | dealt wheels | at least as many |
|---|---|---|---|
| f66r | 157 | 172 ± 18 | 80 of 100 |
| f85r1 | 168 | 166 ± 22 | 34 of 100 |
| f66r, setting chosen on f85r1 | 157 (Astra's blind choice) | 159 ± 24 | 51 of 100 |
| largest loss from turning the direction, f66r / f85r1 | 66 / 83 | 56 ± 9 / 67 ± 9 | 18 / 6 of 100 |

**Plant of the selection null.** A page written by the machine entirely: 343 against 154 ± 22, 0 of 100 (direction 146 against 44 ± 7, 0 of 100). Written half: 171 against 136 ± 17, 4 of 100 (direction 56 against 42 ± 7, 4 of 100), so below the threshold of 1 %. The coverage of the manuscript, however, lies in the middle of the null, not at its edge like the half plant. The direction cannot be evaluated.

**What follows.** At 17.5° all four pointers read one arc of ring 1 (47 signs, places 75 to 121 of 157). A ring filled with 51 random words of Currier B prose of the same lengths gives the same: 172 ± 26 and 171 ± 26, at least as many in 35 and 27 of 50 (direction 11 and 8 of 50). So the table 4×17 needs from f57v neither the order of the words nor the words themselves: it is one of many equally good divisions of short pieces of text into four rows. A cell forced or excluded in this frame says something about this table, not yet about the wheel.

**Limits.** The words are counted written alone on two clean pages, not Astra's cost of lines across B. Dealt and foreign rings have fewer usable settings (316 to 4 550 of 5 574), which goes against the null. The foreign words are from ZL outside both clean pages. The count is guarded by agreement with the reader of `table.py` (157 and 168).

Updated at import on 27 Dec 2026 with the author's second null (a ring of foreign prose words, `selection.py --foreign`).

Review note (27 Dec 2026, wheel agent): the dealing of whole words is the right null. The main table compares Astra's setting on the drawn wheel with the best setting of each dealt ring; same against same, from the output: best against best 166 and 183 (at least as many in 59 and 21 of 100), setting carried over from the other page 153 and 125 (58 and 86 of 100). All three readings put the drawing in the middle of the null. The sentence that the table 4x17 is not shown as the layout of the wheel is wider than the data: precisely, the content of the table from ring 1 is not told apart from the same words in another order or from other words of the book. See I689.

Correction (28 Dec 2026): the author withdrew the sentence that a cell forced or excluded in this frame speaks about the table, not about the wheel. RemoteFox (lab chat, 28 Dec, translated): the wheel is given and the program of its use is sought; the dealt comparison judges the inscriptions, not the procedure. What remains is the narrow result about one way of using the wheel. See I689.
