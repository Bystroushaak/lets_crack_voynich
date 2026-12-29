# Copy a few signs at every v pointer on f57v (I581)

```toml
date = "2026-12-17"
name = "all_pointers"
family = "astra"
what = "Rotate four pink or all seven marked directions against the outer inscription and copy short pieces at every arm."
question = "Can simultaneous copies at the drawn v marks account for continuous prose?"
measure = "Fraction of q contexts admitting a complete block and maximum disjoint coverage of signs on written lines."
null = "Exact quarter turns and independent perturbations of three arms around a quartered cross."
control = "Angle rings, literal and nearest contacts, ZL and IT, planted blocks, independent matchers, q removed, silent gaps and one substitution per block."
script = "data/results/2026-12-17_all_pointers/pointer.py"
verdict = "open"
result = "Four mandatory arms cover at most 40.8% with one to three signs around each contact. Silencing gaps raises this to 90.4% with two or more active arms, beaten or tied by 30 of 39 perturbations on a sample. A fitted longer window on one arm gives dy qol and dy qoky."
facts = ["I581"]
commit = "a35bcbc2"
scripts = ["data/results/2026-12-17_all_pointers/check.py", "data/results/2026-12-17_all_pointers/example.py", "data/results/2026-12-17_all_pointers/packing.py", "data/results/2026-12-17_all_pointers/pointer.py", "data/results/2026-12-17_all_pointers/sensitivity.py", "data/results/2026-12-17_all_pointers/width.py"]
files = ["angles.tsv", "baseline.tsv", "check.txt", "example.txt", "examples.tsv", "packing.tsv", "packing.txt", "packing_plan.md", "plan.md", "pointer.txt", "rates.tsv", "relax.tsv", "sensitivity.tsv", "sensitivity.txt", "sites.tsv", "trials.tsv", "width.tsv", "width.txt"]
data_in_git = true
filled = "17 Dec 2026"
```

RemoteFox asked what happens if one setting supplies a short copy
at **every** pointer. There is a nice example on f75r. Compulsory
copies from the same outer inscription fail on most of the text,
even with a free choice of the next setting.

## Try it on the drawing

[Open the annotated wheel](../../../images/teorie/f57v_v_sipky.jpg).
Number the pink pointers clockwise starting at the upper left.
They stand on ring 2 and point through soeos, ofol, pchchy and okal.
The measured contacts in the drawn setting are s, o, ch and k.

1. Keep the outside inscription in place. Move the four pointers
   together clockwise by about 253 degrees. Start reading at pointer
   3 and go clockwise through 4, 1 and 2.
2. Take the sign under each pointer. At pointer 1 alone also take
   the following signs whose centres are within 2.2 degrees clockwise.
3. Nudge the pointers together. The second pointer changes from l to y
   as the first window reaches the middle of k.

| Turn on the 0.1° grid | 3 in rkedam | 4 in dshdy | 1 in qokar | 2 in saly | Example in both transcriptions |
|---|---|---|---|---|---|
| 252.7–253.4° | d | y | qo | l | f75r.18.2–3, shee**dy qol** |
| 253.5–254.3° | d | y | qok | y | f75r.6.7–8, qokee**dy qoky** |

The width, arm, spelling pair and order were chosen **after** looking
at the matches. A tenth of a degree is the grid resolution, well
beyond what we know about the accuracy of the drawing. An alternative
rule that takes any touched sign switches at 1.4 degrees but also
produces dyql at the earlier end. With the same width on all four
arms, none of 51 widths from 0 to 5 degrees produces both examples
in these 17 cells under either rule. [Contacts](angles.tsv) ·
[Widths](width.tsv) · [Examples](examples.tsv)

The two common spellings already dominate after other endings.
These are counts of the next word's **prefix** with an observed
previous word on the same line.

| Previous word | qol | qoy | qokl | qoky |
|---|---:|---:|---:|---:|
| ZL ends in dy | 93 | 2 | 1 | 51 |
| IT ends in dy | 96 | 2 | 1 | 53 |
| Other endings, ZL and IT each | 128 | 11 | 10 | 89 |

