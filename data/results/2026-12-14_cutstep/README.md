# Which e steps survive different cuts of f57v?

```toml
name = "cutstep"
date = 2026-12-14
family = "astra"
what = "Check repeated e under twelve cut conventions and bound the attainable frequency of two common spellings on fixed Latin input"
question = "Do all cuts force the second e to advance 11, and can this reader supply enough qokeey and qokeedy?"
measure = "Mandatory advances, legal offsets and maximum signed surplus above a literal spelling rate."
null = "A counterexample in any of twelve conventions defeats the joint step claim. Compare ordered Latin with one shuffle per book and an earlier candidate alphabet."
control = "Enumerate all local paths, construct offset witnesses and compare the dynamic program with exhaustive short readings."
script = "data/results/2026-12-14_cutstep/cutstep.py"
scripts = ["data/results/2026-12-14_cutstep/cutstep.py", "data/results/2026-12-14_cutstep/capacity.py", "data/results/2026-12-14_cutstep/opt.cpp", "data/results/2026-12-14_cutstep/compare.py"]
commit = "a43b34b6"
verdict = "no"
result = "The joint robustness criterion fails. All twelve cuts force +11 for oee. Six can write otee in one move. The exploratory UNIT test passes five of 25 books per raw character and zero at the marker-inclusive rate per unit."
facts = ["I486", "I487"]
files = ["cutstep_run.txt", "plain_run.txt", "runs_run.txt", "shuffle_run.txt", "units_run.txt", "second_run.txt", "ey_run.txt", "edy_run.txt", "edge_run.txt", "edge_runs_run.txt", "compare_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** The joint robustness test fails. The second e of `oee` forces an advance of 11 spokes in every tested convention. For `tee` the preceding sign matters. If the reader finishes a run of repeated signs, it can emit `otee` in one move. Of the 1,009 required advances in [I485](../2026-12-14_estep/README.md), at least **412** remain necessary under all twelve cuts.

## I486. One exception and an exact offset condition

Before enumerating paths I required both `tee` and `oee` to be writable and to force the final e on a separate ring 4 to ring 4 move of +11 in **each** of twelve conventions. Use offsets 13 and 32. Cross GLYPH, SIGN and UNIT with run completion off or on, and a cut or whole outer item. Let either end of the substring fall inside a move and allow all starting states. The joint claim fails. Six conventions pass and the six with run completion have 18 exceptional paths each for `tee`. One goes from relative state 2 to 125 with advance 62 and output `otee`. Path counts are possibilities, without probabilities attached.

I then allowed the head and the inner piece to combine even when their positions would prevent it. This larger set covers every offset. In all twelve conventions the following statements hold.

* Only a blank outer head and position 11 on ring 4 can begin an output with e. They give exactly `e`.
* All moves ending in `oe` or `te` finish on ring 4. No single move contains `oee`. The only possible output containing `tee` is `otee`, also ending on ring 4.

Hence a second e after o, or after a t known to have a predecessor other than o, has to start its own move from ring 4. So does every e from the third onward in either run. The whole unmarked groups of I485 contribute 234 steps after o, 138 after t with a visible non-o predecessor and 40 later steps when the predecessor is o or unknown. A group boundary leaves the predecessor unknown. I released 597 constraints without assuming every one can be avoided simultaneously.

### Exploratory offset check

Write b for the outer offset after ring 4. The outer head at (11 − b) modulo 68 must be blank to write the forced step. That gives exactly **18** possible b values for `oee` with every cut. This recovers the offset filter with a direct construction. For any offset a after ring 3, start on ring 3 and choose a first spoke with an empty outer head. Set the initial gap so that the spoke lands on index 28 of ring 4 for o or 31 for t. Two advances of 11 now complete either spelling. The script replays both constructions for all 1,224 admitted pairs out of 4,624 under each convention. The other pairs cannot produce `oee`.

There is a separate issue with reading the whole outer item. The inner pieces never contain q and every outer head containing q is then `qokar` at positions 52–54. Even with arbitrary offsets the next four letters after q are fixed. This excludes `qokeey` and `qokeedy`. Cutting the head opens `q`, `qo` and `qok` separately.

## I487. How much can the best possible sequence of moves write?

This exploratory test follows the failed minimal repairs of I485. I chose two frequent forms after looking at local counts. Use UNIT, a cut outer item, no run completion, offsets 13 and 32 and project alphabet `abcdefghilmnorstu`. Supply each of the 25 folded Latin books continuously. Allow any initial relative state and absolute rotation. One letter selects a spoke modulo 17, with four physical copies and two ring choices. The selection can vary freely at every step with full knowledge of the rest of the input.

I counted 303 instances of `qokeey` and 299 of `qokeedy` inside untouched lowercase groups of ZL3b-n.txt outside f57v. To set a lenient target I used **602 / 190,190**, counting the length of the larger cleaned sample from I484. That sample itself contains 312 and 307. The two samples have different inclusion rules. This is a reference rate for comparison, not a reconstruction of omitted signs.

For a path with H hits and L output characters maximize

```
190190 × H − 602 × L
```

A negative maximum excludes every possible path at the target rate for that input. A nonnegative maximum means that at least one path reaches the combined count per character. The reported length and hits describe a path maximizing the signed difference. A path maximizing the ratio itself could be different.

Keep the best score at each pair of wheel state and longest unfinished prefix of the two targets. There are 136 wheel states and seven prefix lengths from the empty string through `qokeed`. Append the entire move, count completed matches anywhere in it or across its leading boundary, and keep the new suffix. Any two histories at the same state and suffix allow identical future choices and score increments. Thus the lower score can be discarded. On ties keep the shorter output. The first input difference is free because of the unknown starting angle. Later differences come from adjacent letters of the book. Each run also compares the solver against full enumeration of 26 short cases, including paths for both spellings.

### Results and sensitivity checks

| Test on each complete book | Target | Books meeting it out of 25 |
|---|---:|---:|
| [Plain UNIT](plain_run.txt) | 602 / 190,190 | 5 |
| [Complete repeated signs](runs_run.txt) | 602 / 190,190 | 5 |
| [Only qokeey](ey_run.txt) | 303 / 190,190 | 11 |
| [Only qokeedy](edy_run.txt) | 299 / 190,190 | 19 |
| [One within-book shuffle](shuffle_run.txt) | 602 / 190,190 | 0 |
| [Earlier candidate order](second_run.txt) | 602 / 190,190 | 0 |
| [Count units](units_run.txt) | 602 / 163,067 | 2 |
| [Include literal matches beside markers](edge_run.txt) | 618 / 163,067 | 0 |
| [Markers and run completion](edge_runs_run.txt) | 618 / 163,067 | 0 |

All five books passing the first test also pass the two separate tests. Each optimization can use a different path. In the first test the best signed scores summed across the 3,654,824 input letters of all 25 books give −213,864,952. Resetting at every book does not rescue that pooled comparison. The project order beats one independently shuffled input per book in all 25 comparisons. It beats the earlier order `adourgnmfstblcehi` in 24. This compares two specific alphabets and one shuffle per book.

### Why the last two books drop out

As a sensitivity check, count `ch`, `sh` and `aiin` as one unit each in both the reference length and every emission. All other characters still count separately. The solver checks that no output starts with h and that the only i signs occur in complete `aiin` units, so none of these contractions can cross a move boundary in this reader. The reference length becomes 163,067. Neither target spelling changes.

At the original count of 602, the two surviving books are *Libellus de ingenio bonae nativitatis* and Oresme’s *De monetis*. For a book of N letters every path emits at least N units. Raising the target numerator by k therefore decreases the maximum surplus by at least kN. Retaining the previously selected path supplies a lower bound. At each integer threshold below the two bounds agree on the number of books passing.

| Hits per 163,067 units | 602 | 603 | 606 | 607 | 618 | 619 |
|---|---:|---:|---:|---:|---:|---:|
| Books reaching the rate | 2 | 1 | 1 | 0 | 0 | 0 |

For example, Oresme's 56,302 letters yield an optimum at 602 of 237,317 with 215 hits in 57,844 output units. That path reaches the rate 606 / 163,067. Raising the target by five subtracts at least 281,510 from every score. No path reaches 607 / 163,067.

I checked the discrepancy between the literal and cleaned counts after seeing this sensitivity. I treated `<%>`, `<$>` and `<->` as additional boundaries inside groups previously discarded in full. Without joining anything this adds nine literal `qokeey` and seven `qokeedy` occurrences. All sixteen loci are listed in the [marker audit](edge_run.txt). I leave the remaining difference of one to the cleaned count out of the test. Direct optimization at 618 agrees with the bound and gives zero passing books with run completion too. See [comparison log](compare_run.txt).

**Limits** The rate tests are exploratory. They compare complete continuous inputs to a transcription sample whose length depends on a chosen counting convention. The thresholds are empirical. The result on 25 particular books does not exclude other Latin, short excerpts, different alphabets, variable offsets, resets, silent actions or an extra spelling rule. An attainable rate supplies no plaintext. The cut result itself assumes an uninterrupted literal reading across the relevant signs, with no silent move between them.

**Files** [Cut and offset checks](cutstep.py), [cut log](cutstep_run.txt), [Latin input and short controls](capacity.py), [dynamic program](opt.cpp), [comparison](compare.py). The prefix state is encoded by the length of a prefix of `qokeed`. The output logs list the input length, signed score, selected output length and hits in that order. Each mode runs in a separate process.

From `data/` in the project environment, write the logs to a fresh directory.

```bash
D="$PWD/results/2026-12-14_cutstep"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
W=$(mktemp -d)
python3 "$D/cutstep.py" > "$W/cutstep_run.txt"
g++ -std=c++17 -Wall -Wextra -O3 "$D/opt.cpp" -o "$W/solve"
for mode in plain runs shuffle second units ey edy edge edge_runs; do
    python3 "$D/capacity.py" "$W/solve" "$mode" > "$W/${mode}_run.txt"
done
python3 "$D/compare.py" "$W" > "$W/compare_run.txt"
```
