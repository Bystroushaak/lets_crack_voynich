# Independent replication of the stratified r/s-foot test (brick W2.PATKA.C1.R1): pre-registered gate failed; post-hoc diagnostic reproduces observed MIs and significance

```toml
date = "2026-12-27"
name = "patka_rs_stratified_repl"
family = ""
what = "Independent count-based reimplementation (own MI, random-key within-stratum permutation, stratified G/chi-square, exact conditional logistic) of the stratified r/s-foot-after-o test W2.PATKA.C1, with a pre-registered control gate and a separately labelled post-hoc gate-repair diagnostic."
question = "Does an independent implementation with fresh seeds reproduce the stratified within-before and within-skeleton page and hand effects on the r/s foot after o (N=2701; page z +12.71/+11.89, hand z +6.75/+4.66)?"
measure = "Observed MI I(foot;target) in bits; WSP z and within-stratum permutation p (unconditional MI against foot labels permuted within before/skeleton/stem_e strata); stratified G and chi-square; conditional MI; exact conditional logistic LR; per-hand and leave-out WSP; comparison with the original z (5% tolerance) and observed MI (4 decimals)."
null = "Within-stratum foot-label permutations (2000 draws; fresh seeds 20261229-20261231); composition-only plants (before, skeleton) expected null only on skeleton-target tests; Bernoulli(p=0.85) random feet on 24 checks; 500 draws for the control gate."
control = "Pre-registered gate FAILED 38/40 and the run is VOID (no manuscript verdict): plant_skeleton WSP(before,hand) G z +3.75 p 0.0020 (not a valid null expectation: a skeleton-only plant keeps a within-before hand link) and random_203 G(before,page) z +2.66 p 0.0060 (1 of 24 random checks, passes Bonferroni 0.05/24 = 0.00208). A post-hoc corrected gate with valid expectations PASSED 32/32; the pre-registered script and its recorded output are left byte-identical."
script = "data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl.py"
verdict = "partly"
result = "Pre-registered run: control gate failed (38/40) -> void. Post-hoc diagnostic (separate script, corrected gate 32/32): observed MI matches the original to 4 decimals on every channel (0.1285 page, 0.0082 hand), all effects keep sign and significance (WSP(skeleton,page) z +11.25 vs +11.89; WSP(skeleton,hand) z +4.25 vs +4.66; per-hand +7.94/+4.69/+4.53; conditional logistic LR 13.61, p 0.0011), two of six z values fall outside the pre-registered 5% tolerance (5.3% and 8.8%, Monte Carlo sd), and the stratified G/conditional-MI statistic is underpowered for page|skeleton (z +1.62, p 0.053)."
facts = []
scripts = ["data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl.py", "data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag.py"]
files = ["data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_run.txt", "data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag_run.txt", "data/results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag_results.json"]
data_in_git = true
```

**Result in one word: partly.** The pre-registered replication run is **void**: its control gate failed
38/40 and the script stopped before any manuscript statistic. A clearly labelled **post-hoc diagnostic**
(separate script, corrected gate 32/32) shows that the independent implementation reproduces the
original observed MIs to 4 decimals and every effect keeps its sign and significance, but two of six
z values fall slightly outside the pre-registered 5 % tolerance and the stratified G/conditional-MI
statistic has low power for the within-skeleton page effect. This is **not** a confirmatory "yes".

## What was asked

Independent replication of `data/results/2026-12-27_patka_rs_stratified/` (brick W2.PATKA.C1), which
reported that for the 2,701 occurrences of unit `o` directly followed by `r` or `s` (hands 1-3, REVA
default reading, first reading), the page and hand effects on the foot survive stratifying by the
preceding unit, the exact word skeleton, or the e-collapsed skeleton:

| test | original observed MI | original z (seed 20261228) |
|---|---|---|
| WSP(before, page) | 0.1285 bits | +12.71 |
| WSP(skeleton, page) | 0.1285 bits | +11.89 |
| WSP(before, hand) | 0.0082 bits | +6.75 |
| WSP(skeleton, hand) | 0.0082 bits | +4.66 |
| WSP(stem_e, page) | 0.1285 bits | +11.19 |
| WSP(stem_e, hand) | 0.0082 bits | +4.39 |

The brief required independent code (no import from the original module), fresh seeds, the same
control gate, and a comparison of observed MIs and z values.

## Pre-registered run (void)

