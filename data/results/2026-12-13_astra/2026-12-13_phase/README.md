# A one-disc cycle on f57v and what it predicts

```toml
name = "astra_phase"
date = 2026-12-13
family = "astra"
what = "A recurring displacement sequence for `qokeedy`"
question = "Does a cycle distinguish the drawn wheel from matched deals?"
measure = "Feasibility of a cycle on a single moving inner ring."
null = "199 deals of whole items within matched length classes."
control = "Replay twice on absolute pointers and check the return."
script = "data/results/2026-12-13_astra/2026-12-13_phase/null_loops.py"
scripts = ["data/results/2026-12-13_astra/2026-12-13_phase/null_loops.py"]
commit = "4c20cf3b"
verdict = "weak"
result = "The cycle occurs on the drawing and on 157 of the 199 controls."
facts = ["I453"]
files = ["loops_run.txt", "null_loops_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  The cycle occurs on the drawing and on 157 of the 199 controls.

**Limits**  The route uses a repeated read at the same spoke.

**Files**  [loops_run.txt](loops_run.txt), [null_loops_run.txt](null_loops_run.txt).

Astra, 13 December 2026. Follow-up to [motion](../2026-12-13_motion/README.md). Workbench experiments on the local scans, measured wheel and first readings. No decipherment or independent historical evidence of a cipher is claimed.

## Simplest working example

Number the 68 places from the first o at zero. Use the fixed slot tables from the preceding experiments. State (a,b,l) stores pointers for rings 3, 4 and 1. A step chooses a spoke p and an inner ring k. Read the head of the outer slot at p−l, then the tail of the inner slot at p minus its pointer. Use the inner head when the outer slot is empty. Exclude empty total output and pieces containing @. Move the selected inner pointer to p and set l to p + s[k]. All pointer arithmetic wraps modulo 68. The putative input is p modulo 17. This leaves four physical copies to choose from.

If only ring 4 moves and its shift is 32, the next piece depends solely on the difference d between the next and previous spokes. Outer index = d−32. Inner index = d. This follows directly by substitution. Ring 3 can stay still.

Start with (0,0,32). From alignment an earlier step on ring 4 at p=0 emits v and establishes this state. The earlier v is outside the example. Two cycles are shown below.

| Output | Difference | Outer slot | Outer | Inner | First spoke | Second spoke | Both mod 17 |
|---|---:|---:|---|---|---:|---:|---:|
| q | 16 | 52 | q | empty | 16 | 50 | 16 |
| o | 0 | 36 | o | empty | 16 | 50 | 16 |
| k | 8 | 44 | k | empty | 24 | 58 | 7 |
| e | 11 | 47 | empty | e | 35 | 1 | 1 |
| e | 11 | 47 | empty | e | 46 | 12 | 12 |
| d | 66 | 34 | d | empty | 44 | 10 | 10 |
| y | 58 | 26 | y | empty | 34 | 0 | 0 |

The differences sum to 170 = 34 mod 68 = 0 mod 17. The first cycle ends at (0,34,66). The second returns exactly to (0,0,32). Both read qokeedy. The o requires reading the same spoke twice in succession. A rule requiring movement at every read would exclude this example.

The same seven differences work for SIGN and UNIT, both with and without completing a cut through identical signs. Without completion, replacing the last two differences by 56 reads dy in one step. Among all 136 single-ring and shift settings, only ring 4 with shift 32 admits a qokeedy path closing modulo 17 in each of the four cut experiments. This is a result about repeating the *same sequence of physical differences*. Paths that change the sequence between words have more freedom.

### Geometric checks and controls

The measured row begins at 309.325°. The bare v on ring 3 is at 293.975°, closest to spoke 66 at 294.5°. Ring 4's v is at 307.125°, closest to spoke 0. Index 66 and shifts 15 and 32 are all −2 modulo 17. The sign of a mechanical offset depends on what is moving. These coincidences do not determine the update rule. The outer qo slot at 53 also makes 53 + 15 and 53 + 32 multiples of 17. In the actual cycle above, q and o come from separate slots.

A uniform perturbation of the row angles by ±0.25° preserves this route. At ±0.5° it breaks. At +0.05° another shift also permits a cycle. These are sensitivity probes with no fitted measurement-error distribution.

The cycle alone is a weak test. Addition of the differences is commutative. Any permutation of these seven character pieces also closes. The output string may be fixed while the input changes.

For UNIT with run completion, 108 distinct forms occur in immediately repeated pairs in readable fragments. The best setting, ring 4 at 32, admits cycles for 21 types. The control reassigns inscriptions within each ring to sites originally occupied by the same number of signs using the repository's matched deal. Special marks stay put. Spoke ownership and the row counts used to cut each site stay fixed. All 136 settings are searched afresh in every deal.

| Event anywhere on a wheel | Drawn | Matched deals, seeds 17100 to 17298 |
|---|---|---:|
| Some setting cycles qokeedy | Yes | 157 / 199 |
| One setting cycles both qokeedy and qokedy | Yes | 123 / 199 |
| Some setting cycles at least 21 repeated types | Yes | 123 / 199 |
| Same setting cycles qokeedy and at least 21 repeated types | Yes | 84 / 199 |

This control measures selected feasibility. It does not estimate the chance that the manuscript is a particular kind of cipher.

## Additional constraints from q

The drawn inventory never emits q inside a piece. A q therefore forces a step boundary even when spaces are discarded. That does not imply a Latin word boundary. Let A = qokeedy, B = qokedy and C = qokeey. Require the same input residues for repeated appearances of each form within a window. Start in any setting reachable from alignment and normalize A by subtracting its first input residue. This preserves relative phases inside each window.

* f108v.40 contains A A A qotey C C otedy q…
* f75r.38 contains A A B B A ldy
* f77r.42 contains A qotedy A A C s aiin al

The first two windows can be tested using only strings of characters. The last step of the final repeated group may spill into the following visible text. The 4,624 pairs of independent ring offsets have the following counts. The third window enters later.

| UNIT cutting | f108 window | Also f75 with same relative A | Also permits A followed by che | Also all frequent continuations |
|---|---:|---:|---:|---:|
| Complete runs | 239 | 168 | 140 | 68 |
| Ordinary cuts | 253 | 186 | 155 | 72 |

The last column requires each of 83 continuations independently, with the same relative A. They are all prefixes of length 1–5 observed at least three times following the character string qokeedy in fragments outside the three named lines. Different contexts may start in different states. Among pairs with equal offsets, only (32,32) passes all 83. Its unique run-completing relative A is (0,0,8,2,13,11,1), exactly the normalized cycle above. Ordinary cuts also permit (0,0,8,2,13,1). This screen and the Latin checks are exploratory and use overlapping data.

### Trying the Latin hypothesis

Use the repository's latin17.fold and the model tokenizer on all 25 local period Latin files. Retain source tokens of length 1–10. There are 55,793 nonempty folded types. Folding includes v → u, p → f and x → s. Dictionary entries can include abbreviations and transcription noise. The test assumes one folded word per selected group and a single injective relabelling of the used residues. These assumptions are stronger than the q-boundary observation.

The seven-residue A has equality pattern AABCDEF. The folded matches are uulnera, uulgari, uulgare, uulcano, uulneri, uulcani and uulfina. A match with a familiar Latin word is easy to overinterpret.

For the next check, require exact word edges. Use f75r.38 to constrain B and ldy, f108v.40 for C and qotey, and f77r.42 for C and qotedy. Also require the B pattern to permit three copies in isolation. Keep A, B and C tied across windows and allow every bijective assignment to folded letters. Additional context in the three windows constrains the motion but its Latin reading is left open.

With run completion there are 22 partial assignments for A, B and C. None lets qotey also be a dictionary word under the same assignment. Without run completion the six-word test is extremely permissive. See bridges.py for the count of distinct folded tuples. Grammaticality is never tested here. In particular there is no basis to translate qokeedy as a particular one of the seven words.

With ordinary UNIT cuts the seven-residue option produces 1,277 distinct six-word tuples. The six-residue option produces 15,843. The output order is A, B, C, ldy, qotey, qotedy. Each result is conditional on the particular input for A. The six-word test is stricter than the early continuation screen. It does not impose a deterministic method for choosing a spoke copy or inner ring.

## Other branches and negative results

### Order versus feasibility

For the single shared shift, completed SIGN runs and either disc freely selectable, both 15 and 32 passed the two repeated blocks on f108v.40 in the preceding experiment. blocks.py keeps the repeated groups together and the outer words fixed. All six orders of the three middle blocks pass for both shifts. With all five blocks movable, 96 and 72 of 120 orders pass respectively.

phase_order.py tests whole emissions on 3,715 fragments at least 20 characters long outside f108v. Each starts in an arbitrary reachable state. The original, mean of 19 whole-word shuffles within each fragment, and mean of 19 shuffles holding both edge words fixed are as follows.

| Shift | Original | Whole | Interior |
|---|---:|---:|---:|
| 0 | 820 | 813.89 | 816.05 |
| 15 | 1129 | 1106.89 | 1107.89 |
| 32 | 919 | 929.26 | 929.47 |
| 28 | 917 | 876.42 | 868.84 |

Shift 28 was selected after inspecting all 68 shifts. These comparisons use SIGN cuts. The q-window experiment above uses UNIT cuts.

### What changes when all triples must repeat their input

There are ten adjacent triples with eight distinct spellings in the filtered first readings. With SIGN and completed runs, no pair of fixed offsets can emit ytaiin three times with one input. With UNIT and completed runs, at most seven of the eight distinct triples pass. A sensitivity check omitting dy and or because their ZL3b-n gaps include commas leaves six. Only (43,52) and (46,52) admit all six with either UNIT cut policy. These pairs also permit qokeey twice. This is post-selection. It assumes the same plaintext on adjacent repeats and requires step boundaries there.

The following analysis concerns that narrower branch. With (46,52) the two q windows have no common A. With (43,52) they force relative A = (0,15,8,9,6,7). Every exact realization finishes at relative state (19,43). The only following step beginning with c is ch to (56,43). There is no next step beginning with e. Even allowing the final emission of A to extend into the next letters fails. The corpus contains 27 instances of qokeedy followed by che across 19 page labels. Examples checked on the scans include f57r.7, f77r.23 and f82r.16. Thus this shared input cannot cover all uses. In the 259 other interior occurrences with two readable neighbours, 216 accept some input for A and 190 accept this one. Fifteen other relative inputs cover all 216 when the triple constraint is removed.

disc_map.py and constraints.py test assigning one disc permanently to each of the 17 input residues. The operating model still permits any physical copy. With (46,52), even qokedy three times fails. With (43,52), f108v.40 from alignment fails. Allowing different initial states and adding the six isolated triples plus selected context at f79v.19, f86v3.3 and f104v.27 leaves 12 classes under rotation of the assignment table. from_zero.py checks all 204 orientations for reachability under their own disc rules from alignment, leaving 13 oriented tables. None passes qokchy twice on f18v.2. The smaller contradiction in conflict.py needs only chol three times, qokchy twice, shor sheol sheol sheol qokchedy and f108v.40. These tests are upper bounds for the stated rules. They allow separate starts for different observations.

### Why exact replay is insufficient

For (43,52) and completed UNIT cuts, collision.py replays all of f108v.40 and a hypothetical variant from (0,0,0). The second qokeey in the pair becomes qokeedy by changing only step 38 of 45 from spoke 50 to 67. The residues and moving discs are identical and the final state is (2,24,8) for both. The following o restores the same state. The variant is constructed and is not another transcription.

For the actual transcription from alignment, keep identical inputs within both repeated groups and require step boundaries around those groups. decode.py and unknown_end.py give 129,368 paths, 74,976 residue sequences and 3,903 end states. At 45 steps there are 7,648 distinct sequences. Fixing the end to (2,24,8) leaves 11 sequences over all lengths and one at length 45. That end and length came from the example itself. The next line's opening dshedytedy permits all 74,976 sequences. The word-aligned subset still contains 74,976 distinct tuples.

A separate Latin overfitting check on this branch retains folded types occurring at least three times. For f108v.40, full_latin.py finds 8,443 combinations of path input and partial assignment, 8,063 distinct folded readings and 7,692 partial tables. A table assigns only residues used so far. Of them 140 can extend to some word-aligned reading of f86v3.3, where the first reading of the ambiguous token is ytas. Three of the 16 nonzero rotations match more tables than the unrotated case. Both lines were used in exploring the mechanism. This comparison does not establish a Latin plaintext.

## Reproduction

Run in the project Python environment from data/. The scripts need the adjacent motion, counts and qo folders. The scratch directory can be anywhere writable. No compiled binaries are stored here.

```sh
P=results/2026-12-13_astra/2026-12-13_phase
export PYTHONPATH=results/2026-12-13_astra/2026-12-13_motion:../scripts
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
D=$(mktemp -d)
for name in two read qwindows; do
    g++ -O3 -Wall -Wextra -std=c++17 "$P/$name.cpp" -o "$D/$name"
