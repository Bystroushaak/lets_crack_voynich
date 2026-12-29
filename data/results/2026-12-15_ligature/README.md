# I518. Four bench expansions admit many paths, but coverage does not recover the rule (exploratory, post hoc after I506 and I510)

```toml
date = 2026-12-15
name = "ligature"
family = "astra"
what = "Bench gallows as written ligatures on complete paths"
question = "Do fixed ligature expansions recover stretches and constrain the move that writes the gallows?"
measure = "Complete-stretch coverage and d modulo 17 masks at each gallows"
null = "One within-stretch group shuffle, unrestricted concatenation and bare insertion controls"
control = "Independent probability reader, known legal paths and a post hoc all-offset scan"
script = "data/results/2026-12-15_ligature/report.py"
verdict = "partly"
result = "At (13,32) X admits 405 of 417. At (61,52) every rule admits all 417 even shuffled. Only one planted rule wins uniquely. Two local identities survive as conditional model constraints."
facts = ["I518"]
scripts = ["data/results/2026-12-15_ligature/calibrate.py", "data/results/2026-12-15_ligature/grid_input.py", "data/results/2026-12-15_ligature/grid_report.py", "data/results/2026-12-15_ligature/ligature.py", "data/results/2026-12-15_ligature/report.py", "data/results/2026-12-15_ligature/verify_laws.py", "data/results/2026-12-15_ligature/verify_masks.py", "data/results/2026-12-15_ligature/all_offsets.cpp"]
commit = "e90ae047"
files = ["calibrate_run.txt", "grid_report_run.txt", "masks.tsv", "offsets.tsv", "report_run.txt", "union.tsv", "verify_laws_run.txt", "verify_masks_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) and [supplement](supplement.md) were written before scoring. The offset scan and short identities followed the results. This test substitutes an output for each cXh, X in ktpf. [I510](../2026-12-15_benchchain/README.md) instead used silent shifts of the gap. A shift by 34 and a shift by zero coincide modulo 17. These measurements of an emitting move cannot confirm or contradict the silent shift assignments.

## Coverage

Use the [I506](../2026-12-14_intersection/README.md) panel with every obstruction inside a bench. It contains 417 stretches of at least 30 original characters, 565 benches and 1,611 bare gallows. Keep one rule for an entire stretch and every other character unchanged. Permit clipping at either end. [Full report](report_run.txt) includes denominators by hand, singleton distributions by letter and counts after dropping non-P loci.

| Reading | (13,32) | Same groups shuffled | P only out of 400 | Hand 1 / 141 | Hand 2 / 137 | Hand 3 / 103 | (15,52) descriptive |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| X | 405 | 400 | 389 | 137 | 130 | 103 | 415 |
| Xe | 400 | 398 | 384 | 134 | 130 | 102 | 414 |
| eX | 375 | 375 | 358 | 117 | 126 | 98 | 415 |
| eXe | 350 | 348 | 335 | 105 | 120 | 95 | 414 |
| Omission | 410 | 407 | 394 | 139 | 134 | 103 | 416 |
| ch | 303 | 313 | 291 | 116 | 84 | 74 | 416 |

X is the selected best of four at the primary offsets. Omitting the bench admits even more. The I385 directional comparison has smaller losses for adding an initial e in hands 2 and 3. For eXe versus Xe the losses are 29, 10 and 7 stretches in hands 1, 2 and 3, for eX versus X they are 20, 4 and 5. All are losses. This does not establish a ligature reading. Free concatenation of the 1,116 emissions admits all 417 for every replacement. The 721 and 746 previously admitted stretches do not change. No rule repairs the 252 with additional ain or iii obstructions, or any of 421 stretches with other obstructions after replacing 565 bare gallows.

[Calibration](calibrate_run.txt) uses a legal walk at (13,32) to supply hidden blocks, connecting them by legal edges and extending both ends. For each rule use the same sample of 100 manuscript lengths and counts (4,780 characters and 150 benches). All known central residues survived. Only X won uniquely, by one stretch. When eXe was planted all four readings admitted all 100. The construction samples feasible paths, without a claim about a historical distribution of inputs.

## Possible input differences

For each gallows take the bitwise union of 1 shifted left by d modulo 17 over complete paths. Bit zero denotes residue 0. A zero mask denotes no path. [Per-model masks](masks.tsv) record both the whole stretch and the isolated group. Uppercase denotes a bench. Positions and gallows indices start at zero. [A second implementation](verify_masks_run.txt) checked all 17,408 site and model pairs using independently clipped substring tables and the I508 probability reader.

[Union across eight models](union.tsv) leaves all 17 possibilities at 324 benches, none at f55r.8.1 and just one at two benches. Both survive exclusion of non-P loci. The isolated-group union can include models already excluded by the rest of the stretch. On f31v.6 the two surviving models each force 12 even within the group. On f87r.2 the four surviving models give {1,4} in the group and only 4 in the full stretch. Neither example has a path at (13,32).

## Post hoc sensitivity and local identities

[Grid plan](grid_notes.md), [summary](grid_report_run.txt), [full grid](offsets.tsv). At (61,52) every reading admits all 417 in both orders. The counts below are numbers of settings among 4,624. Thresholds include ties.

| Rule | Perfect | At most one miss | At most three misses | Perfect shuffled |
| --- | ---: | ---: | ---: | ---: |
| X | 9 | 15 | 33 | 8 |
| Xe | 7 | 14 | 28 | 7 |
| eX | 7 | 13 | 25 | 10 |
| eXe | 4 | 11 | 28 | 9 |

Both bench singletons widen to all 17 residues over all offsets. [The overlap check](verify_laws_run.txt) explains two more specific observations.

* In f87r.2, the p of cphecthy follows m or me in the expanded stream and is followed by e. All 1,472 admissible offset pairs force **d = b + 3 modulo 17** for that move. After m or me the previous ring is 4. The only possible outer heads containing p are p at slot 37 and pch at 38. The next e excludes pch. Thus d uses the second offset b and slot 37. All six I504 settings have b = 52, hence the value 4.
* The bare f in cheef on f31v.6 has **d = 12 modulo 17** at all 637 admissible pairs. Even allowing any head per move, the suffix hee forces previous ring 4. The next f in heef must be a one-character emission, from ring 4 slot 12. Staying on ring 4 cancels the gap. This is a different site from the bench in checfhy. It is an implication of the reader, independent of how often the input letters occur.

These are restrictions on differences conditional on a path through this wheel. No absolute input letters or historical use of the mechanism follow.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_ligature"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/report.py" "$W" > "$W/report_run.txt"
python3 "$D/verify_masks.py" "$W" > "$W/verify_masks_run.txt"
python3 "$D/calibrate.py" > "$W/calibrate_run.txt"
g++ -std=c++17 -O3 -Wno-return-type "$D/all_offsets.cpp" -o "$W/grid"
python3 "$D/grid_input.py" > "$W/input"
"$W/grid" 0 2312 < "$W/input" > "$W/raw_grid"
"$W/grid" 2312 4624 < "$W/input" >> "$W/raw_grid"
python3 "$D/grid_report.py" "$W" > "$W/grid_report_run.txt"
python3 "$D/verify_laws.py" "$W" > "$W/verify_laws_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