Script `patka_rs_stratified_repl.py` (sha256 `3a62024e5e260c9fa91aa20b4447e7770077e0f21aa5b4eb89b8f8be2b48e235`),
output `patka_rs_stratified_repl_run.txt` (sha256 `01ad79d3fde8ba421831694dd3a98a6e7a49a069d73dfc118f60a59c85dbb62c`,
two runs byte-identical). Universe: **N = 2,701 (r = 2,371, s = 330)**, 188 pages, 3 hands, 675 skeletons,
647 e-collapsed skeletons, 30 `before` values. Methods: own count-based MI; random-key within-stratum
permutation; stratified G and chi-square; conditional MI; exact conditional logistic.

**Pre-registered control gate: FAIL 38/40 -> `VERDICT: control failed (void). No manuscript verdict.`**
The two failed checks:

| failed check | MI-WSP | G |
|---|---|---|
| `plant_skeleton`, WSP(before,hand), within-before null | z +1.60, p 0.0619 | **z +3.75, p 0.0020** |
| `random_203`, WSP(before,page), within-before null | z +1.63, p 0.0619 | **z +2.66, p 0.0060** |

By the pre-registered rule this run is recorded as **void**. The script returned at the gate and wrote
no manuscript numbers.

## Diagnosis of the two failed checks (post-hoc, section A of the diagnostic)

1. **`plant_skeleton` on WSP(before,hand) is not a valid null expectation.** The skeleton-only plant
   sets the foot as a function of the whole word skeleton, and the skeleton contains `before`. Inside a
   `before` stratum, the remaining skeleton composition differs by hand (hands use different
   vocabulary), so a foot that is a function of the skeleton inherits a foot-hand link inside `before`
   (within-`before` between-hand variance of skeleton s-share = 0.00559 bits^2). The valid null checks
   for the same plant hold the skeleton fixed and are null: WSP(skeleton,hand) MI z +0.47 p 0.3273,
   G z -0.86 p 0.8164; WSP(skeleton,page) MI z -0.79 p 0.7725, G z -0.78 p 0.7824. The original
   W2.PATKA.C1 gate tested `plant_skeleton` only on skeleton-target tests for this reason.
2. **`random_203` G(before,page) is one of 24 random-foot checks.** At p<=0.01 the expected number of
   flags among 24 null checks is 0.24; the observed single flag at p = 0.0060 is unremarkable and its
   MI-WSP counterpart is p 0.0619. Under Bonferroni FWER 5 % over 24 checks (threshold 0.05/24 =
   0.00208) it passes. The pre-registered gate required every one of the 24 checks to have p > 0.01.

## Post-hoc diagnostic (not pre-registered, exploratory)

Script `patka_rs_stratified_repl_diag.py` (sha256 `4453488f7e0688933d096e028799326f20e4c027d084ea5e9169317153b9fcf2`),
output `patka_rs_stratified_repl_diag_run.txt` (sha256 `44e964ecb23e736a3287131365b2e460e854ecd8959ad8cda59c50a129cde12f`,
two runs byte-identical), tables `patka_rs_stratified_repl_diag_results.json`
(sha256 `1c9a869d2e7883a293818e3005bfb2649faf88fd438c7f074b19ca9fc130c346`). This companion imports the
pre-registered script's functions, repeats the failed checks to diagnose them, and then runs a
**corrected post-hoc gate** with valid expectations (positive plants detected; composition-only
plants null only on skeleton-target tests; 24 random-foot checks at Bonferroni FWER 5 %). It does not
alter the pre-registered script or its output.

**Corrected post-hoc gate: PASS 32/32** (random-foot checks with p<=0.01: 1/24, expected 0.24).

### Unconditional MI, global foot permutation (seed 20261229, D=2000)

| channel | K | MI (bits) | null (bits) | z | p |
|---|---|---|---|---|---|
| hand | 3 | 0.0082 | 0.0005 +- 0.0005 | +14.70 | 0.0005 |
| page | 188 | 0.1285 | 0.0562 +- 0.0049 | +14.71 | 0.0005 |
| before | 30 | 0.0428 | 0.0078 +- 0.0019 | +18.77 | 0.0005 |
| after | 25 | 0.0088 | 0.0063 +- 0.0017 | +1.48 | 0.0830 |
| skeleton | 675 | 0.1846 | 0.1478 +- 0.0078 | +4.71 | 0.0005 |
| stem_e | 647 | 0.1783 | 0.1415 +- 0.0077 | +4.80 | 0.0005 |

