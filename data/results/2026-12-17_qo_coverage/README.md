# Why a common output alphabet has trouble with m and qo (I565)

```toml
date = "2026-12-17"
name = "qo_coverage"
family = "astra"
what = "Separate availability of written units from the shared turn, then require exactly the same 17 outputs in every state."
question = "Which qo intervals are impossible because of the grid, even if the table can be changed?"
measure = "Exact site and type coverage, with an explicit input and spoke path for each reachable interval."
null = "All joined spellings of the 22 permitted cuts before imposing movement. A common table accepts every order of its own units."
control = "Two homes, independent segmentation, full table replay, all 4624 home and start pairs, explicit deficient matching sets, IT agreement and two isolated cut changes."
script = "data/results/2026-12-17_qo_coverage/qo_paths.py"
verdict = "open"
result = "With a new table per spelling all 858 inventory-eligible types work. One universal 17-unit set uniquely reads 1613/2215 sites. The only two-unit collision is m versus qo. No choice of home or copies avoids it on all inputs."
facts = ["I565"]
commit = "84bd817b"
scripts = ["data/results/2026-12-17_qo_coverage/qo_check.py", "data/results/2026-12-17_qo_coverage/qo_paths.py", "data/results/2026-12-17_qo_coverage/qo_residues.py", "data/results/2026-12-17_qo_coverage/qo_sets.py"]
files = ["am.tsv", "check.txt", "expansions.tsv", "failures.tsv", "inventory_plan.md", "kchyqo.tsv", "maxima.tsv", "obstructions.tsv", "pairs_blocked.tsv", "paths.tsv", "paths.txt", "plan.md", "residue_plan.md", "residues.txt", "sets.txt", "static_keys.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

[The previous machines](../2026-12-17_q_repeat/README.md) use the
VM2 shared turn, one of four copies per input, the unit under the
indicator or one of the cuts qo, ke and te. The inner disc returns
to home. Every occurrence of qo leaves the outer disc at 53. Here
we change the table and keep those rules. All positions are one-based.

## Why the two contacts conflict

The pointer can take **m** alone only from inner 5. The only **qo**
begins at outer 53. At home 32, start the outer at 12 and turn to
inner 5. This reaches outer 53. Both outputs are available, but
choosing either requires the same input letter. The letter cannot
select both in a deterministic table.

| Outer before | Inner for m | Inner to reach qo | Same input position among 17 |
|---:|---:|---:|---:|
| 12 | 5 | 5 | 5 |
| 29 | 5 | 56 | 5 |
| 46 | 5 | 39 | 5 |
| 63 | 5 | 22 | 5 |

Changing the copy cannot help. At any start the 17 possible next
letters reach all 17 residues modulo 17, since moving to p adds
p minus home to the outer position. Four copies of a letter differ
by multiples of 17. One next letter must therefore reach one of the
four rows, whatever its copy. A different home shifts the rows
together. The check covers all 68 × 68 home and start combinations.

This rules out demanding **both outputs in every reachable state**
when arbitrary inputs are allowed. A state-dependent alphabet can
omit one at those positions. Among all 231 pairs of the 22 units,
this is the sole pair blocked by a shared single input. Larger
sets may still fail through a shortage of distinct neighbours.

## How much text can be written?

Take the same intervals as I564, after one qo through the next on
a continuous clean run, ignoring clear spaces. The six design strings
are included. A separate exact search from 53 for each spelling
requires one consistent choice on every return to a state and a
full matching of 17 inputs in every row. At most 37 extensions
were attempted per spelling against a cap of 5,000. The separate
witnesses need not be compatible with one another.

| Sample | All sites | Inventory alone | Separate tables | One fixed alphabet, unique |
|---|---:|---:|---:|---:|
| ZL | 2,215 | 1,615 | 1,615 | 1,613 |
| ZL, excluding six design spellings | 1,842 | 1,242 | 1,242 | 1,240 |
| Agreement with IT | 1,660 | 1,235 | 1,235 | 1,234 |

At homes 19 and 32 every one of the 858 inventory-eligible ZL
spellings has a physical path. For example, the old home-32 table
could not read `kchyqo`. The new common table can.

| Outer before | Example input | Spoke | Write | Outer after |
|---:|---|---:|---|---:|
| 53 | r | 14 | k | 35 |
| 35 | h | 8 | ch | 11 |
| 11 | t | 16 | y | 63 |
| 63 | e | 22 | qo | 53 |

The input order is arbitrary. No linguistic reading follows.

## One fixed table

Of 20,349 subsets of 17 units containing qo, 1,456 spell all six
design intervals uniquely before testing movement. None do so with
k, ke, t, te and e all present. Any sequence of units from a common
alphabet is writable, so `ke` and `k | e` remain indistinguishable
even when the rest of the interval is available.

The best working set 9811 uses **a aiin am ch d e f k l o qo r s
sh t x y**. Its code admits unique decoding of concatenated units.
It reads 856 spellings from every starting position. The two
inventory-eligible exceptions are `keomqo` and `talomqo`, once
each. All six sets that beat it on any reported objective contain
m and qo. In `obstructions.tsv`, each has a specific row where
more input letters than distinct available outputs must be matched.
The m and qo argument also covers restricting the starting states.

A full common alphabet cannot by itself explain why particular
transitions dominate. All 1,000 random sequences of 100 of these
units also decode. The bound was optimized on these data and the
machine reads one e per turn. Its high coverage supplies no evidence
for the special cuts ke and te or for a plaintext language.

## Which changes would matter?

* Taking m alone from am would add outer 19 and 51. Five of the
  six better-scoring sets then work everywhere. Set 9839 still fails
  at eight positions.
* Independently, taking p one unit to the left within an inscription
  adds outer 38 and 42. Among 54,264 sets requiring p and qo, the
  best working set gives 1,704 unique ZL sites. Both changes were
  invented for this diagnostic.
* Of the 600 ZL sites outside the original pool, 181 become writable
  with arbitrary positive i counts in a…n, 24 in a…r, 92 with p
  and 161 with bench units when added individually. Together these
  changes admit 521, including sites requiring multiple changes.
  On IT agreement the corresponding combined count is 384 of 425.
  Allowing free i and n as well raises the totals to 569 and 413.
  This ignores physical allocation. `failures.tsv` lists all minimal
  combinations per spelling. The alternatives do not establish how
  the scribe chose a length, bench or initial.

## Reproduction

1. Use the project environment and include the scripts directory
   on the Python path. Give the same scratch directory to all four
   scripts via `--out`. Run `qo_paths.py` for the separate tables.
2. Run `qo_sets.py` for the common alphabet. A bit per candidate
   records reachability and a second records multiple segmentations.
   Match sets in decreasing score order until finding a full table.
3. Run `qo_check.py` for literal segmentation, all 58,208 successful
   spelling and start replays, higher-scoring obstructions and missing
   spellings. Run `qo_residues.py` for the pair proof and cut changes.
   The plans explain the order of the follow-up tests.
