# I680: the place in the line, the earlier words with a gallows, or the signs already written

```toml
date = "2026-12-30"
name = "i680_place_or_gallows"
family = ""
what = "A recount of I680 that holds the place of the word fixed, takes the word just before apart from the words further back, compares against the same lines with their inner words shuffled, and checks the power of the test on three planted rules."
question = "Inside a line, does the share of t against k (and of ee) follow the number of earlier words with a gallows, as I680 says, or the place of the word, or the signs already written on the line?"
measure = "Least squares with the mean of every line taken off, errors clustered by line. Outcome: t among words whose first gallows is k or t; ee among words with a gallows. First and last word of the line left out as outcomes, lines of four or more words, tokens that are not plain letters left out."
null = "Outcomes dealt among the same place of the same page (300x); inner words shuffled inside the line (200x), which keeps every tie that only comes from taking the line mean off. Seed 20261230."
control = "Three rules planted on the real lines of B, fitted to the text first (100 draws each): the place only, the count of earlier gallows words only, the place and a gallows in the word just before. The test tells the first two apart by about three of its own spreads."
script = "data/results/2026-12-30_i680_place_or_gallows/place_or_gallows.py"
verdict = "partly"
result = "The share of t rises along the line in both languages (B +2.06 points per word, A +1.74). The clause of I680 'with the number of words with a gallows already written, not with the place of the word' does not hold for t: at a fixed place one earlier gallows word in place of another word adds +2.01 points (z +2.3), and all of it sits in the word just before. For ee the clause holds (-3.73, z -4.7)."
facts = ["I680", "B2", "I96", "I388", "I394"]
scripts = ["data/results/2026-12-30_i680_place_or_gallows/place_or_gallows.py"]
files = ["data/results/2026-12-30_i680_place_or_gallows/place_or_gallows_run.txt"]
data_in_git = true
filled = "30 Dec 2026"
```

