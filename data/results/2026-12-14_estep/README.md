# What the second e forces on the wheel

```toml
name = "estep"
date = 2026-12-14
family = "astra"
what = "Invert repeated e in the literal UNIT reader and test the input constraint on continuous Latin"
question = "Which input differences survive all possible cuts, copy choices and starting states?"
measure = "Forced spoke advances, compatible local paths and aligned Latin matches."
null = "A counterexample after k, separate checks of both neighbouring signs and 199 shuffled letter orders."
control = "Replay every candidate with absolute pointers. Compare unmarked transcription groups with cleaned groups and all four I484 fits."
script = "data/results/2026-12-14_estep/estep.py"
scripts = ["data/results/2026-12-14_estep/estep.py", "data/results/2026-12-14_estep/repair.py"]
commit = "596af4c3"
verdict = "partly"
result = "After t or o, every e after the first forces +11. Neither primary I484 fit can write tee. No Latin match to qoeeeety extends through both neighbours, a common result under shuffled orders."
facts = ["I485"]
files = ["estep_run.txt", "repair_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In this reader, `tee` and `oee` force a move 11 spokes forward from the last selected spoke. Each additional e repeats the move. This gives a necessary relation between adjacent **input** letters even when their identities are unknown. Both primary [I484](../2026-12-14_clear/README.md) fits violate it.

## Why the step is fixed

Use the I477 UNIT cuts with offsets 13 and 32. Consume one letter on every move, keep every emitted sign, allow all four copies and either ring, and let either end of a search window fall inside a move. The starting state can be any of the 136 relative positions and last-ring choices. The two pointers are also replayed in absolute coordinates.

1. Of 16,462 legal moves, 86 start their output with e. All write exactly `e` and finish on ring 4. In all 68 cases that also start on ring 4 the advance is exactly 11 modulo 68.
2. No single output contains `tee` or `oee`. If the first e is joined to its predecessor, the move must end with `te` or `oe`. All five such spellings finish on ring 4. If the first e is separate, step 1 puts the reader on ring 4 as well.
3. The second e must now begin its own move from ring 4. Step 1 applies again for all further e signs. The exhaustive check covers 327 local paths for `tee` and 1,188 for `oee`.

For `kee` there is a counterexample. Starting with both pointers together and ring 4 last, advance 52 and read `ke` on ring 3, then advance **27** and read `e` on ring 4. Only the third e in `keee` is forced to advance 11. An internal `ee` can also occur in outputs such as `dee` and `sheey`.

## How often the condition applies

The literal count uses numeric loci on registered pages of ZL3b-n.txt outside f57v. Split on dots and commas and retain only whole groups matching `[a-z]+`. Count runs inside these groups, without joining across written gaps. The comparison column uses the I484 cleaning and line filter, so the two samples differ in coverage as well as treatment of marks.

| Prefix | Literal runs of 2 / 3 / 4 e signs | Cleaned runs of 2 / 3 / 4 |
|---|---:|---:|
| t | 673 / 51 / 0 | 745 / 55 / 1 |
| o | 140 / 44 / 2 | 179 / 55 / 2 |
| k | 1,860 / 162 / 4 | 2,017 / 179 / 5 |
| d | 47 / 15 / 1 | 65 / 18 / 1 |

In 33,575 literal groups the t and o rows require 1,009 advances of 11, including 99 overlapping pairs and two triples. These are counts of required steps conditional on a successful reading. The triples occur in `oeeees` on f7r.3 and `qoeeeety` on f87r.13. On f86v3.11 the source contains `ytee{ch'}eey`. Removing the marked material creates the cleaned example of four e signs after t. No image reading is assumed.

## A local test for priority tables

Each move permits a set of starting digits in the I484 priority table. Intersect the sets whenever a path uses a table entry again. An empty intersection rules out that path. Otherwise each fitted digit outside the corresponding intersection needs one change. Minimize the number of changes over all paths separately for each spelling. A match is local and allows any incoming state.

For last ring 4 and difference 11 modulo 17, only priorities 0 and 1 allow `tee`. The two primary fits chose 4 and 6. The masked fits both chose 1.

| Window | Exact whole groups | Minimum edits to primary tables | Minimum edits to masked tables |
|---|---:|---:|---:|
| `oteey` | 126 | 1 / 1 | 0 / 0 |
| `qoteey` | 42 | 2 / 2 | 1 / 1 |
| `qoteedy` | 75 | 2 / 2 | 1 / 1 |
| `qoeeeety` | 1 | 3 / 4 | 2 / 2 |

Thus repairing the e choice alone cannot recover even the frequent `qoteedy` in the primary fits. The optimization in I484 scored class transitions with repeated e collapsed. These spelling checks supply constraints that score did not enforce.

## Can one small edit set recover the common spellings?

This follow-up uses the same two 32,768-letter Bacon samples and the same zero start as I484. For each of the four fits, enumerate every minimum change that admits `qoteedy`. Retain the tables also admitting `qoteey`, `oteey`, `oteedy`, `tee` and `oee` from independently chosen states. The minimum for the first form alone suffices in each fit. One shared example sets digit 6 at entry 14 (last ring 3, difference 14) and digit 0 at entry 28 (last ring 4, difference 11) in either primary table. The masked tables need only the former change.

| Starting fit | Joint minimum repairs | Candidate starts for qoteedy per repair, incoming state free |
|---|---:|---|
| Primary 0 | 6 | 1, 2, 0, 0, 0, 0 |
| Primary 1 | 5 | 0, 1, 0, 0, 0 |
| Masked 0 | 4 | 1, 0, 0, 0 |
| Masked 1 | 6 | 1, 0, 0, 0, 0, 0 |

All 136 states are reachable from the zero start in each repaired table with freely chosen input letters. To isolate the requirement on the input, take every path for `qoteedy` in each repaired table. Include the difference from the preceding input letter to the first move, using position zero before the first letter. Count distinct matching starts in that fit’s Bacon sample, allowing the incoming relative state to vary. Only five repairs have any candidates.

Finally replay the continuous input with the actual evolving state. None of the 21 repairs produces even one of the four longer common spellings. The shorter `tee` and `oee` do occur. These are exploratory checks of specific minimal changes on reused text. Other priority tables remain open.

## What survives in Latin

With one fixed 17-letter row, four e signs after o imply four consecutive input letters at positions x, x+11, x+22 and x+33 modulo 17. They are distinct in every ordering. The first e can share its move with earlier signs. In the project order `abcdefghilmnorstu`, 4,259 of the 4,701 matching four-letter windows in 25 books are `umet`. This includes word boundaries.

I checked the surrounding signs too. Each book is a separate continuous stream of folded Latin17 letters, 3,654,824 letters in all. Align on the input letter that emits the first e. Count each aligned position once even if multiple cuts work. The free column allows a new choice on each move. The table column requires a consistent I484 priority table within each path, potentially different at every site.

| Window | Free | Table | Shuffled orders with zero free matches out of 199 |
|---|---:|---:|---:|
| `oeeees` | 3,976 | 3,976 | — |
| `qoeeeety` | 9 | 7 | 71 |
| `yqoeeeety` | 2 | 0 | 174 |
| `qoeeeetys` | 7 | 7 | 87 |
| `yqoeeeetys` | 0 | 0 | 182 |

The local line on f87r.13 reads `keor.ckheey.shody.qoeeeety.s,chody.daiin`. Only the two `iumetlaf` sites extend left. Six `dsicaf` sites and one `uumetnu` site extend right. All six instances of `dsicaf` come from variants of *quod sic appellatur* in the same herbal. No site survives both neighbours. The wheel itself admits 133,717 paths for that longer window before restricting the input to the books.

**Limits** The two longer searches assume continuous operation across written gaps. A reset, a silent move, a different cut or a separate rule for expanding e can change the constraint. Most shuffled orders also give no two-sided match. The books are examples of Latin and the extension test is exploratory. None of the fragments is a proposed decipherment.

**Files** [Search and checks](estep.py) and [full log](estep_run.txt). The [repair enumeration](repair.py) has a [separate log](repair_run.txt). Reproduce from `data/` in the project environment. Site indices are zero-based in the folded book.

```bash
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
python3 results/2026-12-14_estep/estep.py
python3 results/2026-12-14_estep/repair.py
```
