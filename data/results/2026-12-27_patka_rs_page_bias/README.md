# Nesting, small-page bias and permutation calibration of the r/s foot-after-o effect

```toml
date = "2026-12-27"
name = "patka_rs_page_bias"
family = ""
what = "Nesting, small-page bias and permutation-calibration challenger for the r/s foot-after-o effect in the wheel alphabet (brick W2.PATKA.C5, preregistered)."
question = "Is the page and hand association of the r/s foot after o an artefact of page-in-hand nesting, small-page bias, or permutation calibration?"
measure = "(A) page->hand determinism and chain rule I(F;P)=I(F;H)+I(F;P|H); (B) raw I(F;P) vs global foot-permutation null, fixed-margin page-label permutation, first-order 2xK plug-in bias (K-1)/(2N ln2), page-size thresholds n>=5/10/15, mixed-foot pages, cluster bootstrap over the 188 pages, leave-one-page-out jackknife; (C) I(F;H) vs null, G-test, bias, leave-one-hand-out, bootstrap CI; (D) per-hand page MI and page s-share extremes (n>=15)."
null = "Null 1: global foot-label permutation among the 2701 occurrences, 2000 draws (holds foot and page margins). Null 2: fixed-margin page-label column permutation (holds page sizes and foot counts). Null 3: foot permuted within hand strata for I(F;P|H), 2000 draws (holds each hand's foot count and page composition)."
control = "Gate run and printed BEFORE manuscript scoring: plant_page eps=0.15 detected by I(F;P) (z +70.56, p 0.0005), by I(F;P|H) (z +70.44, p 0.0005) and on the n>=10 subset (z +75.12, p 0.0005); plant_hand eps=0.15 detected by I(F;H) (z +541.55, p 0.0005) and null on I(F;P|H) (z -1.50, p 0.9355); three random-foot negatives (seeds 101-103) null on page, hand and page|hand. Gate PASS."
script = "data/results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias.py"
verdict = "partly"
result = "Both associations survive: raw page MI 0.1285 bits is materially inflated by small-page bias (first-order bias 0.0499 bits = 38.9% of raw; null mean 0.0563), yet the page-within-hand excess survives bias correction (raw I(F;P|H) 0.1203 vs Null 3 mean 0.0550, excess +0.0653 bits, z +13.41, p 0.0005) and all page-size thresholds n>=5/10/15 (excess +0.0613 to +0.0648, z +12.24 to +13.49), while hand is nested in page (188/188 pages belong to one hand) and nonzero (I(F;H) 0.0082 vs null 0.0005, z +14.73, p 0.0005)."
facts = []
scripts = ["data/results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias.py"]
files = ["data/results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias_run.txt", "data/results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias_results.json"]
data_in_git = true
```

Exploratory challenger brick **W2.PATKA.C5** (parent `W2.PATKA.R1`, preregistered in
`voynich-ledger/logs/W2.PATKA.C5/prereg.json` before this run). It is not a blind
confirmation: the question follows an already exploratory result
(`2026-12-27_patka_rs_foot`, replicated in `2026-12-27_patka_rs_foot_repl` and
stratified in `2026-12-27_patka_rs_stratified`).

## Data

`box.sources.words(hands="123")`, first canonical reading of each word, every
occurrence of unit `o` directly followed by unit `r` or `s`:

- **N = 2701** (r = 2371, s = 330), **188 pages**, hands 1 / 2 / 3 = 1450 / 618 / 633.
- Page -> hand determinism: **188/188** pages belong to one hand (0 violations).
- Foot by page: **115** mixed-foot pages, **72** r-only pages, **1** s-only page; the
  r-only pages carry **799** r occurrences and have zero MI by themselves.

## Control gate (passed before the manuscript was scored)

