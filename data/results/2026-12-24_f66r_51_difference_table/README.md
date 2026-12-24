# The letter as the turn between the place of the front and the place of the rest: open

```toml
datum = "2026-12-24"
jmeno = "f66r_51_difference_table"
rodina = "fable_astrolab"
co = "A word that names the turn itself: the front is a place of one disc, the rest a place of the other, the letter is the difference of the two places in the row of seventeen; the places learned from language B, not taken from f57v."
otazka = "Does the rest of a word depend on its front the way a difference of two places makes it depend?"
mira = "Bits the front tells about the rest among the words of the eight most frequent fronts, and the number of classes the fitted difference machine gives those eight; beside it the rest foretold on the other half of the pages by three machines of the same freedom."
nula = "The same counts on text written by the difference machine from Latin letters and on text written from a free table of classes, 20 texts each; rests dealt among the words."
kontrola = "The count on the frequent fronts sets the text below all 40 planted texts. The fit on half of the pages does not tell the difference machine from a random Latin square on its own planted text, so no verdict stands on it. Both planted families have flatter rests than the manuscript."
skript = "data/results/2026-12-24_f66r_51_difference_table/difference_table.py"
verdikt = "open"
vysledek = "Among the eight most frequent fronts the front tells 0.047 bit about the rest (IT 0.046); 20 texts of the difference machine give 0.090 to 0.161. The fitted machine puts all eight fronts into one class."
fakta = ["I678"]
skripty = ["data/results/2026-12-24_f66r_51_difference_table/difference_table.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```

24 Dec 2026, thread `fable_astrolab`. Follows I677. Fact I678.

## Where it starts

I677 left this: page, paragraph and line do not hold the pairing of a front with a rest, so nothing longer than the
word keeps the two discs standing. If the wheel is turned anew for every word, the word itself has to tell the reader
the turn. The plainest way: the front is a place of one disc, the rest a place of the other, and the letter is the
turn between them. On f66r.51

`[sair] shek|ey qok|eedar ok|al ok|edy qok|eedy qok|al ok|edy [qokshd]`

`ok|al` and `qok|al` would then be different letters, and `ok|edy` and `qok|eedy` could be the same one.

## Machine

`difference_table.py`. Every front has a class 0 to 16 and every rest has a class 0 to 16. The writer takes any front,
adds the letter to its class and writes a rest of the class that comes out; the reader subtracts the class of the
front from the class of the rest. The same letter can be written with every front. The classes are fitted to the
text: pieces are taken out and put back one at a time where the likelihood of the whole text is highest, first by
drawing, then only uphill, from several random starts.

Fitted on all 8119 counted words (69 fronts, 105 rests) the machine writes all 17 letters and reads back the 200
letters it wrote. The classes it found: `qok 5, ok 5, ot 5, qot 5, k 5, lk 5, t 5, olk 5`. All eight frequent fronts
stand in one class, so on them the machine reads the rest alone: f66r.51 comes out as
`ey=15 eedar=15 al=8 edy=13 eedy=13 al=8 edy=13`.

## Count on the frequent fronts

A difference machine sets fronts at different places, and each of them then sees the rests shifted. Counted without
any fitting: how many bits the front tells about the rest among the words of the eight most frequent fronts
(`qok ok ot qot k lk t olk`, 6916 of the counted words; pieces seen fewer than 30 times lumped, the same count with
the rests dealt taken off). Beside it the number of classes the machine fitted on all counted words gives the eight.

| text | bits, front about rest | classes of the eight fronts |
|---|---|---|
| language B, RemoteFox and ZL | 0.047 | 1 |
| language B, IT | 0.046 | 1 |
| 20 texts written by the difference machine from Latin letters | 0.117 (0.090 to 0.161) | 4.2 (2 to 6) |
| 20 texts written from a free table of classes | 0.087 (0.070 to 0.113) | 4.8 (3 to 7) |

The planted texts keep the fronts of language B in place and write the rests by a machine with random classes.

## Count on the other half of the pages

The classes and the letter frequencies are fitted on one half of the pages (alternating in the order of the book);
counted is how many bits per word the fitted machine foretells the rest from the front better than the frequencies of
the rests alone, on the other half, both ways. `cyclic` is the difference machine, `latin` has a random Latin square
in place of the subtraction, `block` is a free table of 17 by 17 classes, `table` is the counted table of the fitted
half, smoothed.

| text | bits, front about rest | cyclic | latin | block | table | cyclic - latin |
|---|---|---|---|---|---|---|
| language B, RemoteFox and ZL | 0.184 | +0.0998 | +0.1092 | +0.0884 | +0.0696 | -0.0094 |
| the same, rests dealt | 0.000 | -0.0446 | -0.0381 | -0.1205 | -0.0630 | -0.0064 |
| language B, IT | 0.183 | +0.1128 | +0.1059 | +0.1095 | +0.0645 | +0.0070 |
| the same, rests dealt | 0.003 | -0.0444 | -0.0410 | -0.1106 | -0.0719 | -0.0034 |
| 20 texts of the difference machine | 0.115 | +0.0199 | +0.0211 | -0.0064 | +0.0356 | -0.0013 (-0.0274 to +0.0254) |
| 20 texts of the free table | 0.085 | -0.0165 | -0.0183 | -0.0646 | -0.0060 | +0.0018 (-0.0180 to +0.0232) |

