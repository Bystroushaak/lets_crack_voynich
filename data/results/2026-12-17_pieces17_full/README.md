# I539 follow-up: complete word parses lower the 17-piece ceiling to 7,101 tokens

```toml
date = 2026-12-17
name = "pieces17_full"
family = ""
what = "Bound training coverage for I539 by requiring a complete parse for each credited word."
question = "How much can any one reversible 17-piece table cover under the original rules?"
measure = "Integer upper bound on training tokens and direct enumeration of valid table outputs."
null = "Deterministic bound on the real inventory; no test of inventory preference."
control = "Recheck the original feasible key and all 88723 inputs for both tables."
script = "data/results/2026-12-17_pieces17_full/verify.py"
verdict = "no"
result = "At most 7101/11346 training tokens. A reversible table covers 5978 on train and 6072/11436 on the original test pages."
facts = []
scripts = ["data/results/2026-12-17_pieces17_full/verify.py"]
commit = "74592823"
files = ["verify.py"]
data_in_git = true
filled = "17 Dec 2026"
```

**Every single table misses at least 4,245 of the 11,346 training tokens** under the [I539 rules](../2026-12-16_pieces17/criteria.md). The missed tokens can differ between tables. The optimum is between 5,978 and 7,101, inclusive. The [published upper bound](../2026-12-16_pieces17/README.md) remains valid; this narrows the interval without changing the model.

| Check | Training (11,346 tokens) | Original test pages (11,436 tokens) |
|---|---:|---:|
| I539 upper bound, reversible | 8,395 | not bounded here |
| Complete-parse upper bound, reversible | 7,101 | not bounded here |
| Original reversible table | 5,575 | 5,679 |
| New reversible table | 5,978 | 6,072 |

The new table is `a aiin ch da dy e k keey l o pch qo r s sh t y`. It was found by one-piece exchanges and seeded restarts, scored on training counts. The verifier tries all 17² + 17³ + 17⁴ = 88,723 messages for each table and checks that every spelling is unique, including across message lengths. A spelling counts once for every occurrence in the panel. The test pages are reused, not a new blind sample. Neither table assigns Latin values to the pieces.

## What changed

The original relaxation permits a different parse at each character of a credited word. Here a word needs a **whole** parse into two, three or four of the 238 allowed piece spellings. Keep all distinct sets of piece IDs required by such parses. A repeated piece is required only once. Drop strict supersets: choosing all their pieces would already provide a smaller valid support for the same word. Group words by identical lists of remaining supports; a table covers either all or none of the tokens in each group.

Let `x[i]` select piece i, and `z[g,P]` select a support P for group g, of frequency `n[g]`. Maximize the sum of `n[g] * z[g,P]` over all groups and their supports. All variables lie in [0,1]. Use these rows:

1. Total piece weight at most 17.
2. For each group, the sum of its support weights is at most one.
3. For each group and each piece i used by its supports, the sum of weights of supports containing i is at most `x[i]`.
4. For each one-vs-two or two-vs-two spelling collision, the sum of piece weights over the union of the two encodings is at most the size of that union minus one. A one-vs-two collision can be extended by the same selected piece on both sides to give a forbidden two-vs-three collision.

Every legal table supplies a feasible assignment: select its pieces and one support for each covered group. Fractional assignments and some longer collisions are still allowed, so the maximum bounds coverage from above. Enumeration yields 2,261 groups, 13,939 supports and 4,863 distinct collision rows. No assumption about which support a writer preferred is needed.

## Reproduce

From the repository root, using Python 3 and only its standard library:

```bash
python3 data/results/2026-12-17_pieces17_full/verify.py
```

Expected output:

```text
Scaled upper bound: 71012241111/10000000; train <= 7101/11346
Original: 88723 distinct outputs; train 5575/11346; held 5679/11436
New: 88723 distinct outputs; train 5978/11346; held 6072/11436
```

The [verifier](verify.py) reconstructs the inequalities from the input files. Its embedded certificate is a compressed JSON list of 25,986 nonnegative integer row prices, scaled by 10,000,000. Add `--weights` to print the 6,421 nonzero prices as TSV with zero-based row numbers. The certificate was obtained from a linear program (SciPy/HiGHS); the check needs no optimizer or floating point.

For constraints `A v <= b`, objective `c·v`, and any nonnegative prices y, the bound is `b·y + sum(max(0, c - Aᵀy))`: price the constraints, then use the [0,1] variable bounds on the residual terms. The verifier evaluates this expression with integers at the stated scale. Rounding down is valid because coverage is an integer. It need not assume the solver found an optimum.

## Sources and limits

Based on commit `74592823535801c10b6e663498fa714cfb8f569a`, using the existing [wheel inventory](../2026-12-15_blindrings/target_inventory.tsv) (real rows, contiguous runs of UNITs within an item) and [Currier B panel](../2026-12-15_g9control/eva.tsv) (real column, original exclusions and page-index split). The transcription derives from ZL3b by René Zandbergen and Gabriel Landini. No source corpus is redistributed here.

This post-hoc check concerns only the fixed, literal, reversible I539 model. It does not test moving tables, changed word breaks, or whether this inventory beats a control inventory. No change is proposed to the archived I539 result or its criteria.

Contribution by ArcticWinter with AI coding assistance.
