# I512. Does i length transfer between endings on a page? (exploratory)

```toml
date = 2026-12-15
name = "crossending"
family = "astra"
what = "Predict terminal air versus aiir from n endings on other lines of an unseen page"
question = "How much does the page's residual double-i rate before n add to an out-of-folio spelling baseline before r?"
measure = "Log score gain per eligible target, sign tests by numerical folio and simulated recovery."
null = "Keep training folios separate. Compare against hand and spelling. Check token shuffles and whole-page shuffles within hand and quire."
control = "Check raw labels, source exclusions, a different-stem subset, a predictor based on e length and known injected slopes."
script = "data/results/2026-12-15_crossending/crossending.py"
verdict = "partly"
result = "Both directions improve slightly but neither clears the specified folio test. Across different stems in the n family itself the descriptive gains are much larger."
facts = ["I512"]
scripts = ["data/results/2026-12-15_crossending/check_endings.py", "data/results/2026-12-15_crossending/crossending.py", "data/results/2026-12-15_crossending/page_control.py"]
commit = "6fb9bcac"
files = ["check_endings_run.txt", "crossending_run.txt", "page_control_run.txt", "r_sites.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**The predicted i lengths before r improve by about 0.005 bit per target.** The effect falls short of the [criterion](criteria.md) frozen at `fc7df3c5`. This is a question about a page's usefulness for prediction. Earlier I220, P29 and I239 concern variation and associations at page or sheet level.

### Target and baseline

Use unmarked groups of P loci in hands 1–3 outside f57v. Endings here are group-final. A transcription gap can change which targets are eligible. Of 4,691 eligible n endings and 422 r endings, 117 pages on 70 numerical folios contain both families. For each r target take n endings on other numbered lines of the same hand and page panel. At least three are required. The resulting 414 targets include just 71 double i forms on 111 pages across 68 folios. The [direct source audit](check_endings_run.txt) verifies all 5,113 labels and 23,062 source-target links.

Split numerical folios by parity. Learn a logistic model per ending on the training half using hand, section, hand by section, quire, masked stem, stem suffixes, edge flags and neighboring group characters. Each masked a plus i sequence before n or r retains only its ending and a placeholder. Source residuals are observed double-i indicators minus their predicted probabilities. Divide their sum by their count plus four. Fit a single coefficient on training targets to add this score to the target log odds. At test time source n spellings on the new page are visible, target r spellings hidden.

| Test folios | Targets | Fitted coefficient | Gain in bits per target | Upper p |
|---|---:|---:|---:|---:|
| Odd | 203 | 0.461 | +0.006469 | 0.0869 |
| Even | 211 | 1.016 | +0.004393 | 0.1187 |

The upper tails use 9,999 random sign flips of held-out score totals by folio, assuming independent symmetric contrasts. Both must pass at 0.05. Excluding identical stems retains 406 targets and gives +0.008914 and +0.005738. Predicting n from r gains 0.002147 in one direction and loses 0.003604 in the other. See [all scores](crossending_run.txt) and [out-of-folio predictions](r_sites.tsv).

### What the controls can detect

The [additional controls](controls.md) were specified after the primary result. A shuffle of n residuals within hand and parity gives p = 0.001 in each direction. This also destroys the page-level clustering of n spellings. A stricter [page shuffle](page_control_run.txt) keeps the source pages intact within hand, quire and test parity. Reserve one parity of numbered lines for sources and the other for targets and repeat in reverse. At least two eligible pages are required per pool. Only one of the four descriptive comparisons is below 0.05, with p values 0.0965, 0.0482, 0.4827 and 0.2116. A page predictor based on single versus double e loses 0.000413 and 0.000347 bits on 405 common targets.

With a simulated coefficient of 1, a known baseline and the observed source residuals, the positive slope and upper p criterion passes in 23 and 16 of 200 panels. Even with a coefficient of 4 the counts are 146 and 117. The observed data do not establish that the same rule sets both endings. The test often misses a weak shared tendency.

### A stronger descriptive comparison

Predict n from n on other lines and require a different stem. The 4,592 eligible sites give +0.074258 and +0.057865 bits. The gains by hand are +0.001147 and −0.031394 for hand 1, +0.081239 and +0.069653 for hand 2, and +0.113822 and +0.092408 for hand 3. Other n labels on the same page can be sources for each other. This gives a reason to test earlier lines against later ones with disjoint roles. The contrast with r uses different denominators and base rates.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_crossending"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/crossending.py" "$W" > "$W/crossending_run.txt"
python3 "$D/check_endings.py" > "$W/check_endings_run.txt"
python3 "$D/page_control.py" > "$W/page_control_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
