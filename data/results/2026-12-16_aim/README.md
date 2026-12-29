# A fixed diameter from the opening sign fails to predict word three (I551)

```toml
date = "2026-12-16"
name = "aim"
family = "astra"
what = "Compare a physical half-turn and 34 written places, then test the fixed ray on other A21 signs."
question = "Can two quarter turns from the selected y account for the third-word o in I549?"
measure = "Measured angular spans, ring 4 unit matches at word three and compatible intermediate word starts."
null = "Uniform rotation of ring 4. In the text, 3999 shuffles of the other signs within page and base ending."
control = "Grid and arc checks, imposed 10% and 30% targets, IT, audit of all 34 pairs and all intermediate paths."
script = "data/results/2026-12-16_aim/diameter.py"
verdict = "no"
result = "The fixed ray fails on d, s and t. At most 13 of 45 lines admit the intermediate step. The y to o alignment was selected after looking."
facts = ["I551"]
scripts = ["data/results/2026-12-16_aim/diameter.py", "data/results/2026-12-16_aim/transfer.py", "data/results/2026-12-16_aim/middle.py", "data/results/2026-12-16_aim/excess.py", "data/results/2026-12-16_aim/figure.py", "data/results/2026-12-16_aim/check.py", "data/results/2026-12-16_aim/centres.py"]
commit = "645abb85"
files = ["plan.md", "middle_plan.md", "diameter.png", "diameters.tsv", "pairs.tsv", "rotations.tsv", "paths.tsv", "sites.tsv", "scores.tsv", "middle.tsv", "excess.tsv", "geometry.txt", "transfer.txt", "middle.txt", "check.txt", "centres.tsv", "centres.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**The prediction failed.** A fixed diameter gave only one correct
third-word initial in 177 matched lines starting with an attached
`d`, `s` or `t` (p = 0.337). On the selected `y` lines, two equal
quarter turns can cover at most 13 of 45 intermediate initials. Most
of the excess in I549 is on lines the path cannot explain.

**The alignment was selected after looking.** At the drawn relative
angle of rings 2 and 4, one of the four `y` centres points across the
wheel to an isolated `o`. This occurs at 7.89% of relative rotations
for that particular choice of signs, rings and move. Counting 34 places
instead lands in a gap. A working copy made by counting signs could
preserve the order and lose this angle. Turning the inner disc relative
to the row also changes the alignment.

On the [annotated scan](../../../images/teorie/f57v_kolo_sken_s_prepisem.jpg)
find the second ring from the outside. At about four o'clock, take the
`y` between `171` and `e`. Lay a ruler through it and the centre flower.
On the innermost of the four rings near ten o'clock, it crosses the
isolated `o` just before `v`. The angles below come from the measured
glyph table under the project's centre, clockwise from the top.

![Selected after looking. The diameter from y 32 hits o while the direction to y 66 passes through a gap](diameter.png)

**Two different instructions.** Add 180° to the middle of place 32 at
120.95°. The result is 300.95°. Even the whole projected span of `y`,
299.90° to 302.00°, falls within `o`, 298.85° to 302.35°. Count 34
places instead and the direction to place 66 is 290.95°, in a gap on
ring 4. The indicated precision describes the table. The choice of
centre, imperfect circles and a possible different working copy matter.

**Sensitivity to the centre.** I also used the [eight circle fits](centres.tsv)
from the project's scan analysis. For each centre, project from the
inner, middle and outer radii of the ring 2 ink band to the three
corresponding radius choices on ring 4. All nine centre rays from
`y` at 32 hit `o` in every fit. Both edges stay inside it at all nine
radius combinations in six fits. The direction to place 66 always
meets a gap. These checks hold the measured ink coordinates fixed.
The eight fits describe one wheel.

Across [all 34 pairs](pairs.tsv), the median absolute departure from
180° is 6.85°. Eight pairs differ by at least 10°. Places 1 and 35,
both `o`, are 186.95° apart clockwise. Counting the repeated row and
turning a disc through an angle are distinct operations on this drawing.

| y on ring 2 | Centre | Opposite direction | Ring 4 there | Ring 4 at copy 34 places away |
|---|---:|---:|---|---|
| 15 | 29.575° | 209.575° | t in otodal | t |
| 32 | 120.950° | 300.950° | isolated o | gap |
| 49 | 207.125° | 27.125° | gap | gap |
| 66 | 290.950° | 110.950° | gap | t |

One of the four diameters hits an isolated `o` in the drawing. Over
[uniform relative rotations](rotations.tsv), 7.89% put at least one of
these four centres on either isolated `o`. No rotation puts two centres
on isolated `o` marks simultaneously. Allow any `o` unit in an item and
the figures become 22.99% for at least one and 1.84% for at least two.
These fractions integrate the union of angles exactly. The sign, target
and ring were selected after looking, so these fractions cannot measure
evidence of intent. Even fixing the target to `o` leaves five A21
opening signs, three inscription rings and at least three simple moves
(+90°, −90°, 180°). Those choices overlap and were never a fixed search
family.

## Can this read the text?

I added the two equal quarter turns as a testable explanation of the
[third-word observation](../2026-12-16_signs/README.md). That observation
depends on matching and does not by itself specify a period. A sign
setting a disc need not prescribe the next moves or the emitted units.

**Other signs.** The [plan](plan.md) at `d51b08f0` fixed quarter two
and ring 4. Remove all `y` openings and use the other A21 signs literally
available there. The second quarter has `f` in place of `p`. The
[diameters](diameters.tsv) predict `d → e`, `s → s`, `t → x` at word
three. Of [516 ZL lines](sites.tsv), just two match, both after `s`.
No third word in that sample starts with `e` or `x`. These predictions
use the registered centre. In the later sensitivity check, `s` meets
a gap in three fits, and `d` reaches either `e` or `k` depending on
the radius in one fit. I did not refit the text test on those choices.

Within page and last CANON unit of the opening base, 53 groups allow
signs to move. The [test](scores.tsv) gives one hit in 177 lines against
one third expected, one-sided p = 0.337. IT gives three in 190 against
1.44, p = 0.114. Matching by hand, language and written base gives
two in 288 and four in 298. All four comparisons recovered a forced
10% channel in 32 of 32 trials, with at most one null hit in 32.
The synthetic channel can impose rare initials. Its power concerns
literal emission, with no calibration to an unknown plaintext process.

**The intervening word.** On the [45 selected lines](../2026-12-16_signs/examples.tsv)
a 90° move clockwise would give `o` inside `otodal` on ring 4.
Counterclockwise it would give `y`. The [check](middle_plan.md) at
`e8ae8dde` gives 11 and zero matching second words respectively. Allow
any aim within the measured `y`, keeping its error the same at both
steps. A further two lines fit via `t`. Even allowing each line its
own direction and a free choice of ring 1, 3 or 4 for the intermediate
unit, only 13 of 45 fit. In the wider set of 68 eligible ZL lines the
same allowance admits 22. See [paths](paths.tsv) and [lines](middle.tsv).

Could a minority of lines explain the excess? A [descriptive partition](excess.tsv)
retains the original I549 group totals when assigning `y` to bases.

| Middle unit reachable on any of the three rings | Observed | Expected | Excess |
|---|---:|---:|---:|
| Yes | 13 | 7.63 | 5.37 |
| No | 32 | 18.13 | 13.87 |

Most of the observed excess lies on lines outside the proposed path.
This limits the fixed ray as a direct source of initials. A plaintext
letter could move the pointer between words, or the ray might set a
disc without contributing an initial at all.

## Reproduce

From the repository root, set `PYTHONPATH=scripts` and run each
script in this directory with Python 3.13 and `--out aim-check`.
Use the same output directory throughout. The numerical scripts use
NumPy, the plot also needs Matplotlib.

1. `diameter.py` measures the centres and integrates rotations between
   endpoints. It checks a 0.001° grid, joint rotation, opposite rays and
   deliberately centred targets.
2. `transfer.py` reads ZL and IT through `box.sources`. It keeps
   non-paragraph L signs on lines with a third word. It shuffles signs
   3,999 times for the observed test and 399 times per artificial trial.
3. `middle.py` intersects measured arcs using `box.wheel`. `excess.py`
   uses the I549 site table. Keep that folder next to this one.
4. `figure.py` draws the chart. `check.py` writes all opposite pairs,
   verifies intermediate paths on a 0.01° grid and independently
   [counts matches and exact expected totals](check.txt).
5. `centres.py` requires the original f57v scan and uses the existing
   `f57v_glyph_angles.fitted_circle` routine. Fit zero in the table
   denotes the project centre. Other rows are labelled by circle radius.
