# I532 follow-up: distinguish the miss budget from the effective threshold

```toml
date = 2026-12-17
name = "centre_threshold"
family = ""
what = "Check two I532 miss budgets on the same pattern-matched Latin17 panels."
question = "Does omitting an impossible pattern relax the shared-key test?"
measure = "Panels admitting a common injective dictionary mapping at 7/9, 6/8 and 7/8."
null = "Change two sign identities in exactly three usable rows, preserving symbol totals."
control = "Paired one-key panels; identical eight usable rows across threshold choices."
script = "data/results/2026-12-17_centre_threshold/replay.py"
verdict = "undecided"
result = "11/394 two-key controls pass 7/9, 98/394 pass 6/8, and 11/394 pass 7/8. The real panel fails all three."
facts = []
scripts = ["data/results/2026-12-17_centre_threshold/replay.py"]
commit = "74592823"
files = ["replay.py"]
data_in_git = true
filled = "17 Dec 2026"
```

[I532](../2026-12-15_centrekey/README.md) allows two misses in each subset.
In the battery Latin17 dictionary no form has the pattern of `ar al ar ar`
(`aralarar`). That entry must be a miss for every one-to-one key. Requiring
seven hits in nine therefore means at least seven of the other eight. Dropping
the entry but retaining the two-miss allowance changes the requirement to six.
This concerns the *current* eight without `aralarar`, not the legacy eight
without `okear`.

## One fresh paired calibration

| Input | 7/9 | 6/8 | 7/8 |
|---|---:|---:|---:|
| f57v centre, current reading | no | no | no |
| One-key positive controls | 394 | 394 | 394 |
| Two-key controls, same 394 panels | 11 | 98 | 11 |

The difference of 87 passes comes from the threshold alone. The reader
does not recover the generating key merely by finding a dictionary fit:
**50 of 394** one-key positives also admit a second perfect mapping on the
14 observed signs. Unobserved letters do not count as alternatives.
The manuscript result is unchanged.

## How the controls are constructed

* Use the eight current usable [unit patterns](../2026-12-15_centrekey/centre_run.txt)
  and 29,638 distinct [Latin17](../../../scripts/box/plaintext/latin17.py)
  spellings from the battery. Sample one form uniformly per pattern. Keep
  panels with exactly 14 distinct folded letters and an admissible swap.
  Only equalities within each row are matched, not which signs rows share
  with one another in the manuscript.
* In the positive panel the letters themselves serve as arbitrary sign
  names. A common relabelling cannot alter whether an injective key exists.
  In the paired control exchange two letters in exactly three rows. Every
  changed row uses at least one of the two letters, and at least three
  unchanged rows also use one. Require equal total counts for the two
  letters in the changed rows, keeping the global histogram unchanged.
  The replay selects the first feasible swap after shuffling the letters
  and the affected rows; the population is not uniform over possible swaps.
* A single injective key cannot restore the original words in both a
  changed and an unchanged row that touch the swap. It would need either
  two values for one sign or two signs mapped to one value. Therefore at
  most five original rows can be recovered. A fit of six or more relies
  on at least one alternative dictionary word.
* Insert the same impossible-pattern row made from two of the 14 signs
  in both nine-entry panels. Run the [original search](../../../scripts/archive/f66r_column_latin.py)
  for all three thresholds. The replay stops if its 40,000-node cap is
  reached and checks threshold equivalence on each panel.

These are deliberately close alternatives, not a probability of a false
decipherment in general. This post hoc check applies only to the battery's
Latin17 combination. It does not test wheel positions or other languages.

## Reproduce

From the repository root in the project environment, with the existing
[inputs at 74592823](https://github.com/Bystroushaak/lets_crack_voynich/tree/74592823535801c10b6e663498fa714cfb8f569a):

```bash
python3 data/results/2026-12-17_centre_threshold/replay.py
```

Expected output of [replay.py](replay.py):

```text
real: no fit at 7/9 or 6/8
panels 394 seed 53217
one 7/9: 394 6/8: 394 7/8: 394
two 7/9: 11 6/8: 98 7/8: 11
multiple perfect mappings in one-key plants: 50
```

Contribution by ArcticWinter with AI coding assistance.