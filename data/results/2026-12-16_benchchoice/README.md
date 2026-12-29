# Earlier writing and the bench in two spelling pairs remain undecided (I545)

```toml
date = 2026-12-16
name = "benchchoice"
family = "astra"
what = "Rank two spellings differing only in a bench within one page using three memories of earlier writing."
question = "Which site carries the mark after controlling for page, position and the spelling itself?"
measure = "Mean paired accuracy across page and form cells on odd panel pages, gain over position."
null = "999 within-cell mark permutations with a maximum over three extensions."
control = "Paired strong and uniform assignments, two G9 families, project ZL and IT, mask audit."
script = "data/results/2026-12-16_benchchoice/run.py"
verdict = "undecided"
result = "Only 7 of 32 strong controls detected. Three extensions score 56.4% to 59.8% against 60.6% for position."
facts = ["I545"]
scripts = ["data/results/2026-12-16_benchchoice/choice.py", "data/results/2026-12-16_benchchoice/run.py", "data/results/2026-12-16_benchchoice/census.py", "data/results/2026-12-16_benchchoice/verify.py"]
commit = "7be2a2c2"
files = ["calibration.tsv", "calibration.txt", "choices.tsv", "scores.tsv", "panel.txt", "census.txt", "verify.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**The test missed a strong rule even when we put it there.** We gave a
simulated writer a quota of marks for each spelling on each page. Spend
them first where the preceding word ends in `y`, breaking ties randomly.
Only 7 of 32 such writers were detected, below the required 24. With
uniform placement at the same rates, none of 32 triggered a detection.
See the [calibration](calibration.tsv). The manuscript scores cannot rule
out a setting that persists across words.

## A small matched question

[I544](../2026-12-16_benchreader/README.md) gave two different paths of
inquiry. Its pointer failed to account for both `cheky` and `checkhy`.
A second setting might remember something that happened before the head.
Could that information predict which of two otherwise identical groups
carries the bench?

The [frozen design](criteria.md) selected every I544 conflict spelling with
at least 20 occurrences of each form before positional cuts. That gave
`cheky/checkhy` (42/45) and `sheky/sheckhy` (25/33). We kept 137 interior
sites out of 145, then required both forms on the same page. The training
panel has 29 sites on nine pages. The test panel has 37 on ten pages, with
eleven page and spelling combinations. Matching absorbs the page, its
section and any hand constant on the page. A different hand within a page
would remain a possible confound. The split uses the I529 panel flag.

Within each combination, compare every marked site with every bare site.
Give every combination the same weight. Chance is 50%. The baseline uses
position in the line and whether that line opens or closes a paragraph.
Each additional model remembers one thing. No predictor crosses an
interruption. Flipping every target mark leaves all model inputs unchanged
in the [audit](verify.txt).

| Held-out comparison | Accuracy | Change in percentage points | Adjusted p |
|---|---:|---:|---:|
| Position | 60.6% | — | — |
| Plus preceding word's final sign | 56.4% | −4.2 | .851 |
| Plus last gallows in preceding word, bare, marked or absent | 59.8% | −0.8 | .754 |
| Plus a quarter step for each earlier gallows in the segment | 59.1% | −1.5 | .777 |

All p values compare gains with the maximum over the three additions
in 999 shuffles of the held-out marks within page and spelling. There
is no test here of position against chance. The apparent position score
may itself be noisy. Direct enumeration of all marked versus bare
comparisons agrees with rank sums for every scored control and panel.

## What the choices look like

The least negative addition remembers the previous gallows. For display
give the highest ranked sites each page's known quota of marks for that
spelling. Below are the first ten held-out sites in file order. The
backticks pick out the observed word. This display uses the quota, so
counting individual hits here will not reproduce the paired score.
The [full rows](choices.tsv) include the preceding text, position and
prediction for all 37 sites.

| Page and layout line | Line as supplied by I529 | Prediction | Result |
|---|---|---|---|
| f34v.8 | ysheos otar ar choraiin `cheky` olchdaiin or oldar chdar okam | checkhy | miss |
| f34v.10 | daiin chdy tedy kchdy okeedy `checkhy` chdy kain chear or okedy okam | cheky | miss |
| f43v.4 | dchhey ykeedy chees ain shy qocthedy chey qokar `checkhy` okam | checkhy | hit |
| f43v.14 | dykeedain chedy okeedy chedal olkey `cheky` choal chedy oteorom | cheky | hit |
| f75r.9 | qokchdy chcthy lo qokedy qokan `checkhy` qokar olchedy sal | checkhy | hit |
| f75r.30 | qo dain cheeky qokey qokain `cheky` qokal dain chedy o kalol shedy okar olom | cheky | hit |
| f78r.3 | qckhedy `cheky` dol chedy qokedy qokain olkedy | cheky | hit |
| f78r.12 | sor `checkhy` or chckhdy dol kedy qokededy qokan ol | checkhy | hit |
| f78r.33 | y sain `checkhy` qokain cheeky daiin daiin y tees ol y | checkhy | hit |
| f80r.5 | qokedy qokeedy `checkhy` olchedy qokain chey qokechckhy otar cheoltain sy | cheky | miss |

## Other readings and controls

The [complete scores](scores.tsv) include identical fits on the project
ZL and IT readings of the same pages. None improved on position. In IT,
position scored 67.7% and the best addition scored 61.1%. These are
sensitivity checks on the same manuscript. Only 2 of 16 G9 runs had the
required mixed pages and forms, well short of 14 clean controls. Neither
of those two hit. The quarter count clears the numerical cutoff on
`b5_52904` but has only two training pages. It fails the size requirement.

A **post hoc count only** drops the I544 bands. Require exactly one
gallows anywhere in each word and no spelling difference beyond its
bench. Keep the same interior and page cuts. This gives 130 sites per
panel, up to 43 and 45 disjoint pairs, compared with 11 and 15 here.
[Counts](census.txt) include the original two pairs. The wider set has
not been scored and is not an independent sample. It could also combine
different roles for the marks.

## Reproduction

From the repository root set the paths and run the calibration before
the panel. Both use a separate output directory. The verification reads
the archived choices. The [input](../2026-12-15_g9control/eva.tsv) and
the I540 and I542 helpers determine segmentation and alternative readings.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd data
export PYTHONPATH=../scripts:results/2026-12-16_benchshift:results/2026-12-16_benchreset:results/2026-12-16_benchqo
d=results/2026-12-16_benchchoice
out=$(mktemp -d)
python3 "$d/run.py" "$out" plant
python3 "$d/run.py" "$out" panel
python3 "$d/verify.py"
python3 "$d/census.py"
```
