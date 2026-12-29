# Changing qok to qot with the same input spokes

```toml
name = "qoty"
date = 2026-12-14
family = "astra"
what = "Relative readings of qoty and an inner ring choice that changes k into t"
question = "Can identical input spokes produce different signs while restoring both pointers and the last ring?"
measure = "Common movement plans, alternative paths and independently switchable sites on continuous fragments."
null = "Repaired input rotations, shuffled right contexts, substitutions, literal n runs and tied starting pointers."
control = "Absolute slot enumeration, independent forward traversal and replay of all sixteen output variants at two loci."
script = "data/results/2026-12-14_qoty/qoty_batch.py"
scripts = ["data/results/2026-12-14_qoty/qoty_batch.cpp", "data/results/2026-12-14_qoty/qoty_batch.py", "data/results/2026-12-14_qoty/qoty_controls.py", "data/results/2026-12-14_qoty/qoty_core.py", "data/results/2026-12-14_qoty/qoty_five.py", "data/results/2026-12-14_qoty/qoty_offsets.cpp", "data/results/2026-12-14_qoty/qoty_spans.py", "data/results/2026-12-14_qoty/qoty_swap.py", "data/results/2026-12-14_qoty/qoty_switch.py"]
commit = "a4bc97e4"
verdict = "partly"
result = "At (13,32), changing the selected ring on a repeated spoke can change the next sign between k and t with no residual state difference. Four such choices coexist on f104v.4 even with literal n runs."
facts = ["I476", "I477", "I478"]
files = ["qoty_batch_run.txt", "qoty_controls_run.txt", "qoty_five_run.txt", "qoty_offsets_run.txt", "qoty_spans_run.txt", "qoty_swap_run.txt", "qoty_switch_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** In this model, the input spokes alone can leave a choice of `k` or `t` after `qo`. The choice is made one move earlier, while writing `o`. Both inner pointers and the last ring agree again immediately after the changed sign. On f104v.4 four such choices coexist on one exact path. The [replay log](qoty_batch_run.txt) gives the full sequence of spokes and all sixteen alternative outputs.

**Limits** This is a property of a proposed reader. We selected the offsets, patterns and examples after looking at the data. Free choice of the inner ring is essential. A deterministic rule for choosing that ring could remove the ambiguity. The experiment cannot tell whether a scribe used this choice or encoded another message. It supplies no Latin reading.

## I477 · The switch in four moves

Use the [two-ring reader](../2026-12-14_echo/README.md) with UNIT cuts, no run completion and offsets 13 and 32. Positions start at zero and wrap at 68. Let the ring 3 pointer start at 28, the ring 4 pointer at 0 and the previous ring be 4. For a chosen spoke p, subtract the previous spoke and the offset of the previous ring to get the outer slot. Subtract the old pointer of the chosen ring from p to get its inner slot. Read the outer head followed by the inner tail. If the outer head is empty use the inner head instead. Move only the chosen pointer to p.

| Move | Spoke | Ring | Outer slot | Inner slot | Output | Pointers after move |
|---|---:|---:|---:|---:|---|---|
| 1 | 16 | 4 | 52 | 16 | q | 28, 16 |
| 2a | 16 | 4 | 36 | 0 | o | 28, 16 |
| 3a | 62 | 3 | 14 | 34 | k | 62, 16 |
| 2b | 16 | 3 | 36 | 56 | o | 16, 16 |
| 3b | 62 | 3 | 33 | 46 | t | 62, 16 |
| 4 | 33 | 3 | 26 | 39 | y | 33, 16 |

Read 1, 2a, 3a, 4 for `qoky` or 1, 2b, 3b, 4 for `qoty`. Step 2 repeats the exact spoke. The third move reads the head of ring 3 in each case because the outer contribution is empty. The letters would be indexed by the same four residues (16,16,11,16) modulo 17. After step 3 even the physical positions agree, so any continuation of one path works on the other.

The [relative enumeration](qoty_switch_run.txt) uses state 2g + r, with g the ring 4 pointer minus the ring 3 pointer modulo 68 and r equal to 0 after ring 3 or 1 after ring 4. The example runs from 81 to 113 after q, branches to 113 or 0 after o and rejoins at 44 after k or t. Among 2,153 two-step alternatives producing the same first emission and different second emissions at fixed displacements and with identical final state, just one gives the pair k and t. The search requires two nonempty moves, a different intermediate state and no unknown slot codes.

An [independent enumeration](qoty_offsets_run.txt) puts the o spoke at zero. The final ring must agree on both paths. Its partner must already point at the o spoke, since that partner moves on only one branch. Try all positions of the other pointer, both previous rings and every next spoke. Of 4,624 ordered offset pairs, 234 allow this kind of `ok` / `ot` switch. Of those, 137 allow a preceding single q move and 81 also allow zero displacement on o. Of the 68 common offsets, ten have a switch and five allow the preceding q. At (19,32) the switch is possible after q with a nonzero o movement.

## I478 · How many choices can coexist?

Erase spaces inside reliable transcription fragments. Stop at uncertainty and changes of part. In the compact run replace `ain`, `aiin` and `aiiin` with `N` in text and emissions. In the literal run preserve these differences. A fragment may be shorter than its line.

There are 4,194 sites in 2,382 fragments, comprising 3,092 `qok` and 1,102 `qot`. Allow a fresh start per fragment. In the [local test](qoty_swap_run.txt), split at q and compare both versions of the remainder using the states reachable from the prefix. Permit the first and last emissions of the fragment to be cropped. A second calculation reads each variant forward from the beginning. All 8,388 checks agree.

| Context each side | Both possible | Only one possible | This exact switch possible |
|---|---:|---:|---:|
| Up to 3 compact characters | 3,941 | 0 | 3,529 |
| Up to 8 | 3,412 | 1 | 2,567 |
| Whole fragment | 2,205 | 1 | 1,625 |

The single disagreement on f53v.7 runs against the transcription. Both readings have `qotea dchy`. Even `qoteadch` works, but `qoteadchy` fails where `qokeadchy` passes. We retain the recorded spelling. The short synthetic suffix `ef` also distinguishes the two in the reader. As a caution, replacing the third character by `s` preserves basic feasibility at every site. Merely admitting both strings is a weak test. The fixed-spoke switch requires a particular state on each side.

For the [continuous test](qoty_batch_run.txt), add one transition worth one point from state 81 to 44 for each exact `qok` or `qot`. Ordinary transitions are worth zero. Maximize the sum on a single path for each fragment. Selected transitions consume disjoint triples. A path with m selected triples has at least 2 to the power m different outputs with the same input spokes. Each choice can be made without changing the state required at any other choice.

| Table and boundaries | Readable fragments | Sites in them | Jointly switchable sites | Fragments with at least one | Maximum in one |
|---|---:|---:|---:|---:|---:|
| Compact, cropped | 1,207 | 2,205 | 1,321 | 959 | 4 |
| Compact, exact | 1,207 | 2,205 | 1,313 | 953 | 4 |
| Compact, exact and tied | 1,173 | 2,157 | 1,036 | 781 | 3 |
| Literal, cropped | 834 | 1,479 | 866 | 636 | 4 |
| Literal, exact | 834 | 1,479 | 861 | 632 | 4 |
| Literal, exact and tied | 808 | 1,440 | 663 | 508 | 3 |

Tied means both inner pointers start together, with either last ring. At f82v.8 the compact example merges `ain` with other n runs. At f104v.4 the literal example reads the following full fragment, with spaces restored here for readability.

```text
qoteedy chedaiin chokar qotol qotched chol chey qol chedy qoeeey qokeedy
```

Zero-based moves 1, 14, 19 and 40 control its four k/t choices. The two example paths were chosen after maximizing the number of switches. Python replays every variant of the C++ paths through the relative graph and directly from the absolute slot table. The literal example always ends at pointers 19 and 22 with ring 4 last.

## I476 · What led to the switch

Start with the [five conflicting qoty excerpts](../2026-12-14_join/README.md) using the earlier 280 Latin-fitted tables to constrain neighbouring blocks. Continue to require a closing q. Pool allowed neighbour inputs separately at each site. No common input for `qoty` survives even when exactly one arbitrary input index per occurrence can be deleted after reading. Subtracting the first input index from all indices modulo 17 instead leaves one relative sequence (0,9,16). This relaxation allows the alphabet to turn separately for each occurrence. A constant rotation per q interval cannot explain the change while retaining the other assignments. Even the closed pairs of identical spellings among the sixteen force zero rotation in all 280 fitted tables.

A different description specifies the outer slot and selected inner ring at each move. Among 520 plans fitting at least one of the five sites, exactly one fits all five. It reads `q | ot | y` at outer slots 52, 28 and 26, choosing ring 4 each time. This three-move plan is distinct from the four-move example above. None of the 492 exact displacement sequences works everywhere. See [the full search](qoty_five_run.txt). Repeating the plan test with each of twelve other targets having at least two different neighbour constraints leaves at least ten plans per target.

Keep the state through all complete q intervals of [each fitting fragment](qoty_spans_run.txt). Known neighbours must come from a single fitted table per fragment. Before imposing the plan, f58v.32, f79r.9 and f80v.24 already require first indices 4, 0 and 2 respectively for the normalized input sequence. Two absolute readings cannot cover the three.

How informative is the common plan? Set aside all six occurrences on the five fitting loci. Search the remaining 84 literal occurrences of the compact substring `qoty` without using spaces. Require exact emissions for the target but permit cropping at the far ends of the context. There are 597 plans for the isolated target. Count a context as eligible if at least one plan works. Fit every occurrence separately, keeping both surrounding strings.

| Characters per side | Eligible | Passed by the selected plan | Plans passing every eligible site | Right-context shuffles with the same unique winner, out of 999 |
|---|---:|---:|---:|---:|
| 2 | 83 | 83 | 132 | 0 |
| 3 | 77 | 77 | 1 | 999 |
| 4 | 74 | 74 | 1 | 999 |
| 8 | 61 | 61 | 1 | 871 |
| 12 | 56 | 56 | 1 | 825 |
| Entire fragment | 48 | 48 | 1 | 848 |

Each shuffle permutes the right contexts over the same left contexts and recomputes eligibility. At width eight, inserting `qoty` in place of `qoky` also gives this one plan on all 130 eligible sites out of 154. The [controls](qoty_controls_run.txt) show how easily uniqueness can arise from the geometry. A separate observation in I477 is an explicit reversible change of output on the same input path.

## Reproduction

**Files** The Python drivers and two C++ programs sit beside their logs. Use the project Python environment from `data/`. First follow the [earlier reproduction commands](../2026-12-14_join/README.md) through `join_follow.py` to prepare `sixteen.json`, `unit00` and `unit01` in the scratch directory Q and retain the same environment. Only `qoty_five.py` and `qoty_spans.py` require the fitted tables. For the switch alone the two slot tables from `echo_data.py` suffice.

```bash
I="$PWD/results/2026-12-14_qoty"
export PYTHONPATH="$I:$PYTHONPATH"
for i in qoty_offsets qoty_batch; do
    g++ -std=c++17 -Wall -Wextra -O3 "$I/$i.cpp" -o "$Q/$i"
done
"$Q/qoty_offsets" < "$Q/unit00"
for i in qoty_five qoty_spans qoty_controls qoty_switch qoty_batch qoty_swap; do
    python3 "$I/$i.py" "$Q"
done
```