Written by the wheel agent after an outside review (issue #21) read the lab tables m61 and m62 and pointed out
that the two slopes of I680, per earlier word with a gallows and per other earlier word, add up to the place of
the word. At a fixed place the claim of I680 is the difference of the two slopes, and that difference had not
been tested here. The red team of PR #20 had written the same limit (`2026-12-27_w6_redteam_clock_mark`).

## How to run

From `data/`, about ten minutes:

```
PYTHONPATH=../scripts python3 results/2026-12-30_i680_place_or_gallows/place_or_gallows.py all
```

Subcommands: `profile`, `fixed_place`, `shuffled`, `plants`. The recorded output is `place_or_gallows_run.txt`.

## What comes out

RemoteFox's reading first, IT in brackets. Points of share per step; z against the named null.

### The share of t among words with k or t

| | B | A |
| --- | --- | --- |
| thirds of the line, edge words left out | 27.3 / 32.7 / 40.0 % (IT 27.4 / 32.6 / 40.5) | 36.9 / 44.0 / 46.5 % (IT 37.1 / 44.5 / 47.8) |
| per word along the line | +2.06, z +10.0 against shuffled lines, 0 of 200 (IT +2.14, z +10.5) | +1.74, z +4.8, 0 of 200 (IT +1.80, z +4.9) |
| per 5 signs written before the word | +2.64, z +10.1 (IT +2.66, z +10.2) | +2.44, z +4.5 (IT +2.40, z +4.6) |
| place and signs together | place z +0.7, signs z +1.6 (IT +1.2 and +1.0) | place z +1.8, signs z -0.8 (IT +2.1 and -1.2) |
| two counts, as in I680 | +2.80 per gallows word, +0.79 per other word | +1.42 and +2.10 |
| at a fixed place, one earlier gallows word in place of another word | +2.01, z +2.3, 2 of 200 (IT +1.67, z +2.1, 5 of 200) | -0.68, z -0.5 (IT -0.81, z -0.4) |
| the same, place as classes, outcomes dealt among the same place of the page | +1.73, z +1.5, 20 of 300 (IT +1.50, z +1.1, 41 of 300) | -2.79, z -0.6 (IT -3.07, z -1.2) |
| the same without the first lines of paragraphs | +1.17, z +0.8 (IT +0.74, z +0.5) | |
| the same, two words left out at each end | +1.36, z +1.0 (IT +1.17, z +1.0) | |
| a gallows in the word just before, place held | +3.64, z +3.4, 0 of 200 (IT +3.10, z +2.8) | +0.45, z +0.3 (IT +0.50, z +0.3) |
| per gallows word two or more back, word just before apart | +0.60, z +0.5 (IT +0.54, z +0.5) | -3.57, z -1.8 (IT -4.00, z -2.0) |

By distance in B, place as classes: a word with a gallows one, two, three, four back and each one beyond gives
+4.05 (z +3.4), +0.84, -0.67, +1.86, +0.74 (IT +3.43, +1.40, -1.45, +1.95, +0.43).

### The planted rules (B)

Each rule is fitted to the text, then k or t is drawn by it on the real lines 100 times.

| planted rule | per gallows word at a fixed place | a gallows just before | per gallows word two or more back |
| --- | --- | --- | --- |
| the text | +2.01 (IT +1.67) | +4.14 (IT +3.51) | +0.97 (IT +0.79) |
| the place only | -0.02 ± 1.06, text at z +1.9 (IT +1.8) | +0.03 ± 1.33, text at z +3.1 (IT +2.8) | -0.04 ± 1.14, text at z +0.9 |
| the count of earlier gallows words only | +3.09 ± 0.92, text at z -1.2 (IT -1.6) | +3.05 ± 1.23, text at z +0.9 | +3.11 ± 1.06, text at z -2.0 (IT -2.3) |
| the place and a gallows just before | +1.26 ± 0.82, text at z +0.9 | +3.67 ± 1.08, text at z +0.4 | +0.08 ± 0.91, text at z +1.0 |

The place alone is ruled out by the word just before (z +3.1). The count alone is two spreads off at the words
further back. The place together with a gallows in the word just before gives all three numbers of the text
within one spread.

### The share of words with ee among words with a gallows

| | B | A |
| --- | --- | --- |
| per word along the line | -1.38, z -8.2 (IT -1.36, z -8.5) | -0.22, z -0.7 (IT -0.06, z -0.1) |
| at a fixed place, one earlier gallows word in place of another word | -3.73, z -4.7, 0 of 200 (IT -3.89, z -5.1) | -1.97, z -1.7 (IT -2.66, z -2.4, 1 of 200) |
| the same without the first lines of paragraphs | -4.13, z -3.9, 0 of 300 (IT -4.10, z -4.1) | |
| the same, two words left out at each end | -3.91, z -3.4, 0 of 300 (IT -4.55, z -4.4) | |
| a gallows in the word just before, place held | -4.32, z -4.8 (IT -4.24, z -4.7) | -4.60, z -3.8 (IT -3.90, z -3.1) |
| per gallows word two or more back, word just before apart | -2.80, z -3.1 (IT -3.04, z -3.3) | +1.14, z +0.8 (IT -0.43, z -0.3) |
| per 5 signs written before, place held | -15.02 against -11.34 ± 0.90 shuffled, z -4.1 (IT z -4.9) | -8.83 against -6.66 ± 1.74, z -1.2 |

## What this changes

- **I680, the part about t.** The share of t rises along the line; that stands, in B and in A. The clause
  "with the number of words with a gallows already written, not with the place of the word" does not stand.
  What the text shows beyond the place is a gallows in the word just before (+3.6 to +4.1 points in B), which is
  the neighbour effect of I394, not a count. The earlier check against word chains (0 of 40 chains) showed
  that the rise is not made by neighbouring words; it never tested the count against the place.
- **I680 and B2, "not in A".** Wrong as written. With the line mean off A rises by +1.74 points per word. The
  number behind "0 % of the choice, z -1.3" was information between the place counted from the start and the
  choice, the first word included, pooled over all pages; counted from the start the share in A climbs from the
  third to the sixth word (38.1 to 50.3 %) and falls again from the ninth (37.9 %, the tenth and beyond 34.1 %),
  counted from the end it climbs steadily (32.8 to 51.9 %).
  The lab run m87 already gave the rise for hand 1.
- **I680, the part about ee.** Stands in B at a fixed place and beyond the word just before. In A only the word
  just before shows.
- **What the course along the line goes by is open.** Words and signs written cannot be told apart here, and
  I388 found the slope of t twice as steep in short lines, which points at the share of the line. Three
  candidates: the count of words, the signs written, the share of the line.

## Limits

- The number of signs is a count of units of the transcription, not millimetres on the page.
- With the line mean off, the signs written before a word are tied to the length of the word itself, because the
  lengths of the words of one line add up to its length. Words with ee are long and words with t are short, so
  the raw slopes on signs are mostly this tie; only the distance from the shuffled lines can be read.
- The three planted rules are straight lines in the chance of t. A rule that saturates, or a state that
  several gallows words fill and one word empties, was not planted.
- One reading of the gallows per word (the first of k t p f); benched gallows count as their gallows.
- Nothing here separates B by hand or by section.
