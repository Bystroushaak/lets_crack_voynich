# Independent replication of the `r`/`s` foot-after-`o` test (`patka_r_s`): fresh seed, entropy implementation, G-test cross-check, split-half

```toml
datum = "2026-12-27"
jmeno = "patka_rs_foot_repl"
rodina = ""
co = "Independent entropy-based reimplementation of the five-channel r/s foot-after-o mutual-information test with 2000 fresh permutations (seed 20261228), G-test and chi-square cross-checks, a five-plant/two-power/three-negative control gate, and split-half replication (hand 1 vs hands 2+3)."
otazka = "Does an independent implementation with fresh seeds reproduce the patka_r_s 5-channel MI result (S=0.2057 bits, z=+20.42; hand, page and before significant, after not, next_start weak) from the same box.sources data?"
mira = "Per-channel empirical mutual information I(foot; context) in bits and total S, z and one-sided permutation p against 2000 foot-label permutations; G statistic (df=K-1) and Pearson chi-square p as asymptotic cross-checks; split-half S4 z for hands 1 vs 2+3."
nula = "Foot labels permuted among the 2701 eligible occurrences (REVA, hands 1-3), margins held, one shared permutation matrix per dataset, seed 20261228."
kontrola = "Five planted-foot controls (eps=0.10; all z>=3 and MI(planted)>=0.5*max MI: z +128.32, +72.55, +60.76, +64.36, +84.03), power spot-check plant_after eps=0.40 z=+3.10 (eps=0.50 z=+0.12), three random-foot negatives z=-0.20, -0.91, -1.13; gate PASS before the manuscript score. v2-style gate (planted MI >= 0.5 max) because the parent's pre-registered v1 gate was structurally invalid; this replication is independent in code and seed, not blind to the original result."
skript = "data/results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl.py"
verdikt = "holds"
vysledek = "Replicated: N=2701 (r=2371, s=330), observed MI matches the original to 4 decimals on every channel (hand 0.0082, page 0.1285, before 0.0428, after 0.0088, next_start 0.0173, total S 0.2057 bits); total z=+20.29 (p=0.0005) vs null 0.0807+-0.0062; G tests agree (hand p=2.3e-7, page p=8.4e-28, before p=3.8e-20, after p=0.10, next_start p=0.0022); split-half passes (hand 1 S4 z=+11.00, hands 2+3 S4 z=+17.00)."
fakta = ["I692"]
skripty = ["data/results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl.py"]
soubory = ["data/results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl_run.txt", "data/results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl_results.json"]
data_v_gitu = true
```

**Verdict: yes (replication of the exploratory v2 result; the test is not blind to the original).**

## What was asked

Brick `W2.PATKA.R1` (child of `W2.THEORY.01`): does an independent implementation
(chi-square / G-test per channel with exact/Monte-Carlo permutation) reproduce the
`patka_r_s` five-channel result of `data/results/2026-12-27_patka_rs_foot/`
(REVA hands 1-3, N=2701, S=0.2057 bits, z=+20.42)? The original pre-registered v1
control gate failed and was void; its post-hoc v2 gate (exploratory) was the one
that passed. This brick rewrites the measure from scratch, uses a fresh seed
(20261228 vs 20261227), adds G-test / Pearson chi-square cross-checks, and adds a
split-half check (hand 1 vs hands 2+3).

## What was run

- Reading: `box.sources.words(hands="123")` (REVA default, canonical wheel
  alphabet, first canonical reading per word) — 33,176 words, N=2701 occurrences of
  unit `o` directly followed by unit `r` (2371) or `s` (330). Population and all
  five channel marginals equal the original run exactly (e.g. before K=30:
  START 552, ch 544, e 505, sh 164, k 144; page K=188; after K=25; next_start K=37).
- Independent measure: `I(foot; context) = H(foot) + H(context) - H(foot, context)`
  from the observed 2 x K table; the permutation loop recomputes the same entropy
  formula per draw with `np.bincount` (no code is imported from the original
  folder; no shared functions). A hand-computed 8-sample table self-test passes to
  1e-12 (`MI = 0.188721875541`).
- Null: 2000 permutations of the foot labels with seed 20261228, margins held; one
  shared permutation matrix for all five channels and for the total S.
- Cross-checks on the observed table only: G = 2 ln(2) N I with asymptotic
  chi-square p (df = K-1) and Pearson chi-square p of the 2 x K table.
- Split-half (pre-registered): hand 1 vs hands 2+3 on the four non-hand channels
  (page, before, after, next_start), fresh permutations (seeds 20261228+101 and
  +202), both halves must give S4 z >= 3.
- Determinism: the full script was run twice; `patka_rs_foot_repl_run.txt` is
  byte-identical (sha256 `283c9c9474a157cbded42f2f6504d624fbf7b4c7eae33aee7d58485c8847351a`)
  and `patka_rs_foot_repl_results.json` has sha256
  `e569c737bf322945b59cd3e2abfc4c36aad230a10b0b7d1d52304afc016f5d77`.
  Script sha256: `a927f4b9d8cd64c312e029235e5e55095df7c6ce042f3feb1b0bdd46950798c2`.

Exact commands (from `data/`):

```
PYTHONPATH=../scripts uv run --no-sync --project .. python results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl.py > results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl_run.txt
```

(Executed here as `PYTHONPATH=../scripts ../.venv/bin/python results/2026-12-27_patka_rs_foot_repl/patka_rs_foot_repl.py`; 8.0 s.)

## Controls (run before the manuscript score)

