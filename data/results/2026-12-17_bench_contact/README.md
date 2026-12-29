# A gallows just before ch on f57v (I575)

```toml
date = "2026-12-17"
name = "bench_contact"
family = "astra"
what = "Allow the immediately preceding gallows when the outer pointer lies on ch."
question = "Can k, t, p, f, ch and q each bring every reader to a fixed place in a single key?"
measure = "Number of joint destination assignments admitting all 17 inputs at all 68 starts."
null = "Reassign the two added contacts among ch positions and rotate them together through 68 offsets."
control = "Direct contacts, exclusion of the marked second bench, VM2, two independent matching algorithms and every start for each two-step reading."
script = "data/results/2026-12-17_bench_contact/contact.py"
verdict = "open"
result = "Two assignments work. All six placements beside ch tie. 48/68 joint rotations tie or beat. Omitting the marked second ch still allows all four gallows and q to reset."
facts = ["I575"]
commit = "7fd18f32"
scripts = ["data/results/2026-12-17_bench_contact/contact.py"]
files = ["key_1.tsv", "key_2.tsv", "layouts.tsv", "plan.md", "report.txt", "two_steps.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

The [I574 example](../2026-12-17_sync/README.md) includes k and p.
Another I574 table allows k, t and p to reset together. Its obstacle
is f. With direct contacts at most two starts can reach any one
place on f. Here is a different way to read the outer inscriptions
in the project's spoke transcription.

| Spoke | Outer inscription with the pointer in brackets | Extra choice |
|---|---|---|
| 11 | soe**f**[ch]ees | f |
| 38 | **p**[ch]chy | p |
| 39 | pch[ch]y | none |

Keep the 17 units of I574 left_p. Replace its special p rule by
one rule for all four gallows. If the pointer rests on an outer ch,
also allow a gallows immediately to its left in that inscription.
This drops the earlier p at 42 in opaiin. The extra choice concerns
a reading of the drawn wheel. It does not explain the pen strokes
of ckh, cth, cph or cfh.

## Two placements in the actual layout

Require a distinct destination for each of the six units, independent
of the start. For every start there must still be a one-to-one
assignment between all 17 inputs and the 17 written units. The outer
disc keeps its position and the inner disc returns home. Exactly two
sets of targets pass. Many choices for the remaining letters may
complete either set.

| Example at home 19 | k | t | p | f | ch | q |
|---|---:|---:|---:|---:|---:|---:|
| [First key](key_1.tsv) | 18 | 37 | 38 | 11 | 39 | 53 |
| [Second key](key_2.tsv) | 35 | 37 | 38 | 11 | 39 | 53 |

The two extra signs use positions 11 and 38. Assigning ch to
either of those positions as well would require the same input to
write two different units. Only 39 remains. The wheel transcription
flags this second ch as beaked. Removing it from the outer contacts
leaves zero solutions for all six resets. Allow ch to behave like
an ordinary unit and both sets of gallows and q targets work again.

[Controls](layouts.tsv) show how easy this is. Every ordered pair
of distinct ch sites for f and p gives exactly two solutions.
Rotating the two added contacts together while leaving the underlying
wheel fixed gives at least two solutions at 48 of 68 offsets. Both
counts include the actual placement. The direct reader cannot write
p at all. These tests establish feasibility. The particular positions
of p and f receive little support from this criterion.

## What a two-step bench would predict

Suppose cXh stands for two separate moves, ch followed by X, or X
followed by ch. The first move fixes the state. The second input
then depends only on the two targets and the inner home. For
example, at home 19, ch lands at 39 and t must land at 37. The
writer aims two places back from home, at spoke 17. In the example
alphabet this is u. The alternative order gives d.

| Written | ch first, home 19 | ch last, home 19 | ch first, home 32 | ch last, home 32 |
|---|---|---|---|---|
| ckh | s | f | m | b |
| cth | u | d | o | u |
| cph | a | c | r | t |
| cfh | h | o | d | i |

Both assignments agree because the two k targets differ by 17.
[All two-step checks](two_steps.tsv) use the demonstration alphabet.
Relabelling the alphabet changes the letters. The testable constraint
is that every occurrence of a given form has the same second input
under a fixed order, home and key. The first input can be any of the
17 letters as the start varies. These are conditional predictions.
We have no independent plaintext for these forms.

## Reproduction

The [plan](plan.md) describes the initial pilot and subsequent checks.
Run [contact.py](contact.py) with the repository scripts directory
on the Python path and pass an existing scratch directory with
`--out`. Compare standard output to [report.txt](report.txt) and
the four TSV files to the copies here. The script enumerates all
targets reachable from every start. A fixed outer destination visits
every inner spoke as the start varies. When there is no outer contact,
the unit must therefore be present at every inner spoke to qualify.
Each tuple is checked by matching with forced inputs and separately
by SciPy matching on the full VM2 transition table. Removing the
beaked contact affects only ring 1. The checks include all 68 starts
for each proposed expansion in both example keys and at both homes.
