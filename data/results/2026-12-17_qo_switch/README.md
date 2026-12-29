# Should some letters ignore the qo override? (I568)

```toml
date = "2026-12-17"
name = "qo_switch"
family = "astra"
what = "Allow each of 17 inner contacts to ignore the outer qo rule and solve all switch settings exactly."
question = "Does suppressing the override fix the home-19 qokeedy failure on other manuscript spellings too?"
measure = "Held sites after selecting key, home and switch settings on the remaining folios. Compare the change with the all-on rule."
null = "999 common permutations of input residues with the entire key, home and switch selection repeated."
control = "Full independent mask scans, unmodified I567 baseline, VM2 replay, unseen types, exclusion of six selected spellings and separate one-sided rules."
script = "data/results/2026-12-17_qo_switch/qo_masks.py"
verdict = "open"
result = "At home 19 the selected exceptions rescue qokeedy but leave 165/379 other held sites, exactly the baseline count. With all odd homes available the held score moves from 256 to 252 of 448."
facts = ["I568"]
commit = "d15d0e77"
scripts = ["data/results/2026-12-17_qo_switch/qo_masks.py", "data/results/2026-12-17_qo_switch/qo_validate.py"]
files = ["masks.txt", "plan.md", "qo_masks.c", "replayed.tsv", "sides.tsv", "switch_summary.tsv", "switches.tsv", "validate.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

With the [inner key](../2026-12-17_inner_key/README.md), every
input has a primary spoke and an ordinary output. In the original
rule, outer 19 or 53 overrides that output with qo and finishes
at 53. Here each letter has one switch. When off, ignore both
contacts and keep the ordinary unit and the actual outer position.
The key is still deterministic. An observed qo still ends at 53.

At inner home 19 the last y in qokeedy is normally lost to the
override. Switching off y restores the six design spellings.
This change can lose a different interval if the same input was
needed to write its final qo.

## Testing the repair

Keep the six I567 joined single-unit keys. The six other joined keys
lack e. Fit on 1,767 ZL sites and hold out the same 448 on folios
numbered 0 modulo 5. For each of 999 rearrangements repeat the full
selection with the same permutation shared by every key. Ties prefer
fewer switches off, then alphabetical key order, smaller home and
smaller integer mask. These are exploratory checks on one corpus.

| Home search | Ordinary signs with override disabled | Key | Training | Held | Other held | Held spellings absent from training |
|---|---|---:|---:|---:|---:|---:|
| 19 | None | 55 | 916 | 209 | 165 | 74 |
| 19 | y | 55 | 1,054 | 231 | 162 | 79 |
| 19 | y and l | 34 | 1,059 | 234 | 165 | 87 |
| All odd | None | 52 at 7 | 1,099 | 256 | 187 | 85 |
| All odd | e | 52 at 7 | 1,100 | 252 | 183 | 87 |

The last three columns count sites out of 448, 379 and 246 respectively.
Other held sites exclude all six design spellings. In each search,
allowing two exceptions already attains the full training maximum.
The 25-site rise at home 19 is equalled or exceeded by 338 of 999
control changes. The primary all-home comparison loses four held
sites. Of the 999 controls, 856 have a change at least that large and
304 attain at least 252 held sites. The exception fixes one visible
failure without providing convincing evidence for the rule.

The separate one-sided tests use either only direct 53 or only the
half turn from outer 19. At fixed inner home 19 their training
winners read 128 and 155 held sites. With odd homes free they read
140 and 166. No letter switches or permutation selection are added
to these descriptive comparisons.

## Search and checks

The letters of a parseable ordinary prefix determine the cumulative
displacement modulo 17. On every return to zero the current letter
must have its override disabled, or qo would have appeared there.
Collect these letters in F. The closing qo prescribes one letter x
that must be enabled. For a disabled set S this site works precisely
when F is a subset of S and x lies outside S.

For each site add its weight at F and subtract that weight at F
union {x}. Summing the array over subsets of S now gives the exact
score for S. An impossible site with x in F cancels immediately.
The all-on check matches I567 on every draw. Direct enumeration
verifies six full mask searches. Replay of selected settings uses
the VM2 spoke tables, including the actual retained position on
an ignored half turn. The training search covers 6 × 17 × 131,072
settings for each assignment. The fixed home and smaller budgets
are subsets of this same search.

1. In the project environment with the scripts directory on the
   Python path, give all scripts the same scratch directory via
   `--out`. Run `qo_masks.py` with `--shard` from 0 to 9 one at
   a time. It compiles the small C counter with cc.
2. Run `qo_masks.py` once without a shard for `switches.tsv` and
   `switch_summary.tsv`. Each shard covers 100 assignments. Only
   the combined outputs are archived.
3. Run `qo_validate.py` for direct scans and `replayed.tsv` and
   `sides.tsv`. The output dash denotes an unreadable interval.
