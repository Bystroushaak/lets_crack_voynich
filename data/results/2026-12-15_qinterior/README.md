# No extra advantage detected for interiors at fixed written boundaries (I531)

```toml
date = 2026-12-15
name = "qinterior"
family = "astra"
what = "Permute page words with identical length, raw edges, q offsets and segment edge flags."
question = "Does the I530 before-q subset retain an advantage with every written edge pair fixed?"
measure = "1234 losses per unrestricted hit on held-out B, low side."
null = "999 within-page permutations for each I529 stream."
control = "Enumerate possible decisions and compare a separate deliberately selected low-loss arrangement after scoring."
script = "data/results/2026-12-15_qinterior/interior.py"
verdict = "undecided"
result = "Held-out 8/191 (4.19%) against 4.61% shuffled, p = 0.322. Only 56 of 209 sites can switch loss status. Sensitivity to modest effects remains unresolved."
facts = ["I531"]
scripts = ["data/results/2026-12-15_qinterior/interior.py", "data/results/2026-12-15_qinterior/positive.py"]
commit = "a88c6fb6"
files = ["draws.tsv", "interior_run.txt", "positive_run.txt", "scores.tsv", "selected.tsv", "sites.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**With the written edges of words fixed, the test detects no additional advantage for the manuscript's arrangement of interiors.** On the 41 pages held out of the G9 fit, 1234 loses 8 of 191 readable windows (4.19%). The constrained shuffle mean is 4.61% (p = 0.322). Equal raw EVA edges can have different wheel units. The sensitivity to modest effects remains unresolved.

## What changed since I530

[The I530 follow-up](../2026-12-15_sixorders/README.md) found a 12.27% mean loss after shuffling the interior words of each line segment, holding the first and last words in place. That shuffle changes which endings meet which beginnings. Here we retain **every pair of raw characters across spaces**, along with the start of every q window and the location of every space. We allow exchanges across lines of the same page. These controls differ in several ways, so subtracting their means cannot isolate an effect of spelling alone.

Take seven raw characters beginning at each q with enough remaining text in the same segment. Keep windows whose first crossed space leads to a q. The initial q may occur inside a word. Read them with the unrestricted and 1234 readers of I529 at (15,52), free start and final clip. A loss is a window the unrestricted reader accepts and 1234 rejects.

[Criteria](criteria.md) fixed at `ed0f5569` after the subset had been selected on these data and the original loss rates were known. The fixed slots on a page have the same raw length, first and last character, offsets of all q characters, and flags for first and last word of the segment. Permute the available word tokens without replacement in each class. Identical spellings keep their multiplicities. Only pools contributing to the selected windows need to be permuted. NumPy default_rng uses 531000 plus the I529 stream index. The same 999 draws supply both overlapping panels. The low-side rank is (1 + number of shuffle rates at or below observed) / 1000, with ties included. The prespecified threshold is 0.05.

## Results

| Panel | Eligible | Readable | Lost | Rate | Mean of shuffles [range] | Gain in points | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Held-out B | 209 | 191 | 8 | 4.19% | 4.61% [0.53, 8.51] | 0.425 | 0.322 |
| All B | 414 | 381 | 26 | 6.82% | 6.94% [4.26, 10.67] | 0.119 | 0.442 |

Of the 999 held-out shuffles, 321 reach the observed rate or lower, including 18 ties. With all eligible windows as denominator the held-out rates are 3.83% observed and 4.18% shuffled (p = 0.464). The corresponding all-B comparison is 6.28% against 6.36% (p = 0.532). The manuscript fails the threshold in both panels. [Per-stream results](scores.tsv) give both denominators. In [draws.tsv](draws.tsv) replicate zero is the observed arrangement.

| Panel | G9 arm | Passes | Median gain [minimum, maximum] in points |
|---|---|---:|---:|
| Held-out B | Base | 1/8 | −0.405 [−3.480, 2.528] |
| Held-out B | Extra seam | 2/8 | 0.141 [−1.033, 2.415] |
| All B | Base | 0/8 | −0.238 [−1.633, 1.508] |
| All B | Extra seam | 2/8 | 0.601 [−1.588, 2.249] |

The same [I529 archive](../2026-12-15_g9control/eva.tsv) supplies the manuscript and all 16 streams from [JF10R's G9](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) under its [MIT notice](../2026-12-15_g9control/LICENSE-JF10R.txt). All 34 original panels match I530 exactly.

## How many windows can change?

For each opportunity enumerate every possible spelling, respecting distinct token identities when two positions draw from the same pool. These are individual possibilities. Two overlapping windows may require conflicting assignments. In the [site table](sites.tsv), category 0 means unreadable, 1 means a loss and 2 means accepted by 1234. The categories string lists all attainable outcomes. Line and word numbers start at one in the filtered layout. The offset within the word starts at zero.

| Panel | Spelling can change | Category can change | Loss status can change |
|---|---:|---:|---:|
| Held-out B | 185/209 | 84/209 | 56/209 |
| All B | 352/414 | 148/414 | 102/414 |

All eight observed held-out losses can individually switch to acceptance. Ten all-B losses are unavoidable, all outside the held-out panel. Seven have only one spelling and three have two spellings with the same outcome. No minimum number of changeable sites was fixed in advance. We therefore leave the question of sensitivity to modest effects open.

## Post hoc positive control

After seeing the result, we deliberately minimized losses. On each page keep the best of the original arrangement and 128 legal shuffles, breaking ties in favour of more unrestricted hits. Python Random uses 531051 for selection and 531052 for 999 fresh shuffles of the selected arrangement. The [selected pages](selected.tsv) together reach zero losses in 194 readable held-out windows and the lower bound of ten losses in 389 readable windows overall. Fresh shuffles average 4.59% and 6.96% respectively. Both deliberately selected extremes score p = 0.001. This is a check that a strong arrangement can be detected. Selection makes these artificial extremes unsuitable as evidence for a historical mechanism.

Use the I529 Python environment and a C++17 compiler supporting unsigned 128-bit integers.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-15_qinterior"
S="$PWD/results/2026-12-15_sixorders"
G="$PWD/results/2026-12-15_g9control"
W=$(mktemp -d)
export PYTHONPATH="$S:$G:$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 "$G/archive529.py" "$W" "$G"
(
    Z="$PWD/results/2026-12-13_astra"
    export PYTHONPATH="$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
    python3 "$G/prepare.py" "$W" | cmp - "$G/prepare_run.txt"
)
g++ -std=c++17 -O3 -Wall -Wextra -fPIC -shared "$S/orders.cpp" -o "$W/orders.so"
python3 "$D/interior.py" "$W" "$S" > "$W/interior_run.txt"
python3 "$D/positive.py" "$W" > "$W/positive_run.txt"
for file in "$D"/*.tsv "$D"/*_run.txt; do cmp "$file" "$W/${file##*/}"; done
```