[Baseline](baseline.tsv). A striking spelling pair alone gives
little evidence for the specific alignment.

## How much text can the pointers actually supply?

Use the outer ring in box.wheel.angle_rings, 157 signs with ch and sh
each counted once. Try all 3,600 settings. Pink directions are the
v centres at cells 3297, 651, 1550 and 2355. A seven-arm stencil adds
the isolated green directions at 3091, 2939 and 3071. This moves all
seven lines together relative to the outer text. In the actual drawing
the outer v points outside to dairal, another green line enters a gap
and the inner v has an uncertain reading. A stencil is an extra
assumption. [Original interpretation](../../../remotefox/remotefox_analyza_kola.md#v-as-an-arrow)

Allow each block a fresh rotation, any starting arm and either
direction around the circle. Copy consecutive signs, even across item
boundaries. In the most generous mandatory version, each pointer can
independently take one to three signs in either direction with the
nearest sign anywhere in its piece. This retains the angle dependence
between arms. It puts no restriction on the language or input order.
The seven-arm result uses the same rule with all seven directions.

| Rule | q sites in a possible block | Signs in disjoint blocks | Coverage |
|---|---:|---:|---:|
| Four nearest signs, one each | 53 | 27,464 | 17.4% |
| Four nearest, 1–3 clockwise from each | 251 | 45,605 | 28.8% |
| Four nearest, 1–3 freely around each | 467 | 64,446 | 40.8% |
| Seven nearest, 1–3 freely around each | 8 | 678 | 0.43% |
| Four directions, gaps silent, at least two contacts | 2,163 | 142,863 | 90.4% |
| Seven directions, gaps silent, at least two contacts | 432 | 101,633 | 64.3% |

Denominators are 5,298 q sites and 158,121 signs of ZL prose.
Keep readable words other than f57v and f66r, join across recorded
spaces and stop at line ends or missing words. A q counts if any
complete block fits there, even when it overlaps another match.
For total coverage, a separate forward matcher finds possible block
ends and dynamic programming maximizes disjoint coverage. Skipped
signs have no cost. Blocks that cross line breaks are outside this
test. Extracting every q before matching raises the four-arm free
result to 47.5% of the remaining text.

Ring 1 has just one q, in qokar. Among q sites with room for a
whole maximum-length block on either side, four nearest arms cover
276/2924. IT gives 277/2962. Trying arbitrary arm permutations for
each block instead of circular order gives 957/5298 in ZL.
Allowing one substitution per block of four single signs covers
131,328 signs but requires at least 28,422 substitutions among those
covered. [Sites and witnesses](sites.tsv) · [Rates](rates.tsv) ·
[Relaxations](relax.tsv) · [Disjoint coverage](packing.tsv)

## Is the spacing special?

Exact quarter turns give only 103 q matches versus 467 at the drawn
spacing. Hold the first arm fixed and perturb each of the other
three by up to ten degrees relative to an exact quartered cross.
Of 199 such controls, 98 tie or beat 467. On a fixed sample of 320
readable line segments, 25 of the first 39 controls tie or beat
the mandatory packing and 30 tie or beat the two-contact minimum
with gaps silent. That rule uses literal hits and omits arms in
gaps. Its high coverage comes with considerable freedom to choose
short blocks. [Perturbed crosses](trials.tsv) · [Sample](sensitivity.tsv)

These results concern adjacent output from one outer text at a
single setting. Separate output streams, moving between pointers,
reading other rings and producing commands at some contacts remain
open. For the mandatory variant the first question is how it could
write the many missing sequences at all.

## Reproduce

See the [initial design](plan.md) and [packing follow-up](packing_plan.md).
Use the repository Python environment with scripts on PYTHONPATH.
Run pointer.py, check.py, packing.py, sensitivity.py, example.py
and width.py in that order. Use the same existing directory with
--out each time. Capture standard output to the matching .txt file.
The angle table checks its geometry fingerprint. The source loader
cross-checks the corpus tables. Both matchers recover planted
examples and agree on the q totals for the shared exact rules.
