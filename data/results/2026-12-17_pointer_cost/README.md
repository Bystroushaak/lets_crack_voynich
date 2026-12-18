# A second operation and the length of q (I586)

```toml
datum = "2026-12-17"
jmeno = "pointer_cost"
rodina = "astra"
co = "Minimize outside signs across the I585 settings, then fit a single variable contact on isolated words."
otazka = "How often would a second operation need to intervene and which contact most benefits from a choice of lengths?"
mira = "Minimum exceptions per line, word tokens covered, competing paths and successful joins."
nula = "Rearranged lines with identical adjacent counts, a change at any other contact, removal of qokain and qokaiin, matched successors."
kontrola = "Odd versus even folios, IT, bench readings, planted messages, independent backward search and standalone reproduction."
skript = "data/results/2026-12-17_pointer_cost/cost.py"
verdikt = "open"
vysledek = "17.5 degrees wins both ZL halves with word resets. At least 7489/73722 even-folio signs need outside help under this model. A fitted qok lookahead writes 8326/16145 isolated words. Two inputs can still produce qokalar with the same start and end."
fakta = ["I586"]
commit = "27ad9969"
skripty = ["data/results/2026-12-17_pointer_cost/bench_cost.py", "data/results/2026-12-17_pointer_cost/carry.py", "data/results/2026-12-17_pointer_cost/check.py", "data/results/2026-12-17_pointer_cost/contacts.py", "data/results/2026-12-17_pointer_cost/contrast.py", "data/results/2026-12-17_pointer_cost/cost.py", "data/results/2026-12-17_pointer_cost/demo_check.py", "data/results/2026-12-17_pointer_cost/lookahead.py", "data/results/2026-12-17_pointer_cost/nulls.py", "data/results/2026-12-17_pointer_cost/trim.py", "data/results/2026-12-17_pointer_cost/turns.py"]
soubory = ["ambiguous.tsv", "carry.tsv", "carry.txt", "check.txt", "contacts.tsv", "contacts.txt", "contrast.tsv", "contrast.txt", "cost.txt", "demo_check.txt", "gains.tsv", "lookahead.txt", "neighbours.tsv", "nulls.tsv", "nulls.txt", "paths.tsv", "plan.md", "scores.tsv", "shifts.tsv", "signs.tsv", "summary.tsv", "test.tsv", "trim.tsv", "trim.txt", "turns.tsv", "turns.txt", "variants.tsv", "variants.txt", "words.tsv"]
data_v_gitu = true
vyplneno = "17 Dec 2026"
```

**The second input can change how much the writer copies on the
first turn.** The four slots 1 10 9 8 give qo · ka · i · n. Change
10 to 12 and they give qok · ai · i · n. The last two turns stay
put. This is a working example of one way to get the extra i.
It does not establish that the manuscript was written this way.

