# Can a single wheel setting write the adjacent repeats?

```toml
name = "outgoing"
date = 2026-12-14
family = "astra"
what = "Test the exit from the direct qokee move and enforce the input differences across adjacent q intervals"
question = "Can any continuous excerpt of a project Latin book account for the long repeats with fixed offsets and a fixed shift at each repeat?"
measure = "Conditional double e count, distinct input positions for the second q, missing pairs and the triple on f108v.40."
null = "Fixed margins within page, ending and preceding sign. Shuffle only the letter order at the original offsets. Relax the join and compare three readings."
control = "Replay absolute pointers, cross-check the offset scan by forward search, plant half-turns and allow a free start."
script = "data/results/2026-12-14_outgoing/exits.py"
scripts = ["data/results/2026-12-14_outgoing/continuation.py", "data/results/2026-12-14_outgoing/deck.py", "data/results/2026-12-14_outgoing/excerpts.py", "data/results/2026-12-14_outgoing/exits.py", "data/results/2026-12-14_outgoing/forward.py", "data/results/2026-12-14_outgoing/join.cpp", "data/results/2026-12-14_outgoing/join.py", "data/results/2026-12-14_outgoing/pairs.hpp", "data/results/2026-12-14_outgoing/parallel.py", "data/results/2026-12-14_outgoing/shift_results.py", "data/results/2026-12-14_outgoing/shifts.hpp", "data/results/2026-12-14_outgoing/summary_pairs.py", "data/results/2026-12-14_outgoing/turns.cpp", "data/results/2026-12-14_outgoing/verify.py"]
commit = "71e4fc98"
verdict = "partly"
result = "The exit test has too little power. All 25 books miss the repeat constraints under fixed settings, even with a fixed shift at the join and the smaller shared counts."
facts = ["I491", "I492", "I493", "I494"]
files = ["best_dy_run.txt", "best_y_run.txt", "consensus_run.txt", "continuation_run.txt", "excerpts_run.txt", "exits_run.txt", "forward_run.txt", "grid_dy_run.txt", "grid_y_run.txt", "join_run.txt", "parallel.csv", "parallel_run.txt", "shift_results_run.txt", "summary_pairs_run.txt", "verify_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** The [single e transfer](../2026-12-14_length/README.md) can meet four individual spelling rates. Adjacent copies impose a stronger requirement. Across the 25 Latin books, even the most generous test with a fixed shift fails on the sequence of three `qokeedy` followed by `qotey` on [f108v.40](https://simoneresearch.com/research/voynich/explorer/f108v/). This rules out a continuous excerpt of these inputs under the specified rules. The exit association remains undecided.

## I491. Does the next context predict double e?

Only 28 sites are informative. Power is 0.069 at a hypothetical common odds ratio of two. This test and its direction were specified before examining the association. The model was already selected on this manuscript.

At offsets (13,32), state 112 can move 67 to write `qokee` and finish in state 135. For each of `qokey`, `qokedy`, `qokeey` and `qokeedy`, take six raw characters on either side. Require both e lengths to work across the window and the left context to admit state 112. Does the ending (y or dy) plus the next six characters work from 135? Forward search, reverse search and a sentinel that forces the exit agree.

Of 975 sites, 282 lack context, 123 fail the spelling check and 129 fail entry. Among 441 eligible sites on 73 pages, only seven are blocked at the exit. Hold the numbers of open sites and doubles fixed within each page, ending and preceding character. Four cells on four pages allow variation. Of 24 open sites there, 16 have doubles against 15.4632 expected. Convolving the conditional distributions gives a one-sided upper tail of 0.46444 at a prespecified threshold of 0.05. Other windows and states are sensitivity checks. Overlapping contexts may be dependent.

## I492. Two adjacent occurrences on one input

Use the I489 reader with mask 2. Each folded input letter selects one of its four copies on 68 spokes in the cyclic order `abcdefghilmnorstu`. Each move can choose ring 3 or 4. The state is twice the difference of pointer positions (4 minus 3 modulo 68) plus one if ring 4 was used last. For advance d, read the outer head at d minus the offset of the last ring, modulo 68. Read the selected inner slot relative to its pointer, taking the tail if the outer head is nonempty and the head otherwise. Use UNIT cuts, no run completion, no empty outputs and no marked slots. Double the e at slot 11 on ring 4 only when coming from ring 3 with a nonempty outer head.

In `ZL3b-n.txt`, omit f57v and stop at marked groups and locus boundaries. Locate the second form inside a clean lowercase group. Test the suffix immediately before it, ignoring dots and commas between clean groups. No word boundary is required. Count overlapping pairs. Write Y for `qokeey qokeey` and D for `qokeedy qokeedy`. There are 11 Y and 17 D. A triple contributes two pairs.

The two q signs must begin moves. The first form must end exactly at the join. The last move may extend past the second form. Match differences of the folded Latin input on both sides, including the difference into the first q except at book start. The two sides must share a wheel state at the second q. Count a given input index for that q once per ordered pair, however many paths lead there. Each site can use its own starting state and different sites may require incompatible paths. These counts are upper bounds. The underlying letters need not repeat.

| Test at (13,32) over 3,654,824 letters in 25 separate books | Y | D |
|---|---:|---:|
| Preserve both the input differences and the state | 0 | 1 |
| Free the difference into the first q at every site | 13 | 139 |
| Keep the differences but allow unrelated wheel states at the join | 130 | 398 |
| Largest joined counts across 199 shuffled letter orders, separately | 23 | 190 |

The only joined D uses zero-based input indices 143353 through 143357 in `latin_kalila_et_dimna`. Absolute pointer replay gives `qokee`, `d`, `y`, `qokee`, `dyos`. The match stops within the final move. The input fragment `selib` is a witness to local feasibility. It has no established connection to the meaning of the manuscript.

**Rate comparison** The reference sample from [I487](../2026-12-14_cutstep/README.md) has 163,067 units counting ch, sh and aiin as one each, or 190,190 raw characters. Each input emits at least one unit. If the observed rate applied to the entire pool, the Y requirement would be at least ceil(3,654,824 × 11 / 163,067) = 247 second-q positions across the books. D needs 382. On the raw scale these become 212 and 327. The shuffles change only the order of the 17 letters at fixed offsets (seed 140650, libstdc++). No sampled order reaches either pooled unit threshold. The next test uses absolute counts and needs no assumption of uniform rates.

## I493. Change both offsets

Scan all 4,624 ordered offset pairs with the project alphabet. An index of four following differences narrows the search before matching full paths. Rebuilding the path sets separately in Python confirms the maxima. At (15,52) the pool gives 174 Y and 11 D. At (66,32) it gives 0 Y and 225 D. No book meets both rates even on the raw scale.

For each of 115,600 book and offset combinations, sum the two positive deficits against 11 Y and 17 D. The minimum is 11. Surplus D cannot replace missing Y. A continuous excerpt may gain one pair at its start because its first letter has no incoming difference. Only one first form can begin on that move in a single path. Every later pair was already allowed by the whole-book bound.

**What if a repeated input letter forces the opposite copy?** In `turns.cpp` the loop tries d from 0 to 67 and matches d modulo 17 to the incoming letter difference. Equal consecutive letters already admit d in {0, 17, 34, 51} before checking the output. Requiring d = 34 just removes three options. Every path under that restriction was present in the search above, so it cannot restore a missing pair. This argument assumes the same output rule and pointer update. An extra rotation of another part of the wheel would change the transition itself.

## I494. Move one pointer at the join

Immediately before the second q of adjacent identical long forms, move the inactive pointer by a fixed number of spokes, preserving the last ring and the input differences. With 34 spokes this has the same relative effect as moving only the active pointer by 34, since its letter residue is unchanged. Moving both together by 34 leaves the relative state unchanged. This test concerns an output repeat boundary. The trigger here is the second q, independent of the two plaintext letters.

| Rule | Book and setting combinations | Meet both counts | Within one, including full fits |
|---|---:|---:|---:|
| No shift | 115,600 | 0 | 0 |
| Always +34 | 115,600 | 0 | 0 |
| Choose 0 or +34 at each join | 115,600 | 0 | 0 |
| Any one fixed shift | 7,860,800 | 8 | 10 |
| Choose any shift separately at each join | 115,600 | 553 | 639 |
| Allow any state at the join | 115,600 | 1,399 | 1,641 |

Even optional half-turns leave at least six pairs missing before the start allowance. At (7,26) Torrella has 13 Y and 11 D. The last two rows illustrate what flexibility buys. Neither tests continuity across the entire book.

**Transcription check** I compared the 28 pairs at 26 loci on 14 pages with the parallel readings linked in [parallel.csv](parallel.csv). IT2a differs at [f75r.39](https://simoneresearch.com/research/voynich/explorer/f75r/) and RF1b at [f103r.48](https://simoneresearch.com/research/voynich/explorer/f103r/). Use the minimum count per locus and ending across ZL3b, IT2a and RF1b. These readings share sources. The reduced targets are 10 Y and 16 D. Without a shift the minimum deficit is nine. Mandatory and optional half-turns each leave five. With any fixed shift ten combinations meet both counts and fifteen come within one.

**Consecutive joins** All three readings retain three consecutive copies of `qokeedy` on f108v.40. Search forward through every surviving book with the same shift at both joins. None of the fifteen candidates can write the triple with the real incoming difference. Even freeing that difference everywhere leaves just one candidate, Bernard Gordon at (25,32) with shift 27. A separate longest-prefix search starting anywhere with any incoming state reaches exactly 21 characters at input index 55107. It cannot append even the q of the following `qotey`. The actual line also has `daiin.sheeal` before the triple.

## Limits

I492–I494 are exploratory. The exclusion assumes the reader above, fixed alphabet and offsets, one uninterrupted input excerpt and no additional changes inside the tested strings. It does not cover other books, independent restarts, silent moves, a different transcription of the triple or a rule that changes with the input. No plaintext has been recovered.

## Files and reproduction

Run from the repository root with the project Python environment and a C++17 compiler. The two grid files give offsets, path count, joined, free-first and separate counts, then joined counts in corpus order. The temporary binary files store counts per setting and book for shifts 0 through 67, the union of 0 and 34, the union of all shifts and the free-state control. The excerpt logs give optimistic spans of distinct second-q positions. `None` means even this assignment fails. The planted examples require a half-turn at their designated position when the choice is between 0 and 34. Forward search and the indexed scan agree for all 68 shifts and both unions on 14 short inputs.

```bash
cd data
D="$PWD/results/2026-12-14_outgoing"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 -Wall -Wextra "$D/join.cpp" -o "$W/pair"
g++ -std=c++17 -O3 -Wall -Wextra "$D/turns.cpp" -o "$W/rotate"
python3 "$D/exits.py" > "$W/exits_run.txt"
python3 "$D/join.py" "$W/pair" 2 199 > "$W/join_run.txt"
python3 "$D/join.py" "$W/pair" 15,52 0 > "$W/best_y_run.txt"
python3 "$D/join.py" "$W/pair" 66,32 0 > "$W/best_dy_run.txt"
python3 "$D/forward.py" > "$W/forward_run.txt"
python3 "$D/verify.py" "$W/rotate" "$W" > "$W/verify_run.txt"
python3 "$D/deck.py" > "$W/deck"
"$W/rotate" qokeey 2 0 4624 "$W/qokeey.bin" < "$W/deck" > "$W/qokeey.grid"
"$W/rotate" qokeedy 2 0 4624 "$W/qokeedy.bin" < "$W/deck" > "$W/qokeedy.grid"
cp "$W/qokeey.grid" "$W/grid_y_run.txt"
cp "$W/qokeedy.grid" "$W/grid_dy_run.txt"
python3 "$D/summary_pairs.py" "$W/qokeey.grid" "$W/qokeedy.grid" > "$W/summary_pairs_run.txt"
python3 "$D/shift_results.py" "$W" > "$W/shift_results_run.txt"
python3 "$D/excerpts.py" "$W" > "$W/excerpts_run.txt"
python3 "$D/parallel.py" "$W" > "$W/parallel_run.txt"
python3 "$D/excerpts.py" "$W" shared > "$W/consensus_run.txt"
python3 "$D/continuation.py" > "$W/continuation_run.txt"
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
```
