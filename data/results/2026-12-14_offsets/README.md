# Do the two f111r.17 patterns survive different offsets?

```toml
name = "offsets"
date = 2026-12-14
family = "astra"
what = "Vary the two offsets of the I489 reader and recheck the I499 equality patterns"
question = "Which settings can write the observation, and which require exactly the two patterns at the fixed cuts?"
measure = "Counts of admissible offsets, mandatory cuts and sets of one or two equality patterns in a grid of 4,624 settings."
null = "Swap the two interior groups chey and kal, preserving both endpoints, lengths and character inventory."
control = "Rebuild 31 offset pairs from absolute pointers and compare 124 classifications. Check that the longer reading can only restrict the shorter one."
script = "data/results/2026-12-14_offsets/check_offsets.py"
scripts = ["data/results/2026-12-14_offsets/check_offsets.py", "data/results/2026-12-14_offsets/data_offsets.py", "data/results/2026-12-14_offsets/offsets.cpp"]
commit = "8410f761"
verdict = "partly"
result = "The complete line admits 738 settings. Only (13,32) requires exactly the pair discovered there. Fourteen settings give some pair on the line and 31 do so on the swap."
facts = ["I503"]
files = ["check_offsets_run.txt", "scan.tsv", "swap.tsv"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** The two equality patterns found in [I499](../2026-12-14_anchors/README.md) depend on the offset pair at which they were discovered. Of 4,624 settings, 738 can write the complete f111r.17 run given free input. Exactly one of these, (13,32), forces that pair and no other patterns. The patterns were selected there, so this is a sensitivity result. It cannot identify the key.

## I503. Fixed cuts and free input

This is an exploratory follow-up to [I502](../2026-12-14_forcing/README.md). The [criteria](criteria.md) record the original comparison and the control added after the original scan. Keep the 68 positions on each ring, the I489 transfer at ring 4 slot 11, and all input choices. Vary only the two offsets specifying where the outer head reads after ring 3 or ring 4 was used. No plaintext or order of the seventeen input letters is assumed.

Use the 65-character unmarked run on f111r.17. Compare the raw string from cuts 32 to 50, `keeycheykalchekeed`, with the complete stretch. In each observation test the same boundaries after 33 and 49 characters of the original line. A move may extend past either outer edge. The control swaps `chey` with `kal` inside the four-group block while keeping both tested cuts at the same indices.

| Observation | Settings | Blocked | Crossed | Exact pair | One of the pair alone | Other |
|---|---:|---:|---:|---:|---:|---:|
| Original 18 | 4,624 | 2,548 | 1,954 | 1 | 0 | 121 |
| Original 65 | 4,624 | 3,886 | 563 | 1 | 0 | 174 |
| Swap 18 | 4,624 | 2,837 | 1,651 | 0 | 0 | 136 |
| Swap 65 | 4,624 | 3,908 | 550 | 0 | 0 | 166 |

Blocked means there is no continuous path. Crossed means at least one path writes through one of the tested boundaries inside a move, so the two cuts are not both mandatory. For mandatory cuts, enumerate the differences of all paths between them. Start at residue zero and add advances modulo 17, assigning a new label on the first visit to each residue. The exact pair is `ABCBDEFBEGH` and `ABCBDEFBABC`, with no third pattern. The last column covers all other nonempty pattern sets. Enumeration stops at the third distinct pattern, so we do not measure how often either pattern appears in larger sets.

| Observation | Writable | Both cuts mandatory | One pattern | Two patterns | At least three |
|---|---:|---:|---:|---:|---:|
| Original 18 | 2,076 | 122 | 13 | 12 | 97 |
| Original 65 | 738 | 175 | 18 | 14 | 143 |
| Swap 18 | 1,787 | 136 | 32 | 28 | 76 |
| Swap 65 | 716 | 166 | 25 | 31 | 110 |

Of the 738 settings admitted on the whole line, 655 also admit the swap. A further 61 admit only the swapped line. A tight pattern set alone is a poor criterion for choosing offsets. In particular, the I499 exclusions under (13,32) do not carry over to the other 737 writable settings. This comparison uses one selected line and one control.

## Verification and files

The [summary](check_offsets_run.txt) includes the overlap and a second implementation using absolute pointers. Its sample combines 24 pairs in SHA-256 order with (13,32), (52,52), the first example of each observed class for each comparison, and any exact pair or subset. All 124 classifications agree. The two tables [scan.tsv](scan.tsv) and [swap.tsv](swap.tsv) have four columns without a header. These give the two offsets and the short and long classifications. A cell contains `blocked`, `crossed`, `many` for three or more patterns, or a sorted list of one or two patterns.

Run from the repository root in the project environment with a C++17 compiler.

```bash
cd data
D="$PWD/results/2026-12-14_offsets"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 -Wall -Wextra "$D/offsets.cpp" -o "$W/scan"
python3 "$D/data_offsets.py" > "$W/original"
python3 "$D/data_offsets.py" swap > "$W/control"
"$W/scan" < "$W/original" > "$W/scan.tsv"
"$W/scan" < "$W/control" > "$W/swap.tsv"
python3 "$D/check_offsets.py" "$W" > "$W/check_offsets_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
