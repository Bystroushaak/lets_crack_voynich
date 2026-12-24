# The first sign of a line as the row sign a beak is turned to: no

```toml
datum = "2026-12-24"
jmeno = "f85r1_6_line_setting"
rodina = "fable_astrolab"
co = "The first sign of a line as the row sign a beak of the inner disc is turned to, discs 12|34, the words of the line as a piece of ring 1 plus a piece of ring 3 or 4 under one thread at that turn."
otazka = "Does a line's own setting cut more of its words than the settings of other lines of the page?"
mira = "Words of language B lines that can be cut at the setting named by the first sign of their line."
nula = "Settings dealt among the lines of the page, and among lines of the page whose first word ends alike; 20 dealt wheels."
kontrola = "Planted text seen in 20 of 20 texts down to a tenth of the words, in 16 of 20 at a twentieth."
skript = "data/results/2026-12-24_f85r1_6_line_setting/line_setting.py"
verdikt = "no"
vysledek = "4405 words against 4399.9 with the settings dealt inside the page (z +0.21); the beak of ring 4 +46 words, inside the spread of dealt wheels."
fakta = ["I676"]
skripty = ["data/results/2026-12-24_f85r1_6_line_setting/line_setting.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


24 Dec 2026, thread `fable_astrolab`. Fact I676.

## Where it starts

On f85r1, read from the scan, the first word of a line inside a paragraph is mostly an ordinary word with one more
sign in front:

`t|chedy` (.5), `r|oraiin` (.6), `t|sheed` (.9), `t|dain` (.12), `r|sheodar` (.13), `y|dair` (.22), `t|edair` (.24),
`s|chedaiir` (.25), `y|chedy` (.27), `k|chedar` (.28), `y|tor` (.32), `r|araiiin` (.33), `y|sheedy` (.34)

The signs in front, `y t o r d s k`, are signs of the row of seventeen. RemoteFox, 13 Dec 2026 19:09 (translated):
"for a while I suspected that at the start of a sentence / line there is always a sign that sets something"; 10 Nov 2026 (in I340): "letter is really
some setting that tells you to turn the wheels to this". His reading of the beaks: the beak of ring 3 points at the
row. Put together by the agent: the first sign of a line names the row sign the beak is turned to, and the line is
written at that turn.

## Machine

`line_setting.py`. Discs 12|34. The setting of a line is its first sign, a place of the row (0 to 16; `f` and `p` are
one place). The inner disc is turned until the beak points at one of the four copies of that sign. A word is one piece
of ring 1 and one piece of ring 3 or 4 under one thread at that turn, in either order. The letter of a word is the row
sign under the thread.

The writer gives, for a setting and a list of letters, words that are cut at that setting with the thread on that
letter only; the reader gives the letters back. All 17 settings write a line, and every setting has a word for each
of the 17 letters.

The anchor is not written. At the setting `t` the machine cuts two of the nine further words of f85r1.5 (`qodaiin`,
`tedy`), at `r` three of six in f85r1.6 (`shey`, `ol`, `shedy`).

## Count

Language B, lines inside paragraphs without the first line of a paragraph, 1535 lines whose first sign is a row
sign, 12564 words after the first word. Counted: words that can be cut at the setting of their own line. Controls
inside the text: the settings dealt among the lines of the page, and dealt only among lines of the page whose first
word ends in the same sign (1000 dealings each).

| beak, lines, reading, first word | own | dealt in the page | z | dealt in page and ending | z |
|---|---|---|---|---|---|
| ring 3 `v`, all, RemoteFox and ZL, left out | 4405 | 4399.9 | +0.21 | 4392.9 | +0.58 |
| ring 3 `vo` | 4597 | 4604.6 | -0.31 | 4604.6 | -0.39 |
| ring 4 `v` | 4453 | 4420.3 | +1.33 | 4406.7 | +2.29 |
| ring 3 `v`, only a sign before a word of language B | 3817 | 3801.9 | +0.63 | 3797.3 | +1.04 |
| ring 3 `v`, first word counted without its sign | 4853 | 4859.0 | -0.23 | 4838.3 | +0.67 |
| ring 3 `v`, both of these | 4248 | 4245.0 | +0.12 | 4227.5 | +1.02 |
| ring 3 `v`, ZL | 4406 | 4402.2 | +0.16 | 4397.4 | +0.41 |
| ring 3 `v`, IT | 4354 | 4383.8 | -1.19 | 4367.6 | -0.68 |

Planted text (a share of the words replaced by a word of language B that the machine cuts at the setting of its
line; 20 texts each, 200 dealings): seen in 20 of 20 texts at a half, a quarter and a tenth of the words (z +21.1,
+13.0, +6.0), in 16 of 20 at a twentieth (z +3.3).

The beak of ring 4 alone stands out. It was run again: ZL +1.34 and +2.31, IT +1.18 and +1.85, only a sign before a
word +1.00 and +1.88, first word counted +1.42 and +1.76. On 20 dealt wheels the same z (second control) goes from
-2.86 to +3.16, mean -0.53, and 1 of 20 reaches +2.29. The excess is 46 words of 12564.

**Verdict: no.** With the inscriptions of f57v and words of two pieces, a line is not written at the turn that puts a
beak on its first sign. If such lines exist, they hold fewer than about one word in twenty. The beak of ring 4 is not
shown: one of three beaks, a third of a percent of the words, inside the spread of dealt wheels.

## Where it breaks

- A word that can be cut at all is cut at two settings of three (4405 of 6620): the beak has four copies of the sign
  to point at, and the pieces are wide. A setting of this kind keeps almost nothing from the reader, so it also
  tells him almost nothing.
- Both controls leave something in the text that ties the first sign to the rest of the line: the z of dealt wheels
  is wider than a clean control would give (-2.86 to +3.16). The sign goes with the kind of its word (E14) and
  through its ending with the next word (I669); dealing among lines with the same last sign does not remove all of
  it.
- Only 6620 of 12564 words are cut at any setting. The others need a third piece or a sign the wheel does not have.

**Condition:** a sign that sets the wheel for a line must choose one of the four copies of the row sign, or the reader
gains nothing from it. On the drawn wheel the copies are 78 to 103 degrees apart
(`data/results/2026-12-23_f57v_beak_letter/`), so the copy matters.

**Hypothesis for the next step (untested):** ask the text alone whether a line has a setting at all, without the
inscriptions of f57v. If the inner disc keeps one turn for a line and only the thread moves, the front of a word
fixes the rest of it inside that line: two words of one line with the same front have the same tail more often than
two such words of neighbouring lines at the same distance in words. This is the line as the unit; for the page and
the paragraph it does not hold (I668).

## Limits

- The inscriptions are the drawn ones. The controls stay inside the text, but the pieces do not: if f57v shows
  another configuration (RemoteFox, 23 Dec 2026), the count judges the procedure together with the inscriptions.
- Words of two pieces, a whole item or one cut; one thread; the beak on the middle of the sign.
- Eight looks at the first table and five more at the beak of ring 4; none was foretold.
- Outside f85r1 and f66r the first signs are those of ZL or IT. I589: only about a third of ordinary line openings
  are an added sign, and the rule is reliable for `y`, `d`, `s`, hardly for `t` or `p`.

## Nearest earlier work

- I635: the column of margin signs of f66r and f49v, turn by the drawn angle of the row sign plus a fitted offset,
  thread reading; 0 of 20 cells. Here the input is the first sign of a line in the running text of language B.
- I631: the first unit of a line with a turn learned freely for every sign; passes on ZL, fails on IT; says that
  setting a beak on a sign of ring 2 was not tested. Here the turn is fixed by the drawing.
- I669 (the extra `d`, `y`, `s` as a setting, text only), I670 (the first sign avoids the one above), I340, I552,
  I296 (a free best turn for every line gains 66.8 % against 66.4 %).
- E14 (the extra sign picks the word it stands on, which is why dealing by the ending of the first word is not
  enough), I675 and I654 (spacing of the copies and the beaks). Added at review.

## Files

`line_setting.py`; `line_setting_run.txt` (main run, plants, 20 dealt wheels); `line_setting_variants_run.txt` (seven
variants); `line_setting_beak4_run.txt` (the beak of ring 4 again).

## Proposed entry for `remotefox/astra/machines.toml`

```toml
[[letter_input]]
name = "line setting from the first sign"
result = "data/results/2026-12-24_f85r1_6_line_setting"
input = "first sign of a line = row sign a beak of the inner disc is turned to; one letter a word"
movement = "discs 12|34, one turn for the line, the thread moves"
reading = "a piece of ring 1 and a piece of ring 3 or 4 under one thread; letter = row sign under the thread"
state = "the turn, for one line"
control = "settings dealt inside the page and inside page and first-word ending; planted text; 20 dealt wheels"
verdict = "no; fewer than about one word in twenty; beak of ring 4 not shown"
```
