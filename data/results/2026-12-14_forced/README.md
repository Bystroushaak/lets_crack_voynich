# Two mandatory heads constrain the Latin alphabet on f57v

```toml
name = "forced"
date = 2026-12-14
family = "astra"
what = "The mandatory dk and shk heads at two fixed speeds"
question = "Can any Latin17 alphabet keep both heads as rare as observed, and how much freedom would resets require?"
measure = "Forced heads per interior pair, passing keys, minimum number of starts and cost after transfer."
null = "All cyclic keys, time-averaged starts, shuffled keys and fragment-specific resets."
control = "Known directed graph, absolute copy enumeration and a direct check of every subset of starts."
script = "data/results/2026-12-14_forced/cycle_report.py"
scripts = ["data/results/2026-12-14_forced/cycle.cpp", "data/results/2026-12-14_forced/cycle_data.py", "data/results/2026-12-14_forced/cycle_report.py", "data/results/2026-12-14_forced/cycle_reset.py", "data/results/2026-12-14_forced/key_controls.py", "data/results/2026-12-14_forced/settings.py", "data/results/2026-12-14_forced/transfer.py", "data/results/2026-12-14_forced/verify_cycle.py"]
commit = "1b989e22"
verdict = "partly"
result = "At a fixed start none of 25 Latin references fits the rate at either speed. Three possible starts suffice with full knowledge of each fragment at one earlier key."
facts = ["I466", "I467"]
files = ["cycle_data_run.txt", "cycle_report_run.txt", "cycle_reset_run.txt", "key_controls_run.txt", "settings_run.txt", "transfer_run.txt", "verify_cycle_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In the [nearest-copy model](../2026-12-14_epicycle/README.md) at offset 32, the only two fixed speeds passing 53 recurrent types were 12 and 13 slots per move. Both require more `dk` and `shk` than the manuscript allows when used with any cyclic key on each of 25 Latin references at a fixed start. A choice of starts based on the entire upcoming fragment changes the answer.

**Limits** This is a necessary rate test on particular texts. An unknown text may have different pair counts and timing. A rate match supplies neither a valid path through the inner rings nor a translation. The two heads were chosen after examining the inscriptions and manuscript counts. No text-level significance test is claimed. The model excludes missing letters, unobserved blank moves, phase slips and alternative cuts. A sample with freely placed resets need not resemble a continuous book.

## I466. Two heads give one search over cyclic keys

Write the input alphabet around ring 2 and repeat it four times. Denote the residue of letter x by K(x). The allowed 17-slot window advances by a slots every movement. A previous letter x at time t has window index

~~~text
j = (K(x) − base − a t) mod 17.
~~~

The next letter y has the corresponding index k at t+1. The signed displacement is `d = a + k − j`. For both speeds the following two displacements select the stated outer heads at zero-based slot `(d − 32) mod 68`. Any additional inner output comes after the head.

| Displacement | Slot | Mandatory head | Change modulo 17 | Required previous index |
|---:|---:|---|---:|---|
| 25 | 61 | `shk` | 8 | j ≤ a − 9 |
| −1 | 35 | `dk` | 16 | j ≥ a + 1 |

The manuscript has 32 `dk` and 51 `shk` in 4,989 reliable fragments after removing spaces inside each fragment. Count every occurrence in favour of the machine even if it straddles a movement. To bound the denominator, allow every combination of outer and inner entries under the UNIT cut without run extension. Allow all substrings of these tiles, single characters and the three n-run variants of `aiin`. Find the smallest number of tiles covering each fragment by dynamic programming. This gives at least 56,639 moves. For m moves charge only the transitions into moves 2 through m−1, allowing partial moves at both ends. Summing max(0,m−2) gives at least 46,750 interior pairs. The combined rate is therefore bounded above by 83 / 46,750, or 17.7541 per 10,000 when rounded upwards. A different cut, normalization or allowance for missing tokens changes the bound.

Order the alphabet by steps of **eight** around the ring. This visits every residue exactly once. Two such steps give sixteen. Every charged event is consequently an edge to the next letter in this ordering or to the second next letter. Count the input pairs separately at each t modulo 17. For every possible source residue, tabulate the cost of each directed pair using the index conditions in the table. The total is the sum of two directed cycles' costs in one common ordering.

Anchor the commonest incident letter at the first position of the ordering and try all 17 residues for it. Rotating the key also absorbs an arbitrary common initial angle. Extend the ordering one unused letter at a time. Charge both incoming edges when available and all three wraparound edges when their endpoints become known. Every cost is nonnegative, so any prefix over the allowance excludes every completion. The solver stops after the first witness for a given origin. A zero count of passing origins exhausts all keys.

### Reference results

Use the project's folded Latin17 text and join consecutive words in each book. For the continuous test set t to zero at the beginning of each book. Every book gets a separate key search. The pooled test shares a key and start, resetting time at each book boundary. For the phase average, each occurrence has weight a−8 for the first kind of edge and 16−a for the second, with denominator 17. Each cell counts the books admitting any assignment at the observed rate for the speed in that column.

| Test | Speed 12 | Speed 13 |
|---|---:|---:|
| Average over starting phases | 0/25 | 0/25 |
| Exact positions through the book | 0/25 | 0/25 |
| Same start at each proxy fragment | 0/25 | 0/25 |

At the pooled 3,654,799 consecutive pairs the allowance is 6,488. Even doubling the rate and flooring afterwards gives 12,977 and no passing key at either speed with exact positions. The pooled phase-average search on 3,008,661 within-word pairs also fails. The raw report for the average uses integer costs and allowances multiplied by 17 before flooring.

To test a reset rule use the manuscript's minimum tile counts in corpus order as **proxy lengths**. Begin each book at its first letter, take as many complete fragments as fit in both the length vector and the book, and ignore the remainder. Restart time at zero each time. Charge transitions into the second through penultimate letters only. This is one segmentation of each reference, with a total of 1,117,063 scored pairs. It does not determine the real number of letters per manuscript line.

## I467. How many different starts are enough?

Fix the earlier trial key `adourgnmfstblcehi` from the offset-32 row of [the blind alphabet search](../2026-12-13_astra/2026-12-13_delta/fixed_report_run.txt). Give the writer freedom to examine the entire upcoming plaintext fragment and choose its least costly start from a common subset of residues. At every threshold z a fragment contributes one point if **all** available starts have cost at least z. Count the masks of starts meeting each threshold. A sum over supersets gives the exact total minimum for every one of the 131,071 nonempty subsets.

In all 25 books and both speeds the smallest subset meeting the combined rate has size three. For the Bacon reference the allowance is 83. At speed 12 the best costs with one, two, three and all starts are 982, 156, 40 and 1. One winning triple is 0, 4, 9. At speed 13 the corresponding counts are 980, 210, 68 and 7. The all-start costs of 1 and 7 are in the independent columns of `cycle_reset_run.txt`. A single observed pair forbids at most five consecutive starts, so well-separated options often avoid a costly transition. Matching this one limit can be easy for a writer with advance knowledge.

Fit the subset on alternate books in source order. Keep the subset fixed on the other books, still permitting a free choice per test fragment. Compare with a table that chooses the cheapest start for each plaintext prefix of length one through four in the training books. Give unseen prefixes the best shared training start. Short fragments are padded with an end symbol. Prefix tables have access to all 17 starts. Their per-book fits in `settings_run.txt` reuse the fitted fragments and can heavily overfit.

| Speed | Test fold | Allowance | Two starts | Three starts | First letter | First four | Three-start passes among 19 shuffled keys |
|---|---|---:|---:|---:|---:|---:|---:|
| 12 | 0 | 1,010 | 1,907 | 502 | 9,686 | 8,112 | 11 |
| 12 | 1 | 972 | 1,701 | 394 | 9,208 | 7,494 | 11 |
| 13 | 0 | 1,010 | 2,060 | 532 | 10,189 | 8,161 | 8 |
| 13 | 1 | 972 | 1,825 | 395 | 9,381 | 7,728 | 8 |

No prefix length tested meets the bound on other books. Two starts fail on all 19 shuffled keys in all four comparisons. With three starts, 3, 2, 2 and 2 shuffled keys respectively have costs as low as the earlier fitted key. With four starts, 19, 19, 18 and 19 of the 19 shuffled keys pass respectively. The number three is conditional on the reference, the chosen key and the writer's ability to choose after seeing the fragment. This experiment supplies no evidence that a specific manuscript glyph encodes a phase.

**Files** `cycle_data.py` and `cycle_reset.py` produce the phase-specific pair counts. `cycle.cpp` and `cycle_report.py` implement the all-key bound. The output gives the number of origins with a witness, one example if found and the number of visited prefixes. A cost of −1 means no witness. `settings.py`, `transfer.py` and `key_controls.py` give the subset and prefix tests. `verify_cycle.py` recovers a known directed graph up to rotation, checks sensitivity to one extra pair, enumerates absolute copies for 4,913 triples per speed and verifies every subset cost on a small random table. Each Python program has a corresponding standard-output file ending in `_run.txt`.

## Reproduction

Run from `data/` in the project Python environment. The first two commands after compilation create the intermediate tables in a fresh directory.

~~~bash
set -e
H="$PWD/results/2026-12-14_forced"
Z="$PWD/results/2026-12-13_astra"
G=$(mktemp -d)
export PYTHONPATH="$H:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -O3 -march=native -Wall -Wextra "$H/cycle.cpp" -o "$G/cycle"
python3 "$H/cycle_data.py" "$G"
python3 "$H/cycle_reset.py" "$G"
python3 "$H/cycle_report.py" "$G"
python3 "$H/verify_cycle.py" "$G"
python3 "$H/settings.py"
python3 "$H/transfer.py"
python3 "$H/key_controls.py" 12
python3 "$H/key_controls.py" 13
~~~
