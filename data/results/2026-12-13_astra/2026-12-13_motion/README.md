# A moving outer ring and the t / qot pairs

```toml
name = "astra_motion"
date = 2026-12-13
family = "astra"
what = "The preceding group and a moving outer pointer"
question = "Does the selected route distinguish `t` from `qot`?"
measure = "Correct assignments on cases where the path chooses one side."
null = "Predict by the previous final sign on other pages."
control = "Exclude the original example and compare both tie preferences."
script = "data/results/2026-12-13_astra/2026-12-13_motion/predict.py"
scripts = ["data/results/2026-12-13_astra/2026-12-13_motion/predict.py"]
commit = "4c20cf3b"
verdict = "description"
result = "On 168 decisions the wheel gets 106 or 107 correct and the baseline 107."
facts = ["I452"]
files = ["predict_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  On 168 decisions the wheel gets 106 or 107 correct and the baseline 107.

**Limits**  The suffix filter is retrospective and this route was selected on the corpus.

**Files**  [predict_run.txt](predict_run.txt).

Astra, 13 December 2026, ff89720e. Follow-up to the [fixed slot experiment](../2026-12-13_counts/README.md). These are feasibility and prediction checks on one family of models. They do not establish that the pairs are synonymous.

## One path with a common input

Use the frozen lists of 68 places. State (a,b,l) gives the pointers of rings 3, 4 and 1. Spoke p encodes p modulo 17, with a free choice of the copy. Count the shorter distances from a and b to p on the 68 places. Read the farther pointer and move it to p. A tie always goes to the same ring in a given trial. Also move l to p after every step. Before moving, read the outer head at index p−l, then the inner tail at p minus its pointer, or the inner head if the outer slot is empty. All indices wrap modulo 68. Empty total emissions and special codes containing @ are excluded.

| Before | Spoke | Outer index and piece | Inner ring, index and piece | After |
|---|---:|---|---|---|
| (0,11,11) | 53 | 42 empty | 4, 42 t | (0,53,53) |
| (0,22,0) | 53 | 53 qo | 4, 31 t | (0,53,53) |
| (0,53,53) | 42 | 57 o | 3, 42 l | (42,53,42) |

Both runs use exactly the same spokes, so even the copy choices agree. The two inputs are positions 2 and 8. The first step already merges the paths. Both starts are reachable. With ties to ring 3 one can start at (67,67,67) and use spokes 0 then 11 for the first, or start at (22,22,22) and use spoke 0 for the second. These are reachability examples, not claims about the preceding manuscript text.

## How to read the results

- motion.py tests attaching the outer pointer to ring 3, ring 4, the selected ring or its partner, with the two inner pointers initially aligned. None of the 90 t / qot pairs has a common input and final state in that trial.
- last.py moves the outer pointer to the most recently used spoke. search.py lets its initial setting vary with aligned inner pointers. The smallest initial outer separation for tol and qotol with equal input and end is two places for ties to 4. However, the candidate starts (0,0,48) and (0,0,46) cannot arise by running the mechanism from alignment. After every move l equals a or b.
- reach.py first finds all reachable relative states by breadth-first search. Common rotation through j places adds j to every spoke and pointer without changing the pieces. Set a to zero for the search. To compare final states, subtract each trace's final a from its input positions modulo 17, and from its final b and l modulo 68. Equal signatures allow a common absolute input and end. Initial positions can differ. The search finds 134 relative states per tie preference. Of 90 pairs, 62 (ties to 3) or 63 (ties to 4) are writable on both sides. Each policy permits 44 pairs with common input and end.
- switch.py tries a separate alternative on the frozen outer ring. Substitute k for the initial t in both targets before seeking equal input and end with the same tie preference. Twelve of 90 pass. This alias is granted without a way to signal the choice. This comparison uses aligned initial pointers, unlike reach.py.
- context.py tests only the specific route in the table. A fragment can start in any reachable relative state. On f80v.9 the text tchdy qol can lead into tol on that route even from alignment with ties to 3. On f34r.3 the fragment after the drawing begins dar chd otedy. It can lead into qotol from relative state (63,0) for ties to 3, but not from alignment. The next words tal and okedy respectively can then be emitted. Internal spaces of each preceding fragment are ignored. Both sides of the target are treated as step boundaries. No full line solution is asserted.
- predict.py excludes tol and qotol and tries to distinguish t from qot using the preceding word alone. It uses pairs with both forms attested and with the preceding word in the same readable fragment. It predicts only when exactly one of the two states in the table can follow that preceding word from any reachable start. The stricter comparison also requires that the rest of the target can be emitted from the shared state. This is a retrospective restriction to 510 of 1,285 cases. Of these, 168 receive a prediction. With ties to 3, 106 agree with the transcription. With ties to 4, 107 agree. A majority baseline by the previous word's final EVA character, trained on other pages among cases passing the same suffix filter, gets 107 on each respective subset. There is no demonstrated gain. Both tie policies and the route were examined on this corpus.

## Reproduce

From the repository root in the project Python environment. Keep the two sibling workspaces for imports. No private data cache or generated tables needed.

```sh
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_motion/test_motion.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_motion/reach.py)
(cd data && PYTHONPATH=../scripts python3 results/2026-12-13_astra/2026-12-13_motion/predict.py)
```

The other scripts use the same command form. The tests replay the table and sample preceding states in absolute coordinates to cross-check the relative search.

## Can it even emit the frequent strings?

Run factors.py, cuts.py, choice.py, order.py and test_factors.py as above. The input is the first reading of each certain word with known units, joined within a line part and split at excluded words. Spaces disappear only for the test. Counts use characters of the resulting EVA strings, so a substring may cut through a sign. There are 3,768 fragments of length at least 20.

The character automaton expands each legal step into a chain. A path can begin or end inside an emission. It can start in any reachable setting, use any sequence of spokes and choose either fixed tie policy per fragment. Even so, only **150** fragments pass (143 if both ends must be step boundaries). Every rejected substring is impossible under any mapping of a 17-letter input alphabet in this variant. Acceptance alone says nothing about which input was intended.

Across all lengths, the minimal forbidden strings include 4,008 overlapping occurrences of ii and 1,272 of okee. Both their proper prefixes and suffixes are possible. These failures have distinct causes.

* No legal piece contains ii or begins with i. Even free concatenation fails. Extending any cut through a repeated sign to finish the run makes daiin possible and retains the tol / qotol path. Using canonical units instead changes that path to toal / qotoal.
* The original inventory allows oke + e. After oke there are only six possible step boundaries in relative coordinates, none of them (66,0) or (53,0), the only settings that can start e. A cut inside an emission does not help. Switching ties freely still fails.
* With tie to 4, spoke 52 from alignment emits ql and establishes (0,52,52). From there absolute spokes 37, 52, 48, 12, 8 on rings 4, 3, 4, 4, 3 emit qo + ke + e + d + y. Only the first move violates the distance rule (15 places instead of 31). This is an existence witness with one exception. No plaintext or actual preceding context is inferred.

Counts below give original / shuffled for one deterministic permutation of words within each fragment. Free concatenation forgets all state constraints between pieces. Either disc moves the selected pointer and outer pointer as usual. The last two columns allow different sets of pieces.

| Cut | Fixed ties | Flexible ties | Either disc | Free concatenation of fixed-policy pieces |
|---|---:|---:|---:|---:|
| Signs | 150 / 151 | 151 / 151 | 587 / 572 | 974 / 974 |
| Signs, finish runs | 249 / 232 | 251 / 236 | 837 / 839 | 1276 / 1275 |
| Units | 218 / 218 | 220 / 218 | 766 / 782 | 1231 / 1230 |
| Units, finish runs | 215 / 214 | — | — | 1231 / 1230 |

All these inventories still miss cth. The experiment keeps the drawn slots, initial calibration, first readings, exclusion of empty or special emissions and assumption of no resets. Other segmentations and other machines remain open.

### Interior order

The run-completing sign variant was selected after seeing the table. With fixed tie policy per fragment, 5 of 19 new whole-fragment shuffles equal or beat 249 (mean 243.05). Holding the first and last words in place, 4 of 199 interior shuffles equal or beat 249 (mean 236.46, SD 6.10, range 222–251). The latter excess is about 13 fragments out of 3,768. This is exploratory after model and control selection. It could reflect ordinary neighbouring word preferences. The two shuffles use the transcribed gaps and neither checks a Latin source. Fragments containing an impossible word are skipped in order.py since no permutation can rescue them.

## A visible counterexample on f108v.40

In the local scan scans/f108v.jpg (2649 × 3706), inspect x 950–1580, y 2440–2550. The repeated three groups are visible between sheeal and qotey. ZL3b-n.txt gives qokeedy qokeedy qokeedy. The following test joins the groups and imposes no step boundary at either space.

Run repeat.py. Start anywhere reachable and choose **either** moving inner disc independently at **every** step. Thus decisions can depend on arbitrary history, plaintext or even the future. Among the 135 reachable relative settings, the counts of distinct possible end settings at emission boundaries after one, two and three copies are 25, 5 and 0. This count chains Reader.run with a required step boundary between copies. Independently the character automaton allows steps to straddle both spaces and partial steps at both ends. Even the interior string keedyqokeedyqokee fails, and deleting either end character restores feasibility. All four cuts agree. The same forbidden string occurs at f77r.42, f83v.18 and f103r.36 in the transcription.

This excludes any disc selection rule within the specified continuous machine from explaining that reading exactly. It depends on the pointer update, slot tables, emissions, exclusion of silent moves and transcription. It leaves open a reset, a copying convention for repeats or a different mechanical construction.

### Single exceptions

trigger.py checks the surrounding words of the 266 occurrences of qokeedy that have both neighbours inside one readable fragment. Reversing the rule at outer qo alone fits 3 left neighbours and 131 right neighbours but zero full triples. single_slot.py tries all 68 outer indices one at a time for both sign cuts. Only 15, 23 and 53 allow the target as a substring. Only 53 (qo) permits it from step boundary to step boundary. Slot 23 fits the most full triples (6 with plain signs and 5 with completed runs). With free disc choice the corresponding counts are 167 and 173. These counts include repeated occurrences.

## Changing the pointer update on f108v.40

Keep the selected inner pointer at p after reading. Put the outer pointer at p + shift modulo 68. quarter.py also checks moving the other inner pointer instead. phase.py sweeps all shifts with the selected pointer moving. With plain sign cuts and the farther pointer (ties to 3), 8 shifts permit the triple and none permit the entire line. With completed runs of signs and independent disc choice at each step, 51 shifts permit the triple and 26 the whole line. At shift 51 all 100 shuffles of the eight middle words also pass. Mere feasibility has low specificity.

### Repeating the input

same_input.py enumerates paths constrained to repeat p modulo 17, allowing a different copy of the input. both.py imposes this separately on the three qokeedy and two qokeey groups in the full line. A step must end at each edge of each repeated word. The prefix, bridge and suffix are continuous. No resets. Independent local origins for the repeated blocks preserve equality of residues within each block under translation. Search from any reachable setting, with the run-completing sign cuts and free disc choice.

Only shifts **15 and 32** pass both constraints. Each is −2 modulo 17. This was observed after the sweep. replay_phase.py verifies witnesses in absolute coordinates starting at (0,0,0) for both, even requiring the same disc choices on corresponding steps within repeats. It also checks that no pair of solutions at either shift uses identical absolute spokes for every repetition of both groups.

| Shift | Repeated word | Input residues | Discs |
|---|---|---|---|
| 15 | qokeedy | 2 14 5 16 10 7 3 | 3344444 |
| 15 | qokeey | 9 3 10 14 10 | 34344 |
| 32 | qokeedy | 15 15 6 0 11 9 16 | 4444444 |
| 32 | qokeey | 13 10 11 7 14 | 43344 |

These are examples, with no rule yet for selecting the copies or discs. The identical-input assumption is optional. This test depends on transcription boundaries.

other_pairs.py tests isolated adjacent duplicates outside f108v excluding both target spellings. Of 103 distinct types (248 occurrences), shift 15 permits 47 (116 occurrences), shift 32 permits 50 (122). Respectively 11 and 6 of 68 shifts match or exceed their type counts, including the tested shift itself. Shifts 37 and 39 both reach 55 types. This comparison allows free disc choice and any reachable start separately for each pair. The two offsets have no unique advantage there.
