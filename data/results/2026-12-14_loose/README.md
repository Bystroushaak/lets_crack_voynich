# Which constraint rules out qoty?

```toml
name = "loose"
date = 2026-12-14
family = "astra"
what = "The four qoty pairs with a neighbour from the original ten spellings"
question = "Does the conflict survive removal of the vocabulary from the neighbouring inputs?"
measure = "Admissible physical inputs, number of extendible bases and complete eleven-spelling assignments."
null = "Release the prescribed inputs of the neighbouring blocks. Normalize the first target input to zero."
control = "Independent enumeration in absolute coordinates, with and without fixed neighbouring inputs."
script = "data/results/2026-12-14_loose/loose.py"
scripts = ["data/results/2026-12-14_loose/loose.py", "data/results/2026-12-14_join/join_abs.cpp", "data/results/2026-12-14_join/join_hold.py", "data/results/2026-12-14_join/joined.py"]
commit = "cbff7308"
verdict = "partly"
result = "Extending the original ten spellings with qoty before applying a vocabulary, 28 of 28 bases pass at (13,32) and 0 of 10 at (19,32). Releasing the neighbours restores both offset pairs."
facts = ["I475"]
files = ["loose_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In [the sixteen-spelling test](../2026-12-14_join/README.md), `qoty` had no common input given the neighbouring inputs chosen by a Latin vocabulary fit at (13,32). Return to the 38 base assignments from the earlier ten-spelling test, before consulting a vocabulary or silencing any move. Now every base at (13,32) allows a fixed input for `qoty`. The ten bases at (19,32) still fail. If all neighbouring inputs are free, both offset pairs allow the same target input across the four excerpts.

**Limits** This follow-up was chosen after seeing the conflict. It changes both the allowed inputs and the number of spellings. Only the four contexts below are required for `qoty`. The fifth context from the previous test involves `qokey`, outside the original ten. The 38 bases were selected using earlier observations. A passing assignment only establishes local feasibility under the specified reader. No planted control was used.

## Four occurrences

Use the compact UNIT reader and the [continuous span constraints of I472](../2026-12-14_join/README.md). Find three consecutive written groups beginning with q, with no further q inside the first two. Require exactly one of the first two groups to belong to the original ten. The other group must be at most eight compact characters long and occur at least twice in this sample. There are 14 such spellings at 38 sites. Keep the third q as the start of a feasible next movement. Spaces are unnecessary once the target and its neighbour have been located.

The first screen takes the union of possible inputs for the neighbour from the stored candidate lists for all bases at the same offsets. This is a relaxation. The lists may include inputs incompatible with other neighbours. Each row gives the number of distinct input strings for `qoty` across that union. There is no omission of the second input.

| Locus | Excerpt | (13,32) | (19,32) |
|---|---|---:|---:|
| f58v.32 | qoty qokar q | 1,138 | 201 |
| f79r.9 | qolchey qoty q | 160 | 60 |
| f80r.35 | qoty qokN q | 639 | 198 |
| f82r.29 | qotedy qoty q | 74 | 27 |
| Intersection | | 10 | 0 |

At (19,32) the 27 possibilities on f82r.29 are disjoint from the 201 on f58v.32 and from the 198 on f80r.35. This is the only empty intersection among the 14 new spellings under this relaxation. The [log](loose_run.txt) includes all four sets at (19,32). Context columns give locus, neighbour, target side (0 before the neighbour and 1 after), number of neighbour inputs and number of possible target inputs.

## Joint check and unrestricted comparison

For `qoty` alone, impose all four constraints simultaneously on each original base. For every candidate input restrict each neighbour's list to inputs that work with it. Recount complete assignments by the same forest calculation as I472. This yields 14,691,174 distinct eleven-spelling tables distributed over all 28 bases at (13,32), and none on the ten bases at (19,32). The other thirteen newly screened spellings are outside this joint test.

For each allowed neighbour input compare the full set of possible `qoty` inputs from forward and backward traversal to a second calculation using absolute spoke positions. All sets agree. Finally release the neighbouring inputs entirely. Rotation is now free, so subtract the first target letter from the other letters modulo 17 before intersecting. There are 202 normalized inputs common to the four sites at (13,32) and 71 at (19,32). The failure at (19,32) depends on the earlier fitted input restrictions even in the absence of a word list.

**Files** The shared programs retain their previous defaults for I474. Without an argument `join_abs` uses offset 13 on the first inner ring, and `alternatives()` in `join_hold.py` retains a two-move minimum. This study passes the offset explicitly and allows one-move inputs. A dash in the absolute reader releases the neighbour.

Use the [previous reproduction commands](../2026-12-14_join/README.md) through `joined.py`, including compilation of the updated `join_abs.cpp`. From the same `data/` directory and environment run the following command. The only required intermediate files are `unit00`, `join_abs` and `joined.json`.

```bash
python3 results/2026-12-14_loose/loose.py "$Q"
```
