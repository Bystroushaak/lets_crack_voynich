# What follows one, two or three e after k or t? (I580)

```toml
date = "2026-12-17"
name = "bench_e"
family = "astra"
what = "Move the I578 exception to e, enumerate the state paths and compare the following unit in prose."
question = "Does a third e restore the setting after the first? Can one key supply both qok and qot branches?"
measure = "Exact paths, held-folio next-unit scores, distance to a recorded space and optimistic reference shortfalls."
null = "Compare a fixed e contact, an exceptional first e and an alternating e contact. Match the entire prefix through the gallows."
control = "VM2, both k locations, all homes and starts, agreement, ZL, IT, spelling deduplication, planted keys and 43 folded books."
script = "data/results/2026-12-17_bench_e/paths_e.py"
verdict = "open"
result = "Four homes alternate after k or t. Among 133 matched triples, one further unit ends the word at rates of 21%, 48% and 71% for e, ee and eee. Much of the apparent preference for the double run can come from proximity to a space."
facts = ["I580"]
commit = "95060f5e"
scripts = ["data/results/2026-12-17_bench_e/calibrate_e.py", "data/results/2026-12-17_bench_e/capacity_e.py", "data/results/2026-12-17_bench_e/endings_e.py", "data/results/2026-12-17_bench_e/joint_e.py", "data/results/2026-12-17_bench_e/parity_e.py", "data/results/2026-12-17_bench_e/paths_e.py"]
files = ["calibrate.tsv", "calibrate.txt", "capacity.tsv", "capacity.txt", "endings.tsv", "endings.txt", "joint.tsv", "joint.txt", "parity.tsv", "parity.txt", "parity_plan.md", "paths.tsv", "paths.txt", "plan.md", "sites.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

**The more e marks follow k or t, the more often the next unit ends
the written word.** This remains true when the beginning of the word
is identical. The [wheel model](../2026-12-17_bench_o/README.md)
can alternate between two positions, but the manuscript gives little
reason to choose that setting.

## Read the manuscript first

Take a spelling like qoteeey at f2v.7.3. Find words starting with qot
on other folios. Compare those showing exactly one, two and three e
followed by at least one more unit. Count how often that next unit
finishes the word. Here a unit is one of the model's 17 outputs.
For example ch counts as one. Spaces are those in the transcription.

| Exact run | One more unit to the end | Next unit is y | One more unit, matched beginnings | Next y, matched beginnings |
|---|---:|---:|---:|---:|
| e | 384/1743 | 295/1743 | 21.0% | 16.2% |
| ee | 908/1891 | 789/1891 | 47.9% | 41.3% |
| eee | 99/139 | 86/139 | 70.7% | 61.7% |

The first two columns use all qualifying occurrences in prose at
slots with the same spelling in ZL and IT, excluding f57v and f66r,
unreadable words and words that fail the complete segmentation.
The two transcriptions can share errors. This sample excludes many
spelling variants and the benches. The [139 triples](sites.tsv)
come from 42 folios. There is one further triple at a word end.

For the last two columns, each triple gets one vote. Require at
least one single and one double with the same whole prefix through
k or t on other folios. Average those two groups separately for
each triple, then average the resulting rates across the 133
qualifying triples on 41 folios with 16 different prefixes.
The same control word can serve several triples. Counting each
spelling only once per folio gives 23.5%, 46.1%, 68.8% for a
single remaining unit. ZL and IT separately give the same ordering.
[Matched sites](endings.tsv) · [Summaries](endings.txt)

This comparison was exploratory, prompted by the high rate of y.
It controls for different beginnings. It leaves the total word
length free. A tendency toward particular word lengths could produce
a similar pattern. It cannot tell us whether e marks an operation,
a plaintext letter or a feature of the way a word was written.

## Which setting can alternate?

Keep o at outer position 31. Normally e goes to 49. Once per quarter
seven other outputs would have to share six available inputs. At
those starts take e from inner spoke 9 in shes on ring 3 instead. This is
the second repair in I578. The first is tested in
[I579](../2026-12-17_bench_echo/README.md). Both are proposed ways
to use the drawing. Neither procedure is known from the manuscript.

Here is the second repair with home 7 and k at 18. The first stroke
ends at 53 from any start. The letters in the last column are
invented labels on the input row. Renaming them preserves the
repetitions.

| Output | Position reached | Example input |
|---|---:|---|
| q | 53 | depends on start |
| o | 31 | b |
| k | 18 | m |
| first e | 49 | d |
| second e | 51 | i |
| third e | 49 | e |
| fourth e | 51 | i |

The positions alternate from the first e. The **inputs** alternate
from the second e. At home 7 the third e reuses the position
reached by the first, while it takes a different input to get there.

| Homes | What happens after k and t | Last four inputs of qokee / qotee |
|---|---|---|
| 56 others | All e go to 49 | ABCD / AEAD |
| 7, 24, 41, 58 | Alternate between 49 and another position | ABCD / AEAD |
| 10, 27, 44, 61 | First e after k moves elsewhere, then 49 | ABCD / AEAF |
| 12, 29, 46, 63 | First e after t moves elsewhere, then 49 | ABCD / AECF |

Within each row identical capitals stand for the same input. Different
capitals require different inputs. For current position s and home h
the exception applies when (s − h) mod 17 is 8. Its one-based target
is 1 + ((s − h + 8) mod 68). VM2 checks include both k targets,
every start and all 68 homes. [All paths through six e](paths.tsv)

## Does the next unit reveal a return?

For each triple, predict the next visible non-e unit using single
runs after the same gallows on other folios. Repeat with double runs.
Give each of the 16 outcomes half a count. Positive log2 ratios
favor single runs, negative ratios favor doubles.

| Sample | Triples scored | Mean bits, single over double |
|---|---:|---:|
| Agreement | 139 | −0.693 |
| k only | 111 | −0.715 |
| t only | 28 | −0.607 |
| Initial qok or qot | 38 | −0.837 |
| One spelling per folio | 118 | −0.637 |
| Include word ends | 140 | −0.687 |
| ZL | 197 | −0.655 |
| IT | 195 | −0.645 |
| Only one unit left | 99 | −0.212 |
| Two or more units left | 40 | −0.094 |
| Omit following y | 53 | −0.269 |

The last three controls were added after seeing the counts. Much
of the difference disappears when the next unit's position at the
word end is held fixed. For the 40 interior cases the central 95%
range from resampling folio totals is −0.230 to +0.063 bits.
The overall range is −0.837 to −0.559. These 10,000 resamples
hold the predictions fixed. The manual panel has only two triples.
[Counts and scores](parity.tsv) · [Follow-up design](parity_plan.md)

A return to one position need not restore the next plaintext
distribution. To check the direction, use each run's required input
fragment immediately after k or t. Count its occurrences and translate
the next letter with that state's inverse row. Omit further e.
Train on the other books in the same language, keeping k and t
separate. Use 64 shuffled alphabets, two k positions and two
language pools per setting. Of 256 runs per setting, 146 at home
7 supply at least 139 triples. Of these 122 favor single runs
and 10 score as low as the manuscript or lower. At home 1 only
4 of 118 favor singles. [Calibration](calibrate.tsv)

This uses fragments regardless of whether the preceding input could
actually produce the gallows. It ignores spaces and uses an example
completion of the other contacts. The reused books and keys give
dependent samples. These fractions describe sensitivity to the
settings and plaintext. They are not probabilities for the wheel.

## Can one alphabet supply both branches?

Use the same 25 Latin and 18 medieval Italian books as I579, folded
to 17 letters. Count every overlapping input fragment after q,
even across spaces and without requiring that q itself was possible.
Scale each book's rates to 173,513 written EVA characters, including
unreadable words. This intentionally generous allowance exceeds the
number of usable model units. Compare with initial agreement counts
only. [Requirements](joint.txt) · [Plan](plan.md)

* For qok alone, take the larger of a parent's shortfall and the
  sum of its disjoint children's shortfalls at each depth. Allowing
  two independent pairs of d and y inputs after e and ee reduces
  the best shortfall across books from 139.1 to 113.1 out of 2211.
  The two minima come from different books. For the 28 books of
  at least 50,000 letters they are 293.7 and 247.7. Even allowing
  the first pair to reuse the e input leaves 75.9 across all books.
  [Per-book bounds](capacity.tsv)
* Jointly require qok, qoke, qokee and the corresponding three
  qot counts. After identifying equal input positions across the
  branches, 13 pairs of input fragments survive the k exception
  and eight survive the t exception. None survive the other two
  settings. Two of the 21 book and fragment combinations also
  supply both triple-e counts. None supply all the d and y branches
  even without the triple requirement. We allow any distinct d and
  y labels apart from the e input in each state, with identical
  choices on returning to that state. This relaxes physical constraints.
  [All 172 book and setting rows](joint.tsv)

Eight planted keys pass the joint test. Ten small exhaustive checks
agree with the optimized shortfall calculation. These deficits are
projections from particular book frequencies. They do not count
transcription errors or rule out a different plaintext distribution,
a changing key, a different segmentation or other wheel operations.

## Reproduce

With the repository's Python environment and scripts on PYTHONPATH,
run paths_e.py, capacity_e.py, joint_e.py, parity_e.py, calibrate_e.py
and endings_e.py in that order. Pass the same existing destination
directory with --out to each script. Save standard output under
each script's name with _e.py replaced by .txt. The scripts use the
neighboring I575–I579 experiments, the I579 branch table, corpus
tables and period texts. The TSV files include the per-site values
used to calculate the summaries.
