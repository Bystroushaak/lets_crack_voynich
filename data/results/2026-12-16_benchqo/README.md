# Word endings account for most of the extra qo after a bench. No residual increase detected (I542)

```toml
date = 2026-12-16
name = "benchqo"
family = "astra"
what = "Compare next-word qo after a benched gallows and a bare one with the same focal ending."
question = "Does a bench predict qo beyond the established association of final y with initial qo?"
measure = "Paired difference in proportions, high tail under page swaps and a one-sided cluster upper limit."
null = "I540 order shuffles preserving initial and final signs, G9 base and extra seam."
control = "Paired binary outcomes at pooled ending rates, with and without a 15-point increase, other separators and IT."
script = "data/results/2026-12-16_benchqo/conditional.py"
verdict = "no"
result = "At pooled rates the ending mix predicts 19.82 of 31 extra qo starts. Matched counts 51 versus 47 of 211, p = 0.3219."
facts = ["I542"]
scripts = ["data/results/2026-12-16_benchqo/conditional.py", "data/results/2026-12-16_benchqo/check.py"]
commit = "1da4f6fc"
files = ["calibration.tsv", "check_run.txt", "composition.tsv", "groups.tsv", "initial_panel.txt", "pairs.tsv", "panel_run.txt", "plant_run.txt", "reverse.tsv", "scores.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**After matching the final sign class, the next word begins with qo in 51 of 211 cases after a bench and 47 of 211 after a bare gallows.** The gap is +1.90 percentage points (one-sided p = 0.3219). A direct command to select qokar is unnecessary to account for most of the original difference. A smaller effect remains possible. Conditioning on the ending may remove part of a real operation if the operation itself determines the ending.

## Why the first count looked promising

In [I541](../2026-12-16_benchreset/README.md) I noticed an excess of o one position beyond the next word's first sign. The [original pairs](pairs.tsv) have 80 versus 49 initial qo spellings. Checking actual next words gives the same counts as the two concatenated signs. Those results were already known before [registration](criteria.md) at `39b3fef3`. The [independent transcription study I536](../2026-12-16_transcription_check/README.md) shows that words ending in y are frequently followed by qo across both ZL and IT.

| Focal ending | Bench words | Next qo | Bare words | Next qo | Ending contribution |
|---|---:|---:|---:|---:|---:|
| y | 273 | 77 | 149 | 32 | +32.03 |
| n | 3 | 0 | 21 | 4 | −3.00 |
| r | 10 | 0 | 64 | 7 | −5.11 |
| l | 11 | 0 | 53 | 4 | −2.63 |
| Other | 12 | 3 | 22 | 2 | −1.47 |

For each row, use the pooled probability of qo for both groups. Multiply it by the difference in group sizes. The [sum](composition.tsv) is +19.82 of the original +31 occurrences (64.0%). This is a descriptive decomposition. It does not account for page, position or gallows identity within an ending. The next comparison does, on a different set of pairs.

## Conditional test

Use the [I540 matching procedure](../2026-12-16_benchshift/README.md) and its I529 B layout and exclusions. Require the same last sign class in addition to the same page, central gallows, sign length, line half and paragraph flags. No crossing a line or segment break. Retain all original flank availability requirements. Minimize distance in position and mismatch of the previous ending among eligible matches on different lines. A new match may replace an original one. [By ending](groups.tsv), 194/211 pairs end in y (50 versus 46). The other strata are too sparse to interpret separately.

Among 61 pages the two halves give +5 of 96 pairs and −1 of 115. The arms disagree on 66 pairs, 35 marked-only and 31 bare-only. On each page exchange all roles together. Of 9,999 draws, 3,218 meet or exceed the observed difference. The p value includes the original assignment. The one-sided approximate 95% upper limit is +6.82 percentage points using the page-cluster standard error. The original +10.03 points is above this limit on the matched panel. Matching assumes comparable sites and page swaps assume exchangeability. There is no random assignment of the mark.

| [Panel](scores.tsv) | Pairs | Bench qo | Bare qo | Difference in percentage points | One-sided p |
|---|---:|---:|---:|---:|---:|
| I529 B, focal ending matched | 211 | 51 | 47 | +1.90 | 0.3219 |
| Also match previous ending y, n or other | 113 | 26 | 26 | 0 | 0.5726 |
| Project ZL | 209 | 51 | 46 | +2.39 | 0.2721 |
| Project ZL, split at uncertain spaces | 150 | 40 | 34 | +4.00 | 0.2111 |
| Project IT (Takahashi) | 206 | 52 | 50 | +0.97 | 0.4425 |

The project panels use box.sources with language B. Pictures and unreadable words break segments. They reuse manuscript material. On ZL with uncertain spaces excluded the upper limit reaches 10.56 points, so that panel cannot exclude the full effect. In the [reverse direction](reverse.tsv) the previous word starts with qo 56 versus 51 times in the primary panel. It ends in n 69 versus 47 times, which motivates the additional previous-ending control.

## Controls and audit

[Calibration](calibration.tsv) on the paired slots gave 54/64 detections for an added probability of 0.15 and 5/64 with only pooled ending rates. Both gates passed. The order shuffles gave 13/16 clean controls, below the 14 needed to call a positive result specific. G9 base and extra seam gave 7/8 and 8/8. The observed panel did not detect a positive effect. The frozen negative decision uses calibration, sample size, the composition contribution and the upper limit.

The first panel run at `b23478b0` stopped after the [primary score](initial_panel.txt) because the sample size column and the n ending had the same name in the reverse table. The only change in `73d28256` renamed the sample size field. All three printed lines match exactly. A [separate check](check.py) replays the decomposition, margin, uncertainty and page swaps from stored words.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_benchqo"
W=$(mktemp -d)
export PYTHONPATH="$PWD/results/2026-12-16_benchreset:$PWD/results/2026-12-16_benchshift:$PWD/../scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 "$D/conditional.py" "$W" plant > "$W/plant_run.txt"
python3 "$D/conditional.py" "$W" panel > "$W/panel_run.txt"
head -3 "$W/panel_run.txt" > "$W/initial_panel.txt"
python3 "$D/check.py" "$W" > "$W/check_run.txt"
for path in "$D"/*.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
