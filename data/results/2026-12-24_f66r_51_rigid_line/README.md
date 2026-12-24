# A line written with the discs standing still: no

```toml
datum = "2026-12-24"
jmeno = "f66r_51_rigid_line"
rodina = "fable_astrolab"
co = "A line written at one turn of the inner disc: a word is the front and the rest under one thread, the fronts and rests on the discs learned from language B, not taken from f57v."
otazka = "Do two words of one line with the same front share the rest more often than such words of neighbouring lines at the same distance?"
mira = "Share of same rests among pairs of words with the same front, 3 to 9 words apart in a paragraph, inside one line minus in neighbouring lines, matched by distance; first and last word of a line left out."
nula = "The same count with the line breaks of every paragraph moved by a random number of words, 1000 times."
kontrola = "Lines written by the machine from Latin letters: seen in 20 of 20 texts when a quarter of the lines are planted, in 5 of 20 at a tenth."
skript = "data/results/2026-12-24_f66r_51_rigid_line/rigid_line.py"
verdikt = "no"
vysledek = "Same rest in 11.80 % of the pairs inside a line and in 11.70 % in neighbouring lines; excess -0.0152 against -0.0049 with moved breaks (z -0.88); IT z +0.21."
fakta = ["I677"]
skripty = ["data/results/2026-12-24_f66r_51_rigid_line/rigid_line.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```

24 Dec 2026, thread `fable_astrolab`. The question was left open by I676. Fact I677.

## Where it starts

f66r.51, read from the scan, words cut after the first gallows:

`[sair] shek|ey qok|eedar ok|al ok|edy qok|eedy qok|al ok|edy [qokshd]`

The front `qok` stands in one line with four different rests (`eedar`, `eedy`, `al`, `shd`), and `q` is drawn at one
place of ring 1. f85r1.5 does the opposite, the rest stays and the front changes:

`[tchedy] k|chedy qodaiin olk|eedy oraiin olshedy ok|chy k|edy t|edy [tdam]`

If the two discs stood still against each other for a whole line and a word were the front and the rest under one
thread, a front that stands at few places could take only few rests inside a line.

## Machine

`rigid_line.py`. 68 places around the wheel, one front on the outer disc and one rest on the inner disc at each place.
A line has a setting, the turn of the inner disc in places (0 to 67). A letter is a place of the row of seventeen. The
writer puts the thread on one of the four copies of the letter, starting from the quarter given by the number of the
word in the line, takes the first copy whose front and rest name that letter only at this setting, and writes them.
The reader finds the places that carry that front and rest at the setting and gives the letter back. Every setting
that can write all 17 letters is checked both ways.

The fronts and rests on the discs come from the counted words of language B, not from the inscriptions of f57v:

- `text`: the 68 fronts and the 68 rests are drawn by how often they stand in the text. A frequent front stands at
  many places (`qok` at 14, `ok` at 13, `ot` at 8 in the run), 22 different fronts in all; 62 of 68 settings write
  every letter.
- `single`: the 68 most frequent fronts and rests once each; 68 of 68 settings.

A front with m different rests in one line needs m places at one setting. On the two pages read from the scan no front
needs more than three (`qok` on f66r.54, `qot` on f66r.53); in the book `ot` needs 7 (f113v.5), `qok` and `ok` 5. The
ten most frequent fronts need 39 places together. That alone does not rule the machine out.

## Count

Language B, 2478 lines in 488 paragraphs, 23,179 words. Counted are the 9059 words that are not first or last in
their line and have a gallows (258 different fronts, 596 different rests). Pairs of counted words with the same
front, 3 to 9 words apart in one paragraph. Null: the line breaks of every paragraph moved later by 1 to (median line
length - 1) words, 1000 times.

| reading | fronts | pairs inside a line / in neighbouring lines | same rest inside / beside | excess | moved breaks | z | reach |
|---|---|---|---|---|---|---|---|
| RemoteFox and ZL | all | 1297 / 1983 | 0.1180 / 0.1170 | -0.0152 | -0.0049 ± 0.0118 | -0.88 | 810 of 1000 |
| RemoteFox and ZL | without `qok ok ot qot` | 213 / 212 | 0.0986 / 0.1132 | -0.0067 | +0.0060 ± 0.0323 | -0.39 | 655 of 1000 |
| ZL | all | 1297 / 1984 | 0.1180 / 0.1169 | -0.0152 | -0.0047 ± 0.0118 | -0.89 | 814 of 1000 |
| ZL | without the four | 213 / 212 | 0.0986 / 0.1132 | -0.0067 | +0.0060 ± 0.0323 | -0.39 | 655 of 1000 |
| IT | all | 1295 / 2054 | 0.1189 / 0.1159 | -0.0020 | -0.0046 ± 0.0122 | +0.21 | 402 of 1000 |
| IT | without the four | 205 / 227 | 0.0976 / 0.1013 | +0.0146 | +0.0091 ± 0.0312 | +0.17 | 440 of 1000 |

