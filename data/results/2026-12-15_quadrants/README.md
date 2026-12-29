# Pointing at letters in four quadrants (exploratory, post hoc after I524)

```toml
date = 2026-12-15
name = "quadrants"
family = "astra"
what = "Selecting an absolute copy on the 68-spoke wheel"
question = "Can one fixed order through the four quadrants preserve all readable seven-character windows starting at q?"
measure = "Sites lost among 4,088 readable windows, with starting state and first destination free"
null = "Same graphs on shuffled groups, matched wheel and unrestricted synthetic output"
control = "Clockwise plant and direct absolute position walks"
script = "data/results/2026-12-15_quadrants/report.py"
verdict = "partly"
result = "Of 4,088 readable sites the best cycle loses 61. The best connected five-arrow graph loses one. Shuffled groups also fit well."
facts = ["I525"]
scripts = ["data/results/2026-12-15_quadrants/reading.py", "data/results/2026-12-15_quadrants/report.py", "data/results/2026-12-15_quadrants/spoke_walk.py", "data/results/2026-12-15_quadrants/windows.py"]
commit = "66977da4"
files = ["reading_run.txt", "misses.tsv", "report_run.txt", "scores.tsv", "spoke_walk_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**The best four-quadrant cycle loses 61 of 4,088 readable sites at (15,52). On shuffled groups it loses 52 of 3,977.**

A person could point straight at the next letter. The analyst can measure the distance afterwards. These two descriptions of a move agree. The open question is which of the four physical copies to choose.

One possible path for `qokeedy` under the repeating order 1 → 2 → 3 → 4 starts at reader state 0. Positions inside a quadrant are numbered from zero. The initial letter and starting phase are free.

| Output of this move | Quadrant | Letter position within it | Absolute position | Inner ring and slot |
| --- | ---: | ---: | ---: | --- |
| qo | 1 | 12 | 12 | 4 / 0 |
| k | 2 | 12 | 29 | 4 / 17 |
| e | 3 | 6 | 40 | 4 / 11 |
| e | 4 | 0 | 51 | 4 / 11 |
| d | 1 | 1 | 1 | 4 / 18 |
| y | 2 | 14 | 31 | 4 / 30 |

The writer could see a letter at each of these positions. From the outside we can see two successive moves of 11 spokes, from 29 to 40 and on to 51. The first two destinations show how a repeated input letter could go to different copies. This is one possibility only. The reverse order also writes this string by a different path. [Direct walks](spoke_walk_run.txt) give concrete alternatives. No Latin assignments were assumed or recovered.

## The question and sample

[Criteria](criteria.md) fixed at 58db8abe. The [control specification](controls.md) followed the site count at 935039ef before any schedule scores. This is a separate question after [I524](../2026-12-15_latinbudget/README.md). It asks whether a shared schedule can write short passages at all. It makes no frequency prediction for the input or output. The continuous Latin assumption and random edge selection of I524 do not enter.

Take seven consecutive characters beginning at each q with enough following text in the joined [I520](../2026-12-15_headfilter/README.md) P stretches. A q always begins a move in these tables. The last move may continue beyond the seven characters. At (15,52) the unrestricted I504 reader admits **4,088 of 4,667 sites**, or 1,019 of 1,198 distinct strings. Of 1,839 sites within one transcribed group it admits 1,718. The 579 excluded sites include all 108 with a complete bench string (31 cth, 68 ckh, 7 cph, 2 cfh). The test cannot explain bench behavior.

For each window start with a free machine state and free first destination. At every further move the destination is one of 68 spokes, in four successive quadrants of 17. Keep the two ring choices and every possible input. Only the arrows between successive destinations are constrained. A shift in the origin is absorbed into the starting position. A global quarter rotation just relabels a schedule. The cycle order 1234 follows increasing indices, with no claim about the physical orientation of a historical device.

## What survives

Best coverage in each family, among the same 4,088 baseline sites. Each graph must be shared by all windows. A start can change for every window. Numbers in the right column concern the graph with smallest mask among ties in total coverage.

| Rule | Tested | Tied best | Sites lost | Lost within a group |
| --- | ---: | ---: | ---: | ---: |
| 1234 | 1 | 1 | 142 | 42 |
| 1432 | 1 | 1 | 705 | 239 |
| All cycles visiting each quadrant once | 6 | 4 | 61 | 18 |
| One arrow from each quadrant | 256 | 4 | 24 | 11 |
| One or two arrows from each | 10,000 | 2,004 | 0 | 0 |
| Five arrows, all quadrants mutually reachable | 108 | 4 | 1 | 1 |
| Six arrows, all quadrants mutually reachable | 688 | 120 | 0 | 0 |

[Scores](scores.tsv) give every cycle and the best by family across all 50,625 graphs with no empty row. A slash separates successive rows, e.g. 24/3/1/1 sends quadrant 1 to 2 or 4. Each bit at position 4i+j permits i+1 → j+1. The four winning cycles are rotations of 1243 on the wheel. The same four tie for first at all six settings, with 37 to 113 missed sites, and also win on the matched deal. [Misses](misses.tsv) include the first locus per string (zero-based character index in a joined stretch). For example 1234 loses `qolchee` at f77r.16.1 and twelve other sites. The reverse cycle loses all 75 `qoteedy` sites, including f26v.5.1.

**A caution about returning to a quadrant.** Five arrows suffice for full coverage in the original search. The representative 2/24/1/1 has no arrow to 3, so a walk could use 3 only at the start. After noticing this, I separately summarized the already scored graphs allowing every quadrant to reach every other one. These are the last two rows. The best five-arrow example consists of two loops.

```text
1 → 2 → 3 → 1
1 → 4 → 1
```

It loses only `qekeeey`, at f104r.27.1 index 39. In the [scan](../../scans/f104r.jpg) near the right end of the line between ar and qoparaiin I can see three small curves after k. I retained the transcription. Adding 1 → 1 admits this window too. No rule here decides which way to go at 1. Mutual reachability of the graph does not establish a continuous reading.

## Checks and limits

[Comparison](report_run.txt). Refit the same families under each control. Losses below are conditional on the respective unrestricted reader. The matched deal is one draw. Refitting on it gives the same four winning cycles and 696 misses.

| Panel | Readable / supplied | Best cycle loss | Best single-successor loss | Best connected five-arrow loss |
| --- | ---: | ---: | ---: | ---: |
| Manuscript | 4,088 / 4,667 | 61 | 24 | 1 |
| Shuffle groups within each stretch | 3,977 / 4,546 | 52 | 26 | 4 |
| I510 equal-length deal, manuscript | 4,057 / 4,667 | 696 | 201 | 69 |
| Synthetic, free choice | 1,000 / 1,000 | 2 | 1 | 0 |
| Synthetic, order 1234 | 1,000 / 1,000 | 0 | 0 | 0 |

Only 1234 among the six cycles recovered the entire planted panel. The fixed deal is the earlier matched control, with equal UNIT counts and protected items. Its scores differ substantially, but a single deal gives no significance estimate. The shuffle preserves within-group strings and changes which windows fit before a stretch ends. High coverage also occurs without a schedule. The best cycles miss more sites on real text than on the shuffle. A universal error-free four-cycle fails here. Occasional exceptions, changes of procedure and transcription errors remain unresolved.

[Enumeration](arrows.cpp) stores minimal arrow sets for each possible suffix, state and position within a quadrant. Rotate each continuation back to its actual destination quadrant. A superset of an already sufficient set can be discarded because it cannot admit another graph. [Scoring](report.py) then checks all graphs by inclusion. [Direct replay](spoke_walk.py) agrees on 26 types under eight graphs, using all absolute positions without pruning by arrow sets. The physical starts, paths, letters and rings need not agree across overlapping windows. This closes the short-window test.

## Separate reading note for f104r.27

This is a post hoc sensitivity check after the short-window test. No transcripts, graphs or scores above have changed. The [first group](https://voynich.rfox.eu/site/g/i/data/scans/f104r.jpg.html#f104r.27.10) may have an open o or an e after q. The [following group](https://voynich.rfox.eu/site/g/i/data/scans/f104r.jpg.html#f104r.27.11) has a possible r/s ambiguity. Retain all three e characters after k. The seven-character sample has 27 occurrences of qokeeey (including [f104v.44](https://voynich.rfox.eu/site/g/i/data/scans/f104v.jpg.html#f104v.44.6)) and one of qekeeey.

[Reading check](reading_run.txt). At (15,52), start freely once and require the complete pair without a gap, reset or final clip. The unrestricted reader admits all four alternatives. On graph 24/3/1/1 both second groups work alone. In sequence, both pairs starting with qekeeey fail at its final y. With qokeeey the reader reaches qopa but cannot append r. With s there is a complete path.

```text
output       q  ok  e  e  e  y | q  o  p  a  saiin
quadrant     4   1  4  1  2  3 | 1  2  3  1      2
spoke       53   0 64  7 18 48 |16 18 39 11     17
```

[Replay](reading.py) verifies the path from state zero against the original edge table. The last move emits saiin at ring 4, slot 6. The bar only marks the transcribed space. The readings were proposed after seeing the mismatch. Choosing a transcription because it fits the graph would be circular. An independent comparison with the same hand would be needed to decide the two characters.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_quadrants"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_inputbound:$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/windows.py" "$W"
g++ -std=c++17 -O3 "$D/arrows.cpp" -o "$W/arrows"
for a in 15 16 17 52 59 61 0; do
    "$W/arrows" < "$W/$a.in" > "$W/$a.masks"
done
python3 "$D/report.py" "$W" > "$W/report_run.txt"
python3 "$D/spoke_walk.py" "$W" > "$W/spoke_walk_run.txt"
python3 "$D/reading.py" "$W" > "$W/reading_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
