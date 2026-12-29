# Continuations match across bare gallows more often than across benches in B (I541)

```toml
date = 2026-12-16
name = "benchreset"
family = "astra"
what = "Pair each left window with the correct continuation by sign repetition at marked and bare gallows."
question = "Does predictive repetition drop across a bench, as it might after a state reset?"
measure = "True minus crossed six-sign agreement, bare minus bench, clustered by page."
null = "Page sign flips, constrained order shuffles, G9 base and extra seam."
control = "Paired Latin rotations, no reset, half reset and full reset. Independent arithmetic, rematching and Currier A transfer."
script = "data/results/2026-12-16_benchreset/reset.py"
verdict = "partly"
result = "B wins 66.3% bare and 48.5% marked. Loss p = 0.0062. Control selection matters. A is undecided. No physical command identified."
facts = ["I541"]
scripts = ["data/results/2026-12-16_benchreset/edge.py", "data/results/2026-12-16_benchreset/extract.py", "data/results/2026-12-16_benchreset/reset.py", "data/results/2026-12-16_benchreset/seams.py", "data/results/2026-12-16_benchreset/sensitivity.py", "data/results/2026-12-16_benchreset/verify.py"]
commit = "423b3d7d"
files = ["A.tsv", "A_choices.tsv", "calibration.tsv", "calibration_run.txt", "checks.tsv", "choices.tsv", "edge_run.txt", "extract_run.txt", "panel_run.txt", "positions.tsv", "scores.tsv", "seams_run.txt", "sensitivity_run.txt", "verify_run.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**On the selected Currier B pages the reader paired 66.3% of continuations correctly across a bare gallows and 48.5% across a bench.** The same pairing task with two possible answers has a chance rate of 50%. The difference in the underlying repetition score has a one-sided page sign-flip p of 0.0062. The direction holds in both B panels. This is a loss of one kind of observable continuity. It is compatible with a reset but does not identify a mechanical operation or a home position.

## What the reader sees

[Criteria](criteria.md) fixed in `6e793d25`, [reader](reset.py) in `68b34184`. This was requested by the project owner. [I251](../2026-11-01_bench_flag/README.md) found no excess change in inferred quadrant profiles. Here no wheel layout enters. If two sides of an ordinary gallows share a setting and repeat more signs, clearing that setting at a bench might make the correct continuation harder to recognise. Plaintext, local spelling and repetition of whole words can also link the two sides. A cipher can carry state without repeating signs.

We reused [I540](../2026-12-16_benchshift/README.md), including the exclusions of f57v and f66r, and the original [I529](../2026-12-15_g9control/README.md) paragraph layout and even/odd split. These B pages and their sign distributions had been seen. The test is exploratory. Each marked word has a matched control with the same central gallows, sign length, page, line half and paragraph flags on a different line. Omit the word and one sign on each side. Read the next six signs in either direction, without going past a segment edge. Each occurrence of ch, sh, ckh, cth, cph and cfh counts as one sign.

The first [choice](choices.tsv) uses four different lines of f103r. These are extraction line indices. Spaces below separate signs.

| Line | Left | Omitted word | Right |
|---|---|---|---|
| 13 | e y q o k a | checkhy | o k a i n ch |
| 22 | sh y o k a i | shckhody | d a l q o k |
| 5 | e y q o k e | lkar | e e k y o k |
| 10 | n o l o a i | okeol | o l o k a m |

Within the first two rows, are the two right windows better where they are, or exchanged? Repeat for the last two. Count all 36 cross-window sign comparisons per fit. The margin is the mean number of equal signs in the two correct fits minus the mean in the two crossed fits. Here the bench margin is −1 and the bare margin is +4.5. A preference for one right window independent of the left cannot alter the difference.

## Frozen comparison

Within each page and gallows identity keep pairs in lexicographic marked-location order without reusing a line in that cell. Require at least two pairs in a cell. Of the original 309 matched pairs, 202 on 45 pages remain. They give 305 two-choice comparisons, many sharing sites. Average comparisons within a cell and weight cells by retained sites. Each site has equal weight. Ties get half a win. Only the margins determine the decision.

| B panel | Sites | Bare wins | Bench wins | Bare margin | Bench margin | Difference |
|---|---:|---:|---:|---:|---:|---:|
| Even | 92 | 69.3% | 49.8% | 0.586 | −0.071 | 0.657 |
| Odd | 110 | 63.9% | 47.4% | 0.603 | −0.032 | 0.635 |
| Combined | 202 | 66.3% | 48.5% | 0.595 | −0.050 | 0.645 |

The [independent replay](verify.py) reconstructs the margins with rational weights from the original windows. For bare repetition 12 of 9,999 page sign flips matched or exceeded the observed value (p = 0.0013 including the original). For the difference, 61 did (p = 0.0062). Each flip acts on a whole page. The bare test assumes page contributions symmetric around zero under its null. The contrast assumes exchangeable marked and bare roles by page. Matching is observational and these assumptions can fail. The p values concern the margins, not the win percentages or a probability of a reset.

[Descriptive splits](scores.tsv) contain 142 ckh sites, 54 cth, six cph and no cfh. Only ckh meets the sample threshold alone. The result tells us little about p or f and cannot assign a command to any individual gallows. A near-chance result does not establish zero residual dependence.

## Calibration and controls

On the same window layout, [32 simulations per arm](calibration.tsv) use continuous twelve-letter samples from folded Bacon Latin. Six letters on each side of a control are encoded by a 17-place substitution. At an ordinary control keep the shift. At a marked control keep it, reset with probability one half or always set it to zero. Verify inverse reading with the known shifts. This generates only the scored windows. It does not simulate the manuscript grammar or specify why a control appears.

| Reset probability | Mean bare margin | Mean bench margin | Joint detections |
|---|---:|---:|---:|
| 0 | 0.613 | 0.607 | 2/32 |
| 0.5 | 0.613 | 0.296 | 19/32 |
| 1 | 0.613 | 0.004 | 32/32 |

The baseline passed for all simulated inputs. Calibration cleared both thresholds. The similarity of effect sizes does not estimate a reset rate.

One of 16 constrained within-page order shuffles met the joint decision. None of the eight G9 base or eight extra-seam streams did. These outcomes pass the frozen control gate. **None of the G9 streams showed the required bare dependence either.** They do not distinguish a reset from a different source of continuity at ordinary gallows. Four order shuffles passed the baseline. See the [score log](panel_run.txt).

## Follow-ups after seeing B

The [follow-up plan](followup.md) records timing and the extraction exception. [Check table](checks.tsv) and [summary](sensitivity_run.txt).

* **Choice of controls matters.** Random matching inside the original eligible cells gave a positive pooled difference in 128/128 perturbations, both halves positive in 119/128, a bare baseline in 101/128, and a full joint pass in 38/128. The median difference fell to 0.339. Matching the preceding ending class exactly left 119 sites, 62.0% versus 47.5% wins, with p = 0.0736 for the difference. These are overlapping checks. Leaving out one page at a time kept all 45 decisions positive.
* **Currier A is undecided.** Applying the same procedure to [separate A pages](A.tsv) left 16 and 24 sites, both below the minimum of 30 per half. The two halves disagreed in direction. The complete B extraction matched before transfer. One A line contained the unsupported spelling `chockh[:y]`. Omitting the line or using either reading gave the same pooled difference of −0.0625. See [A choices](A_choices.tsv).
* **The extra o mostly belongs to qo at the first scored position.** On all 309 original pairs that position has 100 o after a bench and 67 after a bare gallows. Of these, 80 and 49 follow a skipped q. Therefore 31 of the excess 33 are accounted for by word-initial qo. Directly after the gallows, including any remaining signs in its word, literal ol occurs four times after a bench and twelve after a bare gallows. A reset of a hidden pointer need not copy ol. The [six positions](positions.tsv) and [edge inspection](edge_run.txt) offer no clear literal home marker.
* **Local spelling accounts for part of the contrast.** Predict each window's sign counts from its adjacent two-sign seam on the other page panel. Subtract those expectations before pairing. The [remaining margins](seams_run.txt) are 0.409 bare and −0.081 marked, difference 0.490, descriptive p = 0.0043. This controls only two local predictors. The adjustment was chosen after inspection.

[Follow-up I542](../2026-12-16_benchqo/README.md) finds that focal endings account for most of the excess qo. Matching the ending leaves 51 versus 47 of 211 pairs.

[I543](../2026-12-16_endingreset/README.md) matched both focal and preceding endings. Only 63 sites remained and 16 of 32 full resets were detected, below the required 24. The stricter comparison is undecided.

## Reproduction

Run from the repository root in the project Python environment with NumPy and SciPy. The archived A table is sufficient. To regenerate it, set G9_SOURCE to a local checkout of [JF10R/voynich at 695b2a4](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) with its dependencies. The [MIT notice](../2026-12-15_g9control/LICENSE-JF10R.txt) is archived with I529.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_benchreset"
W=$(mktemp -d)
export PYTHONPATH="$PWD/results/2026-12-16_benchshift:$PWD/../scripts"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 "$D/reset.py" "$W" calibration > "$W/calibration_run.txt"
python3 "$D/reset.py" "$W" panel > "$W/panel_run.txt"
python3 "$D/verify.py" "$W" > "$W/verify_run.txt"
if [ -n "${G9_SOURCE:-}" ]; then
    python3 "$D/extract.py" "$G9_SOURCE" "$W" > "$W/extract_run.txt"
else
    cp "$D/A.tsv" "$D/extract_run.txt" "$W/"
fi
python3 "$D/sensitivity.py" "$W" > "$W/sensitivity_run.txt"
python3 "$D/edge.py" "$W" > "$W/edge_run.txt"
python3 "$D/seams.py" > "$W/seams_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
