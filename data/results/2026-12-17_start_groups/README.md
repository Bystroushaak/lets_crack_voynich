# Does an extra initial identify a group of starting positions? (I562)

```toml
date = "2026-12-17"
name = "start_groups"
family = "astra"
what = "Set aside a candidate A21 sign, propagate all possible starts for the next text, and learn a reset or a group label on other folios."
question = "Does a proposed opening sign help identify a compatible initial position beyond the same base word, hand and language?"
measure = "Cross-fitted state votes or reset coverage among readable openings. Maximum standardized score over eight designs."
null = "999 deals of signs within hand, language and base. A second test fixes page and base."
control = "Direct state enumeration, explicit sitewise predictions, two plants, held bases, additional lines, repeated witnesses and IT agreement."
script = "data/results/2026-12-17_start_groups/starts.py"
verdict = "open"
result = "Three words give p = 0.306. A selected two-word reset reaches 74.7 percent against 64.9 percent in matched deals. The advantage weakens on unseen bases and IT agreement. Four lines drive the favourable t/y comparisons."
facts = ["I562"]
commit = "965ed776"
scripts = ["data/results/2026-12-17_start_groups/starts.py", "data/results/2026-12-17_start_groups/held.py", "data/results/2026-12-17_start_groups/follow.py", "data/results/2026-12-17_start_groups/bybase.py", "data/results/2026-12-17_start_groups/sensitivity.py"]
files = ["plan.md", "followup.md", "transfer_plan.md", "starts.txt", "masks.tsv", "held.txt", "summary.tsv", "readers.tsv", "follow.txt", "contributions.tsv", "settings.tsv", "extra.tsv", "bybase.txt", "bases.tsv", "matched.tsv", "sensitivity.txt", "sensitivity.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**No reliable opening setting emerged.** A pattern on two words
looks promising until we check how often the same few lines enter
the comparisons. The main test on three words gives p = 0.306.

## A concrete example

On [f80v.18](https://voynich.rfox.eu/site/g/i/data/scans/f80v.jpg.html#f80v.18.1)
ZL and IT both read `ychedy qol okaiin`. The gaps after the first two
groups are consistent with the scan. Set the initial y aside as a
hypothesis. Can we write `chedy qol` starting from outer position 68
with the inner disc returning to 32? Yes. What about 61? No. In the
two-word fit for this folio, y selects 68 and t selects 61.

Eleven ordinary lines beginning `tchedy` match this one example in
hand, language and base. Ten admit both positions and one admits
neither. They give eleven favourable comparisons, all resting on
**one y line**. Among 186
matched t/y pairs, 166 give the same total if the two signs are
swapped, 18 favour t at 61 and y at 68 and two favour the reverse.
Every one of the seven same-page pairs ties. These are descriptive
comparisons using the most frequent fitted settings.

| Decisive line for the favourable difference | Pairs | ZL opening | IT opening |
|---|---:|---|---|
| f80v.18 | 11 | ychedy qol | ychedy qol |
| f79v.22 | 4 | tshey ykeey | tshey ykeey |
| f103v.42 | 2 | yshey sheykain | yshey shey kain |
| f51v.5 | 1 | todaiin ytady | todaiin ytody |

No source text was changed. The table shows why a decision about
one transcription or one space can carry several comparisons.

## What was measured?

[I561](../2026-12-17_start_marks/README.md) shows that the initial
position of a constructed writer can be specified by a group label
together with the text. That particular writer fails on the manuscript.
Here we use the more permissive [I560](../2026-12-17_twospokes/README.md)
fragment reader, with free choice of input and copy. Permit both i lengths
on paired inner aiin items. Read a bench as its central gallows. This
last assumption is favourable and remains unverified.

Use the same 1,125 [A21 candidates](../2026-12-16_signs/README.md)
as I549. Keep three clean ZL words with plain space joins outside f57v
and f66r. That gives 668 regular lines and 263 paragraph openings.
Treat the two populations separately. The five regular candidates
are y, d, t, s and p. The paragraph candidates are p, t, k and f.

1. For each opening, set aside the candidate sign and compute the
   68-bit mask of possible starts. Use inner home 19 or 32. Require a
   stroke boundary at each space or allow strokes to cross spaces.
   There may be multiple strokes per word. No resets inside a path.
2. On four numerical folio folds, compare each sign's mass at each
   position to its expectation within the same hand, language and
   exact remaining first word. Score the fifth fold. For a reset,
   choose the position with the largest excess per sign. The score
   is the fraction of readable sites admitting that position. For a
   group, each readable site shares one vote across possible positions.
   Assign each position to the sign with the largest excess. Score
   the fraction of mass voting for the observed sign. Split ties.
3. Refit on 999 matched deals. Compare the maximum standardized score
   over the eight designs with the same maximum in the deals. Each
   prefix length uses the same clean-three-word sample. Impossible
   openings count in matching and contribute zero mass. Scores use
   the readable count as denominator. This tests compatibility with
   a set of possible starts. It does not recover the true position.

At 19 with spaces removed the three-word reader accepts 567 ordinary
openings. The median accepted mask has **55 possible starts out of 68**.
This limits discrimination. An artificial assignment using the first
compatible position is detectable (p = 0.001). A fixed random labelling
with one random compatible start per site gives p = 0.356. This
experiment could miss a real group label.

## Results and checks

* Three words give p = 0.306 for ordinary lines and 0.529 for paragraphs.
  One word gives no discrimination after exact base matching. Under
  page and base matching only 101 ordinary labels can move and no
  paragraph labels can move. The three-word ordinary maximum then
  gives p = 0.065. With predictions held fixed, the leading page f35r
  contributes 0.222 of the total 0.522 excess vote. Fifteen pages
  contribute positively and thirteen negatively.
* On two words the reset at 32 keeping word boundaries leads with
  74.7% of 506 readable ordinary starts admitted against 64.9% in
  matched deals. The maximum over eight gives p = 0.031. The joint
  maximum over two and three words gives p = 0.065. Restricting deals
  to page and base gives p = 0.087 for two and 0.103 jointly.
* With each whole base excluded from training, the selected two-word
  reset reaches 68.6% against 64.8% (p = 0.236). The [base table](bases.tsv)
  shows gains on ol and losses on or. The 56 additional two-word
  openings have just six movable labels and 27 readable pairs.
  They give p = 0.474 with predictions frozen. This check is weak.
* Refit without f80v.18 and the selected reset falls to 72.5%.
  Exclude all four lines above and it gives 69.5%. On exact clean
  first-two-word IT agreement it gives 69.0% against 65.2% among
  451 readable openings. The maximum across all eight designs gives
  p = 0.074, 0.079 and 0.123 respectively. A different design leads
  all three checks. IT describes the same manuscript.

These follow-ups reuse the data. The [first plan](plan.md),
[additional panel](followup.md) and [base and transcription checks](transfer_plan.md)
record when each test was added.

## Reproduction

Use this directory in the project Python environment with scripts on
the import path. Retain the neighbouring result directories.

1. Run `starts.py` for [original opening fields and masks](masks.tsv).
   The candidate plus base reconstructs word one. Bit zero denotes
   position 1. The suffix after the underscore counts words.
   Direct checks cover 264 masks.
2. Run `held.py` for [scores](readers.tsv) and [maxima](summary.tsv).
   An explicit sitewise calculation checks the observed and first
   shuffled three-word predictions.
3. Run `follow.py` for [selected settings](settings.tsv), [fixed
   predictions](contributions.tsv) and [extra lines](extra.tsv).
4. Run `bybase.py` for the base transfer and [t/y pairs](matched.tsv).
5. Run `sensitivity.py` for [refits](sensitivity.tsv).
