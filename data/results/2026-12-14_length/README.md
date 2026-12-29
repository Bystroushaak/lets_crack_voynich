# Can one input emit two e signs?

```toml
name = "length"
date = 2026-12-14
family = "astra"
what = "Double a single e on a change of ring and check the available spelling paths against manuscript context"
question = "Can this explain frequent double e signs, and does the preceding text predict them where the wheel allows a direct move?"
measure = "Lost substrings, joint lower bounds on four rates, replayed paths and an exact conditional count of double e."
null = "Nine alternative settings, a shuffled input, a second alphabet and fixed margins within folio and ending."
control = "Reconstruct absolute pointers for every letter. Remove a single transfer and reoptimize. Reverse the context search and vary the history length."
script = "data/results/2026-12-14_length/length.py"
scripts = ["data/results/2026-12-14_length/ablate.py", "data/results/2026-12-14_length/audit.py", "data/results/2026-12-14_length/control.py", "data/results/2026-12-14_length/length.py", "data/results/2026-12-14_length/line.py", "data/results/2026-12-14_length/match.py", "data/results/2026-12-14_length/prior_e.py", "data/results/2026-12-14_length/records.py", "data/results/2026-12-14_length/route.cpp", "data/results/2026-12-14_length/route.py", "data/results/2026-12-14_length/sensitivity.py", "data/results/2026-12-14_length/windows.py"]
commit = "5bc3465e"
verdict = "partly"
result = "The transfer rule meets the four minimum rates, as do four of nine other settings, shuffled Latin and another alphabet. The six-character context test gives p = 0.0461 and weakens when matching the preceding sign."
facts = ["I488", "I489", "I490"]
files = ["ablate_run.txt", "audit_run.txt", "control_run.txt", "length_run.txt", "line_run.txt", "match_run.txt", "prior_e_run.txt", "records_run.txt", "route_run.txt", "sensitivity_run.txt", "windows_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** A single input can supply `qokee` if a particular isolated e on ring 4 is doubled while copying it. One continuous path meets all four minimum spelling rates. Four of nine alternative settings, shuffled Latin and another alphabet pass the same two gates. The manuscript test gives a small, context-sensitive excess of doubled signs. No plaintext has been identified.

## I488. One input, two written e signs

Keep the UNIT cuts, 13 and 32 offsets, project alphabet `abcdefghilmnorstu` and free choice of four copies and two rings from [I487](../2026-12-14_cutstep/README.md). Every move consumes one letter. The measured item at position 11 of ring 4 is a single `e`. Try writing it twice when moving from ring 3 to ring 4, once when continuing on ring 4. No silent move is involved.

Before running this test I required both of the following.

1. Preserve every previously writable substring containing e, three to seven characters long and present at least ten times within untouched lowercase groups outside f57v. Either end can cut through a move.
2. Exhibit one continuous path on all 484,364 folded letters of the Latin Egerton 747 herbal reaching each of the four minimum rates below. The reference uses the deliberately lenient I487 convention of unmarked occurrences per 163,067 units of the larger cleaned sample. Here the numerator omits the additional marker sites. Count ch, sh and aiin as single units in the length on both sides.

Of 1,027 frequent substrings, 903 were writable before the change. All 903 remain writable. On the input test optimize a weighted sum of the four surpluses. For each form its surplus equals 163,067 times the hit count minus the reference count times output length. At every input step keep the highest score per wheel state and unfinished target prefix. Backtrack with stored checkpoints and verify the resulting route letter by letter with absolute pointers. The first difference and initial state are free. Later differences are fixed by the input.

| Form | Minimum per 163,067 | Selected path, per 618,924 | Same moves with doubling off, per 614,446 |
|---|---:|---:|---:|
| `qokey` | 107 | 21,788 | 23,989 |
| `qokedy` | 266 | 2,266 | 4,524 |
| `qokeey` | 303 | 2,481 | 280 |
| `qokeedy` | 299 | 2,492 | 234 |

The initial equal weights left too few `qokeey` hits. After seeing that result I used weights (1,1,3,1) in table order. These weights give the witness above. The search did not penalize overshooting. Its output includes 25,976 copies of v, 3,278 of x and zero instances of all four corresponding forms with t. A successful witness only establishes capacity.

### What changes the result?

A mask is the sum of the following flags. Each condition doubles only the e in the inner piece.

| Flag | Condition |
|---:|---|
| 1 | Ring 3 to 4, position 11, empty outer head |
| 2 | Ring 3 to 4, position 11, nonempty outer head |
| 4 | Ring 4 to 4, position 11 |
| 8 | Ring 3 position 52 gives `ke` with an empty outer head |
| 16 | Ring 3 position 4 or 7 gives the ending `ey` after an outer head |

The primary rule is mask 3. The [matched comparison](match_run.txt) uses exactly the successful weights for each alternative. Masks 1, 2, 5 and 6 pass both gates. Masks 0, 4, 7, 8 and 16 do not pass with this search. Mask 3 also passes on a shuffle of the Latin Egerton 747 herbal and on the earlier order `adourgnmfstblcehi`. A failed weighted search alone cannot exclude a different path. The [local scan](length_run.txt) checks all 32 masks separately.

An exploratory check on rarer material exposes losses. Of 11,895 previously writable occurrences of whole unmarked e groups, mask 3 loses 13 including both `sheetey` and both `oeteody` sites. Of 13,216 writable adjacent pairs containing e, it loses 51 when operating continuously across the gap. Mask 2 loses none in either sample. These are local existence tests with a new starting state allowed at each site.

### How easily can selected rates be imitated?

In a separate experiment I excluded moves emitting v or x and actively targeted all eight rates. Choose paths over 128 input letters at a time. Carry the actual terminal wheel state and unfinished prefix across windows. Reward hits of forms below their cumulative reference count and penalize others. This uses the reference frequencies throughout.

| Input under mask 3 | Largest relative error across eight rates |
|---|---:|
| Latin Egerton 747 in order | 0.91% |
| Same letters shuffled | 1.18% |

Even the ordered output gives only 10 copies of `chedy` in 507,447 units against 1,162 reference hits per 163,067. It gives no `qokeeey` at all against 27 reference hits. The eight targeted frequencies are easy to imitate with enough freedom. The output outside those targets is poor.

## I489. Where the extra capacity comes from

The following checks use the Latin Egerton 747 herbal and **mask 2**. They are exploratory. It doubles an e on a transfer only if the same move already copies an outer head. Of its 50 affected moves, one takes relative state 112 to 135. The state number is twice the ring 4 minus ring 3 gap modulo 68, plus one if ring 4 moved last. In state 112 the gap is 56 and ring 3 moved last. Advancing 67 selects outer position 54 (67 − 13) with head `qok` and inner position 11 (67 − 56) with `e`. The output is `qokee`. The next input position is one place back modulo 17.

In the mask 2 witness for the four minimum rates, 2,355 of 2,413 expansions occur on this move. I then optimized each version again from scratch for the earlier combined rate of 602 `qokeey` or `qokeedy` hits per 163,067 units. All choices of starting angle, copies and rings remain free. Each row gives the optimum signed surplus on this specific book, with no ban on v or x.

| Double e on | Hits | Output units | Surplus |
|---|---:|---:|---:|
| No move | 1,553 | 495,292 | −44,922,733 |
| All 50 transfers | 5,778 | 531,866 | 622,017,794 |
| Only 112 → 135 | 5,597 | 530,122 | 593,552,555 |
| Other 49 transfers | 1,814 | 498,532 | −4,312,726 |

This isolates one sufficient change under these conditions. It does not show that a scribe used it.

### A return in the middle of f108v.40

From state 135 there are 15 ways to finish `dy` at a move boundary, exactly one of which returns to 112. Since q can only start a move, that boundary is necessary before another q. The cycle is

| Output | Advance | Relative states |
|---|---:|---|
| `qokee` | 67 | 112 → 135 |
| `d` | 41 | 135 → 54 |
| `y` | 39 | 54 → 112 |

The 147 spokes shift **both absolute pointers by 11**. Consecutive direct starts need the intervening letter differences 7, 5, 16 modulo 17. Across the 25 folded books there are 312 occurrences in 24 books, but zero occurrences of that three-step pattern twice in succession. This leaves the first input unconstrained. A lone y cannot make the return.

In local ZL3b-n.txt the line reads

```
daiin.sheeal.qokeedy.qokeedy.qokeedy.qotey.qokeey.qokeey.otedy,qotaiin
```

Considering the triple alone permits every combination of direct and indirect starts. Including the whole line leaves only `00000`, `00100`, `01000` and `01100` over the five `qokee` sites, in order. A one denotes the direct move. The preceding `eal`, `otey` and `keey` respectively block the first, fourth and fifth uses. Only the second and third can use it, and neither must. This calculation assumes no reset across those gaps.

## I490. Does access to the direct move predict a double e?

I fixed the following comparison before measuring the association, after identifying mask 2 and its direct move. In each locus consider unmarked `qokey`, `qokeey`, `qokedy` and `qokeedy` substrings. Take the six preceding lowercase transcription characters, ignoring dots and commas and breaking at marked groups. Require both the short and long spelling to remain possible after this history. A site is open when the history can end in state 112. Independent forward and backward searches agree. Predict more doubles at open sites, using the upper tail at 0.05.

Of 975 sites, 159 have too little history and 73 fail the joint spelling check. Of the 743 eligible sites on 90 pages, 512 in 47 page and ending combinations on 34 pages allow variation after fixing the margins. Conditional on the counts of open and double sites in each combination, convolve the hypergeometric distributions. In those informative cells 234 of 382 open sites have a double against 226.12 expected. The one-sided probability is **0.04612**. Under a hypothetical common odds ratio of two the expected open share rises from 59.19% to 62.67% and this test rejects 91.30% of the time. This is a sensitivity calculation. The wheel supplies no odds ratio.

| Additional check | One-sided probability |
|---|---:|
| First target per locus only | 0.0528 |
| No `qok` in the history | 0.0424 |
| Ending y | 0.4971 |
| Ending dy | 0.0182 |
| Also match the preceding character | 0.1738 |
| Also match the preceding two characters | 0.1400 |

For history lengths 3, 4, 5, 6, 7 and 8 the values are 0.0153, 0.0741, 0.0761, 0.0461, 0.1042 and 0.2244. Eight of 136 states, including 112, give at least as large a standardized excess on the same eligible sites. The states are correlated, so this is a descriptive ranking. The main test crosses the specified threshold only narrowly. Histories can contain other targets, and exchangeability within a page and ending may fail. Matching the preceding character weakens the result. The data do not establish that the wheel caused it.

**Limits** These tests use one reader and an existing corpus already used to develop it. Neither transcribed e counts nor written gaps have been verified against the images here. Reproducing rates, even with an explicit input and a saved path, does not identify a key or a translation.

**Files** [Local spellings](length_run.txt), [rare contexts](windows_run.txt), [path search](route_run.txt), [matched controls](match_run.txt), [eight rates](control_run.txt), [absolute replays](audit_run.txt), [ablation](ablate_run.txt), [f108v.40](line_run.txt), [main association](prior_e_run.txt) and [sensitivity](sensitivity_run.txt). The [saved paths](records_run.txt) have one header per route with its name, score (zero for window control), unit count, starting state and first difference. Each subsequent digit chooses twice the copy number plus the ring bit. The routes are the weighted mask 3 witness, the eight-rate mask 3 control and the weighted mask 2 witness.

From `data/` in the project environment, use the commands below to repeat the searches and compare the logs. To check just the three saved paths, set D, Z and PYTHONPATH as below and run `python3 "$D/audit.py" "$D/records_run.txt"`.

```bash
D="$PWD/results/2026-12-14_length"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -Wall -Wextra -O3 "$D/route.cpp" -o "$W/route"
for code in length windows line prior_e sensitivity; do
    python3 "$D/$code.py" > "$W/${code}_run.txt"
