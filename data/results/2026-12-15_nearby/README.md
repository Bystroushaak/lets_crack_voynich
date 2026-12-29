# I517. Nearby i lengths help slightly but the two-hand criterion fails (exploratory, post hoc after I514–I515)

```toml
date = 2026-12-15
name = "nearby"
family = "astra"
what = "Distance-weighted prediction from different stems on other lines"
question = "Can a smooth local rate improve over a page rate with the same sources?"
measure = "Leave-line-out gain per terminal n token in bits"
null = "Reorder whole lines and separately reassign lengths within stem and paragraph-start status"
control = "Reversal, direct counts, omit each folio, constant, step and AR plants"
script = "data/results/2026-12-15_nearby/nearby.py"
verdict = "partly"
result = "Both gains are small and positive. The stem shuffle in hand 2 falls short of the required joint result."
facts = ["I517"]
scripts = ["data/results/2026-12-15_nearby/nearby.py", "data/results/2026-12-15_nearby/verify_nearby.py", "data/results/2026-12-15_nearby/fast.cpp"]
commit = "b9b155f2"
files = ["nearby.tsv", "nearby_run.txt", "plant.25_run.txt", "plant.50_run.txt", "plant0_run.txt", "plantar_run.txt", "verify_nearby_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) were frozen at 04ae6490 before scoring. This is at least the sixth question on overlapping subsets of approximately 4,700 targets (I508, I512–515, I517, also I516 for a subset). Questions were selected in light of earlier answers. The test reuses [I514](../2026-12-15_localcount/README.md) pages and line positions.

## Prediction

Every source must come from the same page and hand, a different line and a different masked stem. Compare the Jeffreys-smoothed page rate p to 75% p plus 25% of a nearby rate. For the latter, weight each source by exp(−distance/4) in eligible lines and add four pseudo-observations with mean p. This uses exactly the same sources for both forecasts. All eligible targets had at least three sources.

| Hand | Pages | Targets | Bits gained per target | Whole-line p | Within-stem p | Range omitting one folio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 (reference) | 40 | 695 | −.000163 | .0260 | .3715 | −.001585 to +.001126 |
| 2 | 37 | 1,341 | +.003045 | .0055 | .1805 | +.000755 to +.004442 |
| 3 | 27 | 1,998 | +.005603 | .0005 | .0005 | +.004447 to +.006399 |

[Main log](nearby_run.txt), [page totals in bits](nearby.tsv). Only width 4 was tested. The other widths are descriptive. Both randomizations preserve paragraph-start status and page. The second keeps stem positions and stem-specific rates but can break within-line relations. Both require positive gain and upper p ≤ .01 in **both** main hands. The stem shuffle in hand 2 fails that rule. Its mean gain is already +.001630. Hand 3 by itself gives a lead worth checking on new material. Even there the gain totals about 11.2 bits across 1,998 sites. I would not use this as a hard constraint on a wheel path.

## Sensitivity

Each entry counts panels passing the complete rule for the given hand out of 100, with 199 shuffles per null per panel. The main scores used 1,999 shuffles per null. Reversal and [independent direct sources and scores](verify_nearby_run.txt) agreed on all 104 pages.

| Probability source | Hand 2 | Hand 3 |
| --- | ---: | ---: |
| [Constant](plant0_run.txt) | 1 | 1 |
| [Midpoint step .25](plant.25_run.txt) | 100 | 100 |
| [Midpoint step .50](plant.50_run.txt) | 100 | 100 |
| [AR(1) with rho .8 and SD .20](plantar_run.txt) | 91 | 100 |

The smooth forecast has good sensitivity under these plants, unlike the searched split in [I515](../2026-12-15_split/README.md). It does not distinguish the two processes. Plaintext, writing habits and transcription variation could all contribute. The optional C++ routine accelerates the line permutations. Each call to the permutation procedure compares its first eight accelerated results with NumPy. The observed-panel log also matched with acceleration disabled.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_nearby"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -O3 -std=c++17 -fPIC -shared "$D/fast.cpp" -o "$W/fast.so"
export NEARBY_LIB="$W/fast.so"
python3 "$D/nearby.py" observed "$W" > "$W/nearby_run.txt"
python3 "$D/verify_nearby.py" > "$W/verify_nearby_run.txt"
for mode in 0 .25 .50 ar; do
    python3 "$D/nearby.py" "$mode" > "$W/plant${mode}_run.txt"
done
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
