# Can a doubled Latin letter trigger the missing movement?

```toml
name = "double"
date = 2026-12-14
family = "astra"
what = "Allow the inactive pointer to move before and after a repeated folded Latin letter"
question = "Can this supply the adjacent repeats and connect them on f108v.40 in a continuous excerpt of a project Latin book?"
measure = "Missing pairs, candidate positions for the second q, continuous prefix length and forced characters after a match."
null = "No extra turn, within-book shuffles and a second alphabet with exactly the same repeated-letter positions."
control = "Compare 231,200 baseline counts with I493, plant two half-turn examples and a 38-character path, replay the sole alternate-order count fit."
script = "data/results/2026-12-14_double/report.py"
scripts = ["data/results/2026-12-14_double/all_tails.py", "data/results/2026-12-14_double/alternate.py", "data/results/2026-12-14_double/batch.py", "data/results/2026-12-14_double/controls.py", "data/results/2026-12-14_double/double_reader.py", "data/results/2026-12-14_double/doubled.cpp", "data/results/2026-12-14_double/lagged.py", "data/results/2026-12-14_double/plants.py", "data/results/2026-12-14_double/quiactos.py", "data/results/2026-12-14_double/report.py"]
commit = "8dba1e5a"
verdict = "no"
result = "Optional half-turns at doubled input letters leave at least 11 pairs missing on project Latin. Even arbitrary shifts fail to reach 38 characters. The only alternate-order half-turn count fit forces a continuation absent at all 10 observable sites."
facts = ["I495", "I496"]
files = ["all_tails_run.txt", "alternate_run.txt", "lagged_run.txt", "plants_run.txt", "quiactos_run.txt", "report_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** No project book with the original alphabet and optional half-turns supplies both repeat counts at any fixed offset pair. A different alphabet gives one local count fit. It uses the same Latin token 22 times and fails on the text immediately after the repeated output.

## I495. What changes on a repeated input letter?

This is an exploratory extension of [I493 and I494](../2026-12-14_outgoing/README.md). I wrote down the [criteria](criteria.md) after launching the scan and before computing the deficits. The two forms and the line were already known.

### Criteria and controls

1. Require one book and one offset pair to supply at least 11 adjacent pairs of `qokeey` (Y) and 17 of `qokeedy` (D). Also check 10 and 16, the counts shared by three readings. Sum the positive shortfalls. A surplus of one form cannot replace the other. Keep settings missing at most one pair because an excerpt can have one free start.
2. On f108v.40 the first of three `qokeedy` is internal to the line. Require the actual incoming Latin difference. If the triple works, continue through `qotey` and two `qokeey` without restarting. This is a necessary local test. A match would still need to fit its surroundings and the entire text.
3. The primary rule allows an extra half-turn only on a repeated folded input letter. Immediately before the move, turn the inactive pointer by 0 or 34. Immediately afterwards, independently turn the pointer now inactive by 0 or 34. If the move switches rings, these can be two different pointers. Keep the four possible advances of the active input, both output rings, the I489 double-e transfer and the ban on silent moves. No extra movement occurs just because an output form repeats.
4. The wider rule allows any inactive-pointer displacement at those same two opportunities. It is an upper bound on a larger class of mechanisms. A match there cannot establish the half-turn rule.
5. Both rules get the project order `abcdefghilmnorstu`, a within-book shuffle of the folded letters (NumPy seed 140640), and the earlier order `adourgnmfstblcehi` on the unshuffled books. The last control preserves every adjacent equality and therefore the exact number and placement of extra choices. Each comparison spans 4,624 offset pairs times 25 separate Latin books.

### Counting and replay

Match a whole first copy forwards and a possibly clipped second copy backwards. Track the difference between pointer positions and the ring used last. At a zero letter difference expand the possible pointer gaps before and after the move. A half-turn adds 34 to the gap modulo 68 regardless of which pointer turns. The wider rule preserves just the last ring at these expansions. Intersect the two state sets at the second q. Count a given input index once per pair type. The free first input at book start may also take the zero-difference branch. Each site can choose its own incoming state and individual sites may require incompatible paths. All these relaxations favor the model.

No move writes an internal q, and each writes at least one character. The two D centers in a triple must therefore be at most seven inputs apart. For any possible first center of such a pair, the next candidate center must also be within seven, even if other possibilities intervene. The scanner records these neighbors for books with at least 15 D sites, the lowest count eligible after allowing a free excerpt start. Replay begins one to seven moves before the earlier center, always inside the book. A separate reader follows both pointers relative to the selected spoke and keeps only continuous paths. The prefix length includes any matched characters within the final move.

### Primary result

Each row covers 115,600 book and offset combinations. A count fit is only an upper bound. The triple and continuation must work on one path. See [the full report](report_run.txt).

| Half-turn on equal letters | Equalities in 3,654,824 letters | Smallest deficit for 11 Y and 17 D | Smallest deficit for 10 Y and 16 D | Full count fits at either threshold | Triple among eligible settings |
|---|---:|---:|---:|---:|---:|
| Project order | 94,377 | 11 | 9 | 0 | 0 |
| Shuffle | 282,089 | 11 | 10 | 0 | 0 |
| Alternate order | 94,377 | 0 | 0 | 1 | 0 |

An extra half-turn does create new local possibilities. Summed over the offset grid, the original inputs gain 538 Y and 2,539 D positions. The minimum joint deficit stays at the I493 value. Even with the one-start allowance, only the alternate order at (4,34) on the Latin Egerton 747 herbal survives either count screen. I496 checks that case.

### Wider control

Allowing arbitrary displacements at a doubled input gives many more count fits. The following table uses 11 Y and 17 D. Each row starts with 115,600 combinations. The replay columns include settings within one of the counts. Prefix lengths refer to the 38 raw characters from the first `qokeedy` through the final `qokeey` on f108v.40.

| Any displacement | Both counts | Within one | Three copies | Through qotey | Through both following qokeey | Longest prefix |
|---|---:|---:|---:|---:|---:|---:|
| Project order | 3,893 | 4,101 | 1,811 | 17 | 0 | 30 |
| Shuffle | 17,127 | 18,261 | 8,935 | 580 | 0 | 34 |
| Alternate order | 4,078 | 4,327 | 1,741 | 10 | 0 | 26 |

The reduced thresholds admit 4,390, 19,568 and 4,685 settings respectively within one. None gets through all 38 characters. The shuffle has almost three times as many trigger sites as the original input. The alternative alphabet controls that difference exactly. These are counts of settings on particular books, with no sampling interpretation.

Disabling the extra turn reproduces every one of the 231,200 original counts from I493. [Planted examples](plants_run.txt) test 18 short inputs under each of three rules. Both designated centers require an extra turn when choosing between the original and the half-turn reader. A deliberately constructed input reaches all 38 characters with both forward routines under all three rules.

## I496. What the last move forces

This exploratory check was chosen **after** the I495 result. The sole alternate-order count fit is the [project text of the Latin Egerton 747 herbal](../../period/latin_herbarium_egerton747.txt) at offsets (4,34). It allows 22 Y centers and 30 D centers. The same centers work without either extra turn. The nearest D centers are 682 letters apart, so a triple needing at most seven is already impossible.

[Alternate-order replay](alternate_run.txt) identifies a shortest witness for each distinct second-q input index. All 22 of 22 Y witnesses occupy letters 2 through 7 of the 22 occurrences of `quiactos` in the project tokenizer. Its initial q folds to c. This provides the incoming difference for `uiacto`. For the D centers the shortest witnesses have twelve spellings.

The [six-move paths](quiactos_run.txt) at a Y center share the first five outputs. They differ in the last move.

| Folded input after the initial c | u | i | a | c | t | o |
|---|---|---|---|---|---|---|
| Advance | 58 | 30 | 18 | 13 | 48 | 60 |
| First path | qokee | y | q | o | kee | yodal |
| Second path | qokee | y | q | o | kee | ydy |

Both paths supply `qokeeyqokeey`. The last move must also write `odal` or `dy`. The [exhaustive check](all_tails_run.txt) allows one to six moves per copy, up to 12 in total, with an optional turn before and after each equal-letter move. This covers all lengths under the nonempty emission rule. It finds 44 paths across 22 centers, all with two moves followed by four. None of those six input steps has a zero difference.

In the 11 manuscript Y pairs, read the raw characters immediately following the second y, ignoring dots and commas and stopping at a marked group or the end of the locus. Ten give enough unmarked text to decide whether either forced suffix fits. All ten reject both. On f108v.40, for example, the continuation starts `oted`. The remaining site f111r.20 is unknown under this rule. If the common initial l of the marked next group `l[ch:a]edy` is retained, it rejects both too.

**Delayed trigger control** After identifying this one setting, I moved the opportunity for optional turns one input later on the same book and alternate alphabet. Only the trigger mask wraps over the real differences. Both versions have 12,860 opportunities, with just 43 in common. All 22 Y centers and all 30 D centers stay at exactly the same indices in [the delayed run](lagged_run.txt). This comparison covers only (4,34) on this herbal. Every one of those centers was already available without extra turns.

This is a failed local match. It supplies no proposed translation of `quiactos`. More generally, a search that accepts a target ending inside a move can overcount compatible sites. The remainder of that move can be checked directly against the manuscript.

### Scope

The exclusion covers these 25 continuous inputs, the fixed offsets, alphabet and output rule in each run, and the specified movement at repeated letters. Other plaintexts, different starting conventions within the line, silent moves, different cuts and changes to the inscription readings remain open.

### Files and reproduction

Run from the repository root with the project Python environment and GCC with libstdc++. The temporary grids store the two offsets and one count per book, in corpus order for each of the three inputs. Mode 0 uses only the original books. Mode 34 permits optional half-turns. Mode 1 permits any angle. The report records SHA-256 digests of the grids. The temporary files stay in the working directory printed below.

```bash
cd data
D="$PWD/results/2026-12-14_double"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 -Wall -Wextra "$D/doubled.cpp" -o "$W/screen"
python3 "$D/controls.py" > "$W/controls"
python3 "$D/batch.py" "$W/screen" "$W/controls" qokeey 34 0 1
python3 "$D/batch.py" "$W/screen" "$W/controls" qokeedy 34 0 1
python3 "$D/plants.py" "$W/screen" "$W" > "$W/plants_run.txt"
python3 "$D/alternate.py" "$W" > "$W/alternate_run.txt"
python3 "$D/quiactos.py" > "$W/quiactos_run.txt"
python3 "$D/all_tails.py" "$W" > "$W/all_tails_run.txt"
python3 "$D/lagged.py" "$W" > "$W/lagged_run.txt"
python3 "$D/report.py" "$W" 34 1 > "$W/report_run.txt"
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
```
