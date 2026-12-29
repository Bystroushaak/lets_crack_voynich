# Do the page and hand effects on the `r`/`s` foot after `o` survive stem/skeleton control? (brick W2.PATKA.C1, exploratory)

```toml
date = "2026-12-27"
name = "patka_rs_stratified"
family = ""
what = "Challenger test of whether the page and hand effects on the r/s foot after o (2026-12-27_patka_rs_foot) survive holding the preceding unit, the exact word skeleton, or the e-collapsed skeleton fixed."
question = "Do the page and hand effects on the r/s foot after o survive stratifying by the preceding unit (stem context) and by the exact word skeleton, or are they explained by the stem/vocabulary mix?"
measure = "Unconditional MI I(foot; target) in bits (page, hand, before, after, skeleton, stem_e). Primary composition-controlled test WSP(stratum, target): the same unconditional MI against foot labels permuted within strata (before / skeleton / stem_e), 2000 draws, one-sided permutation p and z. Secondary: conditional MI I(foot; target | stratum) with the same within-stratum null."
null = "Foot labels permuted within strata of before, skeleton or stem_e (each stratum's number of s feet and the page/stratum composition held); global foot permutation for the unconditional table; random-foot negatives seeds 101-103."
control = "Gate 28/28 passed before manuscript scoring: plant_page and plant_hand (eps=0.10) detected by WSP and conditional MI (p<=0.01, z>=3); composition-only plant_before and plant_skeleton null on the relevant stratified tests (p>0.01); random-foot seeds 101-103 null on the four primary WSP tests (all p>=0.234). One isolated secondary conditional-MI flag (seed 101, hand|skeleton p=0.0020) is reported and excluded from the gate after a 30-seed calibration (0/30 flags on the primary WSP tests, 1/30 on conditional hand|skeleton)."
script = "data/results/2026-12-27_patka_rs_stratified/patka_rs_stratified.py"
verdict = "exploratory"
result = "Both effects survive stem control (exploratory, not blind): page MI 0.1285 bits vs within-before null 0.0602+-0.0054 (z +12.71, p 0.0005) and within-skeleton null 0.0673+-0.0051 (z +11.89, p 0.0005); hand MI 0.0082 vs 0.0013+-0.0010 (z +6.75, p 0.0005) and 0.0025+-0.0012 (z +4.66, p 0.0010). The preceding-unit effect (0.0428 bits) is lexical skeleton composition; hand is nested in page."
facts = []
scripts = ["data/results/2026-12-27_patka_rs_stratified/patka_rs_stratified.py"]
files = ["data/results/2026-12-27_patka_rs_stratified/patka_rs_stratified_run.txt", "data/results/2026-12-27_patka_rs_stratified/patka_rs_stratified_results.json"]
data_in_git = true
```

**Result in one word: exploratory (challenger outcome: both page and hand effects survive the stem controls).**
This result is **not a blind confirmatory test**. It is a challenger brick to the exploratory result
`data/results/2026-12-27_patka_rs_foot/` (brick W2.THEORY.01), and the test design was checked on the
same data during development. By the rule in the script header an exploratory result is never called "yes".

## What was asked

The parent result reported that for the 2,701 occurrences of unit `o` directly followed by `r` or `s`
(hands 1-3, REVA default reading, first reading of each word), the choice of the foot is associated with
the page (MI 0.1285 bits, z +14.10), the hand (0.0082, z +15.06), the unit before `o` (0.0428, z +18.82),
and the next word start (0.0173, z +3.50); not with the unit after the foot (0.0088, z +1.43). It left
open whether the page and hand effects are only a vocabulary mix: pages differ in which stems they use,
and stems differ in how often they take `-r` or `-s` (e.g. 26.1 % `s` after `e` vs 4.9 % after `k`).

This brick asks: **holding the stem context fixed, do the page and hand effects remain?**

Two stem controls are used:

- `before`: the unit directly before `o` (or START);
- `skeleton`: the word reading with this occurrence's foot replaced by `F` (so `or`/`os` -> `F`,
  `chor`/`chos` -> `ch|F`, `qokeor`/`qokeos` -> `q|o|k|e|F`), i.e. the exact lexical stem;
- `stem_e`: `skeleton` with runs of `e` collapsed to one `e` (controls the page-dependent number of `e`, I219).

## What was run

- Reading: `box.sources.words(hands="123")` (default REVA, canonical wheel alphabet), first reading.
  Universe: 33,176 words -> N=2,701 occurrences (`r`=2,371, `s`=330), 188 pages, 3 hands, 675 skeletons,
  647 e-collapsed skeletons, 30 `before` values. The same universe and unconditional numbers as
  `2026-12-27_patka_rs_foot` (hand 0.0082 / z +15.06, page 0.1285 / z +14.10, before 0.0428 / z +18.82,
  after 0.0088 / z +1.43, reproduced exactly with seed 20261227).
