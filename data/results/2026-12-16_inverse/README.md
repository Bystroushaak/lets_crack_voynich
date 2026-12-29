# One word per step covers at most 10.14% of B training tokens. Eight ring 4 cycles recovered after a correction on the same wheels (I538)

```toml
date = 2026-12-16
name = "inverse"
family = "astra"
what = "Invert the phase grammar of the I533 Latin controls with weighted matching and outer placement constraints."
question = "Which ring 4 orders and contacts survive when observations are grouped by their possible time phase?"
measure = "Forced ring 4 neighbours, maximum retained training token count and held-out retention."
null = "Training order shuffled within line roles, G9 and false word inventories."
control = "Eight Latin-driven wheels, stress intervention, independent verification of all 57 relaxed optima."
script = "data/results/2026-12-16_inverse/solve.cpp"
verdict = "partly"
result = "All eight known cycles recovered after a registration correction. The manuscript reaches at most 1150/11346 and retains 977/11436, within the shuffle range."
facts = ["I538"]
scripts = ["data/results/2026-12-16_inverse/assess.py", "data/results/2026-12-16_inverse/diagnostics.py", "data/results/2026-12-16_inverse/export.py", "data/results/2026-12-16_inverse/fresh.py", "data/results/2026-12-16_inverse/readback.py", "data/results/2026-12-16_inverse/solve.cpp", "data/results/2026-12-16_inverse/verify.py"]
commit = "64da40c4"
files = ["clean_run.txt", "diagnostics_run.txt", "fresh_contacts.tsv", "fresh_initial_run.txt", "fresh_inventory.tsv", "fresh_roles.tsv", "fresh_run.txt", "fresh_scores.tsv", "fresh_survivors.tsv", "fresh_truth.tsv", "fresh_verify_run.txt", "initial_run.txt", "narrow.tsv", "plant_contacts.tsv", "plant_inventory.tsv", "plant_roles.tsv", "plant_run.txt", "plant_scores.tsv", "plant_survivors.tsv", "readback_run.txt", "stress_check.tsv", "target_inventory.tsv", "target_roles.tsv", "target_run.txt", "target_scores.tsv", "truth.tsv", "verify_false_run.txt", "verify_plant_run.txt", "verify_target_run.txt"]
data_in_git = true
filled = "16 Dec 2026"
```

**After correcting a failed calibration, the ordered constraints recover the seven-word ring on all eight of the same wheels. On the manuscript even the relaxed model covers at most 1,150 of 11,346 training tokens (10.14%).** It retains 977/11,436 (8.54%) on held-out pages, inside the range for shuffled order. There is no consistent layout here from which to infer a forced manuscript contact.

## What order buys

The [I533 estimator](../2026-12-15_blindrings/README.md) saw a bag of words. Here we give the solver the generator's rhythm as a hypothesis. One token is one move. The four quadrants use inner ring 3 in succession, then ring 4 in succession. Repeat across line and page breaks. The eight possible initial phases are unknown. All occurrences in a phase can come from only 17 rays. A single ray always writes the same spelling in that phase. If two different spellings both require the same single ray, that setting is impossible.

For example, the artificial spelling `dey` on plant 0 in phase 6 could use the beginning of defo and the ending of either sheky or oteeody. Only **defo with sheky** survives the other constraints, as used in the generator. See the [contact table](plant_contacts.tsv) and the [55 phase and spelling cases](narrow.tsv) that go from multiple possible ring-4 pairs to one. The latter is a post hoc comparison with splitting each spelling in isolation. Contacts identify item texts, with identical copies treated alike.

The schedule, canonical cuts, inventory and ring membership are supplied. There is no inference of the schedule from unknown natural language. The solver receives no Latin letters, key, coordinates or item order. The generator uses continuous Latin17 input. The counts at token indices modulo eight are sufficient for this particular constraint. They keep the phase information and discard ordering *within* a phase. The search does not learn a general transition grammar or use unobserved bigrams as prohibitions.

## Search and correction

[Criteria](criteria.md) fixed at `1de7eef2` before fitting. [Correction](correction.md) at `ba22142f` after the [initial failed calibration](initial_run.txt). The initial implementation anchored the alphabetically first item at an integer phase and missed seven true settings. A shift of one ring 4 unit is 68/25 places, generally fractional. We retained the original generators and expanded the representation to all seven first items. The original rule forbade a second attempt on these plants. We deviated from that rule and passed the gate on the second attempt, then ran the manuscript comparison as an exploratory analysis. The calibration is therefore an implementation check on familiar examples. It does not estimate performance on fresh generators.

