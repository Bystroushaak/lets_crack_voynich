# Which wheel states survive the whole line?

```toml
name = "anchors"
date = 2026-12-14
family = "astra"
what = "Prune wheel states in both directions, screen Latin starts and infer a repeated-letter pattern without choosing an alphabet order"
question = "Which states and input differences are necessary under the selected reader, and which Latin windows can supply them?"
measure = "Mandatory cuts, unique states and differences, surviving input starts and eleven-letter equality patterns."
null = "Six raw characters on each side, shuffled letters within each book and an alternative alphabet. Exact expected matches under shuffling."
control = "Replay with absolute pointers, retain known planted inputs and compare incremental assignment with equality patterns of complete flank paths."
script = "data/results/2026-12-14_anchors/atlas.py"
scripts = ["data/results/2026-12-14_anchors/anchor_paths.py", "data/results/2026-12-14_anchors/atlas.py", "data/results/2026-12-14_anchors/branch_order.py", "data/results/2026-12-14_anchors/cuts_at.cpp", "data/results/2026-12-14_anchors/independent.py", "data/results/2026-12-14_anchors/inputs.py", "data/results/2026-12-14_anchors/order_check.py", "data/results/2026-12-14_anchors/panel_report.py", "data/results/2026-12-14_anchors/queries.py", "data/results/2026-12-14_anchors/scan_starts.cpp", "data/results/2026-12-14_anchors/screen_f111.py", "data/results/2026-12-14_anchors/trace_run.py", "data/results/2026-12-14_anchors/trim.py", "data/results/2026-12-14_anchors/wheel.hpp"]
commit = "441c296f"
verdict = "partly"
result = "Among 57,024 internal positions in writable stretches, 185 require one wheel state and 932 require one input difference. On f111r.17, 157 candidate windows survive the core with a free alphabet order. None survives the flanks."
facts = ["I497", "I498", "I499"]
files = ["atlas_run.txt", "books.tsv", "branch_order_run.txt", "branches.tsv", "forced.tsv", "hits.tsv", "independent_run.txt", "order_check_run.txt", "panel_run.txt", "scan_run.txt", "screen_run.txt", "trim_run.txt", "witness_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** A continuous path can determine some hidden wheel states even with unknown input. The strongest result that survives a transcription comparison is on [f111r.17](https://simoneresearch.com/research/voynich/explorer/f111r/). Two possible sequences of ten moves there give two equality patterns on eleven input letters. The 25 Latin books have 157 matching positions under arbitrary alphabet orders. Preserving one order across the surrounding moves eliminates all 157.

All three tests are exploratory. [I489](../2026-12-14_length/README.md) had already selected mask 2 and offsets (13,32). I497 and I498 follow the [criteria](criteria.md) recorded before these scans. I499 follows up on two unusually long chains found by I497.

## Try it

Run from the repository root with the project Python environment. The first command shows mandatory boundaries. The second replays a hit from the panel. The third screens a new plaintext against the f111r.17 constraint while allowing any order of the 17 folded letters.

```bash
python3 data/results/2026-12-14_anchors/trace_run.py f111r.17.1
python3 data/results/2026-12-14_anchors/trace_run.py f18r.3.2 --book 0 --start 92259
python3 data/results/2026-12-14_anchors/screen_f111.py --file /path/to/latin.txt --list
```

The suffix after the second dot numbers unmarked stretches within the locus from one. Character cuts and folded input indices start at zero. Cut 33 means the boundary after 33 raw characters. The reader accepts a project book by index or name. To test a short proposed plaintext with the fixed reader, give `trace_run.py` the option `--letters` instead of `--book`. Supply the preceding letter too and use `--start 1` to constrain the first difference. A start at zero allows a free incoming difference. The file option reads a single UTF-8 stream and applies the project Latin17 fold after lowercasing. The project book option uses the model tokenizer.

## I497. A cut has to exist before its state can be unique

Use the [I489 reader](../2026-12-14_length/README.md) with both output rings, all advances and no silent moves. Each move consumes one letter. A state is twice the difference between pointer positions (ring 4 minus ring 3 modulo 68), plus one if ring 4 was used last. Advance d fixes the difference between consecutive letter positions modulo 17.

Take maximal unmarked lowercase stretches of `ZL3b-n.txt` outside f57v, joining across dots and commas. Stop at a marked group or the end of a locus. Leave e and i counts intact. A move can extend beyond either outer edge. At each internal cut, keep only moves that connect a reachable prefix to a writable suffix. Also test whether a longer move can cross the cut. In that case the cut cannot have a mandatory state, even when only one possible state is left among paths stopping there.

The reader admits 2,951 of 5,886 stretches, covering 59,975 of 166,239 raw characters. That is a serious limitation. A failed stretch is excluded from all internal counts, and a failure may concern the reading, the transcription or the model itself. The 2,951 admitted stretches have 57,024 internal positions.

| Constraint on those same positions | Entire stretch | At most six raw characters on each side |
|---|---:|---:|
| A move must end here | 14,815 | 14,026 |
| A cut is optional | 32,216 | 33,068 |
| Always inside a move | 9,993 | 9,930 |
| One mandatory relative state | 185 | 99 |
| One mandatory next input difference modulo 17 | 932 | 753 |
| One mandatory physical advance | 924 | 752 |
| One mandatory outgoing edge | 132 | 66 |

Ignoring moves crossing a cut would add 254 false singleton states in the full scan. In 530 stretches there is at least one forced state or difference. Among the 932 differences, 531 are +11. On f108v.40 the only forced difference is +3 at cut 9 between `daiinshee` and `al`. Either a or al can be emitted there. None of the 60 internal boundaries fixes a unique state.

The [absolute-pointer solver](independent_run.txt) agrees on 100 of 100 admissible and 100 of 100 inadmissible stretches, selected by hash within each class. It checks all internal state and advance sets on the admissible sample. On 100 planted 32-move paths, all 3,200 actual moves replay and all 3,100 internal move boundaries retain the true state and advance. Over 8,514 internal character positions on those plants the method forces just one state and eleven input differences. These are positive controls for retention. They do not model the distribution of scribal choices.

## I498. How many input starts survive?

From each length band 10–14, 15–19, 20–24 and 25–29, select the first four admissible runs in SHA-256 order of the run identifier. Each row below considers 16 runs times 3,654,824 positions across the 25 separate books. Keep the actual incoming difference except at the beginning of each book. A match may finish inside a move at the end of the observed run. Count each start once for a given run regardless of the number of paths.

| Input | Run and start pairs | Can emit first six characters | First six on a path that can finish with some input | Entire run with the actual input |
|---|---:|---:|---:|---:|
| Project alphabet | 58,477,184 | 2,527,289 | 1,386,833 | 2,941 |
| Within-book shuffle | 58,477,184 | 2,348,764 | 1,369,444 | 2,483 |
| Alternate alphabet | 58,477,184 | 2,644,472 | 1,460,629 | 7,172 |

The middle step applies the backward constraints without reading any further input after reaching the six-character threshold. The shuffle and the alternate order use [I495's input controls](../2026-12-14_double/README.md). Every whole match belongs to one of the four shortest runs. None of the twelve longer ones matches in any group. All 100 planted starts survive. Independent replay confirms all 12,596 reported hits across the three groups. These counts measure selectivity. They provide no preference for the original alphabet or evidence of a translation.

For example, the [first book at position 92259](witness_run.txt) admits an output `d | orcheyqokchol | es` for f18r.3.2. The material outside the bars is the unobserved part of the endpoint moves for this particular path. A longer observation must also fit those characters or use another path.

## I499. Two long chains and a free alphabet order

I selected the two longest maximal chains after I497. Link consecutive, completely visible, uniquely determined moves without counting starts nested inside a longer chain. There are 52 chains in 50 stretches, covering 132 forced moves. The longest has nine moves. The second has seven.

**Transcription sensitivity.** On [f70v1.12](https://simoneresearch.com/research/voynich/explorer/f70v1/) the project ZL3b text has `otchykey`. IT2a and RF1b have `oteeykey`. With only this substitution and the same outer limits, cut 55 goes from one state to nine. The nine forced edges between cuts 55 and 66 drop to zero. I therefore set that case aside. On [f111r.17](https://simoneresearch.com/research/voynich/explorer/f111r/) the three displayed transcriptions agree throughout the line. The readings share sources. Agreement reduces one concern and cannot establish the historical spelling.

**The two branches.** On f111r.17 the moves from cut 33 to cut 46 are forced. Through cut 49 the two possible paths for `eeycheykalchekee` differ only at the k. Both use a single input letter per move. Include the input immediately before the first move and assign it residue zero by rotating the whole alphabet. Add each advance modulo 17. Equal residues require equal letters, and different residues require different letters under any bijection.

| Branch | Advances | Pattern of the eleven folded letters |
|---|---|---|
| 0 | 11 11 6 36 56 8 36 41 11 11 | `ABCBDEFBEGH` |
| 1 | 11 11 6 36 56 8 36 57 11 11 | `ABCBDEFBABC` |

The symbols A through H are equality labels. For example, in the second branch the final three letters must repeat the first three. There are 3,654,574 eleven-letter windows in 25 books without crossing a book boundary. The project and alternate fixed alphabets each give zero core matches for either branch. With an arbitrary bijection, each candidate can initially choose its own key. It must keep that same key when extending in both directions.

| Constraint using viable edges of the line | Project 0 | Project 1 | Shuffled 0 | Shuffled 1 |
|---|---:|---:|---:|---:|
| Expected core matches under a within-book shuffle | 111.80 | 2.72 | 111.80 | 2.72 |
| Core from 33 to 49 | 147 | 10 | 119 | 3 |
| Extend to 30–49 | 80 | 5 | 66 | 2 |
| Extend to 30–51 | 41 | 1 | 27 | 2 |
| Extend to 27–54 | 0 | 0 | 0 | 0 |

Expected values use each book's folded letter histogram. For each distinct pattern symbol assign an unused letter, weighting by the falling factorial for its multiplicity. Divide the sum by the falling factorial for eleven draws from the book and multiply by the number of windows. The shuffled columns report one realized shuffle. No significance claim follows from these selected patterns.

[Two checks](order_check_run.txt) agree on each candidate at seven extensions. The first binds a letter when a move first encounters it and refuses collisions. The second enumerates possible left and right difference sequences and tests equality patterns of their concatenations. Both preserve ten deliberately planted full-line inputs per branch under random bijections. The [trim check](trim_run.txt) shows that the 34-character interval from 21 to 55 retains the same 1,289 live edges between cuts 27 and 54 as the entire 65-character line. This is the shortest such interval with at least one character on either side. The middle 27 characters alone were not assumed to impose those edges.

[I503](../2026-12-14_offsets/README.md) later found that 738 offset pairs admit the line and only (13,32) forces exactly this pair of patterns. The exclusion is for these 25 continuous inputs, the Latin17 fold, one fixed bijection per path and this reader. It leaves other plaintexts, a different wheel rule, resets, silent moves and transcription changes open.

## Files

- [forced.tsv](forced.tsv) records cuts with a unique mandatory state or input difference. A blank singleton field means more than one choice.
- [books.tsv](books.tsv) maps the 75 indices to books and controls. [hits.tsv](hits.tsv) gives the run, book index and zero-based folded start with no header. [Panel summary](panel_run.txt) and [per-book counts](scan_run.txt) give the denominators.
- [branches.tsv](branches.tsv) follows every original and shuffled eleven-letter candidate across seven extension tests. The first letter index is the input immediately preceding cut 33. Branches 0 and 1 are defined above.
- [Coverage and controls](atlas_run.txt), [branch details](branch_order_run.txt) and [standalone screening example](screen_run.txt) give the remaining measurements.

## Reproduction

Run from the repository root in the project environment with a C++17 compiler. The final comparison checks nine logs and four tables.

```bash
cd data
D="$PWD/results/2026-12-14_anchors"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 -Wall -Wextra "$D/cuts_at.cpp" -o "$W/cuts"
g++ -std=c++17 -O3 -Wall -Wextra "$D/scan_starts.cpp" -o "$W/scan"
python3 "$D/inputs.py" > "$W/raw"
"$W/cuts" < "$W/raw" > "$W/atlas"
python3 "$D/atlas.py" "$W/atlas" "$W/forced.tsv" > "$W/atlas_run.txt"
python3 "$D/independent.py" "$W/atlas" > "$W/independent_run.txt"
python3 "$D/queries.py" "$W/atlas" > "$W/cases"
"$W/scan" "$W/hits.tsv" < "$W/cases" > "$W/scan.log"
cp "$W/scan.log" "$W/scan_run.txt"
python3 "$D/panel_report.py" "$W" > "$W/panel_run.txt"
python3 "$D/branch_order.py" "$W" > "$W/branch_order_run.txt"
python3 "$D/order_check.py" "$W" > "$W/order_check_run.txt"
python3 "$D/trim.py" > "$W/trim_run.txt"
python3 "$D/trace_run.py" f18r.3.2 --book 0 --start 92259 > "$W/witness_run.txt"
python3 "$D/screen_f111.py" --book 0 > "$W/screen_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
