# Does an extra i instruct the next turn? (I559)

```toml
date = "2026-12-17"
name = "after_i"
family = "astra"
what = "Hide the i count before reading and use it to change the outer position retained between words."
question = "Do distinct commands after ain and aiin admit more pairs than a shared command on matched pages and spellings?"
measure = "Maximum extra pair coverage across four readers, with an out-of-fold comparison."
null = "1999 deals within page and masked word. Repeat holding the first following unit fixed. Also shift before the target."
control = "VM2 plant, favourable assignment within the same strata and 1096 checks by direct forward propagation."
script = "data/results/2026-12-17_after_i/seam.py"
verdict = "no"
result = "Separate commands gain at most nine of 4503 pairs. The matched maximum reaches nine or more in 550 of 1999 deals."
facts = ["I559"]
commit = "36e34e86"
scripts = ["data/results/2026-12-17_after_i/seam.py", "data/results/2026-12-17_after_i/compare.py"]
files = ["plan.md", "after.tsv", "before.tsv", "checks.txt", "compare.txt", "controls.tsv", "folds.tsv", "plant.txt", "summary.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**An extra turn chosen by i length adds little in this reader.**
For example, read `dain` and `daiin` from the same contacts. After
`dain` the operator might advance the outer disc a quarter turn.
After `daiin` the operator might leave it alone. We tried all 36
assignments of six motions to the two spellings. The strongest gain
also occurs in 550 of 1,999 matched deals (plus-one p = 0.2755).

## What was held fixed?

Use the permissive [I555](../2026-12-16_return/README.md) reader and
[I558 VM2 transitions](../2026-12-17_unwritten/README.md). Mask every
a followed by one or more i and n as aiin in both words. At the boundary
after the target, add 0, +1, −1, +17, −17 or 34 places to the retained
outer position. The inner disc returns home. This is equivalent to
adding the shift before reading the next stroke in the VM. Consider
all hidden input letters and copies. A pair starts anywhere. Only
the length label of the target controls the shift. I240 tested
displacements and rings under a different anchor. I508 studied
predictions from the movement that emits the target.

Use clean adjacent ZL paragraph words with a plain space on a common
line, excluding f57v and f66r. The first ends in ain or aiin. Short
forms account for 1,401 of 4,503 targets. With several strokes, require
stroke boundaries at UNIT cuts of the masked words. Allow the same
piece choices as I558 and up to one omitted internal o per stroke.

| Inner home | Strokes per word | Any command | Best shared | Extra with two | Held two | Held shared |
|---|---|---:|---:|---:|---:|---:|
| 19 | One | 1,618 | 1,277 | 0 | 1,277 | 1,277 |
| 19 | One or more | 2,833 | 2,661 | 0 | 2,642 | 2,648 |
| 32 | One | 1,564 | 1,234 | 1 | 1,230 | 1,234 |
| 32 | One or more | 2,806 | 2,586 | 9 | 2,595 | 2,586 |

The last two columns fit the rules on four numerical folio folds
and score the fifth. At 32 the last row favours a half turn after
the short spelling and +1 after the long. These small differences
cannot identify an operator's rule.

## Sensitivity

Only 1,924 labels can change within page side and masked target word.
The main comparison refits the maximum over all readers and command
pairs in every deal. Holding the next initial unit as well leaves
899 movable labels and gives p = 0.182. Inserting the command *before*
the target, using its preceding word, gives ten extra pairs among
3,955 with p = 0.6005. This control uses a different set of sites.

A favourable allocation of the same short forms to the sites best
suited to a quarter turn at 19 gains 24 (p = 0.0005). In a deliberately
simple synthetic plant with the same anchor every time, the intended
short and long commands recover 2,000 pairs against 1,917 for one
command. Neither check establishes sensitivity to subtle effects.

## Reproduction and tables

Use the repository Python environment with scripts on the import path
and this directory as the working directory.

1. Run `seam.py` without arguments for [the plant](plant.txt).
2. Run `seam.py` with `--out .` to recreate [after](after.tsv) and
   [before](before.tsv). Each integer mask records admitted motions
   in the order above, with 0 places at the least significant bit.
   [Checks](checks.txt) compare sampled masks against explicit sets.
3. Run `compare.py` for the [summary](summary.tsv), [fold choices](folds.tsv),
   [controls](controls.tsv) and [console report](compare.txt).
   See the [plan](plan.md) for tie breaking and the calibration design.

The alternative [two-spoke model](../2026-12-17_twospokes/README.md)
uses i length to distinguish two contacts during reading.
