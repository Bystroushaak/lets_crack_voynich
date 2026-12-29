# Predicting k or t after qo across a written gap

```toml
name = "following"
date = 2026-12-14
family = "astra"
what = "Predict k or t after qo using the next visible k or t outside the written group"
question = "Does the same context predict the choice on other folios and at sites that allow the ring switch?"
measure = "Held-out log likelihood gain in bits over the training frequency for each hand."
null = "Shuffle target labels within pages or within folio parity, hand and the next three masked characters."
control = "Mask all qo targets, reverse the training split, keep one target per locus and plant a noisy copying rule."
script = "data/results/2026-12-14_following/following.py"
scripts = ["data/results/2026-12-14_following/following.py"]
commit = "7a794b78"
verdict = "partly"
result = "The later sign improves predictions in both directions across 2,678 cases. On the 935 sites that allow the switch the gain changes sign between folds."
facts = ["I479"]
files = ["following_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** Hide every `k` or `t` immediately after `qo`. Skip to the end of the written group containing the target, then look for the first remaining `k` or `t` in the same fragment. When this later sign is `k`, the target is `t` in 281 of 1,582 cases (17.8%). When it is `t`, the target is `t` in 386 of 1,096 cases (35.2%). A model trained on odd folios improves on the hand frequency on even folios. The reverse split also works. The [ring switch](../2026-12-14_qoty/README.md) admits a smaller set of sites where this prediction improves on only one split.

## Which signs count

The [reader](../2026-12-14_qoty/qoty_swap.py) uses the same paragraph fragments as I478. Join the transcribed groups within each fragment and reduce `ain`, `aiin` and `aiiin` to `N` for context and reachability. Three of the 4,194 targets lack a numeric folio (two on fRos.140 and one on fRos.143). Keep both faces of each numbered folio in the same fold. Mask all targets as `qo_` for context features in both training and test data.

The first scan ignores gaps. Among 4,191 sites the nearest unmasked member of the pair on the left gives a gain of 39.775 bits. The nearest on the right gives 86.692 bits. Here a missing neighbour has its own category. The log also reports the first one or three compact characters on each side.

For the gap test, require the target group to start with the entire `qo[kt]` sequence. This leaves 4,166 targets. Skip the entire group and drop cases with no visible member of the pair later in the fragment. The remaining 2,678 cases form the `known-all` sample. For `known-switch`, also require that the original prefix can reach state 81 before `q` and that the suffix after the target can be written from state 44, allowing clipped fragment edges. This tests each site separately. The `first` samples retain only the first eligible case per locus in each sample.

| Sample | Later k, target k / t | Later t, target k / t | Page-stratified odds ratio | Informative pages |
|---|---:|---:|---:|---:|
| All eligible | 1,301 / 281 | 710 / 386 | 2.164 | 117 |
| Switch possible | 466 / 93 | 260 / 116 | 1.664 | 51 |

The Mantel–Haenszel odds ratios use pages with both levels of each variable, covering 2,431 and 753 cases respectively. They describe association within pages. Prediction on a different folio is a separate test.

## Prediction and controls

For each hand, estimate the training probability of `t` as `p = (T + 1)/(n + 2)`. Keep the unknown hand label as a separate category. Given a feature value for that hand, estimate `q = (T_feature + 8p)/(n_feature + 8)`. Sum the base-two log ratio of the two models' probabilities for the observed test labels, using the contextual model in the numerator. Each fold uses only the other parity for training. Positive values mean better prediction. Totals use unrounded scores.

| Sample | Sites | Test even, bits | Test odd, bits | Total, bits | Page ≥ total | Right 3 ≥ total |
|---|---:|---:|---:|---:|---:|---:|
| known-all | 2,678 | 42.324 | 33.343 | 75.667 | 0 | 0 |
| first-all | 1,693 | 35.549 | 23.724 | 59.274 | 0 | 0 |
| known-switch | 935 | 6.955 | −3.590 | 3.364 | 497 | 32 |
| first-switch | 615 | 3.408 | −4.133 | −0.726 | 706 | 255 |
| planted | 935 | 131.565 | 79.394 | 210.959 | 0 | 0 |

Each control column counts how often a shuffled total matched or exceeded the observed total in 999 trials. Shuffle only the target labels, either within each page or within each combination of fold, hand and up to three masked characters immediately following the target. Refit both models on every trial. The controls preserve different aspects of the text. In the full eligible sample 2,484 and 2,053 sites belong to cells containing both labels. In the switch sample these counts fall to 795 and 555. The planted control copies the later sign onto the switch sample with an independent 20% chance of flipping each label.

**Limits** The comparison is exploratory. We chose the next sign beyond the group after inspecting seven features. The planted rule yields about eight times as much gain per site as observed across all eligible cases (0.226 versus 0.028 bits). Power at the observed strength remains untested. The shuffles hold contexts and site membership fixed, including switch eligibility computed from the original surrounding text. They do not generate new readable fragments. The within-page association on switch sites coexists with weak transfer between folios. The scores measure prediction quality and give no evidence of a particular direction of writing or a hidden payload.

## Reproduction

**Files** [following.py](following.py) prints the [full run](following_run.txt), including all tested contexts, sample sizes and shuffle medians. In the raw counts 0 means `k` and 1 means `t`. Run from `data/` in the project Python environment.

```bash
I="$PWD/results/2026-12-14_qoty"
L="$PWD/results/2026-12-14_join"
V="$PWD/results/2026-12-14_echo"
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$I:$L:$V:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
python3 results/2026-12-14_following/following.py
```
