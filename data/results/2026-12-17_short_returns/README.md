# When can the wheel write qo again? (I566)

```toml
date = "2026-12-17"
name = "short_returns"
family = "astra"
what = "Use cumulative input displacement to count returns to outer 53 without choosing a full table."
question = "How often could a single qo contact recur, and how much can changing the initial phase affect that?"
measure = "Exact minimum pooled share of one- and two-letter returns. Total contact rates under fixed opposite pairs."
null = "Pool all starting residues on each source, then choose a single phase or restart it at every clean block."
control = "Small exhaustive checks, held second halves of 21 books, direct VM2 replay, all 131072 opposite-pair assignments for one letter order and matching at both homes."
script = "data/results/2026-12-17_short_returns/qo_short.py"
verdict = "open"
result = "Whole-book pooled short returns are at least 1.76 percent. A favorable manuscript convention gives 56/4535 or 1.23 percent. Individual phases can cross this threshold. The best opposite-pair lift preserves parity and can support 17 distinct outputs at each reachable position."
facts = ["I566"]
commit = "a3184cbc"
scripts = ["data/results/2026-12-17_short_returns/qo_frequency.py", "data/results/2026-12-17_short_returns/qo_opposite.py", "data/results/2026-12-17_short_returns/qo_parity.py", "data/results/2026-12-17_short_returns/qo_phase.py", "data/results/2026-12-17_short_returns/qo_short.py"]
files = ["blocks.tsv", "cuts_plan.md", "even_plan.md", "frequency.tsv", "frequency.txt", "manuscript.tsv", "opposite.tsv", "opposite.txt", "opposite_plan.md", "optima.tsv", "parity.tsv", "parity.txt", "phase.txt", "phase_all.tsv", "phase_held.tsv", "phase_plan.md", "phases.tsv", "plan.md", "qo_phase.c", "rate_plan.md", "short.txt", "visible.tsv", "without_even.tsv"]
data_in_git = true
filled = "17 Dec 2026"
```

[The shared turn](../2026-12-17_qo_coverage/README.md) adds the
chosen spoke minus the inner home to the outer position. The four
copies of a letter differ by 17. Reduce all positions modulo 17
and the letter alone gives the change. The choice of copy disappears.
Here qo can only be written by landing on outer 53.

## How soon is the next return?

First require qo to be available in every state. Only one input
letter can bring the outer position to the residue of 53. It must
write qo. Thus after a qo the next qo occurs on the first return
of the cumulative displacement to zero modulo 17.

* To return immediately, type the letter of displacement zero.
* To return for the first time on step two, type any nonzero letter
  and then the letter of opposite displacement.

Choose the zero letter. Split the other 16 letters into eight pairs.
A pair costs the combined counts of its two orders in the source.
Find the minimum by pairing the first remaining letter with each
other one and solving the smaller problem. Add the count of the
zero letter in the first position of a two-letter window. Minimize
over the 17 choices. All such partitions can be assigned residues.

For a fixed source, pooling equally over all 17 starting residues
offers every two-letter window exactly once. This includes a virtual
anchor before the first letter. The minimum over assignments is
therefore exact for this pool. A single chosen starting residue can
give a smaller fraction. On 21 folded books the lowest pooled rates
are 1.759% for whole books and 1.801% for the first 131,500 letters.
Both minima are on the Sicilian Rusio.

### Counting the manuscript

Keep only anchors with six further raw EVA characters in the clean
run. Two steps ending in qo take at most six characters in the I564
inventory. This removes obvious end censoring, though the length
filter itself can favour long outputs. Gaps follow I565 conventions.

| Sample | Anchors | Fixed set 9811 | Any I564 single step before qo, or immediate qo | Include short unreadable gaps |
|---|---:|---:|---:|---:|
| ZL | 4,535 | 14 | 15 | 56 |
| IT agreement | 3,495 | 13 | 14 | 41 |

The 15 are nine immediate returns, four after l, one after aiin
and one after al. The last column credits all unparseable gaps up
to six characters as possible short returns, keeping the fixed
parse elsewhere. This gives 1.235% for ZL. It is not a bound for
unlimited changes of alphabet. Even counting *every* gap of up to
six characters gives 497 ZL sites. Using only complete adjacent
pairs as denominator gives 56/2,215. Denominator and parsing matter.

### What changes with one chosen start?

