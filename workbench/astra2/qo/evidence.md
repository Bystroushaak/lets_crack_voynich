# Evidence and limits

These are exploratory experiments. The examples, pages and several
controls suggested later tests. The plan files record what was known
before particular runs. Agreement means the local intersection of ZL
and IT specified in each test. In the manuscript interface the
RemoteFox layer has his own transcription only on f49v, f58r, f66r
and f85r1 at this revision. Elsewhere it returns ZL. A check of all
three modes on those other sides gives two distinct sources at most.
The [separate wheel and column readers](souhrn.md) have their own
choices. In particular his f57v row differs from the original table.

## A decision at q

From a known setting the four copies of one input letter have the
same displacement modulo 17. On the forward wheel grid the only q
is on outer 53 in qokar. A half-turn from 19 changes nothing modulo
17. Thus *at most one input letter from that setting* can signal q.
It is possible to let the destination decide the amount to copy.

[Always taking qok when present](plan.md) fails on a single line.
Put X = qokeedy. On f108v.40 the run is X X X qotey. Starting from
the same position after each qok, reading eedy reaches the same
state each time. The only possible next q command must first copy
qok and later copy qo. Three distinct states after the three qok
strokes would suffice to avoid that particular contradiction. Any
repeated state in this run would force another qok at the last exit.
There are [11 conflicting agreement lines](out/arrival.tsv).
A variable cut, an extra setting or a separate instruction at a space
evades this argument.

The [first paper reader](out/qok-paper.pdf) takes qok at 53, qo at
19 followed by a half turn, then returns only the inner disc to 3.
It writes *beate* as qokm qokm. This constructed example shows why
identical written words need not have identical input. The device
can read eight words on f66r.54 mechanically. It fails on the third
word on f66r.55. The [fourth word sheet](out/ctvrte-slovo.pdf) shows
the divergence on an original scan. The [combined PDF](out/q-a-kotouce.pdf)
includes both demonstrations.

In [the comparison](out/length_summary.tsv), fitting 17 binary choices
to the incoming letters gives 73/187 held triples. Free the very
first cut only and use qo at interior arrivals to get 72/187.
Refitting on shuffled contacts gives at least that one-site improvement
in 344/999 controls. The additional site changes tokenisation in IT.
The [q or qo variant](out/q_summary.tsv) reaches 77/188. Offering two
different landing places for the two cuts creates a decoding problem
unless the short reading cannot be followed by the missing sign.
The [surviving keys](out/two_summary.tsv) read 45/188 or 45/187.
None of these results identifies the incoming rule.

## What repeats on the input side?

* Under the simple one-unit interpretation, the first contact menu
  after qo is too small (I571). [Making the initial o optional](depth.py)
  can hide some of the excess. If a q operation is always offered,
  16 other choices remain. In the agreement sample there are 4,221
  visible qo and 79 other q sites. At least 42 more short cuts are
  needed with free assignment and 71 with the preceding body fixing
  the next cut. This conclusion uses the particular e, i and bench
  distinctions in the [schedule test](out/schedule.tsv).
* A fixed substitution of letters for individual signs would make
  the 65 occurrences of eedy, then qo plus k or t, then eedy into
  two copies of a four-letter pattern E E D Y separated by one or
  two inputs. The [supply check](out/pair_best.tsv) gives a maximum
  of six for any single choice across the best whole reference book.
  [Changing the lengths](out/spans.tsv) helps. State-dependent ordinary
  contacts can evade both restrictions.
* The [four departures](near_plan.md) on f108v.38, 40, 45, 52 agree
  with a periodic qokeedy sequence for 14, 23, 18 and 14 characters.
  At the next sign each diverges. In [one relaxed version](mixed_plan.md)
  eight fits on rows 38 and 40 survived checks on the two tails.
  [The intervening text](out/gap_returns.tsv) left no physical fit in
  that family. The later [seventeen-word test](three_bodies_plan.md)
  drops the fixed displacements and uses a whole paragraph instead.
* At [f108v.40 words 4–6](out/sucus.pdf) a card can turn the folded
  source rsucuseiuscumfulu into qokeedy qokeedy qotey. It starts
  inside a word in *detur sucus eius cum pulvere*. Both neighbours
  fail. The card needs 22 corrections. Keeping the same half rule
  and budget and dropping the initial r, [at least 189/199 other
  excerpts and 110/199 shuffles](out/card_ease.tsv) also fit in a
  conditioned sample. The Latin phrase alone is weak evidence.

## What determines the initial q?

