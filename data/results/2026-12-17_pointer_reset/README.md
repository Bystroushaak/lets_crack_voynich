# Three pointer resets on f108v.40 (I585)

```toml
date = "2026-12-17"
name = "pointer_reset"
family = "astra"
what = "Allow the active pointer to change while the mark and copy table stay fixed."
question = "Can occasional resets extend the six-word reading through the whole line?"
measure = "Minimum changes, consistent slot lengths, complete lines and longest spans."
null = "All distinct word orders with intact words, the previous fixed table and prose outside f108v."
control = "Two starting rules, 3600 angle cells, eight quarter schedules, both directions, ZL and IT, free lengths at unseen contacts and forward replay."
script = "data/results/2026-12-17_pointer_reset/screen.py"
verdict = "open"
result = "A new fitted table writes all ten words in 36 turns with three resets. The original frozen table stops in word seven. Only 10 of 3861 complete ZL lines outside f108v pass with the new table and word resets."
facts = ["I585"]
commit = "84c8cfb6"
scripts = ["data/results/2026-12-17_pointer_reset/audit.py", "data/results/2026-12-17_pointer_reset/corpus_reset.py", "data/results/2026-12-17_pointer_reset/line.py", "data/results/2026-12-17_pointer_reset/screen.py", "data/results/2026-12-17_pointer_reset/search.py", "data/results/2026-12-17_pointer_reset/verify.py"]
files = ["audit.txt", "consistent.tsv", "corpus.tsv", "corpus_reset.txt", "examples.tsv", "hits.tsv", "key.tsv", "line.txt", "long.tsv", "near.tsv", "plan.md", "screen.tsv", "screen.txt", "search.txt", "verify.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**A different mark and table extend the example to ten words.** The
resets below cost one each. The six words between the last two marks
are a continuous sequence of 24 turns.

> daiin **↺** sheeal **↺** qokeedy qokeedy qokeedy qotey qokeey qokeey **↺** otedy qotaiin

[Operate the machine](../../../remotefox/astra/working_machines.md#11-reset-the-pointer-three-times-on-f108v)
or run [line.py](line.py) with Python alone. [The forward command](verify.txt)
supplies all 36 slots. [The reverse trace](line.txt) recovers them
from the ten recorded words. The numbers identify input positions.
Assigning letters to them and predicting resets while writing remain open.

## How far does the previous key get?

The [plan](plan.md) starts with the six-word version of
[I584](../2026-12-17_pointer_gap/README.md). Aim each input in
quarter 2 at 131.4° and advance counterclockwise. Start at pointer 2.

* With the table frozen, even unlimited resets between pieces only
  reach qokee in word 7. Without resets the reader stops at word 6.
* Preserve every contact used in the original six words. Shorten
  ys to y at pointer 4, slot 1. Before word 7 replace the expected
  pointer 4 with 3. Both copies of qokeey now fit. Allowing all
  other lengths to vary at every visit still fails on word 9
  if resets must fall between words.
* Also shorten ey to e at pointer 3, slot 8. Four changes now suffice
  for the whole line, at sign offsets 36, 48, 50 and 52. The last
  two are inside otedy. Neither edit changes the original six words.

[Upper bounds](screen.txt) · [Consistent paths and edits](search.txt)

## How the ten-word setting was found

Allow all 17 input positions on each of four pointers. Keep the
outer ring still. Either keep the input quarter fixed or keep its
offset from the pointer fixed. Try all four values of each, both
directions, 3,600 reference angles and the two I584 starting rules.
These give 115,200 combinations. Of these 11,148 distinguish all
positions in at most three signs at every pointer. Count ch and sh
as single signs. Discard spaces when matching pieces. A piece can
cross a space, and a reset can only occur between pieces. Both ends
of the line require whole pieces. The first pointer is free.

For each contact, take the three clockwise signs starting at the
nearest outer sign. The alternative rule advances the start by
one if the ray lies in the empty gap after that sign and the next
sign belongs to a different inscription. A prefix of length one
to three is admissible if it distinguishes this slot from the
other 16 at the same pointer. A shorter shared prefix would
prevent immediate decoding.

First allow the length to vary even on repeated visits. Then
search the surviving settings while fixing the length at first
use. For unrestricted reset sites, a lower bound with freely
varying lengths leaves just three settings at cost at most three.
One even passes at cost two under that relaxation. It fails the
fixed-length check. The unrestricted search stops at cost three.

| Reset sites | Settings passing with free lengths, any cost | Consistent settings at cost ≤ 3 |
|---|---:|---:|
| None | 0 | 0 |
| Before q-initial words | 1 | 0 |
| Between words | 2 | 1 |
| Any sign boundary | 1,104 | 1 |

The two successes refer to the **same setting**. Use 107.9°,
the quarter immediately counterclockwise from the active pointer,
the gap rule and clockwise pointer order. The only other setting
passing the word screen also passes the q screen at 90.5°. It
fails when a contact must keep its length. The word search covers
all nine possible changes.

[Screen](screen.tsv) · [Candidates](hits.tsv) · [Solutions](consistent.tsv)

## What is and is not determined

The witness uses 12 of 68 contacts. The [key](key.tsv) takes the
shortest admissible prefix at all unused contacts. Three used
contacts need a longer copy in this witness. The geometry result
does not identify a unique table. With this particular completion,
a separate dynamic program counts one minimum path at recorded
spaces and six if spaces are ignored. Both minima are three.
Offsets 5, 10 and 48 count signs already written. Each of the
ten words read in isolation has a unique starting pointer.

How surprising is three? Keep the same table and require complete
pieces at word boundaries for this control. Each word now has a
known start and end. Of 302,400 different orders of these ten
words, **161,280 (53.3%)** require at most three changes. This
tests order conditional on the chosen words and fitted table.
It does not estimate the probability of finding a table by chance.

The three qokeedy force the same four inputs 1 4 1 8 on this
path. A fixed alphabet substitution preserves the repetition.
[The I584 book check](../2026-12-17_pointer_gap/books.tsv)
found no four-letter block repeated three consecutive times in
4,494,989 folded letters across 43 books. A formula, a list or
a changing alphabet could behave differently.

## How far does it travel?

Use complete prose lines in each transcription, excluding f57v,
f66r and lines with missing readings. Hold all of f108v apart.
Search every interval of whole words in each line. Permit the
first pointer to vary and place no cap on resets. A full line
may be as short as one word. Longest spans may be parts of lines.

| Reading outside f108v | Reset sites | Complete lines | Longest complete line | Longest span |
|---|---|---:|---:|---:|
| ZL | Between words | 10 / 3,861 | 4 | 9 |
| IT | Between words | 10 / 3,968 | 7 | 7 |
| ZL | Any sign boundary | 114 / 3,861 | 14 | 14 |
| IT | Any sign boundary | 105 / 3,968 | 13 | 13 |

* Allow fresh lengths on every visit to the 56 unused contacts.
  Even this upper bound gives only 11 complete lines per source
  with word resets. It admits no other complete line on f108v.
  Trying every whole-word suffix of line 39 or prefix of line 41
  joined to the target also fails. With internal resets, the fixed
  table can prepend four ZL words or five IT words for nine
  changes in total. It cannot append dshedy.
* On f77r.42 both sources start with the same five words. The
  table reads them uniquely in 20 turns with zero changes. ZL
  then has s aiin al and fails. IT has raiin al and admits three
  minimum paths at two changes. The standalone reader stops at
  the ambiguous al. This example was selected after scanning.
* The longest exact word sequence shared at one locus with
  word resets has seven words. One example is f111r.27, words
  3–9, with five changes. The nine-word ZL span on f58r.5 needs
  four. At f33v.8 both sources agree on the signs. ZL splits
  dar ar where IT reads darar. With resets anywhere both need
  eight changes, at least four of them internal at that cost.
* For comparison the frozen I584 reader covers six ZL lines and
  four IT lines outside f108v with word resets. Reordering bench
  components as Xch or chX gives ten or eleven complete lines
  per source for the new reader.

[Counts](corpus.tsv) · [Spans of five or more words](long.tsv) ·
[Target page](near.tsv) · [Checks](audit.txt) · [Longest traces](examples.tsv)

## Reproduction

Use the repository Python environment with scripts on PYTHONPATH.
Run screen.py, search.py, verify.py, corpus_reset.py and audit.py in
order. Give each the same existing directory with --out and capture
standard output to the matching .txt file there. Run line.py without
arguments to reproduce line.txt. The search uses the adjacent
I581–I584 code. Only line.py runs on the standard library alone.
