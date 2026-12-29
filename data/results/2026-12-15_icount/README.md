# I508. Does a hidden move predict ain versus aiin? (exploratory)

```toml
date = 2026-12-15
name = "icount"
family = "astra"
what = "Predict a masked i count from visible flanks and compatible moves"
question = "Does the move distribution improve predictions beyond hand and spelling on other folios?"
measure = "Held-out log score improvement in bits per site, tested in both directions."
null = "Split numerical folios by parity. Compare moves plus spelling and hand against spelling and hand alone."
control = "Plant a ring-dependent label, check scalar path sums, regularization, one matched deal, shuffled groups and a probe outside the word."
script = "data/results/2026-12-15_icount/score_icount.py"
verdict = "no"
result = "On 3,804 sites, adding moves costs 0.013873 and 0.011968 bits per site. The planted signal gains 0.087525 and 0.090637."
facts = ["I508"]
scripts = ["data/results/2026-12-15_icount/check_moves.py", "data/results/2026-12-15_icount/deal.py", "data/results/2026-12-15_icount/icontrols.py", "data/results/2026-12-15_icount/moves.py", "data/results/2026-12-15_icount/score_icount.py"]
commit = "76c0739b"
files = ["check_moves_run.txt", "icontrols_run.txt", "moves_run.txt", "predict_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**The tested move probabilities do not improve the prediction.** An earlier [counterexample to a deterministic rule](../2026-12-13_astra/2026-12-13_delta/MINIM.md) left open a probabilistic preference. This test follows the [dictionary limit](../2026-12-14_intersection/README.md) and [unused outer tail](../2026-12-14_outer/README.md). The [primary criteria](criteria.md) were frozen in `4e79bd75`.

Use all unmarked stretches outside f57v before the length filter of I504. Replace every occurrence of a followed by one or more i characters and n with `aiin`, including all other targets in the same stretch. Take eight masked characters per side where available. Require a ten-character window including the target. No group boundary or original index enters the primary prediction. The metadata identify the hand from the transcription. Split by the number before the side or panel designation of the folio.

[Counts](moves_run.txt) give 1,532 short, 3,512 double and 107 triple forms. Triple forms stay masked and unscored. Of 4,849 eligible binary sites, 1,045 do not admit a path at (13,32). Of the 3,804 admitted sites 1,165 are short. None crosses a group boundary.

### What the move probabilities measure

All nine source slots supply `aiin` at the end of one emission. They are 2, 3, 31, 32, 59, 60 and 62 on ring 3 and 6 and 7 on ring 4. Only eleven admitted windows force a unique source. The reader keeps the I489 mask 2 transfer and permits clipped ends. Start uniformly across 136 states. At each move draw one of 17 differences uniformly and then a legal edge for that difference uniformly. Start at a uniform character of the first emission. Multiply the forward weight, target edge weight and backward weight and normalize across all paths. These are modeling assumptions. An actual plaintext could weight differences very differently.

Use 53 marginal probabilities grouped by source, previous and current rings jointly, presence of the outer head, step modulo 17, step quadrant and starting gap modulo 17. The [independent scalar calculation](check_moves_run.txt) verifies all 4,849 masked flanks and 32 vectors per offset pair including clipped cases.

### Transfer to different folios

The spelling baseline uses the hand, left and right n-grams up to length four and paired flanks of widths one and two. The model adds the move probabilities to this baseline. Both use the same logistic penalty. [Full scores](predict_run.txt) include an alternative setting on 3,803 common sites.

| Test folios | Sites | Folios | Move gain in bits/site | Upper p | Planted gain | Planted p |
|---|---:|---:|---:|---:|---:|---:|
| Odd | 1,859 | 52 | −0.013873 | 0.9822 | +0.087525 | 0.0001 |
| Even | 1,945 | 50 | −0.011968 | 0.9558 | +0.090637 | 0.0001 |

The plant draws the target ring according to the masked probabilities and marks ring 4 as short, with 10% independent reversals. It checks a large signal of one kind. The one-sided tests flip score totals by folio 9,999 times and assume independent symmetric contrasts. Both halves must pass at 0.05. This is a reused corpus.

### What the spelling baseline missed

The primary baseline lost to hand alone by 0.070440 and 0.052836 bits per site. I then specified [additional controls](controls.md). With stronger regularization plus section and group position, context improves on hand by 0.031085 and 0.033593 bits per site. Move gains remain negative at −0.001341 and −0.001519. Several things changed together, so this cannot identify the cause of the improvement.

The [checks](icontrols_run.txt) keep the original spelling predictors fixed. One deal permutes items of equal UNIT length within rings, holding special items, outer i items and the mask 2 slot fixed. Use the first draw with nine source positions and the required clipping and terminal rules, draw nine. A second control permutes groups before computing the mechanical features. Common admission leaves 3,237 sites. Neither control nor the drawn layout gives consistent improvement. The whole-group probe inserts just the masked unit between neighboring groups, leaving 3,644 common sites and gains below 0.0005 bit in both directions. This artificial probe changes the available paths.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_icount"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/moves.py" "$W" > "$W/moves_run.txt"
python3 "$D/score_icount.py" "$W" > "$W/predict_run.txt"
python3 "$D/icontrols.py" "$W" > "$W/icontrols_run.txt"
python3 "$D/check_moves.py" "$W" > "$W/check_moves_run.txt"
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
```
