# A fixed reversible alphabet of 17 wheel pieces covers at most 73.99% of B training tokens (I539)

```toml
date = 2026-12-16
name = "pieces17"
family = "astra"
what = "Test one fixed reversible alphabet of 17 literal pieces from rings 1, 3 and 4."
question = "Can each B word encode two to four letters using one uniquely readable table?"
measure = "Integer upper counts on training coverage, feasible dictionaries and held-out matches."
null = "Within-word shuffles, dealt UNITs, false inventories, G9 base and extra seam."
control = "Eight planted equal-width codes, eight irreversible keys, two order invariances, integer certificate verification."
script = "data/results/2026-12-16_pieces17/bounds.py"
verdict = "no"
result = "At most 8395 of 11346 training tokens. A reversible witness covers 5575 and retains 5679 of 11436 on test."
facts = ["I539"]
scripts = ["data/results/2026-12-16_pieces17/batch.py", "data/results/2026-12-16_pieces17/bounds.py", "data/results/2026-12-16_pieces17/certificate.py", "data/results/2026-12-16_pieces17/factors.py", "data/results/2026-12-16_pieces17/report.py", "data/results/2026-12-16_pieces17/verify.py"]
commit = "dc1bc802"
files = ["dual_any.tsv", "dual_rev.tsv", "factors_run.txt", "keys.tsv", "obstructions.tsv", "plant_benches.tsv", "plant_run.txt", "plant_scores.tsv", "report_run.txt", "target_benches.tsv", "target_run.txt", "target_scores.tsv", "timeout_run.txt", "verify_run.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**At least 2,951 of 11,346 training tokens are out of reach.** This rules out an exact reading with one fixed set of 17 pieces, two to four per written word, on the stated transcription. The best upper count here is 8,395. A concrete reversible dictionary reaches 5,575 on training pages and 5,679 of 11,436 on other pages. The interval is wide. With the uniqueness constraints removed the upper count is 8,428 and a selected table reaches 6,000. The difference of 33 between upper bounds does not establish a cost of reversibility.

## The reader

[Criteria](criteria.md) fixed in `cfe315c8` before the [estimator](bounds.py) at `4a0844e8`. [I348](../2026-11-19_joint_pieces/README.md) counted short cuts from the wheel. [I538](../2026-12-16_inverse/README.md) explored a known eight-step rhythm. Here an input letter always writes one of 17 distinct pieces. Each piece is a contiguous run of canonical UNITs from one word item on ring 1, 3 or 4. Every angle and quadrant is available. There are 238 spellings. One state, no switches or added signs. Preserve written word boundaries and concatenate two, three or four outputs inside each word. Any permutation of the key gives the same set of spellings.

Read by listing the 88,723 inputs and their spellings. Reject a table on any duplicate spelling, even if the group lengths differ. With a valid table the inverse map gives the group of piece identities for each covered word. Their Latin names remain unknown. For example, selecting `d`, `aiin` and `daiin` would let `d + aiin + d` and `daiin + d` write exactly the same thing.

## Bounds

Under the unrestricted inventory each token only needs one complete parse. For a common table, take all possible parses and ask which pieces can cover each character position. At every position a word credited to the table must use at least one piece from that position's list. Group identical constraints and remove supersets. This relaxation permits fractional choices and mutually inconsistent parses. Limit total piece weight to 17. To tighten the bound, forbid selecting all pieces of any one-vs-two or two-vs-two collision. This leaves some longer collisions undetected. The resulting maximum still bounds every valid table from above.

[Independent check](verify.py) reconstructs the inequalities by enumerating cuts and compares feasible coverage against a direct list of outputs. For objective c, variables between zero and one and constraints Ax ≤ b, any nonnegative vector y yields the upper bound b·y + sum of positive entries of c − Aᵀy. The [unrestricted](dual_any.tsv) and [reversible](dual_rev.tsv) certificates store the nonzero weights scaled by ten million. The verifier uses just integers, then rounds the upper count down. Run it directly on the archived files to check the B result without an optimizer.

## Controls

Use the [I533](../2026-12-15_blindrings/README.md) B split without f57v and f66r including the I290 line. Fit on even-indexed pages. Freeze each selected dictionary before scoring odd-indexed pages. The unrestricted witness uses the top 17 LP weights. The reversible witness greedily skips choices that would make the inverse ambiguous. Ties use observed support then lexical order. See [training bounds, keys and test scores](target_scores.tsv).

All eight [equal-width Latin controls](plant_scores.tsv) give full coverage on both panels. The true keys decode the complete messages. All eight supplied irreversible keys fail with [explicit collisions](keys.tsv). The estimator has a direct equal-width branch. This checks implementation on easy examples only. Reordering training tokens preserves their counts, and reordering whole items cannot change this inventory. Both invariances were checked.

Ranges below give medians [minimum, maximum] over eight runs per control. Each training column is out of 11,346. The last column is out of 11,436. Free allows the entire inventory. The two bounds allow only 17 pieces.

| Input | Free | Any table bound | Reversible bound | Reversible witness | Witness on test |
|---|---:|---:|---:|---:|---:|
| B | 9208 | 8428 | 8395 | 5575 | 5679 |
| Dealt UNITs | 8709 [8412, 8960] | 7261.5 [6707, 7503] | 7103.5 [6502, 7440] | 5029 [5029, 5246] | 5192 [5192, 5358] |
| Within-word shuffles | 7055.5 [7025, 7100] | 5348.5 [5316, 5377] | 5175 [5137, 5206] | 4159 [4142, 4176] | 4194 [4179, 4209] |
| False inventories | 10054 [8994, 10627] | 8731.5 [8128, 9481] | 8731.5 [8128, 9481] | 5544 [5136, 6140] | 5816 [5285, 6336] |
| G9 base | 8853 [8803, 8926] | 7669.5 [7636, 7817] | 7653.5 [7609, 7794] | 5041.5 [4859, 5112] | 5150 [4800, 5272] |
| G9 extra seam | 8837.5 [8746, 8936] | 7696 [7658, 7828] | 7675 [7624, 7782] | 5086.5 [4900, 5163] | 5153.5 [5044, 5249] |

The last line of [the control report](report_run.txt) counts one case with a proven cost of requiring unique reading. On dealt inventory `deal5` the unrestricted witness covers 6,792 training tokens and the reversible ceiling is 6,590. This comparison concerns that control alone.

All 40 controls also fail the exact-coverage condition. Seven of the eight length-matched false inventories from training words have higher free coverage than the wheel, six have a higher reversible ceiling, and five score higher with their chosen reversible table on test. This comparison cannot establish that the wheel's inventory is special. For the deals, shuffle the UNITs among unique items within each ring, preserving item lengths and repeated slots. For within-word glyph shuffles, false inventories and G9 reuse the I533 inputs, including the [G9 source and license](../2026-12-15_g9control/README.md).

[Bench counts](target_benches.tsv) retain the EVA spelling. All 448 training and 492 test tokens containing cth, ckh, cph or cfh miss even under free choice. Of the 3,960 other words containing ch or sh on each panel, 3,761 and 3,751 pass the free check. For other tokens the counts are 5,447/6,938 and 5,410/6,984.

## Post hoc · What if spaces are wrong?

[Direct counts](verify_run.txt) for the full inventory separate three kinds of misses. Only one piece fits 504 training and 529 test tokens. A minimum of five pieces is required for 55 and 38. There is no exact cut at any length for 1,579 and 1,708. For example, `aiin` has only the whole item, `daiin` has one legal cut `d + aiin` in the required range, and `qokeedy` has 15 possible cuts.

Give each token an arbitrary missing left and right context. Could it occur *anywhere* inside a continuous output with unlimited moves, arbitrary table changes and all 238 pieces allowed? This removes the need to know where words and letters begin. Every piece is a sequence of the following UNITs, and every UNIT is itself an available piece.

```text
a aiin aiir al am ar ch d e f k l o p q r s sh t y
```

[Two independent traversal methods](factors.py) agree. **3,277 of the 3,287 exact-cut failures still cannot occur as substrings** (1,574 on train, 1,703 on test). Moving spaces alone can therefore help at most ten of those 3,287 tokens. This bound does not count failures caused only by the two-to-four restriction. The check allows different hypothetical neighbours for each token, so even the ten are not guaranteed repairs.

For instance, `qokain` contains `ain`. The only UNIT ending in n is `aiin`, which requires another i. Every c is immediately followed by h, excluding the ct of `cthedy`. No shuffle of the same units can change either fact. A missing or misread pen stroke, a different transcription convention or a copying rule that changes UNITs could.

For each impossible token take every shortest local obstruction, meaning a substring that cannot occur but whose proper substrings can. Count the token once if **all** its obstructions contain i or are adjacent EVA pairs of a benched gallows present in that token. This descriptive grouping was chosen after seeing the misses. It covers 1,410/1,574 and 1,570/1,703, together **2,980/3,277 (90.9%)**. Of these 2,082 have only i obstructions, 894 have only benched-gallows pairs, and four have both. Pair attribution is by spelling within the token. [Counts by substring](obstructions.tsv) overlap. [Examples and totals](factors_run.txt) include both panels. This is a limitation of the literal UNIT inventory. It cannot tell us whether the scribe varied i runs, used a separate operation or whether a transcription is wrong.

## Reproduction

From the repository root in the project Python environment with SciPy. To check the B certificates alone run the first block. The independent verification uses the archived tables directly.

```bash
cd data
D="$PWD/results/2026-12-16_pieces17"
export PYTHONPATH="$PWD/results/2026-12-15_blindrings:$PWD/../scripts"
python3 "$D/verify.py" "$D"
```

For the full run start again at the repository root. The first target invocation exceeded a 120-second process limit after [39 output rows](timeout_run.txt). The three batches use the same frozen scoring function. All 39 rows match byte for byte. LP ties and dual weights may depend on the SciPy build.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_pieces17"
W=$(mktemp -d)
export PYTHONPATH="$PWD/results/2026-12-16_inverse:$PWD/results/2026-12-15_blindrings:$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 "$D/bounds.py" "$W" plant > "$W/plant_run.txt"
for part in 0 1 2; do python3 "$D/batch.py" "$W" "$part" > "$W/part$part.txt"; done
cat "$W"/part{0,1,2}.txt > "$W/target_run.txt"
head -39 "$W/target_run.txt" > "$W/timeout_run.txt"
python3 "$D/certificate.py" "$W"
python3 "$D/verify.py" "$W" > "$W/verify_run.txt"
python3 "$D/factors.py" "$W" > "$W/factors_run.txt"
python3 "$D/report.py" "$W" > "$W/report_run.txt"
for f in "$D"/*.tsv "$D"/*_run.txt; do cmp "$f" "$W/${f##*/}"; done
```
