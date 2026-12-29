# I521. All four leading offsets tie without m in four-character windows (exploratory, post hoc after I519–I520)

```toml
date = 2026-12-15
name = "nomb"
family = "astra"
what = "Local path coverage when the first offset is free"
question = "Does 52 outrank the other 67 second offsets without any m in a window?"
measure = "Number of failed four-character windows and margin over the nearest rival"
null = "199 group shuffles within stretches and an I510 matched deal"
control = "Known input panels, direct propagation and post hoc enumeration of the shortlisted settings"
script = "data/results/2026-12-15_nomb/compare.py"
verdict = "partly"
result = "33, 37, 52 and 65 tie in all three main hands. Even the true setting ties in every simulated panel."
facts = ["I521"]
scripts = ["data/results/2026-12-15_nomb/all_four.py", "data/results/2026-12-15_nomb/audit.py", "data/results/2026-12-15_nomb/compare.py", "data/results/2026-12-15_nomb/matrix.py", "data/results/2026-12-15_nomb/windows.cpp"]
commit = "7b40920f"
files = ["all_four_run.txt", "audit_run.txt", "compare_run.txt", "counts.tsv", "exceptions.tsv", "matrix_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) fixed at 94b34dd6. The four leading settings were already seen in [I520](../2026-12-15_headfilter/README.md). [I504](../2026-12-14_intersection/README.md), I520 and this test use overlapping text. They cannot provide independent confirmations.

## Test

Keep the second offset b constant within a window. On moves following ring 3 let the first offset vary without restriction. On moves following ring 4 use the head at (d − b) modulo 68. Allow clipping at both ends. Keep the 136-state linkage within a window. Test every unmarked lowercase P window of four characters outside f57v, including joins, excluding any occurrence of m in those four characters. No i or bench substitutions. [Counts by offset](counts.tsv) and [full run](compare_run.txt).

| Hand | Retained | Excluded | Some b differ | No b reads | Best b |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 34,950 | 504 | 183 | 4,357 | 33, 37, 52, 65 |
| 2 | 44,438 | 298 | 408 | 3,526 | 33, 37, 52, 65 |
| 3 | 52,614 | 562 | 780 | 4,251 | 33, 37, 52, 65 |
| All including other hands | 137,055 | 1,435 | 1,424 | 12,522 | 33, 37, 52, 65 |

All four read every retained window that any b can read. The best rank of 52 is one with four tied. Its worst tied rank is four. The margin over the nearest rival is zero. Both the margin and rank tails equal 1 in every main hand, with no unique win for 52 in 199 shuffles. Restriction to 64,132 windows inside one group gives the same four winners. The deal ties 18 settings. In 50 simulated panels each at b = 52 and b = 33 the true b has zero misses but always ties three rivals. Unique recovery is 0 of 100. The criterion fails and this test cannot choose among the four.

## Why the tie is hard to break

[Matrix](matrix_run.txt) and [independent sample check](audit_run.txt). There are no measured [exceptions](exceptions.tsv) separating the four. The empty file with header records this explicitly. The direct calculation also checks 500 distinct sampled manuscript windows on each table. After seeing the tie, [an exhaustive check](extension.md) agreed on all 456,976 four-letter strings per shortlisted offset. Of the 2,136 theoretical strings distinguishing some pair within the shortlist, just **one** lacks m. It is xpec, accepted at 33 and 52 and rejected at 37 and 65. It does not occur in the retained text. [Exhaustive log](all_four_run.txt).

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_nomb"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 "$D/windows.cpp" -o "$W/windows"
python3 "$D/matrix.py" "$W" > "$W/matrix_run.txt"
python3 "$D/compare.py" "$W" > "$W/compare_run.txt"
python3 "$D/audit.py" "$W" > "$W/audit_run.txt"
python3 "$D/all_four.py" "$W" > "$W/all_four_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
