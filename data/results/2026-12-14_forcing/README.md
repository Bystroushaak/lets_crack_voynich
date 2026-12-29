# How much does word order constrain the wheel?

```toml
name = "forcing"
date = 2026-12-14
family = "astra"
what = "Compare mandatory wheel states in real and simulated text, then follow the same character after shuffling its group"
question = "Does the chosen reader often force states on its own output, and does the observed order of manuscript groups account for the difference?"
measure = "Mandatory states and differences per thousand internal boundaries, conditional totals, site retention and survival of the two f111r.17 patterns."
null = "Length-matched walks with two move policies, group-order permutations conditioned on writability and a second permutation fixing both ends."
control = "Reproduce I497 counts per stretch, compare local windows in rejected stretches and validate the isolated f111r.17 block with the absolute-pointer solver."
script = "data/results/2026-12-14_forcing/report_forcing.py"
scripts = ["data/results/2026-12-14_forcing/block.cpp", "data/results/2026-12-14_forcing/compare.cpp", "data/results/2026-12-14_forcing/isolated.py", "data/results/2026-12-14_forcing/measure.hpp", "data/results/2026-12-14_forcing/report_forcing.py", "data/results/2026-12-14_forcing/shuffle.cpp", "data/results/2026-12-14_forcing/sites.py", "data/results/2026-12-14_forcing/source_runs.py", "data/results/2026-12-14_forcing/transport.cpp"]
commit = "a62f24ca"
verdict = "partly"
result = "Singleton states are 9.76 or 16.89 times as frequent as in matched simulations. Permuting groups produces similar totals but changes which states are forced. Eighteen characters suffice for both f111r.17 patterns."
facts = ["I500", "I501", "I502"]
files = ["all_run.txt", "block_run.txt", "isolated_run.txt", "local_run.txt", "middle_run.txt", "report_forcing_run.txt", "sites_run.txt", "track_all_run.txt", "track_middle_run.txt", "uniform_run.txt", "weighted_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** The reader forces more states on the writable manuscript stretches than on either simulated writer. Keeping the same groups and changing their order produces comparable totals. The locations change substantially. A group alone forces 429 of the 531 observed +11 input differences, but only 21 of the 185 unique states. Specific neighboring groups matter for the other states.

These are post hoc, exploratory tests. During review of [I497](../2026-12-14_anchors/README.md), Claude noticed that 185 of 57,024 internal positions in the manuscript forced a state, against one of 8,514 in the planted control. The resulting factor of 27.62 depended on a single simulated event. The [criteria](criteria.md) specify the comparisons and when the follow-ups were chosen.

## I500. Two length-matched controls

Keep mask 2 at (13,32) and the I497 admission rule. A raw stretch can start and finish inside an emission. Call an internal boundary mandatory only if every connected path ends a move there. A singleton has exactly one relative wheel state at that mandatory cut. An input difference of +11 means the advance of the next move is 11 modulo 17. An exact physical step of 11 is a stronger constraint.

For each writer, generate 40 panels of 2,951 walks. Each panel reproduces the observed length of every admitted stretch, giving exactly 57,024 internal positions. For each walk sample one of the 25 folded Latin books uniformly, a start with enough remaining letters, and a relative state uniformly. Use the actual contiguous input differences. Choose among legal moves uniformly or with weights proportional to the geometric mean of the add-one-smoothed manuscript character frequencies in the emission. The frequencies use all unmarked stretches. This second policy deliberately uses information from the observed text. Start at a uniform character within the first move and clip the last at the required length. Every generated sample must pass the same reader.

| Metric per 1,000 internal positions | Manuscript | Uniform mean (panel range) | Weighted mean (panel range) |
|---|---:|---:|---:|
| Singleton state | 3.244 | 0.332 (0.105–0.754) | 0.192 (0–0.368) |
| Forced difference +11 | 9.312 | 0.215 (0.105–0.333) | 0.117 (0.018–0.210) |
| Forced physical step 11 | 9.224 | 0.204 (0.088–0.316) | 0.113 (0.018–0.210) |
| Singleton more than six boundaries from every forced +11 | 2.017 | 0.265 (0.105–0.526) | 0.157 (0–0.351) |

The two sets of 40 panels, each set covering 2,280,960 positions, give 758 and 438 singleton events in total. The manuscript rate exceeds both sets of 40 simulated rates. The pooled ratios are 9.76 and 16.89. Only 13 of the 185 singletons coincide with a forced +11 difference. Removing its six-character neighborhood still leaves 115 singletons and ratios of 7.60 and 12.89, using all internal positions as the denominator.

**Selection check.** Only 2,951 of 5,886 complete stretches were writable. On all stretches test at most six raw characters on either side of each boundary independently. Of 57,024 positions on admitted stretches all local windows work and 99 force a state, or 1.736 per thousand. On rejected stretches 61,290 of 103,329 windows work and 128 of these force a state, or 2.088 per thousand. The latter rate is also higher in both length bands 10–29 and 30–99. This gives no indication that admitting a stretch enriches it for local singleton states. We cannot infer whole-stretch states where no path exists. Different move policies, cuts and transcriptions could change these rates. See [the complete comparison](report_forcing_run.txt).

## I501. Does the order produce the excess?

Hold each admitted stretch's group multiset fixed. The original dots and commas define the groups. Their use here does not require that spaces mark actual wheel stops. Propose 63 independent uniform permutations of the group occurrences in each stretch. In the second control leave the first and last groups in place. Keep only writable permutations and include the observed order once. Identities and repeated draws keep their multiplicities.

| Conditional comparison | All groups | Fix end groups |
|---|---:|---:|
| Writable proposals out of 185,913 | 184,898 | 185,194 |
| Writable with a changed joined string | 115,211 | 72,003 |
| Stretches with a varying singleton count | 264 | 184 |
| Observed total | 185 | 185 |
| Expected singleton total | 209.95 | 194.31 |
| Upper tail for an excess | 0.840 | 0.668 |
| First total reaching the 0.05 upper-tail criterion | 254 | 231 |
| Expected number of forced +11 differences, observed 531 | 531.99 | 533.35 |

Under the null of exchangeable order within each pool, choose one entry uniformly per stretch. Convolution of these finite distributions gives the conditional tails. The test assumes independent stretches. Under an illustrative alternative weighting each entry by two raised to its singleton count, both comparisons have over 99.99% conditional power. That is a large tilt. The calculation does not establish sensitivity to a small effect.

The observed order adds no detectable excess of singletons over other writable orders. Preserving group shapes is enough to reproduce the high **total** relative to the simulated writers. This leaves room for strong dependence of a particular state on a particular neighbor. The lower tail of 0.0276 for distant singletons with both ends fixed is an exploratory secondary result among several comparisons, in the opposite direction from the primary question.

## I502. Which sites retain their constraints?

This follow-up was chosen after I500 and I501. Transport the character immediately after each original cut with its own group occurrence, keeping the offset inside the group. Identical copies are tracked separately. A character moved to the very beginning no longer has an internal cut. For retention use only changed, writable strings. For the context columns, take the indicated original neighboring groups on each side, clipping at the stretch limits.

| Original constraint | Total | Group alone | One neighbor each side | Two each side | Testable sites | Mean retention after shuffling all groups |
|---|---:|---:|---:|---:|---:|---:|
| Same singleton state | 185 | 21 | 124 | 169 | 182 | 23.96% |
| Same forced +11 difference | 531 | 429 | 498 | 524 | 521 | 88.08% |

The last column weights each testable site equally. Across all site and draw combinations, the corresponding ratios are 2,313/10,208 and 27,339/30,987. Among 164 testable states that require more than the group itself, mean retention is 15.61%. With the first and last groups fixed, mean retention across all testable sites is 29.32% for states and 89.23% for +11. See [site statistics](sites_run.txt).

**Chains.** The two thresholds come from the longest chains in [I499](../2026-12-14_anchors/README.md). Two original runs have at least seven consecutive fully visible forced edges, one has at least nine. The conditional all-group pools give expectations of 2.92 and 1.55 runs. Fixing both ends gives 1.94 and 0.88. These selected lengths are unexceptional by this comparison.

**The two patterns on f111r.17.** Only one of the 63 changed writable orders of the whole line has any chain of seven or more moves. To isolate the relevant text, keep the four adjacent groups `qokeey.chey.kal.chekeedy` in their original slots and permute the eight outside groups. All 40,320 orders remain writable. In all 40,320, the set of allowable equality patterns from I499 is exactly `ABCBDEFBEGH` and `ABCBDEFBABC`. The two endpoints are mandatory, all paths between them consume ten inputs, and the pattern includes the preceding input letter. See [the full enumeration](block_run.txt).

The [absolute-pointer check](isolated_run.txt) finds both patterns even on the contiguous 18 characters `keeycheykalchekeed`, with one sign beyond each cut. All 24 internal orders of the four groups can be written. Only their original order forces exactly those two patterns between any pair of mandatory internal cuts. This specificity check was selected after seeing the outer permutation result.

The 18 characters establish only the two patterns. I499's elimination of all 157 input candidates used additional flanking constraints. The 34-character interval in that test preserved all live edges in the larger region under study. Neither result identifies the plaintext or proves that the writer used this wheel.

## Files and reproduction

The run logs for the two writers contain the policy, panel number and run count. The following eight columns give internal positions, singleton states, forced +11 differences, exact step 11, distant singletons, singleton and +11 coincidences, all forced differences and mandatory cuts. The local log gives the run identifier, length band, admission flag, raw length and those eight columns first for the complete run and then for local windows. The local distance field is unused. The two shuffle logs store per-run histograms with multiplicities. The transport logs record the chain histogram and original site coordinates used by `sites.py`.

Run from the repository root in the project Python environment with GCC and libstdc++. The shuffle sequence depends on the standard library. The final comparison checks eleven logs.

```bash
cd data
D="$PWD/results/2026-12-14_forcing"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
for name in compare shuffle transport block; do g++ -std=c++17 -O3 -Wall -Wextra "$D/$name.cpp" -o "$W/$name"; done
python3 "$D/source_runs.py" > "$W/runs"
"$W/compare" local 0 0 < "$W/runs" > "$W/local.txt"
for mode in uniform weighted; do "$W/compare" "$mode" 0 40 < "$W/runs" > "$W/$mode.txt"; done
"$W/block" < "$W/runs" > "$W/block_run.txt"
python3 "$D/isolated.py" > "$W/isolated_run.txt"
for mode in all middle; do "$W/shuffle" "$mode" < "$W/runs" > "$W/$mode.txt"; done
for mode in all middle; do "$W/transport" "$mode" < "$W/runs" > "$W/track_$mode.txt"; done
python3 "$D/sites.py" "$W" > "$W/sites_run.txt"
python3 "$D/report_forcing.py" "$W" > "$W/report_forcing_run.txt"
for name in local uniform weighted all middle track_all track_middle; do cp "$W/$name.txt" "$W/${name}_run.txt"; done
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
```
