# Recorded r/s alternatives and local reader failures (exploratory, post hoc after I525)

```toml
date = 2026-12-15
name = "uncertainty"
family = "astra"
what = "Recorded alternatives, standalone hooks and blocked endings"
question = "Do explicit alternatives and r/s swaps explain local failures?"
measure = "Sites recovered under fixed rules and marked failure count in matched strata"
null = "Same comparison on the I510 deal and conditional permutation of r/s marks"
control = "Synthetic hook swaps, I525 totals and independent forward search"
script = "data/results/2026-12-15_uncertainty/compare.py"
verdict = "partly"
result = "Of 16 marked r/s windows nine admit both readings, seven neither. The current reader cannot produce ir or is. Only one of 1,000 planted swaps causes a failure."
facts = ["I526"]
scripts = ["data/results/2026-12-15_uncertainty/audit526.py", "data/results/2026-12-15_uncertainty/compare.py", "data/results/2026-12-15_uncertainty/inventory.py", "data/results/2026-12-15_uncertainty/readability.py", "data/results/2026-12-15_uncertainty/sites526.py"]
commit = "35edb1b1"
files = ["anchors.tsv", "audit_run.txt", "changes.tsv", "compare_run.txt", "inventory.tsv", "inventory_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**The reader treats both choices alike at all 16 recorded r/s marks.** Nine local windows admit both. Seven admit neither. The same seven contain `air`, `ais` or `aiir`. The current reader cannot write `ir` or `is` anywhere. One of 1,000 deliberately swapped hooks in synthetic text became unreadable. This test has little power to decide the transcription.

## What was recorded

[Inventory rule](inventory.md) at 98109a41, [criteria](criteria.md) and unscored inventory at 2eae7add. Use the four pages listed by box.sources as read from the scan, f49v, f58r, f66r and f85r1. The four remaining files reproduce the ZL templates in their text fields. [The inventory](inventory.tsv) retains all 49 brace expressions. Of 1,137 groups in 134 P lines, 47 have multiple defined readings. Two expressions with an unknown have only one defined reading each. There are no trailing question marks in the text fields. Spaces and uncertain spaces are joined. A drawing or a line boundary interrupts a stretch.

[Counts](inventory_run.txt). There are 16 explicit r/s sets and 11 a/o sets. Of the 16, thirteen have no corresponding r/s set on the same line in the original template and three have one. These are counts of recorded choices on a line. They cannot identify who first noticed a particular ambiguity. Standalone s can be varied. The s in sh stays fixed. We do not restore the alternatives proposed for f104r.27 in [I525](../2026-12-15_quadrants/README.md).

## Seven characters from q

Read each window first as written using the first defined spelling, then allow its recorded alternatives, then allow any combination of standalone r/s changes. Multiple successful choices at the same site count once. Use free starts as in I525. Each schedule row keeps only sites readable without the schedule on the first spelling. Thus its denominator stays fixed. The two-loop graph is 1 → 2 → 3 → 1 or 1 → 4 → 1. The same graph and the same simple cycle apply to the single matched I510 deal. [Results](compare_run.txt) and [changed or explicitly marked sites](changes.tsv). The table code 15 denotes the drawn reader at (15,52), 0 the deal at those offsets. The graph codes 65535, 4426 and 6210 denote unrestricted, two loops and 1234.

| Sample | Wheel | Rule | Sites | First | Recorded | Also allow r/s |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Four pages | Drawn | Free | 125 | 115 | 115 | 115 |
| Four pages | Drawn | Two loops | 115 | 115 | 115 | 115 |
| Four pages | Drawn | 1234 | 115 | 108 | 108 | 108 |
| Four pages | Deal | Free | 125 | 114 | 114 | 114 |
| Four pages | Deal | Two loops | 114 | 113 | 113 | 113 |
| Four pages | Deal | 1234 | 114 | 84 | 86 | 87 |
| I525 | Drawn | Free | 4,667 | 4,088 | — | 4,088 |
| I525 | Drawn | Two loops | 4,088 | 4,087 | — | 4,087 |
| I525 | Drawn | 1234 | 4,088 | 3,946 | — | 3,954 |
| I525 | Deal | Free | 4,667 | 4,057 | — | 4,057 |
| I525 | Deal | Two loops | 4,057 | 3,914 | — | 3,921 |
| I525 | Deal | 1234 | 4,057 | 2,849 | — | 2,885 |

Only four manual q sites overlap a mark and none overlaps a marked r/s. Six manual sites and 108 I525 sites contain a complete bench. None of those pass the drawn baseline, even with alternatives. In I525, 691 sites admit some change to r/s. Eight 1234 misses recover on the drawn wheel, including `qotoral` → `qotosal` at f80r.37. The deal has more initial misses and recovers 36. This is a sensitivity comparison, with no inference about which layout is genuine.

## Around the marked signs

The [local windows](anchors.tsv) may begin or end inside a move. Both flanks stay fixed when the marked reading changes length. On the drawn wheel 13 of the 47 first choices fail. One is rescued, and two initially readable windows have an unreadable alternative. The two complete bench sites both fail. The deal has 16 failures, three rescues and two losses. At f66r.58, `dsholdaii{r|n}` gives local windows `aiirdal` and `aiindal`. Only the latter works on the drawn wheel. This is a local observation, with no reading assigned to the whole word.

For each of 361 standalone r or s positions, stratify by page, hand, first sign, complete bench presence and contact with a stretch boundary. Uniformly reassign the observed number of marks within each stratum. Sum the exact hypergeometric distributions. Under this conditional comparison 7 of 16 marked sites fail against 2.60 expected. The upper tail is 0.00570. On the deal 8 fail against 3.09 expected, upper tail 0.00386. Sites overlap and exchangeability within these strata is a modeling assumption.

**The calibration did not pass.** In 1,000 pairs of synthetic windows the fourth sign was changed from r to s or vice versa on one side. Each partner was generated with the sign already matching the changed one. Only `otesale` → `oterale` caused a failure. The upper tail was 0.5. We cannot conclude that r/s ambiguity is absent or inconsequential.

## Why the apparent concentration is misleading

[Post hoc audit](audit_run.txt). None of the 1,095 distinct outputs of a move on the drawn wheel ends in i or contains ir or is. The same is true of the 979 outputs on the deal. Thus neither pair can occur inside a move or across two moves. This is a limitation of the cut and reading rule. The outer ring actually carries daiir. [I507](../2026-12-14_outer/README.md) tested using its tail.

| Drawn reader | Window contains a, one or more i, then r or s | Other windows |
| --- | ---: | ---: |
| Marked r/s, failures / sites | 7 / 7 | 0 / 9 |
| Other r/s, failures / sites | 42 / 42 | 16 / 303 |

Those seven marked windows contain six distinct offending positions. At f58r.28 two windows cover the same ais. At f66r.71 the uncertainty in `{r|s}aiir` concerns the first sign. The last two signs already make both choices impossible. Matching also on the presence of this pattern gives 7.19 expected failures against 7 observed. This is a diagnosis after looking at the data. The apparent enrichment does not establish that the hooks were misread.

[Independent forward search](audit526.py) agrees with [backward reachability](readability.py) on all 393 distinct local windows on each wheel. No transcription was changed. This closes the registered comparison.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_uncertainty"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_quadrants:$PWD/results/2026-12-15_inputbound:$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/inventory.py" "$W" > "$W/inventory_run.txt"
python3 "$D/compare.py" "$W" > "$W/compare_run.txt"
python3 "$D/audit526.py" > "$W/audit_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
