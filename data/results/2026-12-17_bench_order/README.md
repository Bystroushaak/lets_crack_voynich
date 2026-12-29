# When does the gallows sit inside the bench? (I576)

```toml
date = "2026-12-17"
name = "bench_order"
family = "astra"
what = "Compare cXh with X ch and ch X, then match the spelling choice within a page side."
question = "Which order fits the flanks, and is the visible spelling predictable?"
measure = "Cross-fitted log score, pairs with different spellings and exact suffix agreement."
null = "Balance the frequency of each written pair. Exchange the direction by folio for matching left contexts."
control = "Two planted orders in Latin and Italian, ZL and IT agreement, literal strings, other signs, one word per side, equal suffixes and both I575 example keys."
script = "data/results/2026-12-17_bench_order/order.py"
verdict = "open"
result = "Among cXh and Xch, 522/568 after ch or sh are cXh against 338/1683 after o. Matched suffix pairs split 289 to 2 with 131 ties. The I575 return rule misses sh."
facts = ["I576"]
commit = "afa7fbad"
scripts = ["data/results/2026-12-17_bench_order/balance.py", "data/results/2026-12-17_bench_order/left.py", "data/results/2026-12-17_bench_order/order.py", "data/results/2026-12-17_bench_order/plant.py", "data/results/2026-12-17_bench_order/specific.py", "data/results/2026-12-17_bench_order/suffix.py"]
files = ["across.tsv", "agreement.tsv", "aliases.tsv", "balance.txt", "balanced.tsv", "collision.tsv", "contexts.tsv", "followup.md", "inside.tsv", "left.txt", "left_plan.md", "neighbours.tsv", "plan.md", "plant.txt", "plants.tsv", "rank.tsv", "rates.tsv", "report.txt", "sites.tsv", "specific.txt", "specificity.md", "spelling.tsv", "suffix.tsv", "suffix.txt", "within.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

Look at [word 5](https://voynich.rfox.eu/site/g/i/data/scans/f13r.jpg.html#f13r.6.5)
and [word 8](https://voynich.rfox.eu/site/g/i/data/scans/f13r.jpg.html#f13r.6.8)
on the sixth line of f13r. Both readings agree across ZL and IT.
I checked the two shapes on the local scan.

| Word | Before | Middle | After |
|---|---|---|---|
| okchy | o | k followed by ch | y |
| chckhy | ch | k through the bench | y |

Let X stand for k, t, p or f. **Among occurrences of cXh or Xch, the
previous unit strongly predicts which of the two is written.** These
denominators exclude every other continuation of the previous unit.

| Immediately before | cXh | Xch | Share cXh |
|---|---:|---:|---:|
| ch | 385 | 36 | 91.4% |
| sh | 137 | 10 | 93.2% |
| e | 217 | 79 | 73.3% |
| o | 338 | 1,345 | 20.1% |

The pooled comparison is 522/568 after ch or sh versus 338/1,683
after o. Keeping only agreeing IT slots gives 420/458 and 267/1,371.
Raw string matches including words outside the reader give 556/605
and 360/1,749. All four gallows show this direction. The contrast is
smaller for p, with 24/38 versus 32/338. See [rates](rates.tsv) and
[locations](contexts.tsv). The previous unit must be inside the word.

## Hold the rest of the word fixed

Match a site after ch or sh to a site after o on the same side of
the same folio with the same X. Take every cross-context pair in each
group, so a word can contribute several times. A forward pair has
cXh after ch or sh and Xch after o. Reverse pairs do the opposite.

| Additional match | Forward | Reverse | Same spelling |
|---|---:|---:|---:|
| Next unit or word end | 435 | 6 | 188 |
| Entire suffix | 289 | 2 | 131 |
| Entire suffix, both agree with IT | 171 | 1 | 84 |
| Entire suffix, same line | 18 | 0 | 1 |

The two [reversals](suffix.tsv) are chkchol / qockhol on f101r
and shtchy / octhy on f106v. The first pair agrees with IT.
The suffix starts immediately after cXh or Xch. Prefixes before the
compared left units may differ. The table counts pairs, with no
assumption that each is an independent observation.

In the first row [57 folios lean forward and one leans back](within.tsv).
The rest tie. No independent sign flip of the folio differences in
9,999 draws reaches the observed sum. Keeping just the first eligible
site per spelling per side gives 268 forward to 6 reverse. Currier A
gives 78 to 3 and B gives 357 to 3. I chose this contrast after seeing
the spelling classifier. These figures describe a pattern in the
current data and should be tested again on independent readings.

## How we got here

[I575](../2026-12-17_bench_contact/README.md) suggests either X then
ch or ch then X as two moves for a single cXh. In a fixed key the
second input and the final position would be fixed for that shape.
Plaintext can affect both neighbours. I tested which order better
predicts the flanks, then asked whether the signs are identifiable.

1. Clean ZL prose, excluding f57v and f66r, supplies 34,569 words.
   Of these 30,093 split completely in the I575 alphabet extended
   with the four bench forms. It retains [1,856 of 1,993 benches](sites.tsv).
   Three have no internal neighbour. Split by folio number modulo ten,
   keeping fRos together in fold zero. Learn separate left and right
   distributions at bare X and ch on the other nine folds with half
   a count per unit. For each cXh score the available neighbours in
   both orders. Add log probabilities on the two sides. A positive
   gap favours X then ch. Each occurrence receives one vote.
2. [Inside words](inside.tsv) X then ch leads by 2.22 bits per
   site. A central 95% interval resampling folios on fixed scores
   is 1.99 to 2.45. Both sides favour that order, as do all four
   gallows. [IT agreement](agreement.tsv) gives 2.23 bits and
   [joining across clean spaces](across.tsv) gives 1.84.
3. [Known-key tests](plants.tsv) take up to 100,000 folded letters
   in each of Bacon, Egerton and Crescenzi from data/period, in that
   order. Use two example keys, both homes and eight alphabet orders
   including the original. Encrypt continuously, retain word lengths
   and contract half the eligible pairs at random within words. Split
   training folds by blocks of 1,000 input letters. The test identified
   96/96 for each order both within and across words. These are related
   variants of one machine. Correct recovery here does not identify a
   Voynich cipher.
4. Literal Xch outnumbers chX 2,616 to 221. In each training fold
   [balance their counts](balanced.tsv) by X. The average flank gain
   remains 0.68 bits, positive in 199/199 draws. With one vote per
   distinct test word it is 1.51 bits. Exact [whole-word substitutions](aliases.tsv)
   are mixed. At equal exposure the Xch spelling matches 35.9% of
   tokens versus 37.3% for chX, or 11.7% versus 7.7% by word type.
   Matching k and t instead of exchanging their labels adds just
   0.071 bits per site in the Xch comparison.
5. [Rank all 17 ordinary signs](rank.tsv). For the pooled right
   side e comes first, then ch, then sh. This matters given the earlier
   e hypothesis in I385. Removing bare signs participating in X with
   ch or sh in either order makes k and t the two worst pooled left
   predictors. The apparent order depends partly on existing pair
   structure. A general writing convention remains plausible.
6. [Predict cXh versus Xch](spelling.tsv) in held folds. Condition
   on X and which sides have neighbours. Use a half-count per spelling
   and shrink finer context rates towards this baseline with eight
   pseudo-observations. Accuracy rises from 61.5% to 76.8% with just
   the left unit. This led to the comparison at the top.

## What this tells us about the reader

For a fixed state the next input and next unit correspond one to one.
Two occurrences of ckh followed by a unit inside the word agree on
that unit 37.6% of the time when sampling distinct sites. For cth it
is 29.8%. No next unit in this sample is another bench. These rates
would also apply to the following input under either expansion.
[Collision rates](collision.tsv) are often higher than in the plants.
Some plant groups are small. We cannot identify a plaintext letter
or prove that a bench represents two inputs from these counts.

If Xch is a return trip after ch, the example reader goes from 39
to X and back to 39. In every complete I575 table with ch fixed at
39, its input already occupies that residue modulo 17 at every
start. No other unit can land there. Both [example readers](suffix.txt)
therefore return after ch and never after sh. Yet 137/147 sites
after sh use cXh. **A literal return to the previous position alone
cannot account for the observed spelling rule in this model.**

## Related tests

I218 had already identified a strong prefix effect for a bench versus
spelled-out e. I216 compared shapes including ch on either side, and
I221 compared ckhy, kchy and keey across pages. [I465](../2026-12-14_epicycle/README.md)
tested both orders on a different reader. The matched side and suffix
comparison here concerns the spelling choice. [I577](../2026-12-17_bench_literal/README.md)
checks it directly in current transcriptions, including ambiguous cuts.

## Reproduction

Read the [original plan](plan.md), [balance check](followup.md),
[alternative signs](specificity.md) and [left-context check](left_plan.md)
in that order. With the repository scripts directory on the Python
path, run order.py, plant.py, balance.py, specific.py, left.py and
suffix.py. Pass the same existing scratch directory with `--out`
to each. The last program reads contexts.tsv from the preceding one.
Compare their output to report.txt, plant.txt, balance.txt, specific.txt,
left.txt and suffix.txt respectively. The TSV files include the sites,
scores and controls. In suffix.tsv direction 1 is forward and -1 is
reverse. In balanced.tsv the identity rows compare matching and
exchanged k and t, while the other rows compare Xch and chX.
