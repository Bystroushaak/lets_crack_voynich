# Five of 51 words land within one place of f57v, equal to the matched median (I533)

```toml
date = 2026-12-15
name = "blindrings"
family = "astra"
what = "Infer the order and phases of three word tracks with angles and sequence withheld."
question = "Does a static prefix and suffix model recover where the drawn inscriptions sit?"
measure = "Unique item midpoints within one row place after joint alignment and distinct predictions on held-out pages."
null = "199 matched location and transfer deals per fit, false word inventories, G9 and shuffled glyphs."
control = "Eight hidden layouts driven by continuous Latin, independent ray and alignment checks."
script = "data/results/2026-12-15_blindrings/judge.py"
verdict = "undecided"
result = "Five positions and seven neighbours match the drawing, equal to the matched medians. Only four of eight planted wheels meet the recovery rule. Two of 50 test types were absent from training."
facts = ["I533"]
scripts = ["data/results/2026-12-15_blindrings/check.py", "data/results/2026-12-15_blindrings/design.py", "data/results/2026-12-15_blindrings/fit.cpp", "data/results/2026-12-15_blindrings/judge.py", "data/results/2026-12-15_blindrings/plot.py"]
commit = "c94cfa67"
files = ["check_run.txt", "design_plant_run.txt", "design_target_run.txt", "judge_plant_run.txt", "judge_target_run.txt", "outputs.tsv", "plant_deals.tsv", "plant_inventory.tsv", "plant_layouts.tsv", "plant_locations.tsv", "plant_manifest.tsv", "plant_scores.tsv", "positions.png", "target_deals.tsv", "target_inventory.tsv", "target_layouts.tsv", "target_locations.tsv", "target_manifest.tsv", "target_scores.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**The blind fit places 5 of 51 words within one row place of f57v, equal to the matched median. It recovers 4 of 8 known wheels under the full rule.** Six were required before interpreting a miss on the manuscript. This search is inconclusive about the drawing. It produced a candidate layout that reuses common words, with no detectable advantage in where the words sit.

![The 51 inferred and drawn positions after a common alignment](positions.png)

## What the estimator knew

[Criteria](criteria.md) fixed in `6248c418`, code in `86dcfdfe` before the positive fits. This is a new exploratory model after [I532](../2026-12-15_centrekey/README.md). The analyst has seen f57v. Only the fitting program is blind. It receives the item spellings in canonical units, sorted alphabetically within rings, and training word counts. The drawing supplies the inventory and the ring identities. The project reading itself reflects earlier work on the manuscript.

The [standalone C++ search](fit.cpp) reads standard input and has no access in its code to the order, angles, spacing or test words. The [exporter](design.py) gives it 30, 18 and 7 words on rings 1, 3 and 4. In the [input inventory](target_inventory.tsv) IDs identify sorted words. The two copies of okal on ring 1 and two of daiin on ring 3 participate in fitting. Exclude both copies of each when scoring positions and neighbours. We do not infer the alphabet ring, marks, gaps, absolute orientation or moving states.

Use the [I529 archive](../2026-12-15_g9control/eva.tsv) of clean Currier B paragraph tokens and streams from [JF10R's G9](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) under the [MIT notice](../2026-12-15_g9control/LICENSE-JF10R.txt). Exclude f57v and f66r, including the I290 line. Keep the original page index parity. Even indices supply 11,346 tokens (3,037 types). Odd indices supply 11,436 tokens (2,837 types). The words on odd pages are held out of the fit. Earlier work on the hypotheses used these pages.

## What was reconstructed

A ring is packed with equal width per canonical unit. Each of 68 evenly spaced rays takes a prefix through the intersected outer unit and a suffix starting at the intersected unit on ring 3 or 4. We treat a written word as one move and try one fixed arrangement. An exact boundary goes to the following unit. Training rewards each distinct predicted spelling once with log₂(1 + its token count). Six simulated annealing starts each make 40,000 proposals to reorder words or change phases. All fits use the same search seed. The two inner choices give 136 outputs, some identical.

The [inferred orders](target_layouts.tsv) include the starting phase of each ring in row places. The manuscript is labelled `real`. Its fitted phases are 54, 20 and 17 before alignment. [Every ray and cut](outputs.tsv) includes training and test counts. The [comparison by word](target_locations.tsv) uses the drawing only after fitting. A common shift of 4.5 places without reflection yields five hits, ddal, dydas, sar and soeos on ring 1 and chedaiin on ring 3.

## Location and transfer

For each candidate the [judge](judge.py) searches all 136 half-place rotations in each direction, including the four possible quarter turns. It scores circular midpoint error against the drawn arcs on a 68-place circle. For the planted controls it uses the true packed positions. Neighbours are undirected circular adjacencies after removing repeated labels. Compare with 199 assignments of the target positions within the same ring and unit count. The input seen by the estimator cannot change in these assignments. For transfer, separately deal fitted words of equal unit count within each fitted ring at its inferred phase. Both comparisons use (1 + ties or better) / 200.

| Manuscript measure | Fit | Deal median | At least as good out of 199 |
|---|---:|---:|---:|
| Positions within half a place | 4 | 4 | 162 |
| Positions within one place | 5 | 5 | 186 |
| Positions within 1.5 places | 7 | 7 | 122 |
| One place, separate rotation for each ring | 9 | 8 | 91 |
| Correct neighbours | 7 | 7 | 101 |
| Predicted types present on odd pages | 50 | 29 | 0 |
| Of those, absent from training | 2 | 4 | 190 |

Of 133 distinct predictions, 59 appear in training. Of the 50 on odd pages, 48 already occur in training. The two new ones, `ssheky` and `pchdal`, occur once each. Ray 18 gives s from saiin with sheky, and ray 52 gives pch from pchchy with dal from deeodal. These are compositions in the fitted model. The same strong transfer of familiar words occurs in G9 and the other controls. It cannot establish the drawing's position or a key.

## Recovery checks

Require at least 13 of 51 joint location hits, location p ≤ 0.05 and total transfer p ≤ 0.05. The intervals below are ranges across fits, with medians first. Thirty of the 32 negative controls match or exceed the manuscript's five location hits. None of the manuscript or negative-control fits passes the full rule.

| Source | Location hits | Neighbours | Odd-page types | New types | Recovered |
|---|---:|---:|---:|---:|---:|
| Hidden wheels | 13 [8, 19] | 15.5 [8, 19] | 71.5 [66, 79] | 0 [0, 0] | 4/8 |
| G9 base | 6.5 [4, 7] | 7 [4, 13] | 51.5 [48, 54] | 3.5 [2, 6] | 0/8 |
| G9 extra seam | 6 [5, 6] | 6 [4, 9] | 49.5 [44, 52] | 2 [0, 5] | 0/8 |
| Shuffle glyphs within words | 5 [4, 8] | 5.5 [4, 8] | 28.5 [26, 34] | 1.5 [0, 3] | 0/8 |
| False word inventories | 5.5 [5, 7] | 7 [5, 10] | 46.5 [43, 52] | 1 [0, 2] | 0/8 |

[Hidden wheels](plant_scores.tsv) use independent word permutations, phases and substitution keys. Consecutive Latin17 letters of the project Secretum secretorum choose row places. The quadrant advances 1234 and the inner ring changes every four tokens. Each original token slot receives one output, with no filler or injected errors. The search receives counts only. Seven plants beat the matched location comparison at p ≤ 0.05. Only four meet the count threshold too. All their test predictions in the text already occur in training. The controls measure recovery under this packed model, which is much simpler than the drawn geometry.

[Other fits](target_scores.tsv) include eight false inventories sampled from distinct training words of equal canonical unit length. The repeated labels retain their multiplicity. For scoring only, each false word inherits the drawn location of the item it replaced. Bench signs stay in the target counts even where a cut cannot write them. The manuscript has 448 training words with a bench sign (139 cth, 258 ckh, 39 cph, 12 cfh occurrences) and 492 test words (172, 267, 40, 14). [Manifests](target_manifest.tsv) preserve bench counts and input and output hashes for each fit. See also the [positive manifest](plant_manifest.tsv).

[Independent check](check_run.txt) recomputes hits under all 272 joint transformations, predictions, training objective and transfer by direct arithmetic. The replay uses g++ 15.2, Python 3.13.17, NumPy 2.5.3 and Matplotlib 3.11.2. Other C++ standard libraries may implement shuffling differently.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-15_blindrings"
W=$(mktemp -d)
export PYTHONPATH="$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR="$W/mpl"
g++ -std=c++17 -Wall -Wextra -O3 "$D/fit.cpp" -o "$W/fit"
for group in plant target; do
    python3 "$D/design.py" "$W" "$group" > "$W/design_${group}_run.txt"
    python3 "$D/judge.py" "$W" "$group" > "$W/judge_${group}_run.txt"
done
python3 "$D/check.py" "$W" > "$W/check_run.txt"
python3 "$D/plot.py" "$W"
for file in "$D"/*.tsv "$D"/*_run.txt; do cmp "$file" "$W/${file##*/}"; done
```
