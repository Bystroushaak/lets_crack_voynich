# I513. Which side carries the i count? (exploratory, post hoc after I512)

```toml
date = 2026-12-15
name = "leaf"
family = "astra"
what = "Compare an early sample from the same page, its reverse and the two sides of the facing leaf"
question = "Do later n endings favor the reverse of a leaf over an equally distant facing page?"
measure = "Log score contrasts on matched openings and stability across early samples."
null = "Swap early profiles between the two sides of a leaf. Shuffle whole page profiles within hand and quire."
control = "Use equal source sizes and leave both leaves out of baseline training. Simulate side and leaf settings and audit every gain."
script = "data/results/2026-12-15_leaf/leaf.py"
verdict = "partly"
result = "The first eight examples help on the same side on average. Neither main comparison replicates across both strata. Reversing the source advantage under a longer sample limits interpretation."
facts = ["I513"]
scripts = ["data/results/2026-12-15_leaf/leaf.py", "data/results/2026-12-15_leaf/leaf_check.py"]
commit = "8692a23d"
files = ["leaf_check_run.txt", "leaf_run.txt", "openings.tsv", "pages.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**These data do not locate a reset at a page or leaf boundary.** Early examples on the same side help on average for hands 2 and 3. The relative performance of the reverse and the facing page depends on source selection and on a few influential leaves. This follows the within-n comparison in [I512](../2026-12-15_crossending/README.md) and the position confound in [I408–410](../2026-12-02_bifolio_i_bench/README.md). The [primary criteria](criteria.md) were committed at `308a4ed7`.

### Two neighbors at the same distance

Use the current ZL page order inside a quire. At each eligible opening, the two inner pages face one another. Each has two neighbors one position away, its reverse and the facing side of the other leaf. The fourth side is two positions away. Require four consecutive positions, the same hand and two different double leaves. The present order may differ from the original one.

Take the first eight eligible tokens on each side, or two in the low-density hand 1 check. Score all later eligible tokens starting with the next numbered line. Learn the I512 spelling baseline outside both leaves. Add four times the shrunken mean residual from each source in turn. Use the same target tokens in every comparison. Positive values below are gains over the baseline in bits per target.

| Hand and quire | Matched pages | Leaves | Targets | Own | Reverse | Facing | Fourth |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2, M | 16 of 20 | 10 | 508 | +0.1321 | −0.1011 | +0.0791 | −0.0687 |
| 3, T | 18 of 23 | 11 | 1,310 | +0.0443 | −0.0055 | +0.0116 | −0.0591 |
| 1, multiple quires | 38 of 111 | 31 | 309 | −0.0159 | +0.0015 | −0.0114 | −0.0097 |

The [opening table](openings.tsv) gives total bits for each target page. Swapping the two early profiles within a leaf gives upper p = 0.1711 and 0.4531 for own versus reverse in the two main strata. Reverse minus facing is −0.180190 and −0.017132. Under a common baseline leaving out the whole quire these differences are −0.105983 and +0.001113. Permuting complete page profiles within quire gives p = 0.7733 and 0.4934. The tests assume the respective profiles are exchangeable under the null. Neither comparison meets the 0.025 rule in both strata.

In simulations with a known common mean, the contrast correctly classifies independent side rates in 157 and 165 of 200 panels. It identifies rates shared across a leaf in 193 and 191 of 200. This falls short of the required 180 for each alternative. See [full scores and controls](leaf_run.txt).

### Dependence on the first few tokens

The [page counts](pages.tsv) show how different two sides can look. On f76r, 28 of 81 eligible tokens have double i. On f76v, 34 of 42 do. Under the [post hoc sampling check](diagnostic.md), take equally sized samples from the first half of each page's eligible lines and score its second half. On average across 500 draws the reverse loses 0.214160 bits per target against facing in M. Excluding openings touching f76 reduces this to 0.047735. In T the reverse now gains 0.074385, or 0.063138 after excluding openings touching f111. This check also changes the target set. It cannot attribute the change solely to sample size. The [audit](leaf_check_run.txt) verifies the metadata, disjoint lines and all 288 gains from the original test.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_leaf"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/leaf.py" "$W" > "$W/leaf_run.txt"
python3 "$D/leaf_check.py" "$W" > "$W/leaf_check_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