[The solver](solve.cpp) now enumerates 7! orders × 68 integer shifts × 8 starting phases = **2,741,760 settings per stream**. Ring 4 uses 25 equal units around the circle. Each ray takes the outer prefix through its intersected unit and the inner suffix from the intersected unit. The rings have no gaps. No extra marks, silent moves, substitutions in the text, altered boundaries or changes of setting are allowed.

1. For each ring 4 phase draw an edge between an observed spelling and each ray whose suffix leaves a valid outer prefix. Accept distinct spellings in decreasing frequency if an augmenting path can still assign each a different ray. The matchable subsets form a transversal matroid, so this gives the maximum retained occurrence count under these constraints. On ring 3 allow any legal split and retain the top 17 distinct spellings per phase. This relaxation can use incompatible outer positions or ring 3 placements. Its optimum is an upper bound on full-wheel coverage.
2. For perfect scores only, remove unsupported ray assignments by testing whether a matching can cover all required spellings with that edge fixed. Intersect the possible outer prefixes on a shared ray across the two inner rings. Keep contiguous placements of outer items on the 112-unit circle. Each item must have a placement, each unit must have an owner, and compulsory occupancy cannot conflict. Repeat until stable. Testing 17 outer shift residues is sufficient because another 17 places shifts the outer tape by exactly 28 units and all starting units are allowed.
3. These are necessary conditions. Surviving settings are an upper bound on complete solutions. In the clean controls a known full generator supplies an existence witness after solving. If all survivors require a relation, every full solution does too. No inference of necessity is made from an empty set. The solver does not reconstruct the full outer or third ring.

## Hidden wheels

Same eight [Latin controls](../2026-12-15_blindrings/plant_manifest.tsv), verified against the training input hashes in I533. No changes to the clean streams. The frozen gate required an exact ring 4 cycle, up to cyclic renaming and reflection, in at least six. All eight recover even the directed cycle. This is a smaller reconstruction target than the three rings of I533. The count of perfect registrations falls from 20 to nine across the eight controls. Each clean fit retains all 11,436 held-out tokens. Seven have one registration. Plant 6 admits two origins (`0614325` at 34 and `4325061` at 53) of the same directed cycle. Every true setting survives, including the initial time phase and outer residue. Each layout yields 24–30 distinct forced outer and ring 4 contacts.

| Plant | Perfect before propagation | Remaining | One surviving order | Forced pairs |
|---|---:|---:|---|---:|
| 0 | 1 | 1 | 1235046 | 28 |
| 1 | 1 | 1 | 4106325 | 25 |
| 2 | 2 | 1 | 6351024 | 28 |
| 3 | 2 | 1 | 4106532 | 30 |
| 4 | 1 | 1 | 1264035 | 24 |
| 5 | 2 | 1 | 4261350 | 30 |
| 6 | 10 | 2 | 0614325 | 29 |
| 7 | 1 | 1 | 5301264 | 27 |

Digits 0–6 denote aiin, ar, as, oteeody, otodal, sheky, teodar respectively. [Survivors](plant_survivors.tsv) encode possible outer residues as a bit mask. [Truth](truth.tsv) is consulted only for evaluation. The [plant scores](plant_scores.tsv) column best_order names the first relaxed maximizer, which can disappear under propagation.

## Ordered text and controls

