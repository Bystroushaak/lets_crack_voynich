# I509. Does a quadrant command predict a bench gallows? (exploratory)

```toml
date = 2026-12-15
name = "benchturn"
family = "astra"
what = "Predict the central letter in a bench and whether a gallows carries a bench"
question = "Do quarter turns predict the identity or position of a bench on other folios?"
measure = "Held-out gain in bits per site, independently for position and identity."
null = "Compare against hand, position, spelling, neighboring groups and section. Repeat on a matched deal and on shuffled groups."
control = "Synthetic labels from posterior commands, scalar state sums and a separate feasibility check over shifts and ring toggles."
script = "data/results/2026-12-15_benchturn/benchturn.py"
verdict = "no"
result = "Neither task gains in either direction. The two positive controls pass. Only one of 1,429 admitted benches forces a quarter-turn choice."
facts = ["I509"]
scripts = ["data/results/2026-12-15_benchturn/benchturn.py", "data/results/2026-12-15_benchturn/check_bench.py", "data/results/2026-12-15_benchturn/feasibility.py"]
commit = "76c0739b"
files = ["benchturn_run.txt", "check_bench_run.txt", "commands.tsv", "feasibility_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**On other folios the predicted quarter turns improve neither task.** The [criteria](criteria.md) were frozen in `31caa963`. Earlier [bench work](../2026-11-24_bench_choice/README.md) found strong spelling constraints on position and much less information about identity. Here the candidate feature is the motion connecting two flanks.

Count within-group `ckh`, `cth`, `cph` and `cfh` as benches. Collapse other benches to their central letter and normalize i counts in the n family inside groups. Hide the entire target. Use at most eight characters per side, at least two, without resetting at group boundaries. With the [I508 weighting](../2026-12-15_icount/README.md), require a complete move immediately before the target and a new one immediately after it. Connect these two sides by a silent change to the gap of 0, 17, 34 or 51 positions. Keep the last ring unchanged. Normalize the resulting four masses. These describe a hypothetical command at the site, including when a bare gallows is the comparison.

The baseline sees hand, section, paragraph marker, position within stretch and group, the neighboring group edges and masked character flanks. For position alone it also sees the central letter. The augmented multinomial model adds the four masses and, for position, interactions with the central letter. See the [complete scores](benchturn_run.txt).

| Task | All | Enough flank | Admitted | Gain on odd folios | Gain on even folios |
|---|---:|---:|---:|---:|---:|
| Identity among benches | 1,803 | 1,546 | 1,429 | −0.001775 | −0.001106 |
| Bench versus bare | 17,043 | 15,034 | 13,727 | −0.000481 | −0.000387 |

In the same order the upper p values are 0.6123 and 0.5719 for identity, 0.7807 and 0.9238 for position. Each task needs both directions at 0.025. Sign flips by numerical folio assume independent symmetric contrasts. On 1,105 and 11,407 common sites, the equal-length deal, shuffled groups and drawn wheel all give negative gains. These checks change only the mechanical features.

Synthetic controls choose a command according to its mass and use it to set the central letter or to decide if the command index matches that letter. With the noise in the criteria, gains are 0.155019 and 0.169260 for identity, 0.050155 and 0.052157 for position. All four p values are 0.0001. The plant has more benches and a more balanced letter distribution. It demonstrates sensitivity to strong simulated effects. Weak effects remain open.

### Local compatibility after seeing the scores

The [scalar check](check_bench_run.txt) agrees at 109 sites including all nine uniquely determined commands. Only one is a bench, `chckhy` at f111r.48. It requires zero change at window widths six, eight, ten and twelve. The full stretch fails under this local treatment of other benches.

For the [post hoc feasibility check](feasibility.md) exclude 257 sites with short flanks and 270 with a nearby bench. Of the 1,276 remaining positions, 98 have an impossible flank at (13,32). Among the rest count commands that work at every occurrence of each form separately.

| Form | Eligible | Allowed quarters in units of 17 | Allowed shifts of 68 | With last ring toggled |
|---|---:|---|---:|---:|
| ckh | 554 | 0 | 14 | 34 |
| cth | 485 | 1, 2 | 3 | 31 |
| cph | 101 | 0, 1, 3 | 59 | 68 |
| cfh | 38 | 0, 1, 2, 3 | 66 | 68 |

Exactly three bijections remain in ktpf order, `0132`, `0213` and `0231`. All 24 pass at (15,52). These are local constraints, with no score for how often a writer selects a path. See [all shifts](commands.tsv), [witnesses](feasibility_run.txt) and the [whole-stretch experiment](../2026-12-15_benchchain/README.md).

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_benchturn"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/benchturn.py" "$W" > "$W/benchturn_run.txt"
python3 "$D/check_bench.py" "$W" > "$W/check_bench_run.txt"
python3 "$D/feasibility.py" "$W" > "$W/feasibility_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