This count does not do what it was built for. On text written by the difference machine itself the difference is not
foretold better than a random Latin square, and both are foretold worse than the plain table. Half of the pages is
too little to learn the classes of 69 fronts and some 250 rests. Nothing is concluded from it, except that on the
manuscript a few classes foretell the rest better than the counted table (+0.10 against +0.07 bit).

## Verdict

Open (set at review; the author proposed "no"). The letter as the difference of the places of front and rest in the
row of seventeen, classes learned from language B, is not decided: the fit on half of the pages does not tell the
difference machine from a random Latin square on its own planted text, so the planned test cannot be judged. Among
the eight most frequent fronts (6916 words) the front tells 0.047 bit about the rest, and the fitted machine puts all
eight into one class. That count was chosen after the halves failed, and the manuscript lies below both planted
families (difference machine 0.090 to 0.161, free table 0.070 to 0.113), both with flatter rests than the
manuscript; so it does not separate a difference machine from one without differences. A plant with rests at the
manuscript's frequencies is missing. The narrower reading (frequent fronts at different places, letters as unequal as
Latin) describes the gap, it is not a verdict. That frequent fronts are nearly exchangeable for the rest is I664 seen
from another side, in line with I667.

## Where it breaks, and the condition

The eight frequent fronts, which stand in 6916 of the 8119 fitted words, can be exchanged for one another almost
without changing which rests follow. A front is therefore not one of two coordinates whose difference is the letter.
What is left for a machine of this kind: all frequent fronts at the same place of the row (then the letter is in the
rest alone and the front is chosen by something else), or letters that are nearly equally frequent.

## Seen beside it: what the front is tied to

Neighbouring counted words of a line, both fronts among the eight frequent ones (2483 pairs; IT 2520):

| front taken | front and the rest of its own word | rest of the word before and the front |
|---|---|---|
| as written | 0.050 (IT 0.048) | 0.108 (IT 0.107) |
| without its `q` | 0.035 (IT 0.031) | 0.051 (IT 0.053) |
| only `q` or no `q` | 0.024 (IT 0.025) | 0.067 (IT 0.063) |

Over all fronts the tie inside the word is the stronger one (0.187 against 0.130 bit), as I608 found with another
cut. Among the frequent fronts the front is tied to the rest of the word before it at least as much as to its own
rest, and most of that is the choice of `q` after `-y`, which is known (I536, I653, I656). Not a new finding; it shows where the
little the front has in common with anything lies.

## Hypothesis from it (not measured)

The front and the rest behave as two separate choices: the rest does not care which frequent front stands before it,
and the front follows the end of the word before it in its `q`. The two pages read from the scan show both halves
moving alone: f85r1.5 keeps the rest and changes the front (`k|edy t|edy`), f66r.51 keeps the front and changes the
rest. Next to ask of the text: when a word comes again a few words later with one half changed, which half is it,
and does the changed half step to a neighbour on the drawn wheel.

## Limits

- One cut of the word (after the first gallows); words without a gallows and the first and last word of a line are
  left out; pieces seen fewer than five times are left out of the fits.
- Seventeen classes only. The planted letters are Latin letters folded to seventeen places (3.89 bits); a machine
  with flatter letters ties the front to the rest less and is not ruled out.
- The climb does not always reach the best classes: on planted text it comes close to the true ones on all words,
  and gives the eight frequent fronts 2 to 6 classes where about 6.5 different ones are planted.
- The planted difference texts have flatter rests than the manuscript (some 250 rests seen five times against 105).
- The count on the frequent fronts was chosen after the fit on halves had failed its control.
- Stands on ZL (with the two pages read from the scan) and IT.

## Nearest work

From the review of I677 and a lookup; the codes other than I677 were not opened by the author of this result.

- I606: the ending as a substitution of the head under four states; undoing it raises the tie of head and ending on
  planted Latin and lowers it on the manuscript in all 12 rows. The nearest test, with four states in place of
  seventeen differences.
- I430: a word as two letters of one alphabet, the first in the choice of the stem, the second in the edit.
- I442, I338, I449, I671, I672: a letter as a step between words, not inside a word.
- I664, I667: the front shares 0.09 bit with the ending; a list of whole words describes the text more cheaply than
  three pieces chosen independently.
- I608: tie inside the word against tie over the space with another cut, inside stronger by 0.53 bit.
- I536: `q` after `-y` is not an artefact of spacing.
- I677, I668: line, paragraph and page do not hold the pairing of front and rest.

## Proposed entry for `remotefox/astra/machines.toml`

`difference_table = "data/results/2026-12-24_f66r_51_difference_table. A word names the turn itself: front class and
rest class 0 to 16 learned from language B, letter = rest class - front class. Among the eight most frequent fronts
the front tells 0.047 bit about the rest (IT 0.046) against 0.090 to 0.161 in 20 texts written by the machine from
Latin letters; the fitted machine puts all eight fronts into one class. The fit on half of the pages does not tell
the difference from a random Latin square on its own planted text. Frequent fronts are exchangeable for the rest.
Open: front and rest as two separate choices; which half changes when a word comes again."`
