# Matching both endings leaves the continuity question undecided (I543)

```toml
date = 2026-12-16
name = "endingreset"
family = "astra"
what = "Repeat the I541 continuation task on the exact I542 match for the focal and previous ending classes."
question = "Does the repetition loss at a bench survive controlling for both endings?"
measure = "True minus crossed agreement across six signs per side, bare minus bench, weighted by sites."
null = "Paired no-reset Latin rotations, page sign flips, seam-preserving order shuffles and G9."
control = "Full reset on actual slots with the following qo status preserved, second transcription and direct window verification."
script = "data/results/2026-12-16_endingreset/fixed.py"
verdict = "undecided"
result = "16/32 planted resets detected, 24 required. B wins 63.6% bare versus 46.3% marked on 63 sites. Descriptive only."
facts = ["I543"]
scripts = ["data/results/2026-12-16_endingreset/fixed.py", "data/results/2026-12-16_endingreset/check.py"]
commit = "64a759d0"
files = ["calibration.tsv", "check_run.txt", "choices.tsv", "panel_run.txt", "plant_run.txt", "scores.tsv"]
data_in_git = true
filled = "16 Dec 2026"
```

**Only 16 of 32 full resets were detected.** The [criteria](criteria.md) fixed at `2cce2f0e` required 24. The smaller panel cannot settle whether the [I541](../2026-12-16_benchreset/README.md) loss of predictive repetition survives the stricter comparison. The calibration result takes precedence over the manuscript p value.

## Why control two endings?

A bench word often ends in y. The next word is then more likely to begin qo. [I542](../2026-12-16_benchqo/README.md) also found an imbalance in the endings of the words immediately before marked and bare gallows. This could change the signs on both sides without any mechanical reset. We condition on the two endings, which might also remove part of a real operation mediated by spelling.

Use the I542 panel requiring the same focal ending (y, n, r, l or other) and preceding ending (y, n or other), on top of the original I540 page, length, line half, paragraph and gallows restrictions. These are the same B pages previously inspected, without f57v and f66r. Of 113 eligible pairs, 63 survive the I541 requirement of a second pair with the same gallows identity on that page and no line reused in that cell.

For each choice, score the two correct continuations against exchanging them, counting all 36 possible sign agreements between each left and right window. Skip the focal word and the closest sign on either side. Give ties half a win. Weight each cell by its sites. The [63 choices](choices.tsv) happen to equal the number of sites. They overlap. All flips operate on whole pages together.

## Calibration

The [simulation](fixed.py) gives each site a random shift on a 17-place alphabet and a continuous twelve-letter span of folded Bacon Latin. Keep the actual unscored mask, including the focal word and the first sign of the following word. Wherever that word starts in q and has at least two signs, draw the Latin span conditional on whether the first scored output must be o. The observed qo status is preserved on every slot. The rejection step can change the Latin span between interventions. No signs are added or corrupted. All generated letters were checked by reversing the known shift.

[Across 32 seeds](calibration.tsv), the bare baseline passed 26 times. Holding the shift throughout gave three joint detections, the permitted maximum. Resetting to zero at every marked site gave 16 joint detections. No alternative choice of sites or generator was tried.

## Descriptive observations

| Reading | Sites | Bare wins | Bench wins | Bare margin | Bench margin | Difference |
|---|---:|---:|---:|---:|---:|---:|
| I529 B even | 32 | 66.1% | 60.9% | 0.958 | 0.422 | 0.536 |
| I529 B odd | 31 | 61.0% | 31.2% | 0.745 | −0.476 | 1.220 |
| I529 B pooled | 63 | 63.6% | 46.3% | 0.853 | −0.020 | 0.873 |
| Project ZL | 63 | 61.5% | 46.3% | 0.747 | −0.020 | 0.767 |
| Project IT | 61 | 57.0% | 49.5% | 0.691 | 0.022 | 0.669 |

Both B halves give a positive margin difference, but the win rates at benches vary widely. The [independent replay](check_run.txt) counts 27 of 9,999 flips reaching the bare margin (p = 0.0028) and 141 reaching the difference (p = 0.0142). IT has just 25 sites in the odd half, below the required 30. The ZL and IT readings cover the same manuscript material.

[Order controls](scores.tsv) also missed the specificity gate. Nine of sixteen shuffles had enough sites, and one of the nine met the joint decision. This gives eight clean controls against fourteen required. Neither G9 arm had an adequate sample. No physical command follows from this comparison.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_endingreset"
W=$(mktemp -d)
export PYTHONPATH="$PWD/results/2026-12-16_benchqo:$PWD/results/2026-12-16_benchreset:$PWD/results/2026-12-16_benchshift:$PWD/../scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 "$D/fixed.py" "$W" plant > "$W/plant_run.txt"
python3 "$D/fixed.py" "$W" panel > "$W/panel_run.txt"
python3 "$D/check.py" "$W" > "$W/check_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