| control | what was checked | result |
|---|---|---|
| `plant_page` eps=0.15 | I(F;P), I(F;P\|H), n>=10 subset | obs 0.4440, z +70.56, p 0.0005; obs 0.4435, z +70.44, p 0.0005; z +75.12, p 0.0005 -> **PASS** |
| `plant_hand` eps=0.15 | I(F;H) detected; I(F;P\|H) null | obs 0.2923, z +541.55, p 0.0005; I(F;P\|H) obs 0.0480, z -1.50, p 0.9355 -> **PASS** |
| negative seeds 101 / 102 / 103 | page, hand, page\|hand null | page z +0.45 / -0.71 / -0.92; hand z +0.11 / -0.94 / +0.79; page\|hand z +0.46 / -0.58 / -1.09 (all p >= 0.17) -> **PASS** |

**CONTROL GATE: PASS.** The MI self-test (hand-computed 8-sample table,
0.188721875541 bits) passes for both the scalar and the batched implementation.

## (A) Nesting

- I(F;P) = **0.128486** bits; I(F;H) = **0.008175** bits; I(F;P|H) = **0.120311** bits.
- Chain rule: I(F;H) + I(F;P|H) = 0.128486, identity difference **6.939e-17** bits.
- I(F;H|P) = 0 exactly in the sample because page -> hand is deterministic.
- Per hand: hand 1 n=1450, 112 pages, I(F;P|H=h)=0.1288; hand 2 n=618, 46 pages,
  0.1226; hand 3 n=633, 30 pages, 0.0988 bits.

## (B) Page bias

- Raw I(F;P) = **0.1285** bits; first-order bias (K-1)/(2N ln2) = **0.0499** bits
  (**38.9 %** of raw); bias-corrected = **0.0785** bits.
- Null 1 (global foot permutation): mean **0.0563 +- 0.0051**, excess **+0.0722**
  bits, **z +14.08**, p 0.0005, G 481.10, df 187.
- Null 2 (fixed-margin page-label permutation): mean **0.0563 +- 0.0050** (agrees
  with Null 1).
- I(F;P|H): raw **0.1203**; bias term 0.0494; Null 3 (foot permuted within hand)
  mean **0.0550 +- 0.0049**, excess **+0.0653** bits, **z +13.41**, p 0.0005.
- Within-hand page-label permutation (200 draws, cross-check): mean
  **0.0554 +- 0.0051**.
- Mixed-foot diagnostic: 115 mixed, 72 r-only, 1 s-only; r-only pages carry 799 r
  occurrences (zero MI by themselves).

Page-size thresholds (pages with n >= t):

| t | pages | N | I(F;P) raw | bias | null mean | excess | z | p | I(F;P\|H) raw | cond. null | cond. excess | cond. z | cond. p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 175 | 2663 | 0.1258 | 0.0471 | 0.0537 +- 0.0050 | +0.0721 | +14.55 | 0.0005 | 0.1173 | 0.0525 | +0.0648 | +13.49 | 0.0005 |
| 10 | 122 | 2308 | 0.1179 | 0.0378 | 0.0428 +- 0.0051 | +0.0751 | +14.62 | 0.0005 | 0.1062 | 0.0422 | +0.0639 | +12.87 | 0.0005 |
| 15 | 77 | 1775 | 0.1143 | 0.0309 | 0.0341 +- 0.0055 | +0.0802 | +14.67 | 0.0005 | 0.0944 | 0.0331 | +0.0613 | +12.24 | 0.0005 |

- Cluster bootstrap over the 188 pages (1000 draws, pages resampled with
  replacement): I(F;P) 95 % CI **[0.1066, 0.1505]**.
- Leave-one-page-out jackknife: min **0.1240** (f87v, n=15), max **0.1302** (f113v,
  n=36), mean 0.1285, jackknife SE **0.0118**.

## (C) Hand

- Raw I(F;H) = **0.0082** bits; bias (K=3) = **0.0005**; Null 1 mean
  **0.0005 +- 0.0005**; excess **+0.0077** bits; **z +14.73**, p 0.0005;
  G **30.61**, df 2.
- Leave-one-hand-out I(F;H): drop hand 1 -> 0.0176; drop hand 2 -> 0.0031; drop
  hand 3 -> 0.0044.
