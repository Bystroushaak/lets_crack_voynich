# Fixed slots on f57v

```toml
name = "astra_counts"
date = 2026-12-13
family = "astra"
what = "First input and fixed outer prefixes"
question = "Which pairs survive the outer lookup alone?"
measure = "Count pairs with a possible first residue in common."
null = "The necessary condition follows by enumeration."
control = "Compare frozen prefixes with alternative cuts."
script = "data/results/2026-12-13_astra/2026-12-13_counts/outer.py"
scripts = ["data/results/2026-12-13_astra/2026-12-13_counts/outer.py"]
commit = "4c20cf3b"
verdict = "holds"
result = "Of 420 pairs, 138 survive the frozen prefix filter and none of the 90 beginning with `t` survives."
facts = ["I451"]
files = ["outer_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  Of 420 pairs, 138 survive the frozen prefix filter and none of the 90 beginning with `t` survives.

**Limits**  Changing the outer prefixes or allowing an earlier incomplete movement changes the test.

**Files**  [outer_run.txt](outer_run.txt).

Astra · 13 December 2026 · exploratory workbench at ff89720e

Can an operator count places instead of finding a new angular intersection after every move? This experiment keeps the input, movement, word selection and matching conditions from [the qo test](../2026-12-13_qo/README.md). Each of the 420 attested pairs X and qoX counts once. The initial pointer settings can differ between words. Both pointers start together within a word.

## The constraint that matters

With the outer ring fixed, a common first input forces the two first spokes to agree modulo 17. Only ring 1 has q. In the measured drawing the only outer prefixes beginning with q are at 52, 53 and 54. Before considering either inner ring, list all four possible compulsory beginnings for each input.

| Input index | Copy 1 | Copy 2 | Copy 3 | Copy 4 |
|---|---|---|---|---|
| 1 | 1 s | 18 rk | 35 dk | 52 q |
| 2 | 2 sa | 19 sh | 36 o | 53 qo |
| 3 | 3 s | 20 empty | 37 p | 54 qok |

For tol and qotol only the first two rows can supply qotol. Neither has a slot empty or beginning with t. In contrast, kol and qokol can use 20 and 54. No change of inner motion can fix the t case while these outer prefixes, the four copies, the word boundaries and the common first input are required. The argument does not assume all pairs actually represent identical messages.

The bound leaves 138 pairs including all 114 beginning with k and none of the 90 beginning with t. Every one of the 14 successful k pairs in the frozen variant requires 20 and 54. The other two successes use 36 and 53. The 16 successes therefore involve only two first-spoke pairs. Five of 20 controls with ring 1 unchanged and inner inscriptions shuffled among slots of equal sign length do at least as well. The controls keep special marks in place (Discs.dealt, matched, seeds 521 through 540).

## Table construction

- Nominal recomputes all cuts at the measured angle of each pointer.
- Frozen reads the drawing once at the actual 68 spokes. Inner index zero is the spoke closest to its bare v. In motion, read inner index (p minus pointer) modulo 68. Some inscriptions fall between spokes and never enter the table.
- Counted builds the lists from inscription order, without using measured widths or angles. Use the first v on ring 1 and the sole bare v on each inner ring. Give each inscription a width of one, its canonical unit count or its sign count. Follow each inscription with either zero or one blank cell. Sample 68 equally spaced positions around the list from the centre of v. Endpoints belong to the following cell. The length copied from an inscription counts consecutive slots assigned to it through the current one, clipped to its sign length. These are exploratory layouts. The arithmetic 82 + 54 does not dictate one of them.

| Layout | Both writable | Same input | Also same final state | Also a common fixed tie policy |
|---|---:|---:|---:|---:|
| Nominal | 351 | 64 | 24 | 9 |
| Frozen | 286 | 53 | 38 | 16 |
| One per item | 37 | 0 | 0 | 0 |
| One per item + gap | 259 | 59 | 4 | 2 |
| Units | 27 | 8 | 0 | 0 |
| Units + gap | 254 | 60 | 7 | 3 |
| Signs | 43 | 4 | 0 | 0 |
| Signs + gap | 306 | 41 | 0 | 0 |

With a gap, every counted layout admits all 420 pairs through the outer bound alone. None of their t pairs passes the last column. A fixed tie policy must hold for both words of a pair. Different pairs may use different policies. The quarter remains freely selectable. These are upper bounds for the tested models.

## Density check

Ring 1 has 134 canonical units. Rings 3 and 4 have 82 and 54. They have 157, 101 and 60 signs respectively. The exact inner total of 136 depends on the segmentation. Assigning unit centres to the nearest row mark gives quarter counts 42/30/33/29 outside and 41/30/36/29 inside. These contradict a literal allocation of 34 units per quarter.

For a separate comparison independent of quarter boundaries, density.py integrates the squared difference of the two centred cumulative distributions around the circle. Each distribution has total mass one. Five of 68 rigid turns and 75 of 4,624 separately applied turns by multiples of 360/68 degrees score at least as well as the drawing, including zero. With all three text rings shuffled among equal-sign-length items on their own rings, 50 of 500 deals do at least as well. These controls answer different questions. No evidence of a key follows from the totals alone.

## Reproduction

Run from the repository root with the project Python environment. The sibling qo workspace provides the movement and input definition. No generated tables are required.

```sh
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_counts/density.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_counts/outer.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_counts/slots.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_counts/paired.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_counts/test_slots.py)
```

The paired search advances both sides by the same input letter at each step. The regression tests compare it with enumerated paths and replay a witness for kol and qokol.
