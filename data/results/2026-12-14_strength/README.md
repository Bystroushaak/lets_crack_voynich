# How often would the switch sample detect a common association?

```toml
name = "strength"
date = 2026-12-14
family = "astra"
what = "Power of the cross-folio prediction test at 935 switch sites with fixed page margins"
question = "Could the page test detect a common association as strong as the one measured across all eligible cases?"
measure = "Fraction of simulated gains above the 95th percentile of an independent page shuffle reference."
null = "Random assignment of the observed number of target t signs to the observed sites of each page."
control = "Independent null trials, enumeration of small labelled tables and comparison with the original scoring code."
script = "data/results/2026-12-14_strength/strength.py"
scripts = ["data/results/2026-12-14_strength/strength.py"]
commit = "dc2ac281"
verdict = "partly"
result = "At a common odds ratio of 2.164 the page test detects 18,906 of 20,000 simulated associations. The score for the manuscript is low even among simulations with the observed number of paired t signs."
facts = ["I480"]
files = ["strength_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In [I479](../2026-12-14_following/README.md), the next visible `k` or `t` beyond a written group helped predict the choice after `qo` on other folios. The result weakened on the 935 sites where the reader can switch between `k` and `t` on a fixed input. A common association across pages as strong as the pooled estimate from all 2,678 cases would usually be detected even on those 935 sites. In the actual text the gain is 3.364487 bits, below the page test threshold of 11.141020.

## What the simulation holds fixed

Keep the same 935 sites, hands, folio split and later signs. On each page keep the number of targets labelled `t`. Under a uniform shuffle the number of targets labelled `t` that also have a later `t` has a hypergeometric distribution. To simulate a common conditional odds ratio w, weight an allocation with x such pairs by w to the power x. With n sites, u later signs equal to `t` and v target signs equal to `t`, the relative weight of a table is

```text
choose(u, x) * choose(n - u, v - x) * w^x
```

Sample tables independently across pages. Within a page, hand and folio parity are fixed. Any assignment with the same table gives the same score. Refit the two hand-based models of I479 in both directions for every draw. Sum their held-out log likelihood gains over the hand frequency, in bits.

The primary threshold is the 19,000th sorted total in an independent set of 20,000 draws at w = 1. Count totals strictly above that threshold, with a numerical tolerance of 1e-8 bits. Each row below uses 20,000 fresh draws. The last column also requires improvement on both folds.

| Common odds ratio | Basis | Mean bits per site | Above threshold | At most observed | Above threshold and both positive |
|---:|---|---:|---:|---:|---:|
| 1 | Independent null check | 0.003497 | 986 | 9,683 | 980 |
| 1.664 | Estimate for the switch sites | 0.016291 | 14,384 | 979 | 13,956 |
| 2.164 | Estimate for all eligible sites | 0.025951 | 18,906 | 153 | 18,227 |

The two estimates come from the within-page odds ratios in I479. At 2.164 the simulated mean gain per site is close to the observed 0.028255 on the full sample. Detection rates under the assumed common odds ratios are 71.9% at 1.664 and 94.5% at 2.164.

## Where the prediction fails

On switch sites the largest loss occurs for hand 3 when predicting odd folios from even ones. The counts below show how often the hidden target is `t`. For example, on even folios assigned to hand 3 the proportion rises from 14.5% to 37.6%. On odd folios it stays near 22% for either later sign.

| Hand | Test folios | Later k | Later t | Test gain, bits |
|---|---|---:|---:|---:|
| 1 | Even | 4/25 | 7/15 | 2.222099 |
| 1 | Odd | 12/42 | 8/12 | 1.345954 |
| 2 | Even | 17/131 | 22/84 | 4.407900 |
| 2 | Odd | 17/99 | 23/82 | 2.268027 |
| 3 | Even | 19/131 | 38/101 | 0.000789 |
| 3 | Odd | 22/101 | 16/73 | −7.035327 |

The log includes all hand labels. As a secondary check after inspecting the scores, retain the simulations at 1.664 with exactly the observed 116 paired `t` signs. This fixes the entire pooled table as well as the page margins. Among these 1,460 draws, 34 score as low as the observed text or lower. The common odds factor cancels once the total pair count is fixed. How the pairs are distributed across hands and folds matters for prediction.

**Limits** This calibrates the page shuffle only. The model assumes a common odds ratio and independent page tables. It leaves out clustering within lines and any rule that varies by section, hand or folio. The two odds ratios are descriptive estimates from overlapping samples. The hand breakdown and the conditional check are exploratory. The low score is hard to reconcile with a uniform association of the larger size under this model. It leaves heterogeneous associations and the use of the ring switch unresolved.

## Reproduction

**Files** [strength.py](strength.py) prints the [full run](strength_run.txt). The program checks the table probabilities against exhaustive labelled allocations through eight sites, verifies each simulated page margin and compares the first 100 scores per simulation batch with the original I479 implementation. Use the same project Python environment from `data/`.

```bash
C="$PWD/results/2026-12-14_following"
I="$PWD/results/2026-12-14_qoty"
L="$PWD/results/2026-12-14_join"
V="$PWD/results/2026-12-14_echo"
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$C:$I:$L:$V:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
python3 results/2026-12-14_strength/strength.py
```
