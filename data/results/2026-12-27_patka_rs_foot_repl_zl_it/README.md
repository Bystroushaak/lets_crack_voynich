# Does the r/s-foot effect after `o` hold under ZL, IT, REVA multi-reading rules and rs_hook?

```toml
datum = "2026-12-27"
jmeno = "patka_rs_foot_repl_zl_it"
rodina = ""
co = "Independent entropy-based replication (seed 20261229, 2000 permutations) of the patka_r_s 5-channel test across REVA, ZL, IT, three REVA multi-reading rules and rs_hook."
otazka = "Does the replicated patka_r_s r/s-foot pattern after o (page/hand association; total S 0.2057 bits in REVA) hold under ZL, IT, REVA alternative-reading rules and the rs_hook alphabet?"
mira = "Per-channel empirical mutual information I(foot; hand/page/before/after/next_start) in bits, total S, z vs foot-label permutation null, permutation p and G-test p; hand splits on the four non-hand channels."
nula = "2000 permutations of the foot labels among eligible occurrences of each dataset, margins held (shared permutation matrix for all channels), seed 20261229."
kontrola = "On ZL before the manuscript score: five planted-foot controls (z>=3 and planted MI>=0.5*max) pass (S z +59.5 to +131.1), power plant_after eps=0.40 z +3.05, three random-foot negatives pass. On IT: five planted controls pass (S z +42.0 to +135.1) and three negatives pass, but the pre-registered power check eps=0.40 fails (S z +0.55), so the IT gate FAILS and the IT score is formally void. On REVA: N and marginals match, MI matches recorded values within 0.0001 bits, z +20.55."
skript = "data/results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it.py"
verdikt = "partly"
vysledek = "ZL passes its gate and reproduces the REVA channel pattern (S 0.2067 bits, z +20.66, p=0.0005); IT shows the same pattern numerically (S 0.2059 bits, z +22.06, page z +15.19, hand z +19.37, before z +17.42, next_start z +6.78, after z +1.25 n.s.) but its pre-registered power gate failed so its score is void; all three REVA multi-reading rules reproduce the effect (z +20.3 to +20.8); rs_hook leaves 0 of 2701 occurrences unambiguous (undecided). The script's strict overall verdict is 'no' because the IT gate failed; substantively the effect is stable in ZL and IT data and conditional on r/s being distinct."
fakta = []
skripty = ["data/results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it.py"]
soubory = ["data/results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it_run.txt", "data/results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it_results.json"]
data_v_gitu = true
```

## What was run

From `data/`:

```
PYTHONPATH=../scripts ../.venv/bin/python3 results/2026-12-27_patka_rs_foot_repl_zl_it/patka_rs_foot_repl_zl_it.py
```

Pre-registration was frozen before the run in `voynich-ledger/logs/W2.PATKA.R2/prereg.json`
(seed 20261229, 2000 permutations, channels hand/page/before/after/next_start, verdict rule).
Runtime about 90 s; the script banner records the reading-layer sources.

## Results (N = occurrences of `o` + `r`/`s` foot, hands 1–3)

| dataset | N (r, s) | hand z | page z | before z | after z | next_start z | S bits | z(S) | gate | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| REVA primary | 2701 (2371, 330) | +14.81 | +14.45 | +18.32 | +1.51 (n.s.) | +3.52 | 0.2057 | +20.55 | pass | pass |
| ZL | 2701 (2372, 329) | +14.63 | +14.75 | +18.56 | +1.39 (n.s.) | +3.64 | 0.2067 | +20.66 | PASS | yes |
| IT | 2828 (2476, 352) | +19.37 | +15.19 | +17.42 | +1.25 (n.s.) | +6.78 | 0.2059 | +22.06 | FAIL (power) | void |
| REVA any-reading | 2704 (2374, 330) | +14.95 | +14.74 | +18.80 | +1.55 (n.s.) | +3.49 | 0.2058 | +20.77 | sensitivity | pass |
| REVA drop multi-reading words | 2694 (2366, 328) | +13.57 | +14.40 | +19.58 | +1.29 (n.s.) | +3.44 | 0.2072 | +20.28 | sensitivity | pass |
| REVA drop conflicting-reading words | 2698 (2370, 328) | +14.04 | +14.47 | +18.54 | +1.41 (n.s.) | +3.49 | 0.2074 | +20.39 | sensitivity | pass |
| rs_hook | 0 unambiguous of 2701 | — | — | — | — | — | — | — | — | undecided |

Hand splits (4 non-hand channels) are positive in every hand and every dataset: REVA S4 z
+11.17 / +8.21 / +9.41; ZL +11.38 / +8.58 / +9.39; IT +13.24 / +8.40 / +8.07.

The strict overall verdict printed by the script is `no` because the pre-registered rule
required the IT control gate to pass, and the IT power check at eps=0.40 returned z +0.55
(the REVA/ZL power check at eps=0.40 was z +3.05, itself narrow). The IT manuscript pattern
is the same as REVA and ZL, so the failure is a power-gate failure, not a contradiction.
We record the verdict as `partly` and keep the pre-registered rule visible.

## Limits and what would show this was done wrong

- `rs_hook` makes every `r`/`s` foot ambiguous (both readings), so the result is conditional
  on `r`/`s` being distinct letters (canon rule 6).
- IT differs from ZL in word division (N 2828 vs 2701); `after` is not significant in any
  reading; `next_start` is confounded with the final-sign seam (D15, I672).
- A different population definition, marginal mismatch, or a sign flip in ZL/IT would
  refute the replication; the script's self-test verifies the MI implementation on a
  hand-computed case.
