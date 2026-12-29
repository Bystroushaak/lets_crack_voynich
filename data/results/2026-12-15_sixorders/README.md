# 1234 ranks fifth of six in the manuscript and every G9 draw (I530)

```toml
date = 2026-12-15
name = "sixorders"
family = "astra"
what = "Apply the six quadrant cycles to I529 with paired unrestricted counts."
question = "Does the 1234 cycle win on held-out B and benefit from the written order of words?"
measure = "Rank by raw hits and change in the loss due to the quadrant rule, per eligible q window."
null = "39 within-segment permutations of each stream, paired across readers."
control = "Replay I529 totals, verify rotation symmetry and check all manuscript types in both directions."
script = "data/results/2026-12-15_sixorders/report530.py"
verdict = "no"
result = "1234 ranks fifth in all 34 panels. It loses 52 held-out sites against 22 for 1243. Its paired gain is 1.253 points. An exploratory split locates 1.065 points before q."
facts = ["I530"]
scripts = ["data/results/2026-12-15_sixorders/check.py", "data/results/2026-12-15_sixorders/explain.py", "data/results/2026-12-15_sixorders/fixed.py", "data/results/2026-12-15_sixorders/orders.cpp", "data/results/2026-12-15_sixorders/report530.py", "data/results/2026-12-15_sixorders/six.py"]
commit = "0b251669"
files = ["arms.tsv", "benches.tsv", "boundary.tsv", "check_run.txt", "counts.tsv", "explain_run.txt", "fixed.tsv", "fixed_run.txt", "fixed_summary.tsv", "manuscript.tsv", "positions.tsv", "report530_run.txt", "six_run.txt", "splits.tsv", "statistics.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**1234 ranks fifth of six by coverage in the manuscript and every G9 draw.** The same four cycles tie for first on both panels of all 17 texts. The [I529](../2026-12-15_g9control/README.md) result does not select 1234. A separate property survives the comparison. Of all six orders, 1234 benefits most from the manuscript's actual word order. The post hoc analysis below locates much of that benefit at a written boundary followed by q.

## The comparison

[Criteria](criteria.md) committed at `71e7a387` and clarified at `14a5211c` before scoring alternatives. This is exploratory after [I525](../2026-12-15_quadrants/README.md) and I529. We expected 1234 to lose on coverage because it lost on a different sample in I525. Retaining it required a unique win on coverage and a positive paired effect at the stated threshold. It failed the first condition.

The primary panel uses the 41 B pages whose words were held out of the G9 fit. Earlier experiments already used them. The 83-page all-B panel includes those 41 pages. Take every seven-character stretch starting at q in each joined segment of a line. Each order is shared across the sample. Each window has its own free starting state and first landing. Its final move can continue past the cut. At (15,52), the reader without a quadrant constraint covers 1,737/2,009 held out and 3,432/3,945 overall. Use all eligible windows in the denominator, even those it cannot read.

| Order | Rank | Held-out hits / 2,009 | Lost from 1,737 | All hits / 3,945 | Lost from 3,432 | Held-out G9 base % | Held-out G9 extra seam % |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1234 | 5 | 1,685 | 52 | 3,331 | 101 | 80.83 | 81.44 |
| 1243 | 1 | 1,715 | 22 | 3,390 | 42 | 84.32 | 84.68 |
| 1324 | 1 | 1,715 | 22 | 3,390 | 42 | 84.32 | 84.68 |
| 1342 | 1 | 1,715 | 22 | 3,390 | 42 | 84.32 | 84.68 |
| 1423 | 1 | 1,715 | 22 | 3,390 | 42 | 84.32 | 84.68 |
| 1432 | 6 | 1,434 | 303 | 2,831 | 601 | 69.67 | 69.84 |

G9 entries are medians of eight draws each. [Ranges by arm](arms.tsv) and [per-stream ranks and shuffle ranges](statistics.tsv) include both panels. There are zero 1234 wins. Four tied orders have one effective reading here. Adding 17 modulo 68 to every landing preserves every displacement and rotates the quadrant names. The first landing is free, so every path maps to a path under the rotated rule, and the inverse rotation maps it back. The four versions of 1243 agree on all 37,452 distinct windows, including shuffled samples.

On held-out B, switching from 1234 to 1243 admits 44 new sites and removes 14. For instance, all seven copies of `qolchee` go in and all six copies of `qoteeyq` go out. [Manuscript strings and counts](manuscript.tsv) give all six decisions. On all B, 87 enter and 28 leave.

## What word order contributes

Each shuffle keeps the words in the same segment, with no passage across a drawing or line break. A constraint can only lose hits. The paired score is the negative share lost to the constraint, (cycle hits − unrestricted hits) / eligible windows. Compute that score on each text and on each shuffle. A positive gain means the original ordering of words reduces the penalty for this cycle.

All gains below are observed minus the **mean** of the 39 shuffles in percentage points. The raw gain is the unrestricted gain plus the paired gain, apart from rounding. The unrestricted gain is −0.595 held out and −0.511 on all B. The held-out 1234 raw gain over the **median** is 0.624 as in I529.

| Order | Held-out raw | Held-out paired | Paired p | All raw | All paired | Paired p |
|---|---:|---:|---:|---:|---:|---:|
| 1234 | +0.658 | +1.253 | 0.025 | +0.888 | +1.399 | 0.025 |
| 1243 and its three rotations | −0.695 | −0.100 | 0.825 | −0.553 | −0.042 | 0.675 |
| 1432 | −0.962 | −0.366 | 0.875 | −0.734 | −0.222 | 0.825 |

Only 1234 benefits on both manuscript panels. Among unrestricted hits alone its gains are 1.419 and 1.581 points respectively. One-sided descriptive p uses (1 + number of shuffles matching or exceeding the original score) / 40. There is no multiple-testing adjustment. On held-out B, the 1234 paired gains in G9 have medians 0.516 [0.248, 0.847] for base and 0.543 [−0.156, 1.043] with the extra seam. Four and three draws respectively pass the paired threshold. The manuscript exceeds the 16 observed gains. These draws share a fitted model and do not establish population bounds.

## Exploratory follow-up after scoring

For each loss under 1234, record the first written boundary after the starting q inside the window. Group by the first raw EVA character after that boundary, keeping a separate group for no boundary. Sum each group's losses divided by all eligible windows in each shuffle, then compare the mean with the original. The contributions sum to the paired gain. A boundary before q accounts for **1.065 of 1.253 points** held out and 1.045 of 1.399 overall. The held-out manuscript has eight such losses against a shuffle mean of 28.79. [Contributions by character](boundary.tsv) and [individual splits](splits.tsv) include negative contributions too. The bar in a split marks the first boundary, so further boundaries may be hidden.

One prominent shuffled split is `qokam|qo`. In the [held-out text](positions.tsv), 11 of 12 instances of qokam end a line. Moving them into the middle creates new neighbours. We therefore repeated 39 permutations retaining the first and last word of **each segment**, using the same random keys for the interior positions.

| Held-out sample with fixed ends | Manuscript | Shuffle mean |
|---|---:|---:|
| First crossed boundary leads to q | 209 | 260.28 |
| Of those, readable without a quadrant constraint | 191 | 216.74 |
| Of those, lost to 1234 | 8 | 26.64 |
| Lost as a percentage of the readable subset | 4.19% | 12.27% |

The last row averages each shuffle's own ratio. Fewer opportunities alone cannot explain this difference. The drop is 8.08 points in the manuscript, with G9 medians 1.65 and 2.54 and maxima 3.78 and 5.83. On all B the corresponding manuscript drop is 7.19 points. Across **all** windows with ends fixed, the manuscript paired gain falls to 0.734 points held out and 0.880 overall. See [fixed-end counts](fixed.tsv) and [ratios](fixed_summary.tsv).

We selected the boundary and the extra control after looking at the results. Ordinary word transitions, transcription choices and the reader's sensitivity to particular endings remain possible explanations. The q at the start of the window may be inside a written word. A space marks a transcription choice. This comparison cannot determine where a historical operator would restart, or whether the underlying text was encrypted.

## Checks and files

The archived [I529 inputs](../2026-12-15_g9control/eva.tsv) contain clean ZL3b B paragraph words and streams from [JF10R's G9](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) under the [MIT notice](../2026-12-15_g9control/LICENSE-JF10R.txt). No new fit. The solver includes I529's C++ reader and changes only the allowed quadrant transitions. [All 1,360 rows](counts.tsv) match I529 on window totals, unrestricted hits and 1234 hits. A separate [forward traversal](check_run.txt) agreed with the backward solver on all 977 observed manuscript types in all six orders. [Bench inventories](benches.tsv) agree on all 34 original panels, including 510 held-out and 958 total manuscript words with a bench sign. The solver still inherits the limitations of I525.

Use the I529 environment with NumPy and a C++17 compiler supporting unsigned 128-bit integers.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-15_sixorders"
G="$PWD/results/2026-12-15_g9control"
W=$(mktemp -d)
export PYTHONPATH="$G:$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 "$G/archive529.py" "$W" "$G"
(
    Z="$PWD/results/2026-12-13_astra"
    export PYTHONPATH="$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
    python3 "$G/prepare.py" "$W" | cmp - "$G/prepare_run.txt"
)
g++ -std=c++17 -O3 -Wall -Wextra -fPIC -shared "$D/orders.cpp" -o "$W/orders.so"
for name in six check report530 explain fixed; do python3 "$D/$name.py" "$W" > "$W/${name}_run.txt"; done
for file in "$D"/*.tsv "$D"/*_run.txt; do cmp "$file" "$W/${file##*/}"; done
```
