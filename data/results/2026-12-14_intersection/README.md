# Which long stretches can the f57v reader write?

```toml
name = "intersection"
date = 2026-12-14
family = "astra"
what = "Intersect possible wheel settings across long stretches and trace the common failures to individual spellings"
question = "Can the same two offsets account for most of the manuscript panel, and how much could changing them at every move recover?"
measure = "Exact coverage, rank, transfer to other folios, paired excess over shuffling and minimal forbidden substrings."
null = "Shuffle the groups of each stretch once, scan the same settings, select on one folio parity and score on the other."
control = "Generate a matching panel with known offsets. Check previous admission masks, explicit deletions and independent substring counts."
script = "data/results/2026-12-14_intersection/report_grid.py"
scripts = ["data/results/2026-12-14_intersection/audit.py", "data/results/2026-12-14_intersection/batches.py", "data/results/2026-12-14_intersection/bounds.py", "data/results/2026-12-14_intersection/check_grid.py", "data/results/2026-12-14_intersection/grid.cpp", "data/results/2026-12-14_intersection/panel.py", "data/results/2026-12-14_intersection/report_grid.py"]
commit = "7d4230fa"
verdict = "no"
result = "Six pairs cover the same 746 of 2,460 stretches. Even unrestricted concatenation leaves the same 1,714 failures. The most frequent obstacles involve i and bench gallows."
facts = ["I504", "I505", "I506"]
files = ["audit_run.txt", "blockers.tsv", "bounds_run.txt", "check_grid_run.txt", "controls_run.txt", "grid.tsv", "intersection_run.txt", "panel_run.txt", "per_run.tsv"]
data_in_git = true
filled = "14 Dec 2026"
```

**Changing offsets alone cannot repair this reader.** Six settings already write every long stretch that the move vocabulary permits. Even allowing any sequence of its 1,116 distinct emissions leaves the same 1,714 stretches out. The model has a very specific blind spot. All 52 emissions containing `i` use it inside `aiin`. The table has no way to write `ain` or `ir`, even across moves.

## I504. Shared offsets (exploratory)

The [criteria](criteria.md) and [input inventory](panel_run.txt) were committed at `c833ede6` before scanning. Include all 2,460 unmarked stretches of 30–180 raw characters outside f57v, on 186 pages. Concatenate consecutive groups matching `[a-z]+` within each locus of ZL3b-n. Dots and commas carry no wheel instructions. Marked groups interrupt a stretch. No prior success with this reader is required.

Follow [I503](../2026-12-14_offsets/README.md) with the UNIT cut, mask 2, the same handling of unreadable slots and no empty moves. After ring 3 or 4, respectively, offset a or b determines which outer head is read. The state records the gap modulo 68 and the previous ring. Try all 68 advances and both destination rings. This allows every input difference modulo 17, including zero. A path may start and finish inside emissions. Require continuous motion within a stretch and allow an independent start for every stretch. Even a poor plaintext is allowed. Imposing any plaintext restriction can only reduce coverage.

| Test | Best out of 2,460 | Pairs tied | Pairs above half | At (13,32) | Rank of (13,32) | Best shuffled |
|---|---:|---:|---:|---:|---:|---:|
| Exact | 746 | 6 | 0 | 721 | 177 | 746 |
| Drop at most one observed character | 1,244 | 5 | 114 | 1,166 | 482 | 1,246 |

The exact winners are (15,52), (16,52), (17,52), (52,52), (59,52) and (61,52). Their admitted sets are identical because their union over the **entire grid** also contains only 746 stretches. Each attains the maximum for every hand, with 140/444, 275/839, 264/1,002, 48/122 and 19/53 respectively. The sensitivity test joins the states across the deletion. At (13,32) this rescues 445 stretches, at (15,52) it rescues 497. It cannot simulate a missing glyph in the transcription. An EVA character can also be part of a larger glyph.

See [counts](intersection_run.txt), [all settings](grid.tsv) and [support per stretch](per_run.tsv). In the grid, suffixes 0 and 1 mark even and odd folios. The stretch table counts admitting settings.

## I505. Selection on separate folios (exploratory)

On 2,460 simulated stretches of the same lengths, using contiguous folded Latin differences and uniform legal choices, only the true pair (13,32) passes all. The runner-up reaches 2,456. This checks recovery for one known writer.

Select on all pages of one numerical folio parity, then score the fixed pair on the other. The paired score subtracts the number of successes on a single within-stretch shuffle. Include repeated groups and unchanged orders.