The first row was the planned one; the other five are further looks.

## Control

The counted words of a share of the lines are written by the machine from Latin letters (each planted line at its own
setting), the rest of the book stays. 20 texts for each row, 200 moves of the breaks each; seen = fewer than 5 % of
the moves reach the text.

| rings | share of lines | excess, all fronts | z | seen | excess, without the four | z | seen |
|---|---|---|---|---|---|---|---|
| `text` | 1.00 | +0.2189 | +13.1 | 20 of 20 | +0.5267 | +11.0 | 20 of 20 |
| `text` | 0.50 | +0.1055 | +7.9 | 20 of 20 | +0.2488 | +5.9 | 20 of 20 |
| `text` | 0.25 | +0.0405 | +3.7 | 20 of 20 | +0.1129 | +3.2 | 19 of 20 |
| `text` | 0.10 | +0.0050 | +0.9 | 5 of 20 | +0.0364 | +1.1 | 3 of 20 |
| `single` | 1.00 | +0.9864 | +16.5 | 20 of 20 | +0.9873 | +14.6 | 20 of 20 |
| `single` | 0.50 | +0.1055 | +5.5 | 20 of 20 | +0.3710 | +7.1 | 20 of 20 |
| `single` | 0.25 | +0.0244 | +2.0 | 12 of 20 | +0.1608 | +4.1 | 20 of 20 |
| `single` | 0.10 | -0.0010 | +0.4 | 1 of 20 | +0.0520 | +1.4 | 7 of 20 |

## Verdict

No. Inside a line the same front takes the same rest as often as in the neighbouring line, 11.8 % against 11.7 %.
Lines written at one setting would be seen if they were a quarter of the lines, also when the frequent fronts stand at
a dozen places each; at a tenth of the lines the count does not see them.

## Where it breaks, and the condition

The pairing of a front with a rest is not held by the line. Page and paragraph do not hold it either (I668; there for the narrower class only: on all words with a gallows the page gives 1.48x against 1.36x between pages, noted at review). So no
unit longer than the word keeps the two discs standing: whatever chooses the rest under a front is set again for every
word. A machine that turns the inner disc once for a line and then only moves a thread is out, with any inscriptions
of this shape (one cut, one front per place, the setting fixed for the whole line, and at least a quarter of the
lines written so), not only with those of f57v.

## Hypothesis from it (not measured)

If nothing outside the word holds the pairing, the word itself has to tell the reader the turn: the front names a
place of one disc, the rest a place of the other, and the letter is the turn between them. The same letter could then
be written with any front, which fits the front being nearly independent of the ending and a front alone carrying no
letter. Text alone can be asked for it: the table of fronts against rests would have to be a table of differences
(classes for fronts and classes for rests such that front class and rest class together name the letter).

## Limits

- One cut of the word (after the first gallows); words without a gallows are left out, so are the first and the last
  word of a line. The first reading of an uncertain word is taken.
- Pairs closer than three words are left out: with the edge words gone, neighbouring lines have no such pairs.
- The machine has one front per row place (68), ring 1 of f57v has 51 items; fronts and rests are whole pieces.
- A setting that changes inside the line by a rule the reader can follow is not judged here.
- The `single` rings change which fronts are frequent in the planted lines; the `text` rings keep them.
- Six looks at the text, the first one planned. Without the four frequent fronts there are only 213 and 212 pairs.
- Only two pages of language B are read from the scan; the count stands on ZL, with IT beside it.

## Nearest work

- I676: the first sign of a line as the setting, with the inscriptions of f57v: no. This count asks the same without
  those inscriptions and without naming what sets the line.
- I668: page and paragraph do not set the pairing.
- I394: gallows and runs of `e`, the line against the passage over the line end at the same distance.
- A quick count of the wheel thread on 24 Dec (same front, same rest, pairs up to 8 words apart, edge words in):
  1.51 times inside a line against 1.31 times in neighbouring lines, undecided, with the warning that the nearest
  distances compare the last word of a line with the first. With the edge words out the difference is gone.
- I296: the best free turn for a line cuts hardly more than one turn for all (66.8 % against 66.4 %).

## Proposed entry for `remotefox/astra/machines.toml`

`rigid_line = "data/results/2026-12-24_f66r_51_rigid_line. A line written at one turn of the inner disc, a word as
front + rest under one thread, fronts and rests on the discs learned from language B (68 places): same front, same
rest in 11.80 % of pairs inside a line vs 11.70 % in neighbouring lines (z -0.88 against moved line breaks; IT +0.21);
planted rigid lines seen from a quarter of the lines. No unit longer than the word holds the pairing of front and rest
(page and paragraph: I668). Open: the word itself names the turn (front place and rest place, letter = the turn
between them)."`
