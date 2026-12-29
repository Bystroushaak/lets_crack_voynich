# Can four copies decide how many e marks to write? (I570)

```toml
date = "2026-12-17"
name = "copy_memory"
family = "astra"
what = "Count mutually incompatible readings after qo and solve the shortest repeated count sequences."
question = "Could a choice of four starts after qo determine e length, i length and bench form when the underlying contacts are the same?"
measure = "Necessary starting states and minimum number of excluded disjoint tails under arbitrary deterministic response trees."
null = "Exact compatibility test. Each start may choose a fresh state, with a different rule on each side or line in the sensitivity checks."
control = "Two transcriptions, direct scan checks, exhaustive state tables up to four states, 270 brute force checks and independent pairwise witnesses."
script = "data/results/2026-12-17_copy_memory/counts.py"
verdict = "open"
result = "Two rows on f75r require five starts together for exact e counts. One edit suffices there. Across agreeing slots a common rule for all three marks needs at least 14 starts. Four trees miss 105 of 4212 disjoint tails, or four with side-specific rules."
facts = ["I570"]
commit = "cff17de9"
scripts = ["data/results/2026-12-17_copy_memory/counts.py", "data/results/2026-12-17_copy_memory/edits.py", "data/results/2026-12-17_copy_memory/forks.py", "data/results/2026-12-17_copy_memory/orbit.py"]
files = ["bounds.tsv", "chains.tsv", "counts.txt", "edits.tsv", "edits.txt", "edits_plan.md", "forks.tsv", "forks.txt", "orbit.txt", "orbit_plan.md", "orbits.tsv", "plan.md", "prefixes.tsv", "witnesses.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

## Two lines on the same side

On [f75r](../../scans/f75r.jpg) compare the three short groups just
right of the green column, around y = 1060, with the five groups
left of the lower green pool, around y = 2625. Coordinates refer to
the 2,852 by 3,759 scan. The shapes and relative lengths look
consistent with the readings below. Both transcriptions agree.
The automatic line finder missed three lines on this page. These
are visual checks at the corresponding text, not automatic boxes.

| Locus and slots | Transcription | e counts |
|---|---|---|
| f75r.13, 4–6 | qokedy qokedy qokedy | 1 1 1 |
| f75r.38, 1–5 | qokeedy qokeedy qokedy qokedy qokeedy | 2 2 1 1 2 |

The drawing separates slot 3 from slot 4 in the first row. Leave
slot 3 out. Imagine the same basic contacts k e d y qo every time,
with e length chosen by the current setting. Once a setting is
known the next setting is determined. Pick any initial setting for
each row.

1. The bottom row contains all four pairs **22, 21, 11, 12**. Each
   pair needs a different starting state. That uses all four copies.
2. The state giving **11** must then continue with **2** in that row.
   But the top row requires **11** followed by **1**. One state
   cannot give both continuations.
3. Five states suffice for these two rows. Run a cycle **2211**
   for the lower row. Give the top row a separate state that keeps
   writing **1**. A single change of the final 1 to 2 on the top
   row would let both use that same four-state cycle. This is a
   sensitivity check. The transcription stays as recorded.

This test assumes that reading the same basic contact from the same
state gives the same visible output and next state, with no lookahead.
It allows the mark to affect motion. An additional input letter for
the second e, a different cut, a new operator choice, or another
retained disc can break that assumption. It says nothing about the
number of input letters needed in those models.

## Repeated contacts across the book

Start after qo. Observe the count at k e. Extend through d y qo
only when the next two contacts are again k e. The last count can
be followed by any contact. The 13 agreeing starts with two such
extensions give every short and long triple.

| Counts | 111 | 112 | 121 | 122 | 211 | 212 | 221 | 222 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sites | 2 | 1 | 2 | 1 | 1 | 1 | 3 | 2 |

There is also a 23 and a start at 3. These ten mutually exclusive
prefixes need ten states. For just these k e chains, ten suffice.
Use four separate cycles labelled **1**, **2**, **112122** and
**23**. If every possible start must lie on one cycle, the shortest
is length 12, for example **311121222112**. These are fitted examples,
not evidence for such cycles on f57v.

For the 1,159 agreeing k e counts, allow a free start on every
maximal chain. With at most four states the best single cycle needs
33 count edits, a permutation needs 21 and an arbitrary transition
function needs 16. The last number falls to three when fitted on
each side and zero when fitted on each line. If every count must
be followed by d y and triple e breaks a chain, 517 marks remain.
The corresponding arbitrary-function counts are three, one and zero.
The edit unit is a single count, including when several triples use it.
Most chains have only one mark, so low error alone is easy to obtain.
See [chains](chains.tsv) and [all fits](orbits.tsv).

## Why branching matters

Use clean I563 runs within a line. Join words across plain gaps.
Use the project UNIT cuts and merge q followed by o. Collapse each
positive e run to one e contact, each positive i run in a…n to ain,
or each cXh to X for X in k, t, p, f. Test each convention separately
and all three together. A final run of e at a break has unknown length
and is omitted when testing e length. Agreement requires equal clean
words in corresponding ZL and IT slots, and plain gaps in both.
Agreement is a sensitivity check, not independent palaeographic proof.

Two starts conflict if a written mark differs before the basic
contacts diverge. For a common state, different next inputs may
use different responses. At each step take the **maximum** over
possible next inputs. For a fixed input take the **sum** over its
different visible outputs. This gives a largest mutually conflicting
family. [Each witness](witnesses.tsv) records the position of qo as
locus.word/unit and the shortest part needed to verify the conflict.

For example, the eight binary triples and the pair 23 still count
when the rest of the text is included. Two starts beginning with 3
continue through y qo k with different lengths. Both conflict with
the other nine, giving eleven. Combining all three masks adds three
starts with a bench on the first k.

| Mark chosen by the state | One shared rule | Largest within one side | Largest within one line |
|---|---:|---:|---:|
| e length | 11 | 6 | 4 |
| i length in a…n | 5 | 3 | 2 |
| Bench | 3 | 3 | 2 |
| All three | 14 | 6 | 4 |

These are lower bounds on starting states in the agreement sample.
A set of 14 witnesses does not construct a writer with 14 states.

## How many exceptions would be needed?

Stop each observation before the next qo or at the end of the clean
run. The 4,212 nonempty tails now contain disjoint observations.
Give each starting state an unrestricted tree of future responses.
At each input, partition the available trees between outputs to
maximize retained tails. A different input can reuse all trees.
This relaxation does not enforce mechanical continuity. Even the
best physical rule under the stated assumptions must set aside at
least the following numbers of tails.

| Shared rule | One tree | Two | Four | Eight |
|---|---:|---:|---:|---:|
| e | 873 | 120 | 25 | 0 |
| i | 326 | 12 | 2 | 0 |
| Bench | 134 | 43 | 0 | 0 |
| All | 1,294 | 295 | 105 | 5 |

For all three together, removing tails with three or more e or three
or more i in a…n leaves 62 exclusions in 4,092 at four trees. With
separate rules per side the original 105 falls to four. Changing the
rules by page or allowing some exceptions matters a great deal.
An excluded tail could reflect a misreading, a different operation
or the wrong contact convention. It is not a proposed correction.

## Reproduction

1. Put the project scripts directory on the Python path. Give each
   script the same scratch directory with `--out`. Run `counts.py`
   to reproduce fixed-prefix maxima and the alternative readings.
2. Run `orbit.py` for repeated chains. It enumerates all functions
   and outputs on up to four states. Its pair diagnostic uses the
   original two motivating rows f75r.38 and f108v.40 (22112 and 222).
   The same-side example emerged from the page check.
3. Run `forks.py` and then `edits.py`. The latter checks all 24 full
   thresholds against the pairwise method and 270 small optima by
   brute force. Full tails may overlap. The gap and first modes use
   respectively each disjoint interval and just the first start per
   clean run. The short filter also drops benches for individual e
   and i checks. The plans record when the comparisons were chosen.
