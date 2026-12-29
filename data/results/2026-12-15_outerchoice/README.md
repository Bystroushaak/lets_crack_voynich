# Choosing d or the tail of daiir by quadrant or ring (exploratory, post hoc after I507, I525 and I526)

```toml
date = 2026-12-15
name = "outerchoice"
family = "astra"
what = "A fixed selector at outer spoke 29"
question = "Can an absolute quadrant or an ordered ring pair select the reading of daiir on every visit?"
measure = "Coverage, repeated visits and gains under mandatory choices"
null = "Paired group shuffles, literal and variable tails, free choice ceiling"
control = "Planted repeated visits, earlier panel baselines and independent path verification"
script = "data/results/2026-12-15_outerchoice/report528.py"
verdict = "partly"
result = "Alternating air and aiir by quadrant reaches 892/2460, tying 25 other rules. It also reaches the shuffle ceiling. Ordered ring pairs reach 877."
facts = ["I528"]
scripts = ["data/results/2026-12-15_outerchoice/report528.py", "data/results/2026-12-15_outerchoice/select.cpp", "data/results/2026-12-15_outerchoice/supply528.py", "data/results/2026-12-15_outerchoice/validate528.py", "data/results/2026-12-15_outerchoice/witness528.py"]
commit = "ee6c3aec"
files = ["alternating.tsv", "changes.tsv", "f105r.tsv", "f66r.tsv", "paths.tsv", "report_run.txt", "rules.tsv", "supply_run.txt", "validate_run.txt", "witness_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**A fixed quadrant rule reaches the free-choice ceiling of 892 original stretches and 891 on shuffled groups.** The literal cut of daiir supplies only d and aiir, which together reach 767 original stretches. The larger test adds air and aiiir by hypothesis. For example, quadrants 1 and 3 can supply air and quadrants 2 and 4 can supply aiir, without having to count strokes anew at each visit. This shows feasibility and leaves the historical procedure unresolved.

The [project transcription](../../../scripts/box/sources/data/f57v_glyph_angles.tsv) records only double i runs on the active rings 1, 3 and 4. It does contain air in [dairal outside ring 1](../../../images/teorie/f57v_dairal_vsuvka.jpg) and in [oparairdly in the centre](../../../images/teorie/f57v_stred_sken.jpg). Neither inscription supplies a second literal reading at spoke 29 in this model.

## A discriminating row

On [f105r.20](https://voynich.rfox.eu/site/g/i/data/scans/f105r.jpg.html#f105r.20.5), find `ykair`, `paiir` and `airody`. All three endings must be produced in one connected walk. The table shows visits to outer spoke 29 in [one full path](alternating.tsv). Absolute positions run from 0 to 67 and quadrants from 1 to 4. All three visits go from ring 4 to ring 3 and move 13 spokes. The operator could simply point at a letter. The distance is what an observer measures.

| Group | Prior position | Destination | Quadrant | Outer reading |
| --- | ---: | ---: | ---: | --- |
| ykair | 21 | 34 | 3 | air |
| paiir | 18 | 31 | 2 | aiir |
| airody | 1 | 14 | 1 | air |

No reset occurs between groups. The first visible s is the last character of a clipped des. Free starting positions and clipped ends are built into the panel. This path does not require a fixed order of visits to the four quadrants or a Latin plaintext. The rule only decides which part to write once the operator arrives.

On this stretch 62 quadrant rules work, against none of the 256 rules indexed only by the ordered pair of rings. [Independent validation](validate_run.txt) checked every ring rule again. This example was selected after scoring. In [a second path](f105r.tsv) the first two special visits even share the same state transition 105 → 110 while their absolute destinations differ. The result is conditional on this transcript and this single added outer option.

## Design

[Criteria](criteria.md) at 3298cce6, [planted controls](plant.md) at c9a801d1 and [display note](display.md) at 936d51f3. The last note followed enumeration and preceded inspection of counts. The earlier [I507](../2026-12-14_outer/README.md) allowed a choice at each visit. This test makes each choice mandatory according to one shared table. It uses all 2,460 original [I506 panel](../2026-12-14_intersection/README.md) stretches of at least 30 characters and the existing paired group shuffles. The 161 original stretches previously blocked only by ir remain a separate subset. No corrections to the manuscript are introduced.

The UNIT cut of outer item 24 at spoke 29 is d | aiir. Use the I504 reader at (15,52), with one local change to 267 of its 16,258 edges. Keep each edge's inner reading and state update fixed. A digit 0 chooses d, 1 chooses air, 2 chooses aiir and 3 chooses aiiir. Only 0 and 2 are literal alternatives at this cut. The other lengths are hypotheses. The primary comparison has 16 rules per family, the wider one 256 including the literal rules.

* Q uses the quadrant of the absolute input destination, in order 1, 2, 3, 4. Starting positions are free per stretch. Simultaneously rotating the four assignments leaves coverage unchanged.
* R uses the incoming and outgoing rings, in order 33, 34, 43, 44. Both families leave all letters and copy choices available. These are separate from the schedules tested in [I527](../2026-12-15_cycledeals/README.md).

For example 2110 reads aiir, air, air, d on successive quadrants under Q. Under 1212 the d choice is absent at this spoke. The earlier 746 readable stretches each have a path avoiding this spoke entirely. That is why dropping d there need not lose any of them.

## Results

[Full report](report_run.txt), [every rule](rules.tsv), [gains and losses by locus](changes.tsv). The ceiling permits any allowed reading on each visit. Ties count all four-digit tables before identifying rotations.

| Panel | Choices | Baseline | Ceiling | Best Q (ties) | Best R (ties) | Require repeated visits |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Original | Literal | 746 | 767 | 767 (15) | 767 (8) | 0 |
| Shuffle | Literal | 743 | 768 | 768 (15) | 768 (8) | 0 |
| Original | Vary i | 746 | 892 | 892 (26) | 877 (16) | 33 |
| Shuffle | Vary i | 743 | 891 | 891 (34) | 880 (4) | 34 |

Literal aiir adds 21 original stretches. Each can use a single visit to the spoke. Free starting phase lets any quadrant containing the literal tail work, so the literal data alone cannot distinguish the arrangements. With the wider spelling choice 113 additional stretches need only one visit and 33 need at least two. Q reaches all 146 gains. The best R reaches 131. Of the 33 repeats, only f105r.20.1 fails under every R table considered individually. The best shared R rule 0210 covers 25 of the 33. The 871 stretches containing a complete bench string on each panel remain excluded.

[Replay checks](witness_run.txt). There are seven Q winners up to rotation with varying i. All 26 winning labeled Q assignments also win on the shuffle. The attractive alternating rule 1212 is an illustration picked afterwards. On [f66r.58](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.58.1), [rule 2110](f66r.tsv) supplies aiir in dsholdaiir and air in shekair. There are also 16 viable ring assignments on that stretch. The separate manual r/n uncertainty at the first ending remains unchanged.

## Verification and limits

The [backward solver](select.cpp) tracks admissible assignments at each of 68 possible previous positions. For each matching emission intersect the continuation with the assignments allowing that reading, then take the union over moves. A distinct recurrence tracks the fewest visits under free choice. In [paths.tsv](paths.tsv), −1 denotes impossible. In Q and R bit j corresponds to the four base-four digits of j, least significant digit first. [Position checks and independent replay](witness528.py) verify the original and shuffled baselines by folio parity. A separate position-set solver checks all 33 repeated cases for Q 2110 and R 0210. The I507 liberal paths agree at all 161 loci under both spelling ranges.

All 40 paths per planted rule survive their own rule. Different assignments offering the same set of spellings lose at least one path in each of the four controls. Thus the procedure can detect some rule differences on deliberately dense repeat visits. It does not establish that the real text singles out the alternating choice, predicts unseen i counts, or requires the actual position of daiir. The original placement was not unusually successful in I507. This closes the fixed-selector test.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_outerchoice"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_outer:$PWD/results/2026-12-15_uncertainty:$PWD/results/2026-12-15_quadrants:$PWD/results/2026-12-15_inputbound:$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/supply528.py" "$W" > "$W/supply_run.txt"
g++ -std=c++17 -march=native -O3 "$D/select.cpp" -o "$W/select"
"$W/select" < "$W/problem" > "$W/paths.tsv"
python3 "$D/report528.py" "$W" > "$W/report_run.txt"
python3 "$D/witness528.py" "$W" > "$W/witness_run.txt"
python3 "$D/validate528.py" "$W" > "$W/validate_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
