# I514. Within-page changes in terminal i length, weak nearest-line evidence (exploratory, post hoc after I512–513)

```toml
date = 2026-12-15
name = "localcount"
family = "astra"
what = "Within-page variation in ain and aiin"
question = "Does a page have similar adjacent lines or a larger division into two regions?"
measure = "Neighbor contrast and maximum weighted difference of residual line means"
null = "Shuffle whole lines within page, hand and paragraph-start status and repeat every cut search"
control = "Raw rates, fixed-stem shuffle, step plants and post hoc lag, deletion and AR checks"
script = "data/results/2026-12-15_localcount/localcount.py"
verdict = "partly"
result = "The maximum cut passes in hands 2 and 3. Immediate neighbors do not. Smooth correlated probabilities can also produce a large maximum."
facts = ["I514"]
scripts = ["data/results/2026-12-15_localcount/diagnostics.py", "data/results/2026-12-15_localcount/localcount.py"]
commit = "49d43ba1"
files = ["diagnostics_run.txt", "lags.tsv", "line_cuts.tsv", "localcount_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Frozen criteria](criteria.md) at a3384f9f cover the first two statistics, raw and stem comparisons, page maxima and step plants. [Later checks](diagnostics.md) at bd9a132c followed the primary results and review. All data come from ZL3b-n P loci using [I512](../2026-12-15_crossending/README.md) n targets. The two forms include prefixed words. Triple i, labels and f57v are excluded. A line step counts the next eligible numbered locus. It can span several lines of writing.

## Primary results

Each site's double indicator is centered on its spelling forecast from opposite-parity folios and averaged by line. Within each hand and page, compare neighboring squared differences with all pairs and search for the strongest division of that sequence. The first score weights by adjacent pair count, the second by page. [Run log](localcount_run.txt) reports the same columns in that order. Tails use 9,999 randomizations with ties and add one.

| Hand | Pages | Lines | Targets | Neighbor contrast | Upper p | Best division, mean | Null mean | Upper p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 (reference) | 40 | 438 | 695 | −0.004468 | .7665 | .228891 | .200802 | .1457 |
| 2 | 37 | 759 | 1,341 | +0.010370 | .1752 | .543955 | .372865 | .0003 |
| 3 | 27 | 935 | 1,998 | +0.011216 | .0973 | .648145 | .436375 | .0004 |

Only the division passes .025 in both primary hands. Raw rates give .0003 and .0013. Randomizing token lengths within page, hand, masked stem and paragraph-start status gives .0106 and .0001. The latter preserves where stems occur but breaks within-line dependence. With a nominal midpoint change of .25 the division detects 100 of 100 simulated panels in each hand, neighbors 73 and 90. Clipping can reduce the actual change.

[Selected divisions](line_cuts.tsv) are descriptive. No one page passes the joint maximum correction across hands 2 and 3 (smallest p = .1797). Opposite directions occur, for instance an increase at f76r and a decrease at f115r. These are fitted contrasts, subject to selection.

## Secondary checks

[Direct calculation](diagnostics_run.txt) matches the vector scores on all 104 pages, including after reversal and adding a page constant. [Lag profile](lags.tsv) gives actual pair counts and pointwise shuffle intervals. These intervals do not account for searching lags. Dropping the three highest maxima afresh in each draw gives p = .0006 and .0002. The least favorable single-folio deletions give .0026 and .0028.

A varying probability with no discrete switch also passes this test. Under the specified AR(1) plant, the division passes in 78 and 95 of 100 panels, the neighbor score in 89 and 99. The manuscript gives evidence for order within pages. This test cannot identify a physical setting, isolate a boundary or rule out changes in vocabulary, writing practice or transcription.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_localcount"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/localcount.py" "$W" > "$W/localcount_run.txt"
python3 "$D/diagnostics.py" "$W" > "$W/diagnostics_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