- **Primary test `WSP(stratum, target)`**: the unconditional empirical MI I(foot; target) in bits,
  compared with a null that permutes the foot labels **within strata** of `stratum` (holding each
  stratum's number of `s` feet and the page/stratum composition), 2,000 draws, fresh seed 20261228,
  one-sided p = (1 + #{null >= obs}) / 2001, z = (obs - mean) / sd.
- **Secondary test**: conditional MI I(foot; target | stratum) = sum_s (n_s/N) I(foot; target | s),
  against the same within-stratum permutation null (the metric named in the brick brief).
- **Controls first** (`CONTROL GATE: PASS (28/28 checks passed)` printed before any manuscript table):
  - `plant_page` (foot set by alternating sorted pages, eps=0.10): detected by WSP(before,page)
    z +88.56, WSP(skeleton,page) z +64.84, cond(page|before) z +37.60, cond(page|skeleton) z +19.72
    (all p<=0.0020).
  - `plant_hand` (eps=0.10): WSP(before,hand) z +137.07, WSP(skeleton,hand) z +60.06,
    cond(hand|before) z +136.32, cond(hand|skeleton) z +53.18 (all p<=0.0020).
  - `plant_before` (foot set by `before` only, composition-only negative): WSP(before,page) z +0.75
    p 0.2194; WSP(skeleton,page) z +1.14 p 0.1254; cond(page|before) z +1.56 p 0.0619;
    cond(page|skeleton) z +1.13 p 0.1317 -> null, PASS.
  - `plant_skeleton` (foot set by `skeleton` only, composition-only negative): WSP(skeleton,page)
    z -1.18 p 0.8816; cond(page|skeleton) z +0.27 p 0.4112; WSP(skeleton,hand) z -1.10 p 0.8631;
    cond(hand|skeleton) z -0.59 p 0.7026 -> null, PASS.
  - random feet (Bernoulli p=0.85, seeds 101, 102, 103): all 12 primary WSP checks p>=0.234, PASS.
    Secondary conditional-MI tests are reported with 500 draws and are not in the gate: seed 101 gave
    cond(hand|skeleton) z +3.37 p 0.0020 (one isolated flag; a 30-seed calibration outside the repo at
    `voynich-ledger/logs/W2.PATKA.C1/` found 0/30 flags at p<0.05 on the primary WSP tests and 1/30
    at p<0.01 on conditional hand|skeleton). This is why the primary test is WSP and not conditional MI.

Exact command (from `data/`):

```
PYTHONPATH=../scripts python results/2026-12-27_patka_rs_stratified/patka_rs_stratified.py
```

(here run with the repo virtualenv: `PYTHONPATH=../scripts ../.venv/bin/python3 ...`, runtime ~30 s).
Output `patka_rs_stratified_run.txt` (sha256 `137401fafcf9632c2cae6c4f3420b6dd2b909960eec5afcaa6ffe6f20d6aa846`),
tables `patka_rs_stratified_results.json` (sha256 `bb98b18d625036be3884429b29335778e219aea4811a0c79fb8071d111c31a8d`).
Two consecutive runs gave byte-identical output and JSON (runtime is printed to stderr only).

## Manuscript results

### 1. Unconditional MI, global foot permutation (seed 20261227, D=2000)

| channel | K | MI (bits) | null (bits) | excess | z | p |
|---|---|---|---|---|---|---|
| hand | 3 | 0.0082 | 0.0005 +- 0.0005 | +0.0077 | +15.06 | 0.0005 |
| page | 188 | 0.1285 | 0.0565 +- 0.0051 | +0.0720 | +14.10 | 0.0005 |
| before | 30 | 0.0428 | 0.0078 +- 0.0019 | +0.0351 | +18.82 | 0.0005 |
| after | 25 | 0.0088 | 0.0063 +- 0.0017 | +0.0025 | +1.43 | 0.0815 |
| skeleton | 675 | 0.1846 | 0.1476 +- 0.0079 | +0.0369 | +4.69 | 0.0005 |
| stem_e | 647 | 0.1783 | 0.1413 +- 0.0078 | +0.0370 | +4.76 | 0.0005 |

### 2. Primary composition-controlled test (WSP, fresh seed 20261228, D=2000)

| stratum -> target | MI (bits) | null (bits) | excess | z | p |
|---|---|---|---|---|---|
| before -> page | 0.1285 | 0.0602 +- 0.0054 | +0.0682 | +12.71 | 0.0005 |
| before -> hand | 0.0082 | 0.0013 +- 0.0010 | +0.0068 | +6.75 | 0.0005 |
| skeleton -> page | 0.1285 | 0.0673 +- 0.0051 | +0.0612 | +11.89 | 0.0005 |
| skeleton -> hand | 0.0082 | 0.0025 +- 0.0012 | +0.0057 | +4.66 | 0.0010 |
| stem_e -> page | 0.1285 | 0.0681 +- 0.0054 | +0.0604 | +11.19 | 0.0005 |
| stem_e -> hand | 0.0082 | 0.0026 +- 0.0013 | +0.0056 | +4.39 | 0.0015 |

How much of the effect is vocabulary composition? The unconditional page excess over the global null
is 0.0720 bits. Dealing feet within `before` leaves a null level of 0.0602 bits, so 0.0682 of the
excess remains (95 %); dealing feet within the exact `skeleton` leaves 0.0612 of 0.0720 (85 %);
dealing within `stem_e` leaves 0.0604 (84 %). The page effect is **not** explained by which stems
appear on which page. The hand excess over the global null is 0.0077 bits; within-skeleton dealing
leaves 0.0057 (74 %), within-before 0.0068 (88 %).

**Within each hand** (page is nested in hand: every page belongs to one hand), WSP(skeleton, page):
hand 1 n=1450 s=177, obs 0.1288 vs null 0.0722 +- 0.0072, z +7.80, p 0.0005;
hand 2 n=618 s=44, obs 0.1226 vs null 0.0737 +- 0.0102, z +4.81, p 0.0005;
hand 3 n=633 s=109, obs 0.0988 vs null 0.0541 +- 0.0098, z +4.58, p 0.0005.
So the page effect is present inside each hand separately, not only between hands.

**Leave-out sensitivity** (WSP by skeleton, D=2000): dropping `F` (`or`/`os`): page obs 0.1474 vs
null 0.0774 +- 0.0061, z +11.44, p 0.0005; hand obs 0.0076 vs null 0.0021 +- 0.0012, z +4.56,
p 0.0005. Dropping `ch|F`: page z +9.59, hand z +3.35 (p 0.0035). Dropping both `F` and `ch|F`:
page obs 0.1477 vs null 0.0861 +- 0.0064, z +9.69, p 0.0005; hand obs 0.0061 vs null 0.0023 +- 0.0014,
z +2.76, p 0.0180. The page effect does not rest on the two biggest skeletons; the hand effect weakens
but stays positive.

### 3. Secondary: conditional MI I(foot; target | stratum) (D=2000)

| target \| stratum | cond MI (bits) | null (bits) | excess | z | p |
|---|---|---|---|---|---|
| page \| before | 0.2786 | 0.2284 +- 0.0069 | +0.0502 | +7.30 | 0.0005 |
| hand \| before | 0.0226 | 0.0125 +- 0.0024 | +0.0102 | +4.27 | 0.0010 |
| page \| skeleton | 0.2752 | 0.2668 +- 0.0050 | +0.0084 | +1.68 | 0.0490 |
| hand \| skeleton | 0.0543 | 0.0415 +- 0.0035 | +0.0128 | +3.69 | 0.0010 |

**Why is `cond(page | skeleton)` only z +1.68 (p 0.049) while `WSP(skeleton, page)` is z +11.89?**
Both use the same null (foot permuted within skeleton). Conditional MI weights each skeleton by
`n_s/N` and compares with a permutation null whose mean is 0.2668 bits: small skeletons with many
pages have huge finite-sample MI noise (the bias grows with the number of pages per skeleton), which
inflates the null mean and its variance and dilutes the signal from the large skeletons. WSP uses
the unconditional page MI, whose within-skeleton null is much tighter (0.0673 +- 0.0051), so the
same null hypothesis is tested with much more power. Both are reported; the primary test is WSP
(pre-registered in the script header). The conditional table still says the same thing qualitatively:
hand survives conditioning on skeleton; page survives conditioning on `before`; the low-power
conditional page|skeleton statistic is at the border, not evidence against the WSP result.

### 4. Demonstration on words and positions

Per-skeleton table (skeletons with n>=15 and both feet, top 14 by n; page MI and hand MI inside one
skeleton against 1000 within-skeleton permutations). No single-skeleton page result is Bonferroni
significant (16+ skeletons tested), but the hand effect is concentrated in `F` and `ch|F`:

| skeleton | n | s | pages | page MI z (p) | hand MI z (p) | s-share by hand |
|---|---|---|---|---|---|---|
| `F` (`or`/`os`) | 374 | 22 | 125 | +0.50 (0.314) | +4.80 (0.006) | h1 14/111=13 %, h2 4/174=2 %, h3 4/89=4 % |
| `ch|F` | 231 | 33 | 113 | +2.83 (0.005) | +5.77 (0.002) | h1 20/192=10 %, h2 1/10=10 %, h3 12/29=41 % |
| `ch|e|F` | 107 | 29 | 63 | +0.89 (0.195) | +1.14 (0.138) | h1 21 %, h2 24 %, h3 44 % |
| `sh|F` | 103 | 10 | 70 | +0.19 (0.435) | +0.05 (0.498) | h1 8 %, h2 6 %, h3 23 % |
| `sh|e|F` | 54 | 10 | 43 | +0.79 (0.283) | +0.24 (0.309) | h1 12 %, h2 15 %, h3 33 % |
| `s|F` | 50 | 3 | 44 | +1.00 (0.092) | +1.41 (0.188) | h1 13 %, h2 0 %, h3 0 % |
| `cth|F` | 45 | 2 | 35 | +1.13 (0.284) | -0.31 (1.000) | h1 5 %, h2 0 % |
| `l|F` | 37 | 3 | 27 | -0.50 (0.607) | +0.88 (0.249) | h1 20 %, h2 13 %, h3 0 % |
| `F|aiin` | 36 | 5 | 28 | -0.68 (0.714) | +0.23 (0.446) | h1 0 %, h2 14 %, h3 21 % |
| `o|t|F` | 33 | 2 | 28 | -0.68 (0.929) | -0.91 (1.000) | h1 8 %, h2 0 %, h3 9 % |
| `o|k|F` | 30 | 2 | 26 | -1.14 (0.978) | -0.30 (0.547) | h1 5 %, h2 0 %, h3 20 % |
| `q|o|k|F` | 30 | 1 | 27 | +0.45 (0.826) | -0.70 (1.000) | h1 7 %, h2 0 %, h3 0 % |
| `o|l|F` | 29 | 2 | 20 | +1.39 (0.165) | -0.56 (1.000) | h1 0 %, h2 5 %, h3 17 % |
| `k|F` | 28 | 3 | 24 | -1.93 (0.987) | -0.16 (0.698) | h1 14 %, h2 0 %, h3 0 % |

The hand effect is heterogeneous: hand 3 takes the `s` foot more often inside `ch|F` (41 % vs 10 %
in hand 1), `ch|e|F` (44 % vs 21 %), `sh|F` (23 % vs 8 %), while inside `F` (`or`/`os`) hand 1 has
the most `s` (13 % vs 2-4 %). The page effect inside one skeleton is small per skeleton and is spread
thinly over many skeletons.

Pages with the largest within-skeleton `s`-excess (observed `s` count minus expectation under 1,500
within-skeleton permutations; pages with n>=10):

| page | n | s | expected | sd | z | skeletons contributing `s` (top) |
|---|---|---|---|---|---|---|
| f113r | 49 | 19 | 9.3 | 2.0 | +4.85 | `ch|F`:4, `F|aiin`:1, `sh|F`:1, `sh|e|F`:1, `k|e|e|F`:1, ... (16 skeletons) |
| f89v2 | 27 | 11 | 4.9 | 1.5 | +4.18 | `ch|F`:2, `ch|e|F`:1, `cth|F`:1, `o|k|e|F`:1, ... |
| f106v | 27 | 10 | 4.5 | 1.4 | +4.03 | `ch|F`:1, `sh|e|F`:1, `ch|e|F`:1, `o|l|F`:1, ... |
| f87v | 15 | 9 | 4.7 | 1.2 | +3.48 | 9 different skeletons, one each |
| f114r | 19 | 9 | 4.4 | 1.3 | +3.45 | `ch|F`:3, `p|ch|e|F`:2, `ch|e|d|al|F`:1, ... |
| f87r | 22 | 8 | 3.5 | 1.3 | +3.35 | 8 different skeletons, one each |
| f1r | 16 | 5 | 1.5 | 1.1 | +3.18 | `F`:2, `o|t|e|F`:1, `k|F`:1, `sh|F`:1 |

The excess is spread across different skeletons on the same page (e.g. f113r: 19 `s` feet over 16
skeletons); this is the pattern expected from a page-level tendency to take `-s` rather than `-r`,
not from one word type. On f113r the `s`-share is 38.8 % (19/49); the overall `s`-share by hand is 12.2 %, 7.1 % and 17.2 %
(hands 1, 2, 3).

### 5. Reading sensitivities (same code, no separate plant gate for these rows)

| reading | N | WSP(before,page) | WSP(skeleton,page) | WSP(before,hand) | WSP(skeleton,hand) |
|---|---|---|---|---|---|
| REVA (primary) | 2701 | z +12.71, p 0.0005 | z +11.89, p 0.0005 | z +6.75, p 0.0005 | z +4.66, p 0.0010 |
| ZL | 2701 | z +13.04, p 0.0005 | z +11.63, p 0.0005 | z +6.73, p 0.0005 | z +4.42, p 0.0005 |
| IT | 2828 | z +13.30, p 0.0005 | z +12.15, p 0.0005 | z +11.18, p 0.0005 | z +5.50, p 0.0005 |

`RS_HOOK`: all 2,701 occurrences have both `r` and `s` readings under `sources.RS_HOOK`; the foot is
unidentifiable by construction there, so the whole result is conditional on the canon assumption that
`r` and `s` are distinct letters.

## Interpretation

1. **The page effect is not a stem/vocabulary artefact.** Holding the exact word skeleton fixed,
   the foot is still strongly predicted by the page: MI 0.1285 bits vs within-skeleton null
   0.0673 +- 0.0051 (z +11.89, p 0.0005), i.e. about 85 % of the excess over the global null remains.
   It holds within each of the three hands, after dropping the two biggest skeletons, and in REVA,
   ZL and IT, and under the e-collapsed stem control.
2. **The hand effect also survives, but it is small, heterogeneous and nested in page.** Within-
   skeleton hand MI 0.0082 vs null 0.0025 +- 0.0012 (z +4.66, p 0.0010); it is concentrated in the
   high-frequency skeletons `F` and `ch|F` (hand 3 favours `-s` in `ch|F`, hand 1 in `or`/`os`) and
   falls to p 0.018 when both are dropped. Because every page belongs to one hand, hand is the
   between-hand component of page-level variation and cannot be separated as an independent second
   mechanism from page.
3. **The preceding-unit effect is lexical composition.** `before` is part of the skeleton, so
   WSP(before, before) is exactly the observed value with zero null variance; the strong `e` vs `k`
   contrast is stem structure, not a separate state channel.
4. The page-level `s`-excess is spread over many skeletons on the same page (f113r: 19 `s` over 16
   skeletons), compatible with a per-page setting or scribal habit that shifts the foot choice of
   unrelated stems together.

## Limits and what would show this was done wrong

- **Exploratory, not blind.** The test follows an exploratory result and was designed on the same
  data; the script header states the rule and control gate before the final run, but the author had
  seen exploratory summaries. No claim of a confirmatory "yes".
- **RS_HOOK** makes all 2,701 feet ambiguous; the result depends on the canon reading that `r` and
  `s` are distinct signs. Under `RS_HOOK` the question cannot be asked.
- **Observable context dependence, not plaintext.** Page-level foot bias is not yet information about
  meaning; it is compatible with a page setting of the wheel (I201, I202, I219, I220) or a scribal
  habit (page vocabulary excluded, page style not).
- **Hand nested in page** (0 pages span two hands): the hand result is not independent evidence of
  a second mechanism.
- **Skeleton definition** is one reading per word (first reading; 58 REVA words have >1 reading per
  the parent README). A finer control (word + line/position, alternatives) or a different reading
  layer could change the size, but the ZL, IT and `stem_e` variants give the same verdict.
- Would be shown wrong by: an independent implementation giving different MI/z on the same data
  (WSP is a straightforward within-stratum permutation; a slow reference agreed with the vectorised
  MI in the swarm logs); a permutation null that leaks margins (here within-stratum permutations
  hold the number of `s` feet per skeleton and the page-skeleton composition); or the result
  disappearing after conditioning on a confound not used here (line position, paragraph, page `e`/`i`
  counts).
- The secondary conditional-MI statistic is biased and low-powered on many small skeletons
  (`cond(page|skeleton)` z +1.68, p 0.049); that is reported, not hidden, and the primary WSP test
  with the same null is used for the verdict.

## Related results and facts checked first

`data/results/2026-12-27_patka_rs_foot/` (parent, brick W2.THEORY.01, exploratory v2),
P51 (withdrawn), B1/B2 (k/t, p/f, ch/sh interchangeability), D15 / I672 (r vs s final-sign seam),
I219 / I220 (page-dependent `e` and `i` counts), I201 / I202 (page setting of the core), I658-I661
(page-level `q`). No prior fact tested the `r`/`s` foot after `o` under stem stratification; the
repository owner assigns fact codes (left empty in the header).