### Primary WSP and stratified G (fresh seeds 20261229-31, D=2000)

| stratum -> target | observed MI | new null (bits) | new z | 3-seed WSP z | G z (p) | original z | rel. diff |
|---|---|---|---|---|---|---|---|
| before -> page | 0.1285 | 0.0602 +- 0.0053 | +12.87 | +12.87, +12.88, +13.24 | +7.54 (0.0005) | +12.71 | 1.3 % AGREE |
| skeleton -> page | 0.1285 | 0.0675 +- 0.0054 | +11.25 | +11.25, +11.52, +11.48 | +1.62 (0.0525) | +11.89 | **5.3 % CHECK** |
| before -> hand | 0.0082 | 0.0013 +- 0.0010 | +7.00 | +7.00, +6.88, +6.60 | +4.46 (0.0005) | +6.75 | 3.6 % AGREE |
| skeleton -> hand | 0.0082 | 0.0026 +- 0.0013 | +4.25 | +4.25, +4.50, +4.26 | +3.66 (0.0015) | +4.66 | **8.8 % CHECK** |
| stem_e -> page | 0.1285 | 0.0681 +- 0.0053 | +11.39 | +11.39, +11.48, +11.27 | +2.17 (0.0165) | +11.19 | 1.8 % AGREE |
| stem_e -> hand | 0.0082 | 0.0025 +- 0.0013 | +4.53 | +4.53, +4.46, +4.45 | +3.36 (0.0005) | +4.39 | 3.2 % AGREE |

- **Observed MI equals the original to 4 decimals on all four primary pairs** (0.1285 page, 0.0082 hand).
- All six WSP z values have the same sign and p <= 0.0025; the three-seed spread is 0.09-0.40.
- Two z values miss the pre-registered 5 % tolerance: skeleton->page 5.3 % lower, skeleton->hand
  8.8 % lower. Both differ because the within-skeleton null sd is a Monte Carlo estimate from 2000
  draws (new sd 0.0054 vs original 0.0051 for page; 0.0013 vs 0.0012 for hand), not because the
  observed MI differs. By the pre-registered criterion the script marks them CHECK, so the strict
  diagnostic verdict is **partly**, not yes.
- The stratified G statistic equals 2 ln 2 * N * conditional MI(foot; target | stratum): it strongly
  confirms before->page (+7.54) and before->hand (+4.46) but is underpowered for skeleton->page
  (+1.62, p 0.0525) and stem_e->page (+2.17), in line with the conditional-MI table below. The
  powerful test of the unconditional page MI against a within-skeleton null is WSP(skeleton,page)
  (+11.25, p 0.0005), as in the original brick.

### Secondary conditional MI I(foot; target | stratum) (D=2000, seed 20261229)

| target \| stratum | observed (bits) | null (bits) | new z | original z |
|---|---|---|---|---|
| page \| before | 0.2786 | 0.2287 +- 0.0070 | +7.09 | +7.30 |
| hand \| before | 0.0226 | 0.0124 +- 0.0023 | +4.46 | +4.27 |
| page \| skeleton | 0.2752 | 0.2669 +- 0.0051 | +1.61 (p 0.0620) | +1.68 |
| hand \| skeleton | 0.0543 | 0.0418 +- 0.0034 | +3.66 | +3.69 |

### Per-hand, leave-out, conditional logistic

- Per-hand WSP(skeleton,page): hand 1 n=1450 s=177 obs 0.1288 z +7.94 (orig +7.80); hand 2 n=618 s=44
  obs 0.1226 z +4.69 (orig +4.81); hand 3 n=633 s=109 obs 0.0988 z +4.53 (orig +4.58).
- Leave-out WSP(skeleton,page): drop `F` z +11.44, drop `ch|F` z +9.37, drop both z +9.92 (orig
  +11.44 / +9.59 / +9.69). Leave-out WSP(skeleton,hand): +4.63 / +3.44 / +2.87 (orig +4.56 / +3.35 / +2.76).
- Exact conditional (fixed-effects) logistic for hand with skeleton strata: 74 strata, 1663 rows,
  beta[2] = +0.2569 (se 0.2234), beta[3] = -0.5069 (se 0.1795), **LR chi2 = 13.614 on 2 df,
  p = 0.001106** (same direction as the original hand effect).

