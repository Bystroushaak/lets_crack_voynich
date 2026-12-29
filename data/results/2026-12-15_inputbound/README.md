# I523. The upper bound leaves uniform edge selection undecided (exploratory, post hoc after I519/I520)

```toml
date = 2026-12-15
name = "inputbound"
family = "astra"
what = "Uniform edge choice under arbitrary input"
question = "Can the forced +11 count exclude uniform conditional edge choice for every fixed input?"
measure = "Hits of I519 +11 triggers per 138,490 windows and an exponential upper tail"
null = "Maximize a conditional moment over input policies with one move of notice"
control = "Short-horizon checks, 25 Latin sources, stem controls and nonuniform edge plants"
script = "data/results/2026-12-15_inputbound/compare_bound.py"
verdict = "partly"
result = "855 hits fall short of the conservative 1,813-hit threshold. Latin simulations are far lower but cannot establish a universal exclusion."
facts = ["I523"]
scripts = ["data/results/2026-12-15_inputbound/compare_bound.py", "data/results/2026-12-15_inputbound/model.py", "data/results/2026-12-15_inputbound/sources.py", "data/results/2026-12-15_inputbound/validate.py", "data/results/2026-12-15_inputbound/envelope.cpp"]
commit = "a5dec3d9"
files = ["books.tsv", "bounds.tsv", "compare_bound_run.txt", "latin_run.txt", "model_run.txt", "plants_run.txt", "shuffle_run.txt", "validate_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) at a39355c6. This is the third question in the immediate series on the forced +11 excess after [I519](../2026-12-15_laws/README.md) and [I520](../2026-12-15_headfilter/README.md). Their counts were known. The panel was chosen for the earlier questions. No new manuscript sample is claimed.

**The primary test is inconclusive.** At (15,52) the manuscript has 855 hits. The bound certifies a tail of at most .01 only from 1,813 hits up. Even the mean envelope of 1,089.6640 lies above 855. The bound allows feedback beyond a fixed input. It cannot establish that any fixed text would reach 855.

## A. Table calculation

An input difference d modulo 17 selects a class of legal edges at the current state. Pick uniformly within that class, with fresh draws. Keep the I504 slot-11 extra e rule. By I520 a +11 trigger can only end at a move writing one e by itself, including when a stretch ends inside another move. The [memory construction](model_run.txt) tracks the longest matching suffix for the first three characters of a trigger. It merges equivalent contexts by refinement. The 779 triggers need 19 memory states, and the 18 ending in tee need four. Neither computation uses the panel text.

Let H count trigger endings. For remaining character budget n, wheel state s, memory q and already chosen input d, maximize the expected value of 2 raised to H. At each step choose the **next** input before the current draw. For each of the legal edges of d, multiply the continuation value by 2 if this move completes a hit and by 1 otherwise. Evaluate the continuation at the destination state and updated memory, reducing n by the emission length. Average over those edges and maximize over the single choice of next input. At n ≤ 0 the continuation is 1. The mean calculation instead adds the hit to a continuation with terminal value zero. The free-feedback comparison maximizes future input separately after every edge.

At the first move of each stretch maximize over starting state and current input. Also maximize over every left cut retaining a nonempty suffix of that edge, separately for each draw. No such first emission can complete a hit. For the primary bound the next input must still be named before the draw. Right clipping is automatic. This accommodates any prewritten input and any order of the alphabet chosen before the random draws. Retrospective selection of successful paths, output-dependent sampling, and different emission tables fall outside the calculation.

[Bounds](bounds.tsv) are in units of one billionth. Every division rounds up. Integer overflow guards bound all continuation sums. For each fixed stretch length take the upper moment M. Successive conditioning bounds the moment for the total by the product of the M values, even with adaptive starts. The reported threshold is the least integer h with 2 to the h at least 100 times this product. [Independent array calculation](validate_run.txt) matches both statistics and policies for lengths 1 through 6 at two settings. The mean alone is never used as a hard limit.

## B. Panel and controls

[Comparison](compare_bound_run.txt). There are 5,071 unmarked lowercase P stretches outside f57v, at least four characters each, 153,703 characters in total. Of 138,490 overlapping windows, 855 hit a +11 law and 573 of those end in tee. The additional I520 panel alone has 603 and 392 in 108,821 windows. With one move of notice the total threshold over the six I504 settings ranges from 1,728 to 1,813. It is 2,097 at (13,32). No numeric cutoff passes. For tee at (15,52), 573 slightly exceeds the mean upper bound of 572.3743 but falls short of its 833-hit threshold.

[Latin panels](books.tsv) and [summary](latin_run.txt). Take ten length-matched panels per project Latin book with standard latin17 folding. Each stretch starts at a random contiguous source position and a uniform wheel state, with a uniform first clip. Across the 25 sources mean counts range from 16.7 to 26.9, with at most 37 in any single panel. The tee means range from 3.9 to 7.3. These simulations concern this folding, these starts and this writer. They are descriptive and share the same target sample.

[Controls](shuffle_run.txt). Shuffling complete groups within each stretch gives mean 856.8485 hits. Exchanging vectors of e lengths within the same masked spelling, page and hand gives 853.9596. The latter can move lengths between stretches, but the measured denominator remains 138,490 in all 99 draws. The excess survives these controls because they preserve much of the observed vocabulary.

[Calibration](plants_run.txt). With half the input differences forced to 11 and the rest uniform, ordinary edge choice gives a mean of 255.94 and none of 50 panels crosses 1,813. Weighting every single-e edge by 64 gives a mean of 6,452.4 and all 50 cross. The corresponding tee means are 23.3 and 341.3. Strong edge bias alone in this example produces a different mixture of endings from the manuscript. This stress test establishes sensitivity at a large dose only. The registered comparison ends here.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_inputbound"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -O3 "$D/envelope.cpp" -o "$W/envelope"
python3 "$D/model.py" "$W" > "$W/model_run.txt"
for path in "$W"/*.in; do
    "$W/envelope" < "$path" > "${path%.in}.bound"
done
python3 "$D/validate.py" "$W" > "$W/validate_run.txt"
python3 "$D/compare_bound.py" "$W" > "$W/compare_bound_run.txt"
for mode in latin plants shuffle; do
    python3 "$D/sources.py" "$W" "$mode" > "$W/${mode}_run.txt"
done
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