| control | what | result |
|---|---|---|
| plant_hand, eps=0.10 | foot set from hand categories | S z +128.32; MI(planted) 0.3788 / max 0.4262 -> PASS |
| plant_page, eps=0.10 | foot set from page categories | S z +72.55; MI 0.5622 / max 0.5622 -> PASS |
| plant_before, eps=0.10 | foot set from unit before `o` | S z +60.76; MI 0.3983 / max 0.3983 -> PASS |
| plant_after, eps=0.10 | foot set from unit after the foot | S z +64.36; MI 0.2687 / max 0.2687 -> PASS |
| plant_next_start, eps=0.10 | foot set from next-word start | S z +84.03; MI 0.4783 / max 0.4783 -> PASS |
| power plant_after eps=0.40 | modest effect | S z +3.10, MI(after) 0.0189 -> YES (narrow) |
| power plant_after eps=0.50 | zero-effect level | S z +0.12, MI(after) 0.0073 |
| negative random feet, seeds 101 / 102 / 103 | Bernoulli(0.85) foot | S z -0.20 / -0.91 / -1.13 -> PASS |

Gate: PASS. (As in the parent brick, a hand plant also raises MI(page) because
page is nested in hand, so the gate asks the planted channel for at least half
of the max channel MI rather than the top channel.)

## Manuscript result (independent implementation vs original)

| channel | obs MI (bits) | original MI | null (bits) | z | original z | p_perm | G (df) | p_G | p_chi2 |
|---|---|---|---|---|---|---|---|---|---|
| hand | 0.0082 | 0.0082 | 0.0005 +- 0.0005 | +13.92 | +15.06 | 0.0005 | 30.61 (2) | 2.26e-07 | 3.48e-07 |
| page | 0.1285 | 0.1285 | 0.0562 +- 0.0050 | +14.55 | +14.10 | 0.0005 | 481.10 (187) | 8.36e-28 | 2.23e-28 |
| before | 0.0428 | 0.0428 | 0.0078 +- 0.0018 | +19.04 | +18.82 | 0.0005 | 160.44 (29) | 3.84e-20 | 2.84e-24 |
| after | 0.0088 | 0.0088 | 0.0063 +- 0.0017 | +1.45 | +1.43 | 0.0850 | 33.06 (24) | 1.03e-01 | 7.85e-02 |
| next_start | 0.0173 | 0.0173 | 0.0097 +- 0.0021 | +3.56 | +3.50 | 0.0010 | 64.84 (36) | 2.24e-03 | 3.26e-03 |
| **TOTAL S** | **0.2057** | **0.2057** | **0.0807 +- 0.0062** | **+20.29** | **+20.42** | **0.0005** | **770.05 (278)** | **8.61e-48** | – |

- Every observed MI equals the original to 4 decimals (delta 0.0000 bits). The z
  values differ only by Monte-Carlo noise from the fresh permutation matrix
  (deltas -1.14 to +0.45; hand z has the largest relative shift because K=3 and its
  null sd is tiny).
- The asymptotic tests agree on the pattern: hand, page, before, next_start are
  significant; after is not (p_G 0.103, p_chi2 0.0785, p_perm 0.085). Sparse 2xK
  tables make the asymptotic p-values optimistic, so the permutation p is the
  reference.

## Split-half replication (4 non-hand channels: page, before, after, next_start)

| half | N (r / s) | page obs / z | before obs / z | after obs / z | next_start obs / z | TOTAL S4 | z (p) |
|---|---|---|---|---|---|---|---|
| hand 1 | 1450 (1273 / 177) | 0.1288 / +9.33 | 0.0339 / +6.39 | 0.0118 / +1.24 | 0.0268 / +3.13 | 0.2013 | +11.00 (0.0005) |
| hands 2+3 | 1251 (1098 / 153) | 0.1282 / +11.22 | 0.0863 / +18.15 | 0.0167 / +1.62 | 0.0294 / +2.81 | 0.2605 | +17.00 (0.0005) |

Both halves pass the pre-registered S4 z >= 3 rule; the after channel is
non-significant in both. Note that the next_start channel is weaker inside hands
2+3 (z=+2.81, p=0.0080) than in the full set, and its attribution to `o` is
already known to be confounded with the generic final `r`/`s` seam (D15, I672),
which the separate `W2.PATKA.C2` brick tests.

## Limits and what would show this was done wrong

- **Not blind:** the original v1/v2 outputs were known before this replication was
  written; only the code, the seed (20261228) and the split-half are fresh. The
  gate is the v2-style gate, not the parent's failed v1 gate.
- **Monte-Carlo noise:** 2000 draws leave z uncertainty of roughly +-0.8 at these
  z values; all channels agree within that. Re-running with the same seed is
  bit-identical.
- **Narrow power margin:** plant_after at eps=0.40 gave z=+3.10 (vs +5.34 in the
  parent's seed); the gate passes only just at this noise level. This does not
  affect the manuscript result (whose z is +20.29) but a smaller true effect
  would need more draws.
- **Conditional on r/s being distinct:** under `sources.RS_HOOK` all 2701 feet
  become ambiguous, so the result assumes the canon that r and s are two letters.
- **Interpretation is unchanged from the parent:** observable context dependence,
  not plaintext bits; the page and before effects can be page vocabulary / stem
  structure rather than a cipher state (see `W2.PATKA.C1`, `W2.PATKA.C2`,
  `W2.PATKA.A2` child briefs).
- What would show this replication wrong: a different N or marginal table
  (none: exact match), a different observed MI (none: 0.0000 delta), a control
  failure (none), or a split-half failure (none: +11.00 and +17.00).

## Related facts checked first

`B1`, `B2`, `P51` (withdrawn), `I79`, `I526`, `D15`, `I672`, `I96`, `I680`; the
parent result `data/results/2026-12-27_patka_rs_foot/README.md`.
