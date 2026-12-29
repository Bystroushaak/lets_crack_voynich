# Choosing a copy and a ring while preserving a Latin input

```toml
name = "clear"
date = 2026-12-14
family = "astra"
what = "Fit a deterministic priority for each of the four physical copies and two ring choices while consuming fixed Latin plaintext"
question = "Can the drawn wheel and ordered Latin predict manuscript transitions better than redealt wheels and shuffled Latin?"
measure = "Conditional log loss in bits per adjacent pair in the opposite folio parity, with a different Latin book at test time."
null = "Refit with shuffled letters and on 39 equal-length within-ring redeals."
control = "Generate targets with a concealed policy and verify selected paths using independent absolute pointers. Refit after masking disputed signs."
script = "data/results/2026-12-14_clear/plain.py"
scripts = ["data/results/2026-12-14_clear/plain.py", "data/results/2026-12-14_clear/search.cpp", "data/results/2026-12-14_clear/replay.py"]
commit = "1b6cf8da"
verdict = "no"
result = "With ordered Latin, 31 and 9 of 39 redeals match or improve on the drawn wheel on even and odd test folios. The known-policy control passes both directions."
facts = ["I484"]
files = ["fit0_run.txt", "fit1_run.txt", "literal0_run.txt", "literal1_run.txt", "replay_run.txt", "core_fit0_run.txt", "core_fit1_run.txt", "core_literal0_run.txt", "core_literal1_run.txt", "core_replay_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** The reader can learn copy and ring preferences without changing a single input letter. With the fixed project alphabet and UNIT cuts, it fails the planned comparison on the manuscript. A second fit excluding disputed signs improves the rank on both halves. Its positive control also becomes less reliable.

## A continuous external input

The [earlier transition comparison](../2026-12-14_classes/README.md) counted legal paths equally. Here each letter in a supplied Latin text forces one of 17 residues. All letters are consumed in order, even when an output has several signs. A single policy controls an entire stream. Nothing resets at word boundaries.

Use the project's Latin17 folding and the fixed order `abcdefghilmnorstu`. Both inner pointers start at 0, ring 4 last, with the I477 outer offsets 13 and 32. Let x be the next letter's index minus the last spoke modulo 17. Index the policy by the last ring and x. The 34 entries are digits from 0 to 7, in order of x first for ring 3 and then for ring 4. Digit j requests an advance of `x + 17 floor(j/2)` modulo 68 and ring `3 + (j mod 2)`. Try successive digits cyclically until the cuts give a nonempty output with no unknown code. Every state and residue must have an available action. Update the chosen inner pointer to the new spoke. Each legal action preserves the letter.

The C++ search represents positions relatively. The Python replay uses the two absolute pointers and checks the requested residue at every step. It independently checks both the fit and test losses for the drawn wheel and best scoring redeal in every condition.

## Fixed comparison

Use 4,096 letters of Macer Floridus to fit against odd folios and 4,096 of Herbarium Egerton 747 to fit against even folios. Test against the other parity, switching the input to separate 32,768-letter stretches of the held-out Bacon text. This tests transfer of aggregate statistics across books. There is no assumed translation or alignment between a Latin passage and a manuscript line.

The target is the eleven I482 classes in local ZL3b-n outside f57v on numbered folios. Preserve glyph tokenization at written gaps, count adjacency across gaps within a line and merge repeated e and i classes. The generated stream runs continuously. The test samples contain 81,018 adjacent pairs on even folios and 73,983 on odd ones. Fit row-normalized class probabilities from the output, mixing in 1% uniform mass and using a uniform row when empty. Minimize the conditional log loss of the target pairs in bits. Two random starts each try 600 single-entry changes with a temperature decreasing from 0.024 to 0.00015. Retain the best training score.

Train again from scratch with training and test plaintext independently shuffled, preserving each letter histogram. Also refit every condition on 39 wheels redealt within each ring by equal UNIT length, keeping special marks fixed. For the planted comparison use the same search against outputs from a concealed policy on ordered Latin. The decision rule chosen before fitting requires at most one redeal matching or beating the drawn wheel on **each** fold and a lower loss with ordered input than with the refitted shuffled input on both.

| Target | Test folios | Ordered | Redeals at least as good / 39 | Shuffled and refitted | Redeals at least as good / 39 |
|---|---|---:|---:|---:|---:|
| Manuscript | Even | 2.355013 | 31 | 2.328586 | 31 |
| Manuscript | Odd | 2.306950 | 9 | 2.332541 | 30 |
| Planted | Even | 2.316306 | 1 | 2.320393 | 8 |
| Planted | Odd | 2.303590 | 0 | 2.317266 | 11 |

Holding the policy fixed and shuffling only the test input gives 2.364923 and 2.347825 on the manuscript. Relearning the policy on shuffled letters is the stronger control. On even folios it reverses the apparent advantage of ordered Latin.

## Exploratory refit

After seeing the primary result, exclude every pair touching the e or i class or any benched gallows. Keep the remaining nine classes, normalize among those classes and never join across an omitted sign. The samples shrink to 56,752 and 51,553 pairs. The search budget and control wheels stay fixed. Losses across the two alphabets have different units of observation.

| Target | Test folios | Ordered | Redeals at least as good / 39 | Shuffled and refitted | Redeals at least as good / 39 |
|---|---|---:|---:|---:|---:|
| Manuscript | Even | 2.180638 | 7 | 2.204598 | 20 |
| Manuscript | Odd | 2.171961 | 1 | 2.192582 | 11 |
| Planted | Even | 2.180012 | 13 | 2.167433 | 3 |
| Planted | Odd | 2.153744 | 0 | 2.166619 | 0 |

**Limits** The test is specific to one alphabet order, offsets, reader and search budget. Other keys and policies remain open. The positive control tests one hidden rule and scores the transition distribution, with no requirement to recover its digits. The literal outputs preserve repeated strokes. The primary policies emit only double i and no benched gallows. The e histograms count literal runs separately inside the cleaned written groups of the target and in the unbroken output of each test. Removing transcription markup can join runs, so these are diagnostics. They cannot establish stroke counts on the parchment.

## Reproduction

**Files** [Input and wheel preparation](plain.py), [policy search](search.cpp), [absolute verification](replay.py), [primary log](replay_run.txt), [exploratory log](core_replay_run.txt). The fit logs contain test parity, wheel index (0 is drawn), plant flag, shuffle flag, policy digits, training loss and test loss. Literal logs contain unbroken test output on the drawn wheel for the ordered-input manuscript fits. Each replay log shows the first 30 letters and the corresponding cuts.

Use the project Python environment from `data/`. Each fold runs on one CPU. The output directory is new.

```bash
D="$PWD/results/2026-12-14_clear"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
W=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra "$D/search.cpp" -o "$W/search"
for mode in regular core; do
    flag=()
    prefix=""
    if [[ "$mode" == core ]]; then flag=(--core); prefix=core_; fi
    for fold in 0 1; do
        python3 "$D/plain.py" "$W/search" "$fold" "${flag[@]}" > "$W/${prefix}fit${fold}_run.txt"
    done
    python3 "$D/replay.py" "$W" "${flag[@]}" > "$W/${prefix}replay_run.txt"
done
```
