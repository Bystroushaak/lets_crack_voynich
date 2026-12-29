# The change in sign mix across benched gallows also occurs in G9. No common change in pair order detected (I540)

```toml
date = 2026-12-16
name = "benchshift"
family = "astra"
what = "Pair a benched gallows with a bare one on another line and compare the writing on either side."
question = "Does a bench leave a common change in sign mix or signed pair order beyond the marked group?"
measure = "Agreement of two page panels on after-minus-before contrasts, differenced against matched bare gallows."
null = "Page role swaps, 16 constrained within-page order shuffles, 8 G9 base and 8 extra seam streams."
control = "Two strong planted changes, no-switch controls and independent replay from stored windows."
script = "data/results/2026-12-16_benchshift/paired.py"
verdict = "partly"
result = "Sign mix p = 0.0215, also detected in 7/16 G9 streams. Signed pair order p = 0.188. No command identified."
facts = ["I540"]
scripts = ["data/results/2026-12-16_benchshift/paired.py", "data/results/2026-12-16_benchshift/check.py"]
commit = "307930b0"
files = ["calibration.tsv", "calibration_run.txt", "check_run.txt", "counts.tsv", "pairs.tsv", "panel_run.txt", "scores.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**A shift appears in the sign frequencies, but the control texts also show it.** Seven of sixteen streams generated without plaintext cross the same threshold. The signed pair test finds no common order change. Neither result identifies a command.

## What was compared

[I509](../2026-12-15_benchturn/README.md) tried quarter turns with a particular reader. Here the [criteria](criteria.md) fixed at `ad03d729` predict two possible effects outside the marked word. A change of alphabet could expose a different mix of output signs. A change of direction might alter the order of neighbours. The reader might also rotate and preserve both statistics. A command inside one word, a direct copy of one input letter and different commands with cancelling effects remain open.

Use the [I529 Currier B paragraph lines and G9 controls](../2026-12-15_g9control/README.md), excluding f57v and f66r including the I290 line. Treat ch, sh and each of the four benched gallows as separate single signs. Keep every i. On uninterrupted segments only, omit the entire central word and one additional sign on each side. Compare the next six signs on the left with the next six on the right, both in reading order. Windows can cut through other words. They need not be free of other benches.

The first two [pairs](pairs.tsv) in stored order illustrate the windows. The middle column omits the two skipped signs. The indices are page, line in the I529 extraction and one-based word in that line. They are not gallery coordinates.

| Location | Before | Focal word | After |
|---|---|---|---|
| f103r.13.6 | e y q o k a | checkhy | o k a i n ch |
| f103r.5.6 | e y q o k e | lkar | e e k y o k |
| f103r.18.4 | o l o k a i | checthy | t e e y l sh |
| f103r.1.4 | t e ch y p ch | otey | o t e e y q |

Each word contains exactly one gallows. Match it to the same bare gallows on another line of that page, with equal word length in signs, line half and paragraph start/end flags. Use maximum matching without replacement, minimizing fractional line distance plus absolute difference in gallows positions plus one for a mismatch in previous ending class (y, n, other). Within each pair subtract the change at the bare gallows from the change at the bench. Average separately over even and odd page indices. The statistic is the dot product of these two mean vectors. A positive value means the changes tend to point the same way.

## Frozen tests and controls

The [calibration](calibration.tsv) randomly assigned roles at page level. On half the pseudo-marked right windows in expectation, either exchange o with t and e with s or reverse the six signs. Each strong intervention passed 16/16 times with no detections in 16 no-switch assignments. These interventions test sensitivity on observed windows. They do not model an actual writer.

On the manuscript 309 pairs contributed, 145 on 34 even pages and 164 on 30 odd pages. For sign mix, count each sign out of six. For signed order, count each adjacent pair minus its reverse out of five. [Replaying the windows](check_run.txt) gives 42 and 375 of 1,999 page swaps at least as large as observed. The p values include the original assignment. Swapping the roles of the two words together for every pair on a page leaves all original text and seams in place. Observational differences in surroundings can violate role exchangeability.

| Test | B p | Order shuffles below detection | G9 base below detection | G9 extra seam below detection |
|---|---:|---:|---:|---:|
| Sign mix | 0.0215 | 14/16 | 6/8 | 3/8 |
| Signed order | 0.188 | 14/16 | 6/8 | 4/8 |

At p ≤ 0.025 the first result passes the manuscript threshold but fails the specificity requirement of 14/16, 7/8 and 7/8 clean controls. All controls had enough pairs. Order shuffles exchanged 3,421 to 3,541 interior words with matching page, line half, paragraph flags, length and edge signs. Segment edges stayed in place. All controls were paired again from scratch.

[Descriptive splits](scores.tsv) give 199 ckh pairs, 91 cth, 17 cph and two cfh. Only the first two have enough data on both panels. Neither alone crosses the threshold. A separate direct comparison of ckh to cth has 25 and 42 pairs, short of the required 30 in both panels. It cannot identify different commands for k and t.

## Post hoc counts

Each pooled column covers 1,854 sign positions. [Counts](counts.tsv) show what changes on the two sides. Selection of these examples follows inspection of the pooled score.

| Feature | Before bench | After bench | Before bare | After bare |
|---|---:|---:|---:|---:|
| i | 223 | 109 | 200 | 141 |
| Visible i runs | 146 | 78 | 128 | 94 |
| o | 216 | 274 | 220 | 220 |
| l | 83 | 138 | 90 | 104 |
| ch | 100 | 79 | 115 | 96 |
| sh | 49 | 35 | 38 | 29 |

The drop in i reflects fewer visible runs as well as a difference in their mean visible lengths. A run can be truncated by a window. The previous word ends in n at 104 marked sites and 75 bare ones. Restricting to the 175 pairs with matching previous ending classes gives i counts 111 to 52 versus 122 to 80, and o counts 119 to 158 versus 121 to 124. That restriction changes which pairs are represented. Neither these numbers nor the first two examples isolate a mechanical action.

[Follow-up I542](../2026-12-16_benchqo/README.md) finds that focal endings account for most of the excess qo. Matching the ending leaves 51 versus 47 of 211 pairs.

## Reproduction

From the repository root in the project Python environment with NumPy and SciPy.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_benchshift"
W=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 "$D/paired.py" "$W" calibration > "$W/calibration_run.txt"
python3 "$D/paired.py" "$W" panel > "$W/panel_run.txt"
python3 "$D/check.py" "$W" > "$W/check_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
