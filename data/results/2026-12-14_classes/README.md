# Can the f57v wheel predict the transition table of the manuscript?

```toml
name = "classes"
date = 2026-12-14
family = "astra"
what = "The published two-class partition on intact f57v items and the transition frequencies predicted by the reader"
question = "Does the arrangement of the inscriptions predict the frequencies of adjacent sign classes away from f57v?"
measure = "Crossings between two groups, conditional log loss in bits per pair, missing transitions and ranks against redealt rings."
null = "Shuffle signs within items, sample ordinary groups of matching length, permute the gap between moves or redeal equal-length items within rings."
control = "Synthetic response counts from each fixed transition matrix, a fresh set of redeals, alternative cuts and a second reading of the text."
script = "data/results/2026-12-14_classes/class_forecast.py"
scripts = ["data/results/2026-12-14_classes/bipartition.py", "data/results/2026-12-14_classes/mechanism.py", "data/results/2026-12-14_classes/class_forecast.py", "data/results/2026-12-14_classes/repeat.py"]
commit = "c415e1bd"
verdict = "partly"
result = "The published split uniquely maximizes alternation on intact wheel items. Neither tested two-move reader clears the threshold for predicting the manuscript against redealt rings."
facts = ["I482", "I483"]
files = ["bipartition_run.txt", "mechanism_run.txt", "class_forecast_run.txt", "repeat_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** Intact f57v inscriptions recover the same two groups as the running text. The physical reader changes the pattern. With equal weight per legal two-move path, the drawn arrangement fails to predict the directed transition frequencies convincingly against rings with the same inscriptions in other places.

## What earlier tests already established

[I328](../2026-11-16_ring_windows/README.md) measured how often the manuscript contains pairs found at boundaries between adjacent wheel items. [I344–I347](../2026-11-19_joints/README.md) measured pair coverage, rare or missing pairs, alignment across rings and possible joins. [I373](../2026-11-24_foreign_circles/README.md) checked how much ordinary text can reproduce. Here we ask whether the reader predicts **relative frequencies** across the matrix of directed transitions.

## I482 · Inferring the partition

Using only the inscriptions on f57v and Malia’s glyph classes, I tested all 1,023 ways of dividing the eleven non-space classes into two nonempty groups. Malia’s split was the sole winner. Adjacent signs switched groups in 155 of 185 transitions (83.8%), compared with 103,124 of 124,528 (82.8%) in the rest of the manuscript.

There is a catch. The same split also won outright in 718 of 999 random samples from the rest of the manuscript, matched to the lengths of the inscriptions on the wheel. The inscriptions and the running text share a pattern. That result alone cannot tell us whether the wheel generated the text.

### Source, transcription and counting choices

I used Alejo Malia’s [account of the split](https://alejomalia.github.io/voynich/web/#data) and the [class assignments in his Python implementation](https://github.com/AlejoMalia/voynich/blob/main/automaton-engine/python/automaton_engine.py). The published split puts the classes represented by `o e a n y` on one side and `q k ch d i l` on the other. The test inherits the eleven classes. It discovers the partition conditional on that choice. No additional glyph was assigned to a class by judgement.

I match compound glyphs before single letters, drop unknown symbols and collapse consecutive occurrences of the e class or of the i class. The mappings include v with q, p and f with k and t, g with y, and r, m and j with l. The code lists every assignment. I use the project readings of rings 1, 3 and 4, omit the three standalone special codes and exclude ring 2. Of 115 retained items, 59 contain at least one transition. Each occurrence counts. Crossings between items are excluded.

The comparison uses local ZL3b-n.txt with f57v removed, including labels. It takes the first alternative and treats periods and commas as group boundaries. This yields 38,024 nonempty groups on 226 pages. I make no claim to reproduce the author's entire corpus or his treatment of spaces. A sign changes sides exactly when the corresponding jump between the two clock positions is odd. This statistic depends only on the two classes of positions. It cannot determine the order within either side or a direction of rotation.

Holding q on one side avoids counting complements twice. The score for each partition is just the sum of the adjacent pair counts across its two sides. Each of the 999 within-item shuffles rearranges the already encoded signs. None matches 155 at the published split. In the second control I draw one manuscript group with replacement for each of the 59 items, matching its encoded length. In 477 of 999 draws the published split scores at least 155. It wins including ties in 778 of 999.

### Written items and paths through the reader

Use the [I477 reader](../2026-12-14_qoty/README.md) with offsets (13,32), UNIT cuts and no run completion. Keep literal outputs through concatenation before applying the glyph classes. Count each legal labelled path once, over all 136 relative starting states. This weights a state with more legal paths more heavily. No input language, fitted movement weights or constraints on the choice of copy enter the calculation.

| Material | Changes of side | Adjacent pairs | Share | Best side excluding q |
|---|---:|---:|---:|---|
| Intact items | 155 | 185 | 83.78% | o e a n y |
| 16,462 single moves | 18,142 | 24,497 | 74.06% | o ch a n y |
| 1,992,292 paths of two moves | 5,263,915 | 7,921,315 | 66.45% | o ch a n y |

The unique win is for the pooled inscriptions. On ring 1 alone two other partitions score 83 of 100 against 81 for the published split. Inside single moves one partition scores higher (18,328). On two-move paths three score higher (best 5,365,195).

To separate motion from inscription content, permute the relative gap at the junction between moves, keeping the last ring fixed. Each permutation reuses the same single moves. Of 999 permutations, 679 match or exceed the physical ordering, with a median share of 0.6645604 against 0.6645254. This statistic detects little advantage for the physical continuation.

The published list of absent transitions contains 16 pairs without a space. Our sample has one of those pair types, the y class followed by i, twice. The first reading of `[g:d]iin` on f67r2.35 maps g to the y class, and f72v3.20 contains `chlyiintee`. The current reader allows six of the 16 pair types even in a single move. A transition in the q class may involve v. These checks refer to the local file and class mapping.

## I483 · Predicting frequencies without fitting the text

For each starting class I normalize the counts of the following classes and mix in 1% uniform probability to allow unseen transitions. Empty rows use a uniform distribution. The target consists of all 124,528 adjacent pairs **inside** transcribed groups outside f57v. The reader supplies no spaces, so this is an 11 × 11 table. Lower log loss in bits per pair means a better prediction. These are first-order conditional probabilities. We leave the dependence on two preceding classes open.

The full log prints the count matrices. For example, after the d class the next class is y in 7,532 of 15,091 cases (49.9%). The two-move reader assigns 8.9% to y. After the q class, o appears in 5,310 of 5,434 cases (97.7%) against a predicted 56.6%. These discrepancies remain hidden in an aggregate alternation score.

| Source of predicted probabilities | Bits per pair | Observed pair occurrences missing before smoothing |
|---|---:|---:|
| Intact items | 2.223213 | 5,353 |
| Single moves | 2.395599 | 1,717 |
| Two moves | 2.441002 | 1,531 |
| Two moves, cut at individual signs | 2.587494 | 0 |
| Two moves, read the whole outer item when present | 2.253738 | 647 |

The manuscript has 104 populated cells out of 121. The intact items have 42 and the two-move UNIT reader has 91. With the current cuts the latter misses 20 observed pair types, all involving i or n. The outer ring contains `daiir`, but no available outer head contains i. The only inner pieces containing i are `aiin` and `daiin`. Even allowing arbitrary alignment of the cut tables leaves all 52 spellings containing i out of 1,092 confined to i inside `aiin`. Every i run therefore leads to n. In the actual text 1,040 of 7,079 transitions from the i class go elsewhere, including 884 to the l class. No weighting of the same moves can supply these missing transitions. The whole-outer variant restores the latter 884. The individual-sign cut permits all observed pairs but gives worse probabilities.

As a sensitivity check, canonical ZL paragraph groups with uncertain words excluded and the first project reading of each word give 111,127 pairs. Of these, 749 are i to the l class and 1,414 are absent from the UNIT table. This changes both sampling and normalization.

### Does the physical layout help?

I shuffle whole inscriptions among positions of the same UNIT length on their own rings, holding the special marks, spoke ownership and cut counts fixed. Every alternative retains the same input offsets and choice of inner ring. In the exploratory run 56 of 199 redeals match or beat the two-move log loss. Varying the uniform mixture to 0.1% and 5% gives 53 and 60 of 199.

For a fresh batch of 199 redeals I set the criterion before the second run at **at most nine** equal or better controls per reader at 1% smoothing. Both readings use the same second batch. The text is unchanged. For each positive control, draw independent response counts from the corresponding smoothed matrix using the observed number of opportunities in each row. This checks discrimination under the model. It does not simulate a continuous manuscript.

| Second batch | Drawn wheel | Median redeal | Equal or better out of 199 |
|---|---:|---:|---:|
| UNIT | 2.441002 | 2.463951 | 68 |
| Whole outer item | 2.253738 | 2.318837 | 19 |
| Synthetic UNIT | 2.335425 | 2.430333 | 0 |
| Synthetic whole outer item | 2.108363 | 2.183187 | 0 |

**Limits** The two-move enumeration pools pairs within and across moves without modelling written spaces. An actual writer might break groups selectively, choose copies or rings nonuniformly, or use other cuts. This comparison uses the current project readings and slot tables. Intact items need no intraword angles. The movement results depend on the cut convention. The offsets and reader were developed in earlier work on this manuscript. Excluding f57v gives a disjoint text sample for the item comparison, with no claim of independent discovery of the glyph classes or reader. Neither a shared partition nor a good score would establish the historical use of this wheel.

## Reproduction

**Files** [Partition](bipartition.py) and [log](bipartition_run.txt), [paths](mechanism.py) and [log](mechanism_run.txt), [transition tables](class_forecast.py) and [log](class_forecast_run.txt), [fresh controls](repeat.py) and [log](repeat_run.txt). Run in the project Python environment from `data/`.

```bash
I="$PWD/results/2026-12-14_qoty"
L="$PWD/results/2026-12-14_join"
V="$PWD/results/2026-12-14_echo"
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$I:$L:$V:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
for name in bipartition mechanism class_forecast repeat; do python3 "results/2026-12-14_classes/$name.py"; done
```