[Holding the previous word and the current o word fixed](out/same.tsv)
leaves 271 mixed groups in 7,838 agreement pairs. Even majority choice
per group misses 368 sites. There are 39 conflicts on the same page
side and three on the same line, including okedy okedy qokedy.
Adding the following word still leaves two contexts on the same side.

[Matching the stem as well](head_plan.md), a previous ch or sh start
is more often followed by q than a gallows with the same remainder.
Keeping each line only once gives 19 versus 9 discordant comparisons
and 61 ties on 89 pairs, exact two-sided probability about 0.087.
The stronger pooled comparison reuses words. [The o and ol comparison](out/loops_comparisons.tsv)
is more pronounced. With the page side and the gallows plus its entire
tail fixed, ol has 21/245 and o has 672/990 q prefixes. Fifty sides
favour o and one favours ol. Holding the entire previous word too
leaves only five informative sides. None of these comparisons gives
the rule for an individual word.

## The fitted Latin card

The [f78r search](mixed_k_plan.md) looks for two passages, separated by
at most 336 folded letters between anchors, in the same source. The
first contains qokedy qokedy dal qokedy qokedy and the second contains
qokedy okedy dal. A common destination for k can give k, ke or ked
depending on the arrival. With one fixed bare k and a remainder of
at least two letters the paired search failed.

[Allowing the variable k](out/mixed_k_summary.tsv) gives 4,132 candidate
descriptions, 664 consistent with a shared forward and inverse tree,
466 after the modular restriction and two distinct pairs of positions
with physical paths. One remains with compulsory destinations at both
q and k. One shuffle per reference book produced 11 preliminary
descriptions, none with a physical path. This is a screen on two
selected fragments. No discovery probability follows from a single
shuffle. [The exact strokes](out/audit_trace.tsv) can be replayed.

In the surviving Kempis case there are 163 intervening source letters.
Of the 720 completions of the remaining displacements, 44 reach the
required residue. Two have enough q visits, but both give consecutive
visits. [At most 13 separated visits](out/audit_links.tsv) are
available where 15 are needed. [Local margins](out/audit_margin.tsv)
also fail. The printed key was selected to show the successful parts.

## Why the third cut, and what about sign 171?

On the original card the passage qokchdy qokedy can be read but the
repeated qokchdy qokchdy fails. The [two-cut conflict](fork_plan.md)
and [another version without exceptional q spellings](forced_k_plan.md)
show why extending k costs other spellings. In particular qokchey
precedes qekchdy on f107v.18 and qokaiin on f107v.38. Matched shuffles
weaken the apparent rarity of the [requirements on k](out/forced_k_comparison.tsv).

Keep the fourth b short to preserve f78r.15. Of 27 choices of lengths
on the four b copies, five take the repeated words and qoty on f80v.8.
Three also take the whole five-word example. The printed order
1, 2, 3, 1 changes just two copies relative to taking q on each b.
The two neighbouring filled marks at positions 14 and 31 motivated
a second change. Under the trial alphabet they are copies of r.
Taking q at both lets the reader handle the two f107v fragments while
retaining all 59 strokes fitted on f78r and f80v. Of 55 available
adjacent quarter pairs that actually change both positions, just this
pair handles both selected fragments with the preceding okchey.

There are substantial qualifications.

* [Position 31 alone](out/ink171_transfer.tsv) does the same work.
  On other sides the result changes from 1,651 to 1,661 successes
  in 2,625 pairs, gaining 11 and losing one. Of the 55 alternatives,
  34 match or exceed the new total. The [six orders](out/ink171_triples.tsv)
  in the separate three-word comparison give 640 through 643 matches
  in 1,495 cases. The printed order scores 640.
* [Two more card changes](out/ink171_cost.tsv) can use the existing
  short cut at 64 instead. The possible role of the ink on 171 is open.
* [Two pre-agreed spelling conventions](rewrite_plan.md) each give
  another reversible account of the short form. In one, o before a
  gallows may be written as e by rule. In another, omit the o of qo
  before a non-o. Mixing the two policies without a cue creates a
  lasting collision. At outer 58, au gives qok and ahd gives qoek.
  Both can then be written qek and both stop at 18. No suffix decides.
  On 26 qe plus gallows examples there are 11 matching qo forms on
  the same side and zero qoe forms, against highly unequal base rates.
* [On f66r](out/f66_scores.tsv) the earlier Kempis card with free
  settings takes 70 initial words summed across the RemoteFox sample,
  with no whole line. On row 54 the best four words require 12, 29,
  46 or 63. The column sign y supplies none of them. Even a generous
  alias for the column gives 18 initial words across the sample,
  matched or exceeded in 937/999 reassignments. These results concern
  a particular way of using the margin, and the earlier version of
  the card. They leave the sign correspondences themselves intact.