done
herb=latin_herbarium_egerton747
run_astra_length_route(){
    python3 "$D/route.py" "$W/route" "$1" "$herb" "$2" "$W/$3.path"
}
{
    run_astra_length_route 3 1,1,1,1 first
    run_astra_length_route 3 1,1,3,1 high
    run_astra_length_route 3 0,1,2,1 zero
    run_astra_length_route 2 1,1,3,1 narrow2
    run_astra_length_route 8 1,1,3,1 narrow8
} > "$W/route_run.txt"
{
    for mode in plain shuffle; do
        python3 "$D/control.py" "$W/route" 3 "$mode" 128 "$W/$mode.path"
    done
    for mask in 0 1 2 4 5 6 7 8 16; do
        python3 "$D/control.py" "$W/route" "$mask" plain 128 "$W/control$mask.path"
    done
} > "$W/control_run.txt"
python3 "$D/records.py" "$W" > "$W/records_run.txt"
python3 "$D/audit.py" "$W/records_run.txt" > "$W/audit_run.txt"
python3 "$D/ablate.py" "$W/route" "$W/records_run.txt" > "$W/ablate_run.txt"
{
    python3 "$D/match.py" "$W/route" 0 1 2 3 4 5
    python3 "$D/match.py" "$W/route" 6 7 8 16 shuffle second
} > "$W/match_run.txt"
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
```
