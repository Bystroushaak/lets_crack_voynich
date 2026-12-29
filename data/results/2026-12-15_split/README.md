# I515. A selected cut fails to predict held-out i lengths better than one page rate (exploratory, post hoc after I514)

```toml
date = 2026-12-15
name = "split"
family = "astra"
what = "Internal line validation of the I514 division"
question = "Do rates on either side of a cut predict disjoint lines better than one page rate?"
measure = "Held-out log score differences per terminal n target"
null = "Repeat cut selection and prediction in 9,999 stratified whole-line shuffles"
control = "Linear trend, independent direct calculation and constant, step and slope plants"
script = "data/results/2026-12-15_split/line_prediction.py"
verdict = "partly"
result = "The fitted cut loses 0.072044 and 0.039519 bits per site. Even planted steps often lose under this prediction rule."
facts = ["I515"]
scripts = ["data/results/2026-12-15_split/line_prediction.py", "data/results/2026-12-15_split/verify_prediction.py"]
commit = "c1413a8e"
files = ["folds.tsv", "split_run.txt", "verify_prediction_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

The [criteria](criteria.md) were frozen at bd9a132c after seeing the full-page [I514](../2026-12-15_localcount/README.md) scores. These are internal predictions on the same collection. Leave out pages with fewer than fourteen eligible lines. Split by alternating positions among eligible loci, train on each half and predict the other. The cut is fitted to training residuals with the opposite-folio spelling baseline. All three forecasts then predict raw double probability. The page and segment rates use Jeffreys smoothing. The line trend fits a straight probability with endpoint pseudo-observations. Each model sees the same training tokens. All scores are in bits per held-out token, larger is better.

## Scores

| Hand | Pages | Lines | Targets | Cut minus page | Null mean | Upper p | Trend minus page | Cut minus trend |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 (reference) | 5 | 84 | 129 | −.122141 | −.059069 | .8595 | −.034989 | −.087152 |
| 2 | 24 | 629 | 1,096 | −.072044 | −.067849 | .5974 | −.004181 | −.067863 |
| 3 | 25 | 913 | 1,945 | −.039519 | −.053659 | .1625 | −.004649 | −.034870 |

Neither direction alone has a positive cut gain in either main hand. [Log](split_run.txt) columns are cut minus page, trend minus page and cut minus trend. The null moves whole eligible lines within the same page, hand and paragraph-start status and repeats all fits. The page rate wins on these pooled scores. I514 showed order in a full-page statistic. Estimating two rates and searching for a boundary on half as many lines can waste that information. The scoring populations and weights also differ. No paragraph association was tested.

## Calibration

Each condition used 100 simulated panels per hand and 199 shuffles each. In the table, tail passes count p ≤ .05. The full rule also requires a positive gain. Rates are sampled independently conditional on the specified curve. The spelling forecasts remain fixed.

| Plant | Hand 2 mean gain | Tail passes | Full rule | Hand 3 mean gain | Tail passes | Full rule |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Constant | −.065779 | 4 | 0 | −.045500 | 8 | 0 |
| Step at selected size | −.003135 | 93 | 47 | −.010626 | 93 | 19 |
| Step of .25 | −.020137 | 83 | 21 | −.007924 | 97 | 27 |
| Linear | +.014464 | 98 | 73 | +.007305 | 100 | 74 |

The median full-data raw gaps of .289855 and .234540 are optimistic because they come from selected cuts. The plant locations and orientations are random. Even on these steps the line trend beats the selected cut on average. The pure linear plants give 95th percentiles of −.038330 and −.034066 for cut minus trend. The manuscript exceeds neither threshold. This comparison has poor sensitivity to a real step. Do not infer constant spelling or rule out a physical switch.

[All 108 folds](folds.tsv) include the first eligible position assigned to the later segment. It may belong to the test set. [Independent verification](verify_prediction_run.txt) uses token lists, direct contrasts and a separate least-squares solver.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_split"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/line_prediction.py" "$W" > "$W/split_run.txt"
python3 "$D/verify_prediction.py" "$W" > "$W/verify_prediction_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