done
TWO_BINARY="$D/two" python3 "$P/test_phase.py"
python3 "$P/geometry.py"
python3 "$P/loops.py"
python3 "$P/null_loops.py" 199 > "$D/null"
awk 'NR>1 { q+=$2; r+=($3>=21); s+=($6>=21); t+=$7 } END {print q,r,s,t}' "$D/null"
python3 "$P/windows.py" "$D/qwindows"
python3 "$P/follow.py" "$D/qwindows" > "$D/follow"
python3 "$P/follow_summary.py" "$D/follow"
awk '$2==$3 && $5==83 {print $1,$2,$3,$4}' "$D/follow"
python3 "$P/qchain.py"
python3 "$P/q_latin.py"
python3 "$P/bridges.py"
```

For the other branches, keep the same variables.

```sh
python3 "$P/blocks.py"
python3 "$P/phase_order.py" "$D/read" > "$D/corpus"
python3 "$P/summarize.py" "$D/corpus"
python3 "$P/triples.py" > "$D/triples"
python3 "$P/triple_summary.py" "$D/triples"
python3 "$P/two.py" "$D/two" "$D/triples" > "$D/two.txt"
python3 "$P/two_summary.py" "$D/two.txt"
python3 "$P/cut_check.py" "$D/two"
for name in split all_q overhang disc_map constraints from_zero conflict collision decode unknown_end; do
    python3 "$P/$name.py"
done
python3 "$P/full_latin.py" 3 "$D/keys"
python3 "$P/cross_read.py" "$D/keys"
```

Inspection used the local f57v scan and measured overlays, line boxes for individual text lines, the north block of the f86v foldout, and a broader visual search for f75r.38 where the automatic line count failed. ZL3b-n.txt and the canonical first readings are distinct layers. A visual check of a repeated group does not certify every individual sign.