Use the I529 clean B paragraph tokens and [G9 streams](../2026-12-15_g9control/README.md) from [JF10R](https://github.com/JF10R/voynich/tree/695b2a4eb6bd04c2026e54ae8028bcd301228eb8) under the [MIT notice](../2026-12-15_g9control/LICENSE-JF10R.txt). As in I533, exclude f57v and f66r including the I290 line. Mask odd-indexed pages while retaining their lengths in the time index. Fit on even-indexed pages. For each first maximizing relaxed layout, freeze the selected spelling set per phase and count matches on odd pages. Ties use lexical order then integer shift and starting phase. Each control row gives the median [minimum, maximum] of eight runs.

| Stream | Training bound / 11,346 | Held-out matches / 11,436 |
|---|---:|---:|
| Clean plants | 11,346 | 11,436 |
| Plant order shuffled | 2,600.5 [2,494, 2,640] | 2,100.5 [1,256, 4,778] |
| Plant with 10% of slots replaced | 10,223 [10,213, 10,230] | 11,436 [11,426, 11,436] |
| Manuscript | 1,150 | 977 |
| Manuscript order shuffled | 1,125.5 [1,116, 1,149] | 971 [943, 1,011] |
| G9 base | 1,001 [939, 1,065] | 908 [866, 975] |
| G9 extra seam | 953 [865, 1,022] | 850.5 [762, 885] |
| False word inventories | 1,241.5 [925, 1,367] | 1,151 [935, 1,275] |

Shuffles permute training words within first, interior, final and single-token line roles across the training pages. Test positions are untouched. The stress intervention replaces 1,135 training slots with the manuscript tokens at those indices. This preserves the time index and says nothing about an actual transcription error rate or missing moves. [Post hoc stress check](stress_check.tsv) finds the first maximizing order has the true directed cycle in all eight, but the exact planted registration reaches the bound in only seven. On plant 6 it scores two tokens below the maximum. All stress inputs are inconsistent under the strict model.

On B, at least 10,196 training tokens remain unexplained. Three shuffles do better on held-out pages and one ties. Six false inventories do better and one ties. A one-letter-to-one-word reader with this rigid schedule has very low capacity relative to the 3,037 observed training types. The model cannot select a layout for the manuscript. This result leaves open a variable number of moves per word and a schedule that changes with input or state.

[Target scores](target_scores.tsv), [line roles](target_roles.tsv) and [bench inventories](target_inventory.tsv) retain all tokens. The manuscript has 448 training words with a bench sign (139 cth, 258 ckh, 39 cph, 12 cfh occurrences) and 492 on test (172, 267, 40, 14). [Plant roles](plant_roles.tsv) and [plant inventories](plant_inventory.tsv) include the interventions. [Independent verification](verify.py) uses SciPy rectangular assignment, comparing the maximum, ties, first maximizer and perfect count across all settings of all 57 inputs. It checks the relaxation. The [contact check](assess.py) checks the narrower survivors against the actual planted paths.

Use Bash, the project Python environment with SciPy, and a C++17 compiler. The compilation of the restricted enumeration below is for auditing the implementation error. The expanded search supplies the reported results.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-16_inverse"
W=$(mktemp -d)
export PYTHONPATH="$PWD/results/2026-12-15_blindrings:$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g++ -std=c++17 -O3 -Wall -Wextra "$D/solve.cpp" -o "$W/solve"
python3 "$D/export.py" "$W" plant
sed 's/next_permutation(order.begin(),order.end())/next_permutation(order.begin()+1,order.end())/' "$D/solve.cpp" > "$W/initial.cpp"
g++ -std=c++17 -O3 "$W/initial.cpp" -o "$W/initial"
for n in plant{0..7}; do "$W/initial" < "$W/$n.in" | grep '^B '; done > "$W/initial_run.txt"
for n in plant{0..7}; do "$W/solve" < "$W/$n.in" > "$W/$n.full"; done
python3 "$D/assess.py" "$W" clean > "$W/clean_run.txt"
for n in dealt{0..7} stress{0..7}; do "$W/solve" < "$W/$n.in" > "$W/$n.full"; done
python3 "$D/assess.py" "$W" plant > "$W/plant_run.txt"
python3 "$D/diagnostics.py" "$W" > "$W/diagnostics_run.txt"
python3 "$D/verify.py" "$W" plant{0..7} dealt{0..7} stress{0..7} > "$W/verify_plant_run.txt"
test -f "$W/passed"
python3 "$D/export.py" "$W" target
for n in real shuf{0..7} b0_5290{1..8} b5_5290{1..8} false{0..7}; do "$W/solve" < "$W/$n.in" > "$W/$n.full"; done
python3 "$D/assess.py" "$W" target > "$W/target_run.txt"
python3 "$D/verify.py" "$W" real shuf{0..7} b0_5290{1..8} b5_5290{1..8} > "$W/verify_target_run.txt"
python3 "$D/verify.py" "$W" false{0..7} > "$W/verify_false_run.txt"
python3 "$D/readback.py" > "$W/readback_run.txt"
for f in "$D"/*.tsv "$D"/*_run.txt; do
    case "${f##*/}" in fresh_*) continue ;; esac
    cmp "$f" "$W/${f##*/}"
