# Quadrant cycles on 199 fresh matched wheels (exploratory, post hoc after I525 and I526)

```toml
date = 2026-12-15
name = "cycledeals"
family = "astra"
what = "Cycle loss and layout controls"
question = "How often do fresh matched deals lose as few readable q sites as the drawn wheel?"
measure = "Fraction of initially readable sites lost after fitting the best of six cycles"
null = "199 within-ring permutations of equal UNIT length under the I510 restrictions"
control = "Shared baseline, type weights, shuffled groups, planted and free panels, independent replay"
script = "data/results/2026-12-15_cycledeals/count527.py"
verdict = "partly"
result = "37 fresh deals beat the drawn conditional loss of 61/4088. Fixed 1234 gives four better and one tie as a secondary comparison."
facts = ["I527"]
scripts = ["data/results/2026-12-15_cycledeals/check527.py", "data/results/2026-12-15_cycledeals/count527.py", "data/results/2026-12-15_cycledeals/draw.py", "data/results/2026-12-15_cycledeals/maps.cpp", "data/results/2026-12-15_cycledeals/panels527.py", "data/results/2026-12-15_cycledeals/verify527.py"]
commit = "a16bf7f4"
files = ["check_run.txt", "count_run.txt", "deals.tsv", "scores.tsv", "type_scores.tsv", "verify_run.txt", "words.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**The contrast with the first deal does not hold as a rare result in 199 fresh deals.** With the order refitted on each layout, 37 new layouts lose a smaller fraction of readable sites than the drawn wheel. The drawn result is 38th of 200 including itself. The first deal's loss is worse than 165 of the 199 fresh values or tied with them.

## Design

[Criteria](criteria.md) at 88433ae9 and [secondary checks](secondary.md) at e311073d, before generating deals. We already knew 61/4,088 versus 696/4,057 from [I525](../2026-12-15_quadrants/README.md). The old control is separate. Keep (15,52), the existing reading rule, all 4,667 seven-character q windows, arbitrary initial states and first destinations, and both ring choices. Every subsequent destination must follow one global cycle across four quadrants of 17. Refit all six cyclic orders per layout, counting a site once if any path survives. Free starts allow four of the orders to coincide under rotation. Results concern this chosen reader and local sample only.

[Sampling](draw.py) follows the exact I510 comparator from [deal.py](../2026-12-15_icount/deal.py). Move whole inscriptions within each ring and UNIT count, retaining fixed cuts, marks, ring 4 index 8 and outer items containing i. Their neighbors and angular positions can change. The general box.wheel.dealt_items procedure matches SIGN counts and remaps angles, so it would change this comparison. Apply the original length and nine-source acceptance screen at (13,32), then score at (15,52). Fresh layout j uses seed 527000+j and accepts the first qualifying permutation. There were 8,651 attempts across 199 draws, at most 170 per draw. Seed 151511 reproduces the old comparison exactly at trial 9.

## Results

[Counts](count_run.txt) and [all fits](scores.tsv). B is readable without a quadrant rule and C under the best order. The primary ranking compares (B−C)/B by exact cross multiplication. A zero denominator receives loss 1 as specified in advance. The last column includes ties.

| Measure | Drawn | Old deal | Fresh median | Fresh at least as favorable |
| --- | ---: | ---: | ---: | ---: |
| Baseline B | 4,088 | 4,057 | 4,068 | 36 |
| Retained C | 4,027 | 3,361 | 3,872 | 22 |
| Best cycle loss | 1.49% | 17.16% | 3.93% | 37 |
| Best cycle loss by type | 3.43% | 15.19% | 6.00% | 22 |
| Fixed 1234 loss | 3.47% | 29.78% | 10.60% | 5 |
| Best single-successor map loss | 0.59% | 4.95% | 1.49% | 20 |

The primary plus-one fraction is **0.190**. The predeclared .05 criterion is unmet. On the common baseline of each pair of layouts, the drawn wheel retains more sites in 140 pairs and fewer in 37, with a median advantage of 50 sites over the full 199. The 22 remaining pairs have no common sites. Their controls have no legal edge beginning with q. This was checked directly against the generated edge tables. Among controls with a nonempty baseline, 37 of 177 do better. The 108 bench sites fail on every baseline.

The fixed forward order merits a separate observation. Four controls improve on its loss and one ties, giving 6/200 including the drawn wheel. This is a secondary comparison with no correction for other measures or earlier settings. The order itself loses 142 sites, more than the 61 lost by the best order. Among fresh layouts, 166 have the same four rotated winners as the drawn wheel, 11 prefer 1234 and 22 have no readable q sites. The repeated appearance of the same four winners does not identify a historical schedule.

## Controls

Shuffling groups within stretches gives the drawn wheel a loss of 52/3,977 (1.31%). There are 26 better fresh controls. The real minus shuffled loss difference gives a lower-tail fraction of .640. The original ordering of groups does not explain the apparent advantage. The shuffle preserves many spellings.

The drawn wheel recovers all 1,000 planted sites only under 1234 among cycles. It ranks first against the fresh controls, as required. Fresh control 1 scores 47/199 against the remaining controls including itself. The calibration passes. But the free synthetic panel, also written on the drawn wheel, gives the drawn wheel first place too (998/1,000 retained). The comparison can detect layout compatibility without detecting whether a cycle was actually followed.

## Audit

[Permutations](deals.tsv) give source item indices in destination order. Layout −1 is drawn, 0 the old deal, and 1 through 199 are fresh. [Map search](maps.cpp) keeps the 256 possible deterministic successors as bits at each of 68 absolute positions. A suffix admits a map if a matching move and its continuation both allow it. Unrestricted feasibility is tracked separately. [Independent check](check_run.txt) repeats all 1,198 manuscript types on fresh layout 1 under all six cycles and unrestricted movement with the [I526 solver](../2026-12-15_uncertainty/readability.py).

[Panel weights](words.tsv) and [per-type results](type_scores.tsv) support a short reproduction. Each hex pair represents one layout in the order above. From least to most significant bit the entries denote unrestricted feasibility, cycles 1234, 1243, 1324, 1342, 1423, 1432, then the best single-successor map fitted to real sites. Its four digits in map_rule are the next quadrant for quadrants 1 through 4. [Verification](verify_run.txt) recomputes 1,005 rows and shared baseline fits. To verify the saved counts with the standard library from the repository root, run `python3 data/results/2026-12-15_cycledeals/verify527.py`.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_cycledeals"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_uncertainty:$PWD/results/2026-12-15_quadrants:$PWD/results/2026-12-15_inputbound:$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/panels527.py" "$W"
g++ -std=c++17 -march=native -O3 "$D/maps.cpp" -o "$W/maps"
python3 "$D/draw.py" "$W" -1 9
for i in $(seq 10 10 190); do
    python3 "$D/draw.py" "$W" "$i" "$((i+9))"
done
"$W/maps" "$W" -1 1
for i in $(seq 2 12 158); do
    "$W/maps" "$W" "$i" "$((i+11))"
done
for i in 170 180 190; do
    "$W/maps" "$W" "$i" "$((i+9))"
done
python3 "$D/check527.py" "$W" > "$W/check_run.txt"
python3 "$D/count527.py" "$W" > "$W/count_run.txt"
python3 "$D/verify527.py" "$W" > "$W/verify_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