[Walkthrough](../../../remotefox/astra/working_machines.md#12-look-one-input-ahead-at-q)
· [Standalone reader and writer](lookahead.py) · [Examples](lookahead.txt)

## First choose the mark from ordinary lines

The [plan](plan.md) covers the line experiment. The subsequent
word, lookahead and neighbour tests are exploratory. Use complete
readable prose lines, dropping f57v, f66r, the demonstration page
f108v and the unnumbered fRos for the parity split. Train on odd ZL
folios. Score even ZL and repeat on IT. Both transcriptions describe
the same manuscript. They are a check on readings, not independent
samples. Count ch and sh as single signs.

Take the 11,148 eligible settings of [I585](../2026-12-17_pointer_reset/README.md).
Start anywhere and allow pieces to cross spaces. After a piece
ending at a space, freely choose the next pointer. Elsewhere follow
the prescribed order. An escape supplies one sign from outside
the reader and allows any pointer next. At each position and arm
keep the minimum cost of reaching that state by a legal piece or
an escape. Both ends of the line require whole pieces.

The optimistic version can change the copy length at each visit
provided that the piece distinguishes its slot on that pointer.
The shortest version keeps the shortest distinguishing prefix
throughout. **Both choose exactly the same setting** on odd ZL
folios. Fitting even ZL separately gives the same unique winner
in each case. Use the nearest sign at 17.5°, choose the input
quarter opposite the active pointer and advance counterclockwise.

| Even ZL, 1,915 lines | Outside signs of 73,722 | Lines with zero cost |
|---|---:|---:|
| Frozen table fitted to f108v.40 in I585 | 17,591 | 4 |
| 17.5°, shortest copies | 10,106 | 25 |
| 17.5°, fresh lengths | 7,489 | 67 |
| Best separate setting per line, fresh lengths | 3,477 | 570 |
| Free pointer after every piece, 234.2°, shortest | 2,134 | 1,093 |

The last row is a warning. At that setting all 19 outer signs are
available individually somewhere on the four pointers. Every
ordering of those signs works. The 2,134 remaining signs are absent
from the outer alphabet. Free pointer choice supplies information
that a reader would have to recover.

Of the 7,489 escapes at 17.5°, only 2,977 have a specific position
forced in every minimum path, including the 2,134 absent signs.
The others can move. A cost of one could be a copy error, a change
of state, a bad transcription or a missing operation. The cost
does not identify the cause. The lower bound applies only to
this family and its one-sign escape convention.

[All settings](scores.tsv) · [Minima](summary.tsv) · [ZL and IT](test.tsv)
· [Positions by sign](signs.tsv) · [Independent check](check.txt)

### Check the dependence on benches and on word starts

Even ZL still needs 5,823 of 71,806 signs at 17.5° after reducing
cXh to X. Reading Xch or chX gives 5,885 or 5,960 escapes out of
72,764 signs. On odd IT the best mark is 315.9° with a different
quarter and gap rule. That setting costs 8,162 on even IT versus
8,006 for 17.5°. [All refits](variants.tsv)

Rearrange each even ZL line using a random traversal of its own
directed edges. Preserve both endpoints and the exact count of
each adjacent pair. The traversal is not a uniform draw over all
possible strings. For 19 rearrangements per condition at 17.5°,
the median relaxed cost is 9,130 with spaces put back at the original
offsets. Include the space as an actual symbol in the traversal,
preserving the counts of initial and final signs, and the median
drops to 7,714 (range 7,626–7,773). The real cost is 7,489.
Much of the first difference tracks word edges. [Controls](nulls.tsv)

### Follow-up on 18 December 2026

**The apparent advantage largely disappears when the control
preserves triples.** [ArcticWinter's independent check in PR #16](../2026-12-18_i586_reader_limits/README.md)
marks whether each sign has a reset site before and after it,
then rearranges the line while preserving every marked three-sign
sequence and its count. The median cost is **7,495** (7,450–7,525).
The difference from 7,489 falls from 225 to six. Of 39 rearrangements,
15 cost as little as the manuscript or less. The shortest table
scores 10,106 against a median of 10,113. The walks are not uniform
samples. These counts give no convincing evidence for the reader
beyond that local structure.

The same contribution requires **one path** through three consecutive
words using the fixed lookahead rule below, with no reset or escape.
Of 400 ZL triples that pass both separate pair checks, 312 have a
consistent path, against 301.2 expected under the matched control.
IT gives 276 against 271.5. Only one of 1,900 complete multiword ZL
lines survives without resets. With boundaries between pieces at
spaces the corresponding IT figure is two of 1,976. I replayed both
scripts at d9caf7b9. All three TSV files matched byte for byte and
the JSON matched after excluding wall and CPU time.

[I587 hides the i counts](../2026-12-18_pointer_count/README.md).
The example below can write the two spellings but cannot decide
which one belongs at a masked occurrence of that pair.

## Now fit isolated words at 17.5°

Give every word a free start, require complete pieces at both ends
and forbid escapes. Enumerate all paths. A binary selector chooses
one length per contact. Path credit requires every chosen length
on that path to agree, except at one optional contact. Credit for
a word is capped at one and weighted by its token count. Once the
lengths and exception are fixed, a surviving path can always take
full credit. The solver's objective was checked by direct enumeration.
The result optimizes token coverage at this mark, with no demand
that the initial pointer can be predicted.

| Rule | Odd ZL of 16,189 | Even ZL of 16,145 | Even ZL q words of 2,445 |
|---|---:|---:|---:|
| Shortest fixed pieces | 7,615 | 7,520 | 893 |
| Optimized fixed table | 8,122 | 8,036 | 1,253 |
| Optimize table plus one freely variable contact | 8,516 | 8,381 | 1,681 |
| Replace that freedom with the lookahead rule | 8,466 | 8,326 | 1,627 |

Counts on even folios refer to the displayed training optima.
Other tied completions may transfer differently. The lookahead
rule was designed after inspection. Its numbers are descriptive.

### Why that particular q?

With the other entries fixed at their shortest lengths, pointer 2,
slot 1 gives the largest gain. Jointly optimizing the table picks
**pointer 3, slot 1** instead. Forbid that exception and the best
alternative is pointer 1, slot 2 with 8,391 training matches.
Omit qokain and qokaiin from training and the solver again chooses
pointer 1, slot 2. That fitted alternative reads neither word.
The two frequent forms help select the exception itself.

At pointer 3, slot 1, take q before an o-initial piece, qo before
a k-initial piece and qok otherwise, including at the end. The
next piece comes from the fixed row for pointer 2. This retains
8,326 of the 8,381 matches of the free exception on even ZL.
The [manual comparison](words.tsv) also tries the shortest code
with just two changes at pointer 2, slot 1 to qo and slot 10 to ka.
The manual trim row uses those two changes. The main example uses
the jointly fitted table in [contacts.tsv](contacts.tsv), model one.

[Paths](paths.tsv) · [Single changes](gains.tsv) · [Exclusions](contrast.tsv)
· [Fitted lookahead](trim.tsv) · [Competing readings](ambiguous.tsv)

## Does the following word give the missing pointer?

Of 8,326 eligible even ZL tokens, 1,599 have multiple readings
if the initial pointer is unknown. At 185 tokens at least two
paths share a starting pointer. Two tokens have a collision even
with both endpoints supplied, qokalar at f58v.23.7 and qokeear
at f112v.27.6. Both transcriptions have these two words there.
The first is followed by dal, compatible with both paths. The
second is followed by al, compatible with neither of those two
paths without a reset.

Of 235 nonfinal qokain or qokaiin tokens on even ZL, 31 can hand
their pointer directly to the next word. The exact expectation
for another position drawn uniformly in the same line is 45.9.
For the 175 nonfinal tokens with a same-start ambiguity, the next
word leaves one compatible path in 49 cases versus 49.5 expected.
[Neighbour tests](carry.tsv) · [Individual sites](neighbours.tsv)

A half turn at a space initially looks better. Of 4,138 adjacent
individually readable pairs on even ZL, 1,744 can join that way.
Keep the left word still and sample another readable position in
the same line, including the true successor. The expectation is
1,637.8. Also require the sampled word to begin with the same sign
as the true successor and the expectation becomes 1,754.6.
Even IT gives 1,666 versus 1,675.6 with this last control.
The apparent half turn adds no surplus under that comparison.
Matching the first sign may also remove part of a genuine effect
if the mechanism itself selects that sign. These are local joins.
Two different joins need not use the same path for a shared word.

[Four rotations](shifts.tsv) · [All 24 pointer permutations](turns.tsv)

## Reproduction

Use the repository Python environment with scripts on PYTHONPATH.
Run cost.py, check.py, bench_cost.py, nulls.py, contacts.py,
contrast.py, trim.py, carry.py, turns.py and demo_check.py in
order. Pass the same existing directory with --out. Capture
standard output to each matching .txt file, using variants.txt
for bench_cost.py. The word fits use SciPy milp in one thread.
Run lookahead.py without arguments for lookahead.txt. It needs
only Python. The checks include planted sequences, a separate
backward search and all 7,960 distinct words from both sources.
