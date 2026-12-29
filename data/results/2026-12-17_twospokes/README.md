# Two spokes under one aiin (I560)

```toml
date = "2026-12-17"
name = "twospokes"
family = "astra"
what = "Replace the two added arrows of I555 with an i count and a copy command at a numbered contact."
question = "Can an operator decode an unspaced message, and do the same rules distinguish manuscript i counts?"
measure = "Complete invertible tables, suffix ambiguity, manuscript paths and forced contacts under two orientations."
null = "Ordinary I555 and no arrows. Permute i lengths within page and masked word. Compare fixed and unconstrained spelling."
control = "Exhaust finite unmatched suffixes, replay counterexamples, check short messages and 1200 folded letters. Compare joint length masks with direct counts."
script = "data/results/2026-12-17_twospokes/writer_test.py"
verdict = "partly"
result = "24 arrow-free tables encode all 17 letters and uniquely decode joined messages from a known start. None reads a complete strip. With free fragments the best orientation passes 2008 of 4946 strips, matched mean 2003.356."
facts = ["I560"]
commit = "e712e014"
scripts = ["data/results/2026-12-17_twospokes/writer_test.py", "data/results/2026-12-17_twospokes/context_check.py", "data/results/2026-12-17_twospokes/transfer.py", "data/results/2026-12-17_twospokes/joint.py", "data/results/2026-12-17_twospokes/demo.py"]
files = ["plan.md", "transfer_plan.md", "permutation_plan.md", "writers.tsv", "duplicates.tsv", "writer.txt", "contacts.tsv", "context.txt", "lengths.tsv", "strips.tsv", "sites.tsv", "transfer.tsv", "transfer.txt", "joint.tsv", "joint.txt", "demo.tsv", "prefix.tsv", "demo.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

**A stroke count can do useful work in a cipher built from this grid.**
It can distinguish two different input letters that would otherwise
produce identical writing. This example was designed after finding
the collisions. Its output fits almost none of the manuscript.

![Two choices under the same aiin and two choices under d from different rings.](../../../images/stroje/astra_two_spokes.svg)

## A complete example without the two added arrows

Start with the two discs of [I555](../2026-12-16_return/README.md).
Its default rule without arrows has exactly [18 collisions](duplicates.tsv).
Nine arise when the outer inscription spans two adjacent positions and
the inner spokes 7 and 8 touch the **same** aiin. The other nine arise
when the outer item repeats and spokes 10 and 11 give **different**
inscriptions both reading d. At 11 the preferred fourth ring has
a numbered sign, so the default falls back to d on ring 3.

[Writer 57](demo.tsv) has 48 eligible outer positions. Put the inner
disc at 32 with the demonstration alphabet `abcdefghilmnorstu`
repeated four times. To write a letter, turn both discs together to
the first usable copy in quarter order. Exclude items with v. Require
a whole alphabetic outer item. Prefer ring 4 inside, then ring 3.
A numbered mark on ring 4 counts as usable.

1. Copy the outer inscription.
2. On a numbered ring 4 mark, copy the input letter itself as the
   inner piece. Otherwise copy the chosen inner item. If it ends in
   aiin and covers two neighbouring spokes, shorten aiin to ain on
   the first of them.
3. Return only the inner disc. Repeat from the new outer position.

The VM2 table from [I558](../2026-12-17_unwritten/README.md) supplies
each movement. The lettering, eligibility, readout, priority and home
are hypotheses. These rules do not depend on the input language.

### Try it

Use `demo.py` in the repository Python environment with scripts on the
import path. With `--encode ghlm` it returns `karodyainpchchyhdshdyarlm`.
With `--decode karodyainpchchyhdshdyarlm` it returns `ghlm`. Both use
outer start 2. Supply `--start 7` to try the second example in the figure.
The decoder needs the same starting position and alphabet. It recovers
only the folded input, with no original spelling or spaces.

For example, without the starting position the message `al` can mean
b at outer 2 or t at outer 56. Both leave the outer disc at 40, so even
an arbitrarily long common continuation cannot distinguish these two
inputs. Both rows are in [the demonstration table](demo.tsv).

### How we know the join is reversible

There are [11 prefix pairs](prefix.tsv) for writer 57. At outer 2,
for instance, t writes `qokarl` and u writes `qokarlkeeol`. If t was
written the next position is 54. No output there begins with `ke`
or is the single letter `k`. Check the next two characters, or the end
of the message. That much lookahead resolves every such pair.

For the general check, take two different inputs from the same state.
If the two outputs disagree before the shorter ends, later strokes
cannot help. Otherwise store the two new positions and the unmatched
suffix on the longer side. Advance the shorter side and repeat. Equal
strings give a counterexample even when their final states differ.
Every unmatched string is a suffix of a single emission. Thus there
are only finitely many cases to visit, even for arbitrarily long
finite messages. A common input prefix can be dropped because we
check every eligible starting state. This test assumes a known start.

The [81 settings](writers.tsv) give 63 distinct tables, including three
references with the I555 arrows. We found 24 distinct complete invertible
tables without arrows. They use literal copying on marked contacts.
Configurations with missing inputs fail the writing requirement even
if the remaining messages are unambiguous. We checked one- and two-letter
messages in every state of each successful table and a 1,200-letter
folded Latin round trip. Even the original I555 arrows permit unique
decoding of joined messages in this test.

## Tests against the manuscript

**Deterministic writers.** Each successful table without arrows admits
only one of the 8,095 original I555 word pairs with the given boundaries,
at most 19 after joining, and zero complete [I558](../2026-12-17_unwritten/README.md)
strips. Each example may begin at any eligible position. Writer 57 admits
four joined pairs. Its code is much too restrictive.

**Which spoke is forced?** Now drop that deterministic writer. Permit
all input copies and variable fragments of inscriptions. First require
one stroke per word and mask n-family i lengths as in [I559](../2026-12-17_after_i/README.md).
The final aiin must come from an inner unit. With only a following
word the initial state is free. Both spokes of a shared item can
therefore reach the same outer position. Neither is ever forced.
With both neighbours, at home 19 only 83 of 330 supported targets
force one of the two, and at 32 only 137 of 357 do. The largest
gain over a constant length across the six designs is 411 against
a matched mean of 403.362 (p = 0.1985). A deliberately favourable
assignment reaches 614. See [counts](lengths.tsv) and [sites](contacts.tsv).
A correct match here requires only that *some* path fits the length.

**Hold the position across a whole strip.** The next diagnostic allows
one or more strokes, each with two pieces and at most one omitted
internal o. Both pieces must match complete UNIT strings. The word
spaces only establish the original units. The reader may cross them.
Only ain and aiin are interchangeable under the specified rules.
The totals therefore have a different baseline from I558.

| Inner home | Original | Short on first | Short on second | Free on pairs | Free everywhere |
|---|---:|---:|---:|---:|---:|
| 19 | 1,650 | 1,999 | 2,008 | 2,041 | 2,100 |
| 32 | 1,630 | 1,942 | 1,959 | 2,008 | 2,073 |

The denominator is 4,946 clean ZL paragraph strips outside f57v and
f66r. At 19 the second-spoke rule gains 371 and loses 13 against
the original, yet **352 new strips also work with the opposite rule**.
The extra coverage says little about which side to shorten.

* [One site at a time](sites.tsv), at 19 just 48 of 1,667 eligible
  occurrences force a particular paired spoke. At 32 the count is
  88 of 1,669. Only 10 and 23 forced sites respectively lie in
  informative mixed groups. The larger excess of correct predictions
  over half, allowing both orientations, is six (p = 0.3405).
* [Jointly](joint.tsv), at 19 with short on the second, 1,156 strips
  containing these units work with at least one spelling assignment.
  Of those, 872 accept *every possible assignment* across the strip.
  The joint test includes 4,869 occurrences, of which 2,097 can
  change within page side, masked word and unit ordinal. The maximum
  over both orientations and homes is 2,008 against a matched mean
  of 2,003.356 (p = 0.179). There were 1,999 deals in each test.

These are exploratory checks on the same text. They do not identify
the manuscript's i rule or exclude a more constrained choice of inputs.

## Reproduction

Use the repository environment in this directory with scripts on the
Python import path. The code imports the earlier I555, I558 and I559
experiments from neighbouring directories.

1. Run `writer_test.py` to regenerate the writer grid and duplicates.
   The first table ID identifies equivalent settings. The unique column
   concerns defined paths only. See [the initial plan](plan.md).
2. Run `demo.py` with `--out .` for the full demonstration table,
   [prefix checks](prefix.tsv) and [examples](demo.txt).
3. Run `context_check.py` for contacts and counts with one or both
   neighbours. Masks use bits 1, 2 and 4 for unpaired, first and
   second respectively.
4. Run `transfer.py` for [whole-strip decisions](strips.tsv),
   [totals](transfer.tsv) and the site masks. Zero means no eligible
   strip. Here bit 1 also includes outer contacts. See the
   [longer path plan](transfer_plan.md).
5. Run `joint.py` after transfer.py for [joint totals](joint.tsv).
   It checks the observed assignment against every corresponding
   strip result. See the [permutation plan](permutation_plan.md).
