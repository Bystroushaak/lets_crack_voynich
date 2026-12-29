# I524. Uniform moves at (15,52) yield few tee hits and fail the input test on all 25 Latin sources (exploratory, post hoc after I519/I520/I523)

```toml
date = 2026-12-15
name = "latinbudget"
family = "astra"
what = "A fixed key and the cost of the tee endings in input differences"
question = "Can a single continuous interval of any of 25 Latin books supply the observed tee count under uniform compatible moves?"
measure = "Conditional exponential bound on 5D minus L and upper bounds over all intervals and 17-letter assignments"
null = "Uniform independent draws among compatible edges, two moves of input notice and free starts and clips"
control = "Known exposures, independent scoring audit, exact cycles, two interval certificates and a planted cycle"
script = "data/results/2026-12-15_latinbudget/limits.py"
verdict = "partly"
result = "For 573 hits the nominal .01 test needs 5D minus L above 26,108. The largest certified upper bound is minus 208. This constrains one writer and input class only."
facts = ["I524"]
scripts = ["data/results/2026-12-15_latinbudget/audit_budget.py", "data/results/2026-12-15_latinbudget/check_budget.py", "data/results/2026-12-15_latinbudget/independent.py", "data/results/2026-12-15_latinbudget/key_budget.py", "data/results/2026-12-15_latinbudget/limits.py", "data/results/2026-12-15_latinbudget/budget.cpp", "data/results/2026-12-15_latinbudget/cycle.cpp"]
commit = "54c51a88"
files = ["audit_budget_run.txt", "calibration.tsv", "capacities.tsv", "capacity_run.txt", "check_budget_run.txt", "independent.tsv", "independent_run.txt", "limits_run.txt", "moments.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**Uniform choice among compatible moves produces few of the selected endings even in simulations with abundant +11 inputs.** Even giving each book its best fixed ordering of the 17 folded letters and allowing a free contiguous starting point, the chance of at least 573 scored endings is bounded by .01 under the specified model. This is a conditional calculation about a statistic chosen after looking at the manuscript. It is not a probability that the writer used Latin or that f57v was a cipher.

[Criteria](criteria.md) at a43455b8 and [secondary display](secondary.md). This is the fourth question in this immediate series after [I519](../2026-12-15_laws/README.md), [I520](../2026-12-15_headfilter/README.md) and [I523](../2026-12-15_inputbound/README.md). I523 tested an unpenalized hit count and remains inconclusive. The present test adds a constraint on the supply of input differences. It uses the previously reported 573 hits among 138,490 windows. It is exploratory, without a new manuscript sample or a correction for the sequence of questions.

## What is assumed

* Use the I504 reader at (15,52), with one input difference per used edge. The starting state may change at each of 5,071 stretches. The first and last emissions can be clipped. Each edge, including a clipped one, consumes a difference. All internal output is retained.
* Use a single contiguous interval of adjacent differences of the standard latin17 folding of one source, in order, without wrapping, skipping or reusing input. The wheel may reset between stretches. The input stream continues. Choose one alphabet permutation, book and starting point before the draws.
* Pick an edge uniformly among all legal edges with the required difference modulo 17, using fresh draws. Do not select successful outputs afterwards. The observed lengths are treated as fixed sampling budgets. Only the aggregate hit count and lengths enter the comparison. No requirement to spell the remaining characters of the manuscript is imposed.
* The inference need not survive a preference for a copy or ring, an input restart, an alternative folding, different offsets, or selection or transcription errors that change the sample. This calculation cannot distinguish among those explanations.

## The measured quantity

Let L count input differences, D the number equal to 11, and H the occurrences of the 18 I519 four-character laws ending in tee. The last e is a separate move from ring 4 to ring 4 at slot 11. Hence **D ≥ H** is deterministic on any legal output. This alone gives a weak lower bound of 573. The stronger statement below is probabilistic. A difference of 11 need not produce a visible tee.

There are 153,703 output characters in the sample. Summing the ceiling of each stretch length divided by nine gives L ≥ 19,316. The minimum emission length gives L ≤ 153,703. Define the signed count S = 5D − L. A zero score means exactly one fifth of input differences equal 11.

## The conditional bound

For every character budget n from 1 to 111, maximize an upper bound on the conditional mean of

```text
(5/4)^H × (1001/1000)^(L − 5D).
```

[Moments](moments.tsv) use integer units of 10⁻¹². The next two differences are pending at each step. The policy must choose the difference after those two before observing the current draw. The next pending pair is the second current difference and that newly chosen difference. Any input fixed before the draws satisfies this rule. More general policies with delayed feedback are also covered.

For a fixed state, memory and pending pair, multiply each continuation by 5/4 for a hit and by 1 otherwise. Multiply by 1001/1000 for a difference other than 11, or by (1000/1001)⁴ for 11. Take the uniform edge average and maximize over the new pending choice **outside** the average. Stop with value 1 when the output length is reached. On the first move also maximize over the visible suffix of each possible emission after the draw, then over initial state and pending choices. The first emission alone cannot complete a hit. Every division rounds up. The one-step comparison bounds the same quantity with less advance notice.

Successive conditioning bounds the moment for the full sample by the product M of the length-specific bounds. Its natural log is 97.160877087. For any proposed upper bound c on S,

```text
Pr(H ≥ h and S ≤ c) ≤ M × (4/5)^h × (1001/1000)^c.
```

At h = 573, the largest integer c giving at most .01 is **26,108**. The adjacent integers were checked by exact integer comparisons. A path with S ≤ 26,108 is possible, but the joint event is rare under this rule. This is not a probability conditional on having observed H. With one move of notice the corresponding value is 7,288. [Numerical limits](limits_run.txt).

| L | Smallest D clearing the two-step test | Fraction |
| ---: | ---: | ---: |
| 19,316 | 9,085 | 47.03% |
| 60,000 | 17,222 | 28.70% |
| 100,000 | 25,222 | 25.22% |
| 153,703 | 35,963 | 23.40% |

## How much can the sources supply?

[Every source, reconstructed key and interval results](capacities.tsv). Since 11 is coprime to 17, advancing by 11 visits each symbol exactly once before returning. For a fixed assignment the profitable ordered pairs therefore form one directed Hamiltonian cycle through the alphabet. Conversely every such cycle is realizable by an assignment. Held–Karp dynamic programming maximizes its weight in the book's directed adjacency counts. Rotating all positions together changes no differences. The reported alphabet lists the folded symbol at each position 0–16 using A–Q for folded indices 0–16. Each key was replayed on the source.

The exact whole-book maxima range from 15.42310% to 18.07231%. For example, Alphita gives 13,367 of 73,964 under AEIHMQPDJBFCOLGNK. These percentages by themselves cannot rule out a more favorable passage. The I523 tee shares in the table are descriptive under its standard mapping and range from 15.12% to 29.66%, versus 573/855 or 67.02% for the manuscript.

For intervals, round both boundaries outward to multiples of 256 differences, capped by book end. At most 510 added differences can lower S by at most 510. For each of 3,905,201 enlarged intervals, bound D by the independent row and column maxima, then refine potentially maximal values with an assignment allowing multiple disjoint cycles. This permits more freedom than a single alphabet. The upper bound includes the worst possible boundary loss. The attained column instead uses a concrete feasible interval and key, with zero-based half-open indices into the differences. No claim of an exact interval maximum is needed.

[Summary](capacity_run.txt). The strongest ceiling across all books is **−208** for Alphita. A concrete interval there reaches −828. All 25 ceilings lie below 26,108. With this strongest ceiling, 456 hits would already give the nominal .01 bound, 117 fewer than observed if the lengths stay fixed. Counts of overlapping windows are not counts of independent transcription errors.

## What the simulations show

A descriptive check after seeing the [calibration](calibration.tsv) gives at most 7, 19, 33, 38 and 55 hits per panel at the five increasing doses. Even the run with all 72,778 differences set to +11 produced only 55 hits, compared with 573 in the manuscript. This illustrates how much the choice among compatible moves can matter. No planted path approaches 573, so these simulations do not demonstrate recovery of a source capable of producing that many hits. Nor do they prove that every possible input fails. The comparison with 25 books tests the uniform choice rule on one family of inputs and cannot distinguish Latin from other languages.

## Verification

* [Score and move audit](audit_budget_run.txt) reconstructs the edges by inner slot and follows raw trigger prefixes on 659,868 reachable state and edge combinations. [Independent recurrences](check_budget_run.txt) agree through length six to within 2 × 10⁻¹¹.
* [Known paths](calibration.tsv). All 41 retain the true exposure, including ten panels each at four input doses and one all-11 cycle. The latter supplies all 72,778 differences and the key optimizer recovers its full capacity. These are calibration checks. Failure to exclude a synthetic path is not a guarantee of sensitivity to small departures.
* [Key checks](capacity_run.txt). The optimizer agrees with 32 brute-force tests through nine symbols. Six small interval panels also admit no counterexample to the ceiling.
* [Post hoc independent certificate](independent.tsv), [log](independent_run.txt). For each pair, bound its interval excess above its book frequency by the range of centered prefix counts multiplied by book length n. Let U bound the whole-book cycle count and V bound the sum of those ranges along a cycle. Both use integer row and column prices checked to dominate the respective off-diagonal entries. For interval length L, nS ≤ (5U − n)L + 5V. Every book has 5U ≤ n. Thus even allowing any length, the largest independent ceiling is 23,911, still below 26,108. This cross-check uses the same moment calculation.

The small nominal tail in the log applies to a fixed source choice made before draws. It is not adjusted for choosing the study after earlier observations. This closes the registered e and +11 comparison.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_latinbudget"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_inputbound:$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
P="$PWD/results/2026-12-15_inputbound"
python3 "$P/model.py" "$W" > "$W/model.txt"
g++ -std=c++17 -O3 "$D/budget.cpp" -o "$W/budget"
"$W/budget" < "$W/15_52_tee.in" > "$W/moments.tsv"
python3 "$D/check_budget.py" "$W" > "$W/check_budget_run.txt"
python3 "$D/limits.py" "$W" > "$W/limits_run.txt"
python3 "$D/audit_budget.py" "$W" > "$W/audit_budget_run.txt"
g++ -std=c++17 -O3 -fPIC -shared "$D/cycle.cpp" -o "$W/cycle.so"
python3 "$D/key_budget.py" "$W" > "$W/capacity_run.txt"
for batch in 0 1 2 3 4; do
    python3 "$D/key_budget.py" "$W" "$batch"
done
python3 "$D/key_budget.py" "$W" merge >> "$W/capacity_run.txt"
python3 "$D/independent.py" "$W" > "$W/independent_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
