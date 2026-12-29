# None of four tests predicts the bench reliably in the wider B sample (I546)

```toml
date = 2026-12-16
name = "benchwide"
family = "astra"
what = "Final same-page comparison of single-gallows spellings with and without a bench."
question = "Can position or one of three memories of previous writing pick the marked site?"
measure = "Cell-weighted paired accuracy and gains on 130 test sites after training on 130."
null = "999 within-cell mark permutations with one maximum across all four tests."
control = "Strong ending and position writers, uniform assignments, G9, ZL, IT and a complete mask flip."
script = "data/results/2026-12-16_benchwide/panel.py"
verdict = "no"
result = "Controls pass 25/32 and 32/32 with one false hit. No manuscript hit. Best accuracy 52.1%."
facts = ["I546"]
scripts = ["data/results/2026-12-16_benchwide/wide.py", "data/results/2026-12-16_benchwide/calibrate.py", "data/results/2026-12-16_benchwide/panel.py", "data/results/2026-12-16_benchwide/audit.py"]
commit = "fad7bfd4"
files = ["calibration.tsv", "calibration.txt", "choices.tsv", "scores.tsv", "panel.txt", "audit.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**Take two spellings on the same page that differ only by a bench. Which
one carries it?** After training on 130 sites, the best of four predictors
got 52.1% on another 130, close to the 50% chance rate. The exercise could
detect two strong rules deliberately inserted in the same layout. It did
not detect any of the four tested relationships in the manuscript. A
different role for the mark, different behaviour across spellings or a
weaker signal remain possible.

## What was held fixed

The [I545 census](../2026-12-16_benchchoice/census.txt) counted interior
words with exactly one gallows anywhere, without requiring the hand-built
I544 bands. Require both the bare and marked spelling on the same page,
with every other sign identical. Each page and base spelling is one cell.
We used all comparisons between the two forms within that cell and gave
cells equal weight. The 260 sites allow at most 88 disjoint pairs. The
two pairs of spelling types studied in I545 are included. The wider sample
is not an independent replication.

| Panel | Pages | Cells | Sites | k | t | p | f |
|---|---:|---:|---:|---:|---:|---:|---:|
| Train | 23 | 40 | 130 | 108 | 22 | 0 | 0 |
| Test | 20 | 39 | 130 | 100 | 30 | 0 | 0 |

[Criteria](criteria.md) were frozen in `dcb69121`. Position uses the
relative place in the line, its square and flags for lines opening or
closing a paragraph. Each extension adds exactly one memory to this
baseline. Training removes page and spelling intercepts by centring
within cells. Test comparisons need no intercept. History stops at
interruptions. Flipping all 260 target marks before reading the history
leaves all model inputs identical. Direct pair counts agree with the
rank calculation in every scored run.

## Could the exercise detect a rule?

Each writer gets the actual number of marked sites in each cell. The
ending writer gives priority to sites after a word ending in `y`.
The position writer favours later places on the line. The coin chooses
uniformly. Each writer starts from scratch on each of 32 seeds.

| Writer | Required | Detected |
|---|---:|---:|
| Ending, by the ending model | ≥24 | 25 |
| Position, by position alone | ≥24 | 32 |
| Coin, by any test | ≤3 | 1 |

The [control results](calibration.tsv) cleared the gate before manuscript
scoring. Ending cleared it by one detection. These controls demonstrate
sensitivity to those deliberately strong rules only. In the first export
the descriptive column for the letter p displaced the adjusted p column.
Separating the two recovered the missing column with the same seeds and
all 384 decisions and prior values unchanged. The gate was committed in
`8ec82c8c`, the column repair in `188e02a1`, the manuscript code in
`5e019f8f`. A separate display fix retained both the previous gallows
class and the predicted word. The entire score file was byte-identical.

## Held-out results

| Model | Accuracy | Contrast in percentage points | Adjusted p | k only | t only |
|---|---:|---:|---:|---:|---:|
| Position | 45.1% | −4.9 | .999 | 43.3% | 51.1% |
| Plus preceding word's last sign | 51.5% | +6.4 | .594 | 46.0% | 69.6% |
| Plus last gallows class in preceding word | 52.1% | +7.1 | .534 | 51.0% | 55.9% |
| Plus a quarter step per earlier gallows in the segment | 42.6% | −2.4 | .999 | 47.9% | 25.2% |

The first contrast is against chance. The other three are gains over
position. Each adjusted p compares the observed contrast with the largest
of all four contrasts per shuffle under exchangeable marks within cells.
A hit required at least 60% accuracy, positive contrast and adjusted
p at most .05. The k and t columns are descriptive only. There are just
nine test cells for t and no eligible cells for p or f. We do not infer
a reversed rule from below-chance performance.

The [complete scores](scores.tsv) also cover 16 G9 samples. All had enough
cells. Fourteen gave no hit. The ending extension hit on `b0_52901` and
position hit on `b0_52903`. Thus synthetic controls can sometimes meet
the numerical thresholds. Project ZL and IT gave no hits either.

## Examples in file order

The first ten distinct qualifying lines below include repeated rows where
two sites qualified. The last two columns assign each cell's known quota
to the highest scores. They show position and the extension with the
largest gain. The latter remembers whether the preceding word's last
gallows was bare, marked or absent. Counts of correct guesses in this
display differ from the paired accuracy above. [All 130 sites](choices.tsv)
include the full input lines and both guesses.

| Page and layout line | Line with the observed site highlighted | Position | Plus previous gallows |
|---|---|---|---|
| f31v.2 | ytchos `ockhey` okeeo s cheody okeey keeody daiin cheody keedy | ockhey | ockhey |
| f31v.3 | ykeeo daiin shedal `okedy` okey keo dy okchey sair okees o lkedy | ockhedy | ockhedy |
| f31v.3 | ykeeo daiin shedal okedy `okey` keo dy okchey sair okees o lkedy | okey | okey |
| f31v.4 | dair cthedy qokedy okeody chedar oked al `ockhedy` okeedy otas | okedy | okedy |
| f34v.8 | ysheos otar ar choraiin `cheky` olchdaiin or oldar chdar okam | checkhy | checkhy |
| f34v.10 | daiin chdy tedy kchdy okeedy `checkhy` chdy kain chear or okedy okam | cheky | cheky |
| f43v.3 | tody teedy qot `chocthy` chky oky chdy okedy ykaiin chey ody dary | chocthy | choty |
| f43v.3 | tody teedy qot chocthy `chky` oky chdy okedy ykaiin chey ody dary | chckhy | chky |
| f43v.4 | dchhey ykeedy chees ain shy `qocthedy` chey qokar checkhy okam | qotedy | qotedy |
| f43v.4 | dchhey ykeedy chees ain shy qocthedy chey qokar `checkhy` okam | cheky | checkhy |
| f43v.11 | ysheey or air yteey cheody ar sheo qody `chckhy` chdy choty shecthy | chky | chckhy |
| f43v.11 | ysheey or air yteey cheody ar sheo qody chckhy chdy `choty` shecthy | choty | chocthy |
| f43v.12 | yshee `kedy` dar chey qotedy etaiin chedy cthey oteol or aiin odain | ckhedy | ckhedy |
| f43v.12 | yshee kedy dar chey `qotedy` etaiin chedy cthey oteol or aiin odain | qocthedy | qocthedy |
| f43v.13 | dshedy tedy `ckhedy` chekcheey dy keody otedy cheetam okedar amam | kedy | kedy |

## Why two readings of ZL differ

A [post hoc input audit](audit.txt) found the same 260 observed words,
predecessors and relative positions in the I529 layout and project ZL.
The model inputs differ only in three training flags on [f75v](../../scans/f75v.jpg).
Layout lines 2, 3 and 5 correspond to ZL loci 3, 5 and 10. I529 gives
them start flags without end flags. The project groups each as a single
line paragraph and derives both flags. The [transcription](../../ZL3b-n.txt)
has intervening label loci. The scan shows detached signs by the right
ends of the upper lines. I cannot identify separate paragraphs there
from the scan alone.

Because the slopes are learned jointly, changing these training flags
can change the order of close predictions on other pages. The previous
gallows model scores 52.1% in I529 and 62.3% in project ZL (adjusted
p .079), then 54.1% in IT. This sensitivity makes the higher figure
particularly poor evidence for a mechanism. Neither source was edited.
This closes the same-page bench pair tests on this sample.

## Reproduction

Run from the repository root with the project environment. The panel
script checks the archived gate. Compare the regenerated calibration
before running it. The audit checks the archived display.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd data
export PYTHONPATH=../scripts:results/2026-12-16_benchchoice:results/2026-12-16_benchshift:results/2026-12-16_benchreset:results/2026-12-16_benchqo
d=results/2026-12-16_benchwide
out=$(mktemp -d)
python3 "$d/calibrate.py" "$out"
cmp "$out/calibration.tsv" "$d/calibration.tsv"
python3 "$d/panel.py" "$out"
python3 "$d/audit.py"
```
