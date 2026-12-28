# pass_without_copying: may the hand pass an arrow and copy nothing?

```toml
datum = "2026-12-27"
jmeno = "lab_pass_without_copying"
rodina = "astrolab_lab"
co = "Table `table.py` with the parameter `passes` (input 0 = a passed arrow, only between two pieces of a word); passing one arrow of four is taking the opposite one; nulls of the same size: another extra move, the second neighbouring arrow (two passed) or the same again (three)."
otazka = "Can the hand pass an arrow and copy nothing, so that `okchy okchdy otchedy` are the same round and differ only in which arrow was passed?"
mira = "Number of words of 8 places and share of words of B (1 500 most frequent types of prose, 19 740 / 19 379 words, written one by one) that the table writes; the number of readings of the three words as a line; single readings of 200 messages."
nula = "The same 68 pieces dealt among the cells, 12x; an extra move of the same size (second neighbouring arrow, the same again)."
kontrola = "All messages read back, the writer and the reader agree; the nulls (another extra move of the same size) cost the same, on dealt tables too (about +30 points)."
skript = "data/results/2026-12-27_lab_pass_without_copying/machine.py"
verdikt = "no"
vysledek = "An extra move rises words of 8 places from 37 of 72 to 61 and words of B from 60.6 / 59.3 % to 84.0 / 83.3 % (dealt tables 28.6 / 26.8 % to 60.2 / 59.1 %), but the second neighbouring arrow gives 58 and 83.4 / 82.8 %, the same again 64 and 88.3 / 87.6 %, and a single reading is left in 24 of 200 messages: it FELL as a free move."
fakta = []
skripty = ["data/results/2026-12-27_lab_pass_without_copying/machine.py"]
soubory = ["data/results/2026-12-27_lab_pass_without_copying/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_pass_without_copying), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py`, `probes.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`.

**Cell:** `pass-without-copying`, excluded (`f85r1.19`)

**Place:** `f85r1.19` `okchy okchdy otchedy dam,lam`. The table writes `otchedy` as one round of four arrows back to the first (`ot · ch · e · d · y` on arrows 2 1 4 3 2), `okchy` and `okchdy` it does not write.

**What it would force:** when the hand may pass an arrow without copying, the three words are the same round and differ only in which arrow was passed (`-` = passed):

    okchy    2:ok  1:-   4:ch  3:-   2:y
    okchdy   2:ok  1:-   4:ch  3:d   2:y
    otchedy  2:ot  1:ch  4:e   3:d   2:y

**Machine:** `table.py` with the parameter `passes` (input 0 = a passed arrow, only between two pieces of a word). Passing one arrow of four is taking the opposite one. **Null of the same size:** another extra move, the second neighbouring arrow (two passed) or the same again (three).

| extra move between pieces | three words as a line | words of 8 places | words of B (ZL / IT) | dealt tables | single reading of 200 |
|---|---|---|---|---|---|
| none | 0 readings | 37 of 72 | 60.6 / 59.3 % | 28.6 / 26.8 % | 154 |
| the opposite arrow | 3 readings, only with holding the arrow across the space | 61 | 84.0 / 83.3 % | 60.2 / 59.1 % | 24 |
| second neighbouring | 0 | 58 | 83.4 / 82.8 % | 57.2 / 56.1 % | 28 |
| the same again | 16 readings (12 even without holding) | 64 | 88.3 / 87.6 % | 56.9 / 55.7 % | 32 |

Words of B = the 1 500 most frequent types of prose (19 740 / 19 379 words), written one by one; it is only a yardstick. Dealt tables = the same 68 pieces dealt among the cells, 12x.

- **FELL as a free move.** The line is written, but: (1) the reader does not know which arrow the hand passed (`okchdy` alone 4 readings, the three words 3); (2) "the same arrow again" writes the line too and gives more on the words of B; (3) every extra move of that size costs the same, on dealt tables too (about +30 points); (4) a single reading is left in 24 of 200 messages. All messages read back, the writer and the reader agree.
- **New condition:** the text asks for an extra move (37 -> 61 words on eight places), but a move that is not visible in the transcription is only freedom. The reader must recognize the extra move from what is written.
- **What the spaces of the same line say** (parameter `across` = by how many arrows the hand moves across a space; 0 holds, 1 the next, 2 the opposite): the table as it stands, without an extra move, reads `otchedy dam` and `dam lam` in exactly one way and only with `across 2`. The ladder `okchy okchdy otchedy` goes only with `across 0`. So on one line the spaces want two different things; it agrees with the exclusion of `hold-across-space` (neon, the same day: no fixed constant across a space). Two and two spaces, without zero.
- **Limits:** the pieces are Astra's, tuned to the text; the decomposition of `okchy` stands on them. The extra move only inside a word. The numbers are on the table after the exclusion of `hold-across-space` (across a space the next arrow). One line and eight places; the count over B decides nothing.