| Training folios | Criterion | Selected | Other half | Shuffled there | Paired excess | One-sided p |
|---|---|---|---:|---:|---:|---:|
| Even | Coverage | (12,52) | 334/1,147 | 335 | −1 | |
| Odd | Coverage | (2,52) | 408/1,313 | 408 | 0 | |
| Even | Excess | (49,64) | 293/1,147 | 281 | +12 | 0.1322 |
| Odd | Excess | (37,30) | 328/1,313 | 317 | +11 | 0.1453 |

Coverage correlates at 0.986751 across the halves, paired excess at 0.163727. The training coverage maxima include nine and fifteen ties. Report the first pair lexicographically. Six pairs maximize coverage in both halves. No pair passes the [predefined conditions](criteria.md). The sign tests flip all paired differences on a folio together. They assume independent symmetric folio contrasts and use one shuffle per stretch. Neither direction clears 0.05. With one deletion allowed, the corresponding exploratory p values are 0.0284 and 0.5830. The effect fails to repeat in the opposite direction. This comparison has limited sensitivity to small order effects. See [controls including deletion sensitivity](controls_run.txt).

## I506. What survives unrestricted motion? (exploratory, post hoc after I504–I505)

The [follow-up](bounds.md) keeps exactly the same observations. At each step a free offset may select any outer head. Taking the union of those moves preserves both pointers through the relative state. Dropping that constraint too gives a dictionary of complete emissions with arbitrary concatenation and the same clipping at the two ends.

| Rule | Original blocked | Shuffled blocked |
|---|---:|---:|
| Fixed original winner (15,52) | 1,714 | 1,717 |
| Choose a fixed pair separately per stretch | 1,714 | 1,714 |
| Choose new offsets at each move | 1,714 | 1,714 |
| Concatenate any emissions | 1,714 | 1,714 |

The [nesting check](bounds_run.txt) tests membership for each stretch. A minimal blocker fails under arbitrary concatenation but passes after removing either end character separately. This suffices because every substring of an admitted string is admitted. Of 4,431 overlapping blocker occurrences, 4,422 fall within groups and nine cross joins. Every rejected original contains at least one internal blocker. Shuffling preserves all such occurrences.

| Raw form | Within groups | Stretches containing it within groups | Dictionary can write it |
|---|---:|---:|---|
| `ain` | 1,168 | 802 | No |
| `aiin` | 2,475 | 1,464 | Yes |
| `aiiin` | 83 | 77 | No |
| `ir` | 475 | 395 | No |
| `ckh` | 559 | 467 | No |
| `cth` | 444 | 390 | No |
| `cph` | 103 | 90 | No |
| `cfh` | 33 | 33 | No |

For example, f1r.2 has `ckhar`, `kair` and two instances of `cthar`. On f1r.8 the group `dain` contains the forbidden `ain`. These readings are unmarked in ZL3b-n. This checks the transcription only. On the panel, 1,139 bench forms account for 2,278 overlapping blockers because `ckh` contains both `ck` and `kh`, and likewise for the other three. Only 54 occurrences are single-character blockers.

Of the 1,714 failures, 400 contain only `ain` or `iii` blockers, 417 only blockers inside bench forms, and 252 both with nothing else. Together these make 1,069. Adding `ir` brings the total to 1,381. These are counts of known obstacles. A change to the move table can expose new obstacles or change the allowed paths. The data do not establish that the spellings represent equivalent symbols, silent moves or errors.

[All 42 blockers](blockers.tsv) include affected stretches by hand and section, zero-based position in the first example, and overlapping counts in 5,917 unmarked stretches of all lengths including f57v for the book column only. The [direct string audit](audit_run.txt) checks frequencies independently and reports disjoint categories. The [reference checks](check_grid_run.txt) compare the earlier admission masks and try 7,496 individual deletions in the older Python reader.

## Reproduction

From the repository root with the project Python environment, NumPy and a C++17 compiler. The scratch matrix has one row per setting, ordered by a then b. In each row the original, shuffled and positive panels use codes 2 for exact, 1 for rescued and 0 for rejected. Only exact reading is tested on positives.

```bash
cd data
D="$PWD/results/2026-12-14_intersection"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/panel.py" > "$W/panel_run.txt"
python3 "$D/panel.py" input > "$W/input"
g++ -std=c++17 -O3 -Wall -Wextra "$D/grid.cpp" -o "$W/grid"
python3 "$D/batches.py" "$W"
python3 "$D/check_grid.py" "$W" > "$W/check_grid_run.txt"
python3 "$D/report_grid.py" "$W"
python3 "$D/bounds.py" "$W" > "$W/bounds_run.txt"
python3 "$D/audit.py" "$W" > "$W/audit_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
