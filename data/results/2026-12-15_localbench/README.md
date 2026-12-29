# I516. Local ch share fails to improve i length predictions in M and T (exploratory, post hoc after I409 and I512–I515)

```toml
date = 2026-12-15
name = "localbench"
family = "astra"
what = "Local version of the I409 page association"
question = "Does excess ch relative to sh on nearby disjoint lines improve prediction of a terminal double i?"
measure = "Unit positive logit slope and gain over the other-line page rate in bits per target"
null = "Rotate whole source sequences by independently sampled even distances within pages"
control = "Plants at four slopes, reversal and detrending, post hoc e and between-page comparisons"
script = "data/results/2026-12-15_localbench/localbench.py"
verdict = "partly"
result = "The local predictor loses in both quires. A weak association would often be missed."
facts = ["I516"]
scripts = ["data/results/2026-12-15_localbench/check_bench.py", "data/results/2026-12-15_localbench/localbench.py"]
commit = "4264a8b5"
files = ["alignment.tsv", "check_bench_run.txt", "localbench_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[I409](../2026-12-02_bifolio_i_bench/README.md) found a positive association across pages that was largely confounded with position in the quire. [Criteria](criteria.md) at d40a435d specify a within-page question before scoring. The narrower ZL3b-n sample uses unmarked lowercase groups ending in ain or aiin, including longer words with these endings. For the source, count each group once per presence of ch and sh. A bench gallows by itself contributes neither. Keep P lines without the paragraph start mark. All retained lines count as positions, even when they have no target. Drop the last line on odd-length pages. M lost 90 starts and 10 unpaired lines with six targets on the latter, T lost 281 starts and seven unpaired lines with 15 targets on the latter. No further page failed the thresholds.

For each target line estimate the page rate on all the other lines. Add to its log odds the local excess ch fraction among opposite-parity lines within four positions, shrunk toward the full opposite-parity fraction with weight four. This uses the lines at distances one and three on either side when present. Source and target never share a line. Each randomization rotates the source by a uniformly sampled even number of positions on each page. The neighborhood itself never wraps around. This null assumes the source origin is exchangeable within that cycle.

| Quire and hand | Pages | Lines | Targets | ch + sh presences | Gain in bits per target | Mean under rotation | Upper p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M, 2 | 20 | 692 | 794 | 2,076 | −.0009192 | −.0017172 | .4011 |
| T, 3 | 23 | 784 | 1,495 | 2,672 | −.0006652 | −.0009145 | .4544 |

[Main log](localbench_run.txt) and [page scores](alignment.tsv). The gain derivative at zero is positive but small in each panel. Centering spelling residuals within page gives upper p = .4919 and .5172. Removing a linear vertical trend in the source gives .1318 and .3757. The sign of gain varies under single-folio deletions. The positive prediction fails in both panels. This leaves the original across-page comparison open.

| Planted logit slope | M passes both conditions out of 200 | T passes both conditions out of 200 |
| ---: | ---: | ---: |
| 0 | 13 | 14 |
| 1 | 83 | 82 |
| 2 | 167 | 184 |
| 4 | 200 | 200 |

Conditions are positive gain and upper p ≤ .05, with 9,999 rotations on the manuscript and 999 in each simulation. Power is limited at the chosen unit slope. These simulations use conditionally independent labels and the observed source profiles.

[Checks specified after scoring](controls.md) and [output](check_bench_run.txt). Recounting directly from all 1,476 raw lines and checking every rotation against scalar probabilities reproduces the scores. Replacing ch and sh with double and single e yields +.0006442 and −.0045488 bits. Permuting complete local profiles across pages within quire and hand at matched relative heights yields upper p = .4540 and .2893. This last comparison is descriptive because pages differ in length and quire position.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_localbench"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/localbench.py" "$W" > "$W/localbench_run.txt"
python3 "$D/check_bench.py" > "$W/check_bench_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
