# Does the association across a gap depend on the ring switch?

```toml
name = "paired"
date = 2026-12-14
family = "astra"
what = "Compare k/t pairings at switch and other sites on the same pages"
question = "Does the association between the hidden letter and a later k or t differ where the model allows the ring switch?"
measure = "Number of paired t signs at switch sites, conditional on both margins by group and the total paired t count per page."
null = "Within each page the odds ratio is common to switch and other sites. It may vary across pages."
control = "Enumerate small labelled samples, tilt the conditional distribution, restrict to one site per locus and check hand 3 in quire T."
script = "data/results/2026-12-14_paired/paired.py"
scripts = ["data/results/2026-12-14_paired/paired.py"]
commit = "6cf7d386"
verdict = "partly"
result = "On 43 informative pages there are 90 paired t signs at switch sites against 96.645 expected. Neither the pooled count nor the hand 3 contrast passes the two-sided 0.05 threshold."
facts = ["I481"]
files = ["paired_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In [I479](../2026-12-14_following/README.md), a later visible `t` beyond a written gap raised the probability of `qot` at the target. [I480](../2026-12-14_strength/README.md) found that prediction transferred poorly to odd folios assigned to hand 3 at sites allowing a particular [ring switch](../2026-12-14_qoty/README.md). Here I compare those sites to other sites on the same pages. I find fewer paired `t` signs at switch sites than expected, with a two-sided probability of 0.08634 under the specified null. The comparison remains unresolved.

## What changes within a page

Use all 2,678 eligible sites from I479. Mask every `k` or `t` after `qo`. At each group beginning with `qok` or `qot`, find the next unmasked `k` or `t` beyond that group in the same reliable fragment. A pair counts as TT if the hidden sign and that later sign are both `t`. Split each page into sites where the I477 switch is locally possible and all other sites. Membership stays fixed.

Of 194 pages, 119 contain both kinds of site. On just 43 pages, covering 1,773 sites, the number of TT pairs assigned to switches can vary under the following constraints.

* Keep the number of targets, the number of hidden `t` signs and the number of later `t` signs separately for each kind of site on each page.
* Also keep the **combined** number of TT pairs on that page. This allows different pages to have different overall associations.

For a group of n sites with u later and v hidden `t` signs, the number of ways to place i pairs is `W(i) = choose(u,i) × choose(n−u,v−i)`. If the page has K pairs, the relative weight for i at switch sites is `W_switch(i) × W_other(K−i)`. A shared odds ratio on the page contributes the same factor to every allocation because the exponent is always K. Normalize the weights for each page and convolve the distributions across independent pages. Pages with only one feasible allocation add a constant and are left out of the reported counts.

## Comparisons

The two-sided test sums the probability of all outcomes at least as far from the conditional mean as the observed count. The threshold of 0.05 was chosen before computing the pooled test and hand 3 contrast. The contrast is the switch TT count on even folios minus that on odd folios. The choice of hand and parity followed inspection of I480 and is exploratory.

| Sample | Sites before conditioning | Informative pages / pages | Sites on those pages | Observed | Expected | Two-sided probability |
|---|---:|---:|---:|---:|---:|---:|
| All | 2,678 | 43 / 194 | 1,773 | 90 | 96.645 | 0.08634 |
| Hand 3 contrast | 1,125 | 19 / 30 | 955 | 20 | 16.759 | 0.27031 |
| Hand 3 contrast in quire T | 1,017 | 17 / 22 | 892 | 20 | 16.952 | 0.26131 |
| First eligible site per locus | 1,693 | 28 / 194 | 693 | 41 | 42.998 | 0.55917 |
| Hand 3 contrast, first per locus | 658 | 14 / 30 | 391 | 10 | 7.841 | 0.28350 |

Here are the raw rates of hidden `t` for hand 3 on the 19 informative pages, before conditioning on the individual page tables. The distinction on odd folios looks large in the pooled counts. The page comparison above shows how much information remains once each page's totals are fixed.

| Test folios | Switch allowed | Later k | Later t |
|---|---|---:|---:|
| Even | Yes | 19/115 | 34/92 |
| Even | No | 40/195 | 42/100 |
| Odd | Yes | 22/91 | 14/65 |
| Odd | No | 19/180 | 36/117 |

## Checks and sensitivity

The program enumerates labelled allocations for 4,536 combinations of margins and overlaps in small tables and checks the counts against the formula. As a sensitivity check, multiply the switch odds ratio relative to the other sites by a constant m across pages. This tilts the pooled probability of each count x by a factor of m raised to x. Summing the tilted probabilities over the original rejection region gives the following detection probabilities without sampling noise.

| Multiplier | 1/3 | 1/2 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|
| Probability of rejection | 0.98785 | 0.76816 | 0.04775 | 0.69767 | 0.97784 |

**Limits** This test compares the strength of the associations within pages. It does not test whether an association exists in the full text or whether the scribe used a wheel. It assumes exchangeable allocations within the fixed tables and independence between pages. Multiple sites may share a later sign, and the original surrounding text determines switch eligibility. Keeping one site per locus changes both the sample and the number of informative pages. A weak difference or variation within a page can remain hidden.

## Reproduction

**Files** [paired.py](paired.py) produces the [complete log](paired_run.txt). Page rows list n, u, v and the observed TT count for each kind of site, followed by the feasible range for the switch count. Quire labels come from `corpus/tokens.tsv`. Run from `data/` in the project environment.

```bash
C="$PWD/results/2026-12-14_following"
I="$PWD/results/2026-12-14_qoty"
L="$PWD/results/2026-12-14_join"
V="$PWD/results/2026-12-14_echo"
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$C:$I:$L:$V:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
python3 results/2026-12-14_paired/paired.py
```