Split the first 131,500 letters at 65,752, the nearest clean ZL
block boundary. Optimize the pairing on the first part. Test 2,048
assignments preserving those pairs and 17 phases. Count only anchors
leaving two letters within a block. In continuous motion the state
carries across the split. In the restart model every block uses
the same initial residue. Select the lowest training fraction.

| Model | Books at or below 56/4,535 in training | Same settings on second part | Lowest second-part rate | Selected on entire excerpt |
|---|---:|---:|---:|---:|
| Continuous | 9/21 | 0/21 | 1.568% | 3/21 |
| Common restart | 9/21 | 0/21 | 1.630% | 4/21 |

The last column reselects pairs, assignment and phase on the whole
excerpt. It demonstrates the danger of treating an average as a
hard bound. With unconstrained foresight and a fresh phase per block,
all books can avoid short returns entirely. The blocks use the
original UNIT lengths as a sensitivity check. Their true plaintext
lengths and the scribe's restart policy are unknown.

## Total qo frequency and opposite copies

For 5,178 ZL occurrences, allowing the I564 inventory plus arbitrary
single-character fallbacks gives 130,852 to 167,192 steps. The
expanded inventory, including positive i counts in a…n and a…r, p
and benches, lowers the minimum to 121,837. This gives a broad
3.097–4.250% diagnostic range. On the 3,603 runs entirely readable
with the I564 pool, the range is 3.942–4.350%. These counts constrain
spelling only. The fallback units have no assigned physical contacts.

| Rule | Pool over all starting positions |
|---|---:|
| Always the same copy per input letter | At most 1/68 |
| Either of two fixed opposite copies per letter | At most 1/34 |
| Always offer qo, all four copies available | Exactly 1/17 |

A fixed copy acts by translation modulo 68. Two opposite copies add
the same displacement modulo 34. Only one residue can reach the
contact at any step. The ceilings assume every opportunity can be
used. Choosing the opposite copy *only on doubles* does not impose
a fixed pair for other inputs.

For demonstration order `abcdefghilmnorstu` at home 32, exhaust
both possible opposite pairs for each letter, or 131,072 assignments.
For a given position the higher pair shifts the cumulative sum by
17 only for letters seen an odd number of times. Group positions by
the residue modulo 17 and a bit mask of these parities. The Walsh
transform of signed counts yields the exact counts at both residues
modulo 34 for every assignment. Check all 34 phases. Here every
step counts. No requirement about other outputs is imposed.

All 84 maximizations on 21 books, two schedules and two selection
lengths pick mask 87381. Shifting `acegimosu` by 17 makes all
displacements even. Starting on an odd outer position then keeps
the pointer on the half containing 53. An even start never visits
53. This explains how the pooled ceiling can coexist with a selected
rate near 1/17. It follows from parity, independent of the language.
At home 19 the complementary lift has the same property. In both
cases every odd state supports a matching of 17 different physical
units, even with qo forced on contact. All 34 states remain closed.
This only certifies a segmented writer.

Remove this one lift. Under continuous motion the highest whole
excerpt rates across books are 3.148–3.246%. Two of 21 settings
selected on the first half reach the low threshold in the second.
With a common restart all 21 exceed even the higher threshold on
the second half. Each book has 10 to 57 non-parity lifts attaining
the higher threshold on both halves with a common restart chosen
after seeing both. Reaching a rate under a favourable selector does
not explain actual qo placement. The pair search fixes the input
order. It gives no general exclusion of a language or of rotating
discs.

## Reproduction

1. Set the project scripts directory on the Python path. Use the same
   empty scratch directory via `--out` throughout. Run `qo_short.py`.
   Inspect `manuscript.tsv`, `optima.tsv`, `phases.tsv` and
   `blocks.tsv`. The tests include 60 small exhaustive assignments
   and all 1,156 transitions of the I565 demonstration key.
2. Run `qo_phase.py` with `--lang latin`, then `--lang italian`,
   then without a language to combine the tables. It builds the
   small single-threaded C counter with cc. Python replays winning
   settings independently. The optima and phase searches use
   different sampling boundaries as described above.
3. Run `qo_frequency.py`. Then run `qo_opposite.py` and
   `qo_parity.py` each with the same three language arguments as
   in step 2. The former compares the transform against 816 direct
   VM2 checks. The latter also compares two matching algorithms.
   The plans record which follow-ups were chosen after inspection.
