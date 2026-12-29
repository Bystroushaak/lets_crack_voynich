# A moving pointer for the four copies on f57v

```toml
name = "epicycle"
date = 2026-12-14
family = "astra"
what = "Nearest copy of a letter on ring 2, with a moving pointer"
question = "Does a clock predict which copy to take, or where a bench gallows occurs?"
measure = "Exact attainable intervals, supported starts, paired changes after swapping blocks and recoverable empty moves."
null = "Reordered speeds, independently turned inner rings, moved markers and interchanged blocks."
control = "Known clocks on Latin, empty moves on Latin, direct enumeration and a second implementation of the wheel."
script = "data/results/2026-12-14_epicycle/orbit_select.py"
scripts = ["data/results/2026-12-14_epicycle/band.cpp", "data/results/2026-12-14_epicycle/band_data.py", "data/results/2026-12-14_epicycle/band_report.py", "data/results/2026-12-14_epicycle/gap.cpp", "data/results/2026-12-14_epicycle/gap_data.py", "data/results/2026-12-14_epicycle/gap_report.py", "data/results/2026-12-14_epicycle/graph.hpp", "data/results/2026-12-14_epicycle/orbit.cpp", "data/results/2026-12-14_epicycle/orbit_data.py", "data/results/2026-12-14_epicycle/orbit_grid.py", "data/results/2026-12-14_epicycle/orbit_select.py", "data/results/2026-12-14_epicycle/orbit_span.py", "data/results/2026-12-14_epicycle/rigid.cpp", "data/results/2026-12-14_epicycle/rigid_data.py", "data/results/2026-12-14_epicycle/rigid_report.py", "data/results/2026-12-14_epicycle/swap.py", "data/results/2026-12-14_epicycle/ties.py", "data/results/2026-12-14_epicycle/verify.cpp", "data/results/2026-12-14_epicycle/verify.py", "data/results/2026-12-14_epicycle/wheel.hpp"]
commit = "e2a719d1"
verdict = "no"
result = "53 of 54 recurrent types pass a fixed speed, tied by 19 of 39 turned wheels. A marked empty move and omission each admit 125 of 254 types."
facts = ["I463", "I464", "I465"]
files = ["band_data_run.txt", "band_report_run.txt", "gap_data_run.txt", "gap_report_run.txt", "orbit_data_run.txt", "orbit_select_run.txt", "orbit_span_run.txt", "rigid_data_run.txt", "rigid_report_run.txt", "swap_run.txt", "ties_run.txt", "verify_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** Two fixed speeds at offset 32 admit the same 53 recurrent types. A model chosen on these types also reads many rare strings. The decisive comparison is whether it prefers the *order* of the original text to that of a disturbed text more strongly than other wheels do. On fresh fragments the advantage is ordinary. There is no recovered plaintext.

**Limits** The test concerns one family of copy selectors, one cut of the inscriptions and one rule for moving rings. Nothing here identifies an astronomical source. A pair of rotating vectors supplies a concrete, testable sequence of speeds. It has no assigned celestial bodies, calendar, physical periods or fitted planetary parameters.

## What is observed

Start with the same [split wheel and corpus](../2026-12-13_astra/2026-12-13_delta/README.md) as the previous tests. Read reliable pieces of a line separately, breaking on uncertain words or part changes. Remove spaces inside a piece. Replace each complete `ain`, `aiin` or `aiiin` by `N` in the inscription output of a move and in the observation. This normalization can lose distinctions, including at a seam. Across 4,989 fragments every nonfinal `q` gives one interval ending just before the next `q`. There are 2,573 intervals of 1,661 different types. An interval can cross any number of written gaps.

In this model `q` occurs only at the start of a move. Require the next move to begin with the closing `q` and leave the rest of that move unobserved. For a joint test concatenate successive intervals and use only the last closing marker this way. Two adjacent single intervals share an observation. Neither intervals nor types are independent draws.

Ring 2 has 68 angular slots. Label a spoke by its residue modulo 17, with four copies for each input. A move goes to spoke `p`. The previous spoke plus offset `h` sets the origin of ring 1. Take the ring 1 head at that relative position. Select either ring 3 or ring 4, add its tail if ring 1 supplied a head and its head otherwise. Move just that inner pointer to `p`. Use the UNIT cut without extending runs, exclude unknown inscriptions and exclude empty outputs except in the marked test below. The relative state consists of the gap between the inner pointers and the last ring used. There are 136 choices before the observation.

Now restrict the spoke to 17 consecutive slots centred on a clock hand. This is equivalent to taking the nearest copy for each input on an equally spaced ring. If the preceding spoke had index `j` in the preceding window, the new index is `(j + d − speed) mod 68`, where `d` is the spoke displacement. Only 0 through 16 are legal. Window position and clock phase are free at the start. This is a feasibility test over all input strings. It never uses the identity of a particular Latin letter to score an interval.

## I463. Does the order of the speeds help?

Use the rounded angle of the sum of two vectors, in slots,

~~~text
C(t) = a t + round(68/(2π) arg(1 + r exp(2π i b t/68)))
speed(t) = (C(t+1) − C(t)) mod 68
~~~

Advance on every move. At each of four offsets compare all 68 constant speeds with 198 two-vector schedules. The latter use central speed `a = h + 53 + k` modulo 68 for k from −15 through 15 in steps of 3, relative frequency b in 3, 7, 13, 17, 23, 29 and radius ratio r in 0.25, 0.50, 0.75. The centre of this grid comes from the three displacements that can emit `q`.

Alternate folio numbers in first-seen order, keeping sides and panels of a folio together. Among 1,337 training intervals choose one constant and one variable schedule per offset by most intervals admitting a path. Break ties by the sum of supported phase and index pairs across intervals, then grid order. The sum counts up to 68 × 17 starts per interval regardless of how many paths realize them. Compare each selected variable schedule with 19 fixed permutations of its 68 increments on the other 1,236 intervals. Each permutation retains total advance and all step frequencies. These are conditional comparisons after selection. The permutations are not refitted.

| Offset | Constant | Hits | Two vectors a/b/r | Hits | Shuffled range | Shuffled ≥ hits | Shuffled ≥ start sum |
|---|---|---:|---|---:|---:|---:|---:|
| 52 | 27 | 691 | 22/13/0.75 | 914 | 956–975 | 19 | 0 |
| 15 | 6 | 520 | 15/29/0.75 | 779 | 838–876 | 19 | 0 |
| 32 | 12 | 820 | 11/7/0.75 | 959 | 976–993 | 19 | 11 |
| 8 | 51 | 459 | 46/7/0.75 | 611 | 582–730 | 7 | 19 |

The secondary measure favours the ordered steps at 52 and 15. It counts many starts for a subset of observations and gives no probability for a text. Without resetting at internal markers, the selected two-vector schedules cover 125, 46, 173 and 30 of the same 344 multi-interval fragments in table order. The numbers of permutations reaching each score are 18, 19, 19 and 19.

Generate Latin with the project's plant text, a shuffled alphabet and a random legal ring at every move. Break the sequence whenever neither ring can write the letter and restart after it. The generator logs 12,809 such letters for the fixed clock and 7,713 for the variable clock. Take the first 300 intervals and intervals 1,301 through 1,600 for fitting and testing. The planted variable clock 31/13/0.75 at offset 52 alone fits all 300 training cases, then covers 300 against 282–290 after shuffling. On 150 further simulated fragments with three to six markers it covers 150 against 88–98. The fixed clock 34 covers all its test cases too, though nine schedules tie on training coverage. The positive controls establish sensitivity to one strong signal and also show that a successful clock need not be unique.

## I464. How much variation in speed is necessary?

Allow a fresh choice of speed at each move anywhere from `a` through `a + w` modulo 68. Vary h and a independently over all 68 slots. A backward pass records every feasible preceding index for each remaining displacement sequence. Widening by w gives the union over all allowed speeds. A width of 52 already makes every individual displacement possible from every index, since 53 consecutive slots intersect any 17-slot window. Stop widening once all types possible with free copies are attained.

Take every type occurring at least five times. Of 54 types with 827 occurrences, only `qockhey` (five occurrences) is impossible at every offset even with free copies. The inscriptions cannot emit its bench sequence in this model. Both project and ZL readings have the same set of frequent types and the same five loci. They offer little independent replication here. At width zero only (32,12) and (32,13) attain all other 53 types, or 822 occurrences. Among the 24 types with at least ten occurrences, 13 settings at four offsets suffice.

Rotate each inner table by a fixed offset, preserving its entire order, gaps and inscriptions. Sample 39 distinct pairs without replacement, excluding the drawn pair. Refit all 4,624 settings on every wheel. Nineteen controls match the 53-type maximum. Choose between equal maxima by the sum of supporting indices over types and then by smaller offset and speed. This picks (32,13). It admits 76 of 97 types occurring two to four times (12 controls at least as high), and 684 of 1,510 singleton types (two as high). These strata separate types, not folios.

As an additional check pick one random 20-character substring per sufficiently long fragment containing no `q`. Allow a partial first and last move. Exchange the two middle quarters by atom count, keeping `ch`, `sh` and bench gallows intact within the substring. At (32,13) the wheel admits 142 originals and 115 swapped strings. The excess of 27 is matched by 15 of the 39 wheels. At (32,12) it admits 169 and 114. This more promising difference of 55 was noticed after inspection.

Give all wheels the same opportunity. Across the 104 settings tied for best frequent-type coverage on their respective wheels choose by largest excess on these 1,044 fragments, then smaller h and speed. Two controls reach 55 there. Freeze every choice and transfer to 803 different fragments with exactly one `q`, sampling a 20-character stretch on one side of it. The drawn pair (32,12) gives 132 originals and 109 swaps, an excess of 23. The control median is 26 and 22 of 39 reach 23. The apparent advantage does not transfer.

## I465. Is a bench gallows a marked empty move?

There are 254 different intervals containing exactly one `cKh` with K in k, t, p, f. At the selected (32,13), require both contributing positions to be blank and still advance the pointers and clock. Compare this with omission, K alone, `ch`, `chK` and `Kch`. Their coverages in this order, starting with the empty move, are 125, 125, 115, 61, 43 and 82. The empty move, omission and K alone are matched by 1, 0 and 1 of 39 turned wheels respectively. High coverage is shared by several readings. The empty move and omission each explain 16 cases the other misses. Only five cases pass exclusively under the empty move. In `qockhey` all four possible positions of the empty move pass.

Remove the marker and reinsert it at every atom boundary after the initial `q`, including just before the closing marker. Keep `ch` and `sh` intact on either side. Give every type equal weight. For each type with at least two eligible cuts, subtract the mean hit over its cuts from the observed hit and sum. Against all cuts the excess is 9.86, with 14 of 39 rotated wheels as high. Among 183 types with alternative cuts followed by the same atom as the real cut, 69 positions pass against an expectation of 66.51. Only 37 of these types vary across eligible cuts. The excess of 2.49 is matched by 22 of 39 controls.

Plant an empty move at blank pairs during Latin generation at (32,13). Among the first 254 distinct single-marker types, 254 pass at the true position and 213 after omission. The matched excess is 34.95 on 174 eligible types, above all 39 controls. The marker identity is hidden in this simulation. It tests localization of an empty move only.

**Files** The `orbit` programs score phase and index support. The `band` programs compute possible speeds. The `rigid` programs rotate and refit the wheel. The `gap` programs implement the forward reader used by `swap.py` and `ties.py` as well. Each report has a corresponding `*_run.txt` log. The verification programs compare all 68 move tables with the reference, enumerate small examples directly and cross-check both directions on the recurrent types.

## Reproduction

Run from `data/` in the project Python environment with a C++17 compiler supporting unsigned 128-bit integers. The commands keep all generated data in a new scratch directory. Run the stages in order. The training and test files use numeric labels 0 and 1 for the manuscript, 2 and 3 for constant speed, 4 and 5 for variable speed. In the gap reports source 0 is the manuscript and source 1 the plant. Rule 0 is the drawn wheel, rules 1 through 39 are the turns and rules 40 and 41 are sensitivity checks at (32,12) and (52,27).

~~~bash
set -e
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
B=$(mktemp -d)
export PYTHONPATH="$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
for t in orbit band rigid gap verify
do
    g++ -std=c++17 -O3 -march=native -Wall -Wextra "$E/$t.cpp" -o "$B/$t"
done
python3 "$E/orbit_data.py" "$B"
python3 "$E/orbit_grid.py" "$B"
for h in 52 15 32 8
do
    "$B/orbit" "$B/graph$h" "$B/set0" "$B/clocks$h" > "$B/train$h-0"
done
for i in 2 4
do
    "$B/orbit" "$B/graph52" "$B/set$i" "$B/clocks52" > "$B/train52-$i"
done
for i in 2 4 0
do
    python3 "$E/orbit_select.py" "$B" 52 "$i" make
done
for h in 15 32 8
do
    python3 "$E/orbit_select.py" "$B" "$h" 0 make
done
python3 "$E/orbit_span.py" "$B"

python3 "$E/band_data.py" "$B"
for h in $(seq 0 67)
do
    "$B/band" "$B/band_graph$h" "$B/recurrent" "$h"
done > "$B/bands"
python3 "$E/band_report.py" "$B"
python3 "$E/rigid_data.py" "$B"
"$B/rigid" "$B/slots" "$B/strata0" "$B/turns" 0 1 > "$B/rotations0"
"$B/rigid" "$B/slots" "$B/strata0" "$B/turns" 1 21 > "$B/rotations1"
"$B/rigid" "$B/slots" "$B/strata0" "$B/turns" 21 40 > "$B/rotations2"
python3 "$E/rigid_report.py" "$B"
"$B/rigid" "$B/slots" "$B/strata0" "$B/turns" 0 20 "$B/winners" > "$B/transfer1"
"$B/rigid" "$B/slots" "$B/strata0" "$B/turns" 20 40 "$B/winners" > "$B/transfer2"
python3 "$E/rigid_report.py" "$B" transfer

python3 "$E/gap_data.py" "$B"
for key in gap other
do
    "$B/gap" "$B/slots" "$B/$key-words" "$B/gap-rules" > "$B/$key-results"
done
python3 "$E/gap_report.py" "$B"
python3 "$E/swap.py" "$B"
python3 "$E/ties.py" "$B"
python3 "$E/verify.py" "$B"
~~~
