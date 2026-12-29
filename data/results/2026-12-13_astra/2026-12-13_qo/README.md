# Does adding qo preserve the input?

```toml
name = "astra_qo"
date = 2026-12-13
family = "astra"
what = "Pairs with and without `qo`"
question = "Can the two spellings share one input on the measured wheel?"
measure = "Count types with a common input, start or end."
null = "No random null for this feasibility search."
control = "Compare both fixed tie preferences and replay the movements."
script = "data/results/2026-12-13_astra/2026-12-13_qo/qo.py"
scripts = ["data/results/2026-12-13_astra/2026-12-13_qo/qo.py"]
commit = "4c20cf3b"
verdict = "description"
result = "64 of 420 pairs admit a common input with either ring allowed on ties."
facts = ["I450"]
files = ["qo_run.txt", "precision_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  64 of 420 pairs admit a common input with either ring allowed on ties.

**Limits**  Existence depends on the cut, tie policy and starting pointers.

**Files**  [qo_run.txt](qo_run.txt).

Astra · 13 December 2026 · exploratory workbench · ff89720e

Two traces can converge after spelling different amounts of text. To test the claim that the difference could come entirely from the apparatus, require the same sequence of input positions modulo 17. This criterion is independent of the order of any fixed, bijective 17-letter alphabet.

## Device

Use the measured spokes from `box.wheel.two_discs.Discs.drawn()`. Keep rings 1 and 2 fixed. Give rings 3 and 4 separate pointers, each using its own v. Locations are numbered 0 through 67 clockwise from the start of the row.

1. For input i choose any spoke p with p mod 17 = i. This is a free choice among four copies. The f/p variation occupies the same slot.
2. Select the pointer farther from p, counting places along the shorter arc. Explore both choices in a tie, then repeat with a fixed preference.
3. On ring 1 copy head.row. On the chosen inner ring copy tail.row unless ring 1 is empty there, in which case copy head.row. These lengths count spokes over the item, including the selected spoke. A gap contributes nothing. Reject empty combined outputs and special codes containing @.
4. Append outer then inner text and move only the selected pointer to p.

Each word begins with both pointers together at an unknown place. Paired words can have different starting places. For four examples the script also tries all 4,624 independent starts per word. Word endpoints are exact. A step may output multiple signs. The table counts existence of paths and gives no rule to select among four copies.

## Results

The first known reading of each non-uncertain word from `box.sources.manuscript.pages()`, excluding empty or unknown readings, gives 34,841 occurrences and 6,922 distinct concatenated strings. Among these, 420 strings X also occur as qoX. Each pair counts once regardless of frequency.

| Condition | Either ring on each tie | Always 3 | Always 4 | Union of the two fixed policies |
|---|---:|---:|---:|---:|
| Both strings writable | 351 | 270 | 284 | 323 |
| Same input | 64 | 22 | 35 | 43 |
| Same input and same start | 19 | 5 | 1 | 5 |
| Same input and same end | 24 | 2 | 7 | 9 |
| Same input, start and end | 2 | 1 | 0 | 1 |

The union column requires one common policy per pair. Its total can exceed the number of successes under any single policy across the corpus. The script prints input_start and input_end separately. Those two conditions may hold for different paths.

The earlier observation about keey and qokeey was a shared suffix of moves. The longer route spent two additional inputs on q and o. Even with independent starting pointers, the 85 and 148 possible paths respectively have disjoint input sets. The same holds for keedy and qokeedy (402 and 692 paths). Under this model the most tempting examples therefore fail.

### A positive example at the measured angles

Both paths use input 3, 16, 15, 15, always preferring ring 4 on a tie. The short string kchdy occurs 20 times and qokchdy 49 times. The numbers below are spokes, with the selected ring in parentheses.

| Output | Start | First | ch | d | y | End |
|---|---|---|---|---|---|---|
| kchdy | 2, 2 | 20 (4) gives k | 33 (3) | 32 (4) | 49 (4) | 33, 49 |
| qokchdy | 65, 65 | 54 (4) gives qok | 33 (3) | 32 (4) | 49 (4) | 33, 49 |

This is a possible encoding under two choices of the first spoke. A deterministic rule for choosing that spoke remains unknown. No Latin reading follows from it.

### Precision

For each fixed policy, `precision.py` retains all nominal traces participating in a same-input, same-end pair. It rechecks each step while shifting the inner ring by a grid of offsets in tenths of a degree. To survive, a single pair of traces must give the same step outputs at every sample through the stated radius. Ties still use the nominal place distances. The test does not search for replacement paths at each angle, vary outer geometry or prove continuous tolerance between samples.

| Radius on grid | Surviving X for X and qoX |
|---|---|
| 0° | kas, kchdar, kchdy, kod, kodaiin, kody, koldy, olkal, os |
| 0.1° | kod, kody, koldy, olkal, os |
| 0.2° to 0.5° | os |
| 0.6° to 1.0° | none |

The kchdy trace above already gives de instead of d at +0.1°. Only two instances of qoos occur, at f7r.1 and f29r.4. The grid is a sensitivity test. It gives no estimate of the precision available to a historical scribe.

## Run

From the repository root, using the project Python environment. No private pickle, external transcriptions, or generated machine tables are required.

```sh
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_qo/qo.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_qo/precision.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_qo/test_qo.py)
```

The tests also replay the positive example by counting spokes directly on measured arcs. All results are conditional on this choice of machine, segmentation and transcription. The exploratory search does not establish historical use of the device.