done
```

## Post hoc check on new layouts

Plan recorded before drawing new layouts. Run the corrected solver and evaluator at `145edf86` once on eight new clean I533 wheels. Change only the generator seeds to 534400 through 534407. Keep the same Latin stream, words, cuts, schedule, split and inventory. No further fitting on manuscript data or changes to the earlier criteria. This checks generalization to fresh layouts within this one generator. It does not test a different language, rhythm or segmentation.

Require all seven undirected ring 4 edges to be forced in at least six of eight layouts, up to rotation and reflection. Report directed uniqueness and surviving registrations separately. Check every true setting and the actual contacts as before. If any true setting or actual contact is excluded, report a failure and stop. No retries, changes of seed, solver edits or parameter adjustments. Report all eight results including misses.

**The one-shot check failed procedurally.** After freezing this plan at `f393fced` I mistakenly invoked the old, restricted executable on the new layouts. It left only one surviving registration across eight wheels. The evaluator stopped at the first missing true setting (plant 0). The [first outputs](fresh_initial_run.txt) and [input hashes](fresh_inventory.tsv) are preserved. I saw these results before running the intended executable. Treat the planned validation as invalid. The following diagnostic runs the exact frozen corrected executable once on the same inputs to measure the effect of this mistake. No new draws, changes to the solver, or independent validation claim.

I reused a scratch executable called `solve` where the corrected build was called `solve_full`. I verified both files byte for byte against fresh builds from `d921a229` and `145edf86` with matching source paths. The corrected source is unchanged since `ba22142f`. I committed the unintended run at `112cff51` before using the intended binary.

**Diagnostic result.** The [corrected search](fresh_scores.tsv) began with 12 perfect registrations and left [one per wheel](fresh_survivors.tsv), each with a unique directed cycle. All eight [true settings](fresh_truth.tsv) survived. All actual contacts were among the [allowed pairs](fresh_contacts.tsv), with 25 to 30 distinct pairs forced on each wheel. Each fit retained all 11,436 held-out tokens. [Independent assignment](fresh_verify_run.txt) agreed on all eight relaxed maxima and ties. This is a check on eight more layouts under the same known schedule. It supplies no calibrated recovery rate.

To audit the diagnostic from the repository root, build both versions in a new directory under distinct names. The seed substitution is the sole change to I533 generation. Input hashes are checked before either executable is used.

```bash
set -eo pipefail
F=$(mktemp -d)
cd data
D="$PWD/results/2026-12-16_inverse"
export PYTHONPATH="$F:$PWD/results/2026-12-15_blindrings:$PWD/../scripts" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
git show d921a229:data/results/2026-12-16_inverse/solve.cpp > "$F/restricted.cpp"
g++ -std=c++17 -O3 "$F/restricted.cpp" -o "$F/restricted"
g++ -std=c++17 -O3 "$D/solve.cpp" -o "$F/all_origins"
sed 's/533100 + rep/534400 + rep/' "$PWD/results/2026-12-15_blindrings/design.py" > "$F/design.py"
python3 "$D/fresh.py" "$F"
cmp "$D/fresh_inventory.tsv" "$F/fresh_inventory.tsv"
for n in plant{0..7}; do echo "$n"; "$F/restricted" < "$F/$n.in"; done > "$F/fresh_initial_run.txt"
for n in plant{0..7}; do "$F/all_origins" < "$F/$n.in" > "$F/$n.full"; done
python3 "$D/assess.py" "$F" fresh > "$F/fresh_run.txt"
python3 "$D/verify.py" "$F" plant{0..7} > "$F/fresh_verify_run.txt"
cp "$F/truth.tsv" "$F/fresh_truth.tsv"
for f in "$D"/fresh_*.tsv "$D"/fresh_*run.txt; do cmp "$f" "$F/${f##*/}"; done
```

## Can the owner of the key read the message?

[Post hoc audit](readback.py) of the original eight I533 controls, with [all collisions and counts](readback_run.txt). The reader is given the **entire** wheel, the Latin17 key and starting phase. This isolates loss of information in the code itself. I538 inferred only the order of ring 4. These synthetic outputs are also much longer than typical manuscript words.

On seven of eight wheels different input letters can give the same output in the same phase. Every one of the 136 phase and letter combinations occurred in the source. On plant 0 in phase 4 (counting from zero), Latin17 `t` selects ray 11 and `o` selects ray 13. They reach consecutive copies of `okal` and the same cut of `oteeody`. Both write `okalteeody` (279 and 171 occurrences respectively). The next phase is independent of the letter. Swapping the two inputs at this position leaves the entire output unchanged. Another collision on plant 1 is `sh + edaiin` versus `she + daiin`. Even a single copy of each inscription can allow two cuts that spell the same word.

**Plant 2 is uniquely readable without spaces.** For each of eight known starting phases, concatenating the outputs of all two-, three- and four-letter inputs produces 88,723 distinct spellings for 88,723 inputs. The result extends to arbitrary finite messages. At the first differing letter of two candidate readings, either the spellings differ immediately or one spelling is a prefix of the other. The only proper prefix pairs in a shared phase are `saiin` / `saiinaiin` (phase 3) and `shkeal` / `shkealal` (phase 4). After the shorter choice the remaining `aiin` or `al` is incompatible with every next output in the required phase, in both prefix directions. No two readings can finish with the same string.

As a separate check, dynamic programming counted paths from the known start through the original 151,863 EVA characters with all token boundaries removed. Without access to plaintext, its length or the ending phase the reader returned one path. All 22,782 folded Latin17 letters agree with the source. The tests use exact strings and a fixed input-independent phase schedule. A reader whose next state depends on the letter may resolve an immediate collision later. This check neither estimates how common reversible wheels are nor identifies the mechanism used in the manuscript.
