# I519. Local input constraints survive arbitrary offsets, adjacent pairs do not exceed shuffles (exploratory, post hoc after I518)

```toml
date = 2026-12-15
name = "laws"
family = "astra"
what = "Four-character input constraints and their adjacency"
question = "Do consecutive forced starts cluster more than expected under group shuffles?"
measure = "Count adjacent singleton starts over 31,058 possible pairs"
null = "999 within-stretch group shuffles"
control = "All 136 states, matched deal, uniform and biased input panels"
script = "data/results/2026-12-15_laws/application.py"
verdict = "partly"
result = "2,627 trigger types imply only +4, +11 or +12. The manuscript has 15 adjacent pairs versus 15.85 shuffled, p = .824."
facts = ["I519"]
scripts = ["data/results/2026-12-15_laws/application.py", "data/results/2026-12-15_laws/laws.py", "data/results/2026-12-15_laws/plant.py"]
commit = "1de7db5f"
files = ["application_run.txt", "hits.tsv", "laws.tsv", "laws_run.txt", "plant_run.txt", "simulations.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) fixed at a4a871b0. The examples on f31v and f87r in [I518](../2026-12-15_ligature/README.md) motivated the search. Table implications and corpus counts answer different questions.

## A. What the reader implies

A window consists of four raw characters. The last must start a new move and its input difference modulo 17 must be identical across all paths for the window. Any of the 68 outer positions is allowed afresh at each move. There are 27 distinct outer head strings, including the empty string. The gap g is initially free. Given an inner slot j, the next gap is g − j for ring 3 or g + j for ring 4, modulo 68. Both are bijections. Thus for an incoming ring index l and outgoing index k (zero for 3 and one for 4), d = j + (k − l)g modulo 68. A ring change permits every residue. Staying on the same ring fixes d to the slot. This relaxation contains every fixed pair of offsets.

Enumerate suffixes ending at a boundary, and also exclude any case where a move could cross the proposed start. [Explicit expansion](laws_run.txt) at all 136 states confirms every classified window. [Catalogue](laws.tsv) lists all singletons, with a dash where that table lacks the law.

| Table | Distinct heads | Emissions | Readable windows | Forced starts | Unique d |
| --- | ---: | ---: | ---: | ---: | ---: |
| Drawn | 27 | 1,116 | 80,673 | 29,024 | 2,627 |
| Matched I510 deal | 26 | 1,000 | 63,272 | 19,872 | 333 |

The drawn table gives 924 laws for +4, 779 for +11 and 924 for +12. The deal gives only +11. There are 316 shared laws, 2,311 specific to the drawn table and 17 specific to the deal. No p value belongs to this enumeration.

## B. What the manuscript supplies

Use the 746 [I506](../2026-12-14_intersection/README.md) stretches admitted by arbitrary concatenation. All 746 admit connected paths with independently chosen heads. The selection favors the drawn inventory. Local implications also hold conditionally on any path for the same characters elsewhere. [Log](application_run.txt), [individual sites](hits.tsv) with zero-based positions in the joined stretch. The crosses flag refers to the four characters. The pair flag refers to the combined five.

| Table | Readable of 31,804 | Forced starts | Singleton sites | Stretches with at least two | Adjacent pairs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Drawn | 31,804 | 4,364 | 307 | 63 | 15 |
| Deal | 31,515 | 6,698 | 114 | 16 | 9 |

The 307 sites occupy 216 stretches, with 299 instances of +11, eight of +12 and none of +4. The 15 pairs in 14 stretches all give (+11,+11). Only three pairs cross a separator. Shuffled orders give 12 to 21 pairs, mean 15.854855 and upper p = .824. The primary excess test fails. The paired starts are necessarily consecutive moves but the text does not show excess adjacency over the shuffled groups.

[I497](../2026-12-14_anchors/README.md) and [I502](../2026-12-14_forcing/README.md) used longer context and fixed (13,32). [I503](../2026-12-14_offsets/README.md) varied offsets on selected text. The present windows can overlap those samples. Their counts cannot be added.

## C. Checks on known input

[Simulation log](plant_run.txt), [per-panel results](simulations.tsv). All 3,622 forced residues recovered the true move start and input difference on 100 length-matched panels written at (13,32). Uniform input gave a mean of 0.12 adjacent pairs and range 0–1. With half the input differences set to 11 and the rest uniform, the mean was 4.88, range 0–10. In 47 of 50 panels this exceeded the uniform 95th percentile of one. Across the 50 uniform panels, singleton counts were 157 for +4, 153 for +11 and zero for +12. These controls have a different vocabulary from the manuscript. They test correctness and sensitivity to a strong input bias. Neither establishes that the manuscript was made this way.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_laws"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/laws.py" "$W" > "$W/laws_run.txt"
python3 "$D/application.py" "$W" > "$W/application_run.txt"
python3 "$D/plant.py" "$W" > "$W/plant_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