- Leave-one-page-out: min 0.0059, max 0.0099, mean 0.0082, jackknife SE 0.0051.
- Stratified cluster bootstrap (pages within hand, 1000 draws): I(F;H) 95 % CI
  **[0.0014, 0.0223]**; I(F;P|H) 95 % CI **[0.0979, 0.1404]**.
- Hand is nested in page by construction: it is the between-hand component of
  page-level variation, not a second independent mechanism.

## (D) Per-hand page MI and page s-share extremes

| hand | N | pages | I(F;P) raw | bias | null mean | excess | z | p | pages n>=15 | s-share min | s-share max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1450 | 112 | 0.1288 | 0.0552 | 0.0626 +- 0.0072 | +0.0662 | +9.18 | 0.0005 | 40 | f8v 0.000 (n=15) | f87v 0.600 (n=15) |
| 2 | 618 | 46 | 0.1226 | 0.0525 | 0.0563 +- 0.0088 | +0.0663 | +7.50 | 0.0005 | 17 | f39v 0.000 (n=18) | f85r2 0.222 (n=18) |
| 3 | 633 | 30 | 0.0988 | 0.0330 | 0.0364 +- 0.0093 | +0.0623 | +6.73 | 0.0005 | 20 | f108r 0.000 (n=15) | f114r 0.474 (n=19) |

Page s-share extremes (all hands, pages n>=15): lowest f108r 0.000 (n=15),
f112r 0.000 (n=24), f13r 0.000 (n=15), f15v 0.000 (n=22), f18r 0.000 (n=15);
highest f113r 0.388 (n=49), f89v2 0.407 (n=27), f93r 0.429 (n=21), f114r 0.474
(n=19), f87v 0.600 (n=15).

## Verdict: **partly** (exploratory)

Pre-registered rule applied: the gate passed; the page-within-hand excess
survives bias correction and all page-size thresholds, while raw page MI is
materially inflated by small-page bias (bias term 38.9 % of raw; null mean is
0.0563 of the 0.1285 raw), and the hand effect is nested in page and nonzero.
So the page association is not an artefact of nesting, small-page bias, or
permutation calibration, but raw page MI overstates the excess and the hand
channel cannot be separated as an independent mechanism from page.

## Limits

- Conditional on `r` and `s` being distinct letters: under `sources.RS_HOOK`
  every foot has both readings, so the foot is unidentifiable (as in the parent
  brick).
- Hand is nested in page (188/188 pages one hand); the hand effect is the
  between-hand component of page variation.
- A page effect within skeleton is context dependence, not yet plaintext
  information; it is compatible with a page setting or a scribal habit.
- This is an exploratory challenger after an exploratory lead; it is not a
  blind confirmation.
- The `before` channel (0.0428 bits in the parent bricks) is not decomposed
  here; `W2.PATKA.C1` found it to be lexical skeleton composition.

## What would show this was done wrong

- A population or marginal mismatch (N, r/s counts, 188 pages, hand counts)
  or a page->hand violation.
- Failure of any control-gate check (plant_page detected only by one statistic,
  plant_hand leaking into I(F;P|H), or a random-foot negative significant).
- A chain-rule identity difference above 1e-12, or the per-hand page excess
  vanishing after removing small pages/r-only pages in a replication.
- Treating the plug-in raw MI as bias-free (it is not: bias 0.0499 bits) or
  claiming hand as an independent mechanism (it is nested in page).

## Exact commands and hashes

```
cd data && PYTHONPATH=../scripts ../.venv/bin/python3 \
    results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias.py \
    > results/2026-12-27_patka_rs_page_bias/patka_rs_page_bias_run.txt
```

- Runtime 8.98 s; two runs byte-identical.
- `patka_rs_page_bias.py` sha256 `0c7bd418c59ca20339852a8bd33669f7b30967d97fc7c807ba052fd6cbab3a26`
- `patka_rs_page_bias_run.txt` sha256 `c4b6df37615053731bc3ab4d0b2d5547cc243ff1842ca5d66406ff2998a2c58c`
- `patka_rs_page_bias_results.json` sha256 `71fb6098a1038b058a0817baaa05dc2b58d9ee824ca3869bad3ef94efc1486be`