## Bugs found in the pre-registered companion script (kept unchanged)

The pre-registered script returned at its failed gate, so its manuscript section was never executed.
When the diagnostic tried to reach the same section 5, two defects appeared in that unreachable code:

1. It calls `stats.logsumexp`, which does not exist in `scipy.stats` (`AttributeError`).
2. Its conditional-logistic shortcut handles only two hands per stratum and silently drops the third
   hand in 3-hand strata (1428 rows instead of 1663).

Both are fixed **only** in `patka_rs_stratified_repl_diag.py` (general polynomial-convolution
likelihood and `scipy.special.logsumexp`, L-BFGS-B converged). The pre-registered script and its
recorded `run.txt` are kept byte-identical, so the recorded void result remains reproducible. Any
future rerun should use a clean copy with both fixes and a valid gate.

## Interpretation

- The independent implementation confirms the deterministic part of the replication exactly
  (observed MIs to 4 decimals) and confirms every qualitative pattern: page and hand effects survive
  `before`, `skeleton` and `stem_e` controls; the page effect holds within each hand; dropping the two
  largest skeletons does not remove it; the exact conditional logistic gives a significant hand
  effect (p 0.0011).
- The pre-registered replication run itself is **void** because its gate contained one invalid null
  expectation and one over-strict 24-check rule. That failure is a gate-design error of this brick,
  not evidence against the parent result. It is recorded as the primary outcome.
- The post-hoc diagnostic is **not confirmatory**: it was written after seeing the gate failure and
  the original numbers. It supports the parent result but does not replace an independent blind
  replication.
- Statistical caveat: the stratified G / conditional-MI statistic has low power for
  `page|skeleton` (z +1.61 to +1.68, p ~0.05), while the pre-registered primary WSP(skeleton,page)
  is +11.25 (p 0.0005). Both are reproduced; the difference comes from how the two statistics weight
  small strata/cells, as already discussed in the parent README.
- As in the parent and all patka_r_s bricks, under `sources.RS_HOOK` every r/s foot is ambiguous; the
  result is conditional on the canon reading that `r` and `s` are distinct signs.

## Limits and what would show this was done wrong

- Pre-registered run is void; the diagnostic is post-hoc and not blind. A clean replication with the
  corrected gate pre-registered before running is the successor brick (W2.PATKA.C1.R2).
- Would be shown wrong by: an independent implementation getting different observed MI (it does not:
  matches to 4 decimals); a valid-null check failing for reasons not covered by the diagnosis (the
  corrected gate passed 32/32, random checks 1/24 at p<=0.01); the z discrepancy exceeding Monte Carlo
  error (three seeds give spread <= 0.40, and the null sd is estimated from 2000 draws, ~1.6 % SE);
  the conditional logistic failing after fixing the two script bugs (it converges, LR 13.61, p 0.0011);
  or the page effect disappearing under a confound not used here (line position, page e/i counts,
  alternative readings — successor briefs).

## Exact commands (from `data/`)

```
PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl.py > results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_run.txt 2> results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_stderr.txt
PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag.py > results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag_run.txt 2> results/2026-12-27_patka_rs_stratified_repl/patka_rs_stratified_repl_diag_stderr.txt
```

(Standard repo form: `cd data && PYTHONPATH=../scripts uv run --no-sync --project .. python results/...`.)
Runtime about 18-23 s per script. Both outputs were reproduced twice with identical sha256; the
pre-registered script was also re-run and matched its recorded output byte for byte.

## Files

| file | sha256 | note |
|---|---|---|
| `patka_rs_stratified_repl.py` | `3a62024e...b48e235` | pre-registered replication script (unchanged) |
| `patka_rs_stratified_repl_run.txt` | `01ad79d3...dbb62c` | pre-registered gate FAIL 38/40, void |
| `patka_rs_stratified_repl_diag.py` | `4453488f...b3f9fcf2` | post-hoc diagnostic companion |
| `patka_rs_stratified_repl_diag_run.txt` | `44e964ec...9cde12f` | post-hoc diagnostic output |
| `patka_rs_stratified_repl_diag_results.json` | `1c9a869d...30c346` | post-hoc diagnostic tables |

Parent: `data/results/2026-12-27_patka_rs_stratified/` (brick W2.PATKA.C1). Brick: `W2.PATKA.C1.R1`.
No fact rows or registries were edited; the repository owner assigns fact codes.
