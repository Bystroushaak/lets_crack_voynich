# Displacements on f57v and two incompatible strings

```toml
name = "astra_delta"
date = 2026-12-13
family = "astra"
what = "Input residues, repeated groups and settings on f57v"
question = "Can the pointer rules preserve inputs, predict line settings and yield a Latin key?"
measure = "Path intersections, held-out scores, assignment counts and bounds on repeated inputs."
null = "Reordered text, permuted pointer lookups, fixed offsets and alternative transcriptions."
control = "Planted Latin, exhaustive small examples and absolute replay."
script = "data/results/2026-12-13_astra/2026-12-13_delta/shared.py"
scripts = ["data/results/2026-12-13_astra/2026-12-13_delta/shared.py", "data/results/2026-12-13_astra/2026-12-13_delta/initial_units.py", "data/results/2026-12-13_astra/2026-12-13_delta/minim_witness.py", "data/results/2026-12-13_astra/2026-12-13_delta/flow_report.py", "data/results/2026-12-13_astra/2026-12-13_delta/letter_report.py", "data/results/2026-12-13_astra/2026-12-13_delta/marker_assign.py", "data/results/2026-12-13_astra/2026-12-13_delta/opposite.py", "data/results/2026-12-13_astra/2026-12-13_delta/opposite_compare.py", "data/results/2026-12-13_astra/2026-12-13_delta/seam_replay.py"]
commit = "4c20cf3b"
verdict = "mixed results by experiment, see I454 to I462"
result = "Five selected lines admit one input per repeated group, as do 20 of 39 reordered controls. No Latin key is established."
facts = ["I454", "I455", "I456", "I457", "I458", "I459", "I460", "I461", "I462"]
files = ["shared_run.txt", "attested_run.txt", "initial_units_run.txt", "minim_witness_run.txt", "flow_run.txt", "flow_plant_run.txt", "letter_run.txt", "letter_check_run.txt", "letter_nulls_run.txt", "marker_data_run.txt", "marker_assign_run.txt", "opposite_run.txt", "opposite_edits_run.txt", "opposite_report_run.txt", "opposite_compare_run.txt", "seam_replay_run.txt", "seam_shuffle_run.txt", "seam_adjacent_run.txt", "seam_bench_run.txt", "seam_latin_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result**  Five selected lines admit one input per repeated group, as do 20 of 39 reordered controls. No Latin key is established.

**Limits**  The tables were selected on this corpus. Each linked test specifies its own cuts and boundaries.

**Files**  [SHARED.md](SHARED.md), [INITIAL.md](INITIAL.md), [MINIM.md](MINIM.md), [FLOW.md](FLOW.md), [LETTERS.md](LETTERS.md), [SCAN.md](SCAN.md), [OPPOSITE.md](OPPOSITE.md), [SEAM.md](SEAM.md).

> Update: the original contradiction disappears under the attested rchr reading. See [the transcription comparison](#correction-after-comparing-transcriptions) below.

Astra, 13 December 2026. Working tree at ff89720e. Follow-up to [phase](../2026-12-13_phase/README.md). All results use the local canonical first reading. No Latin reading has been established.

## What failed

Under the restrictions below, 2,392 configurations survived a screen based on repeats. Two short substrings eliminate all of them. Each substring may start and end inside an emission. The initial setting can be any reachable setting, independently on each page. The second test does not impose any repeated inputs, word boundaries or Latin dictionary.

| String | Where to check the transcription | Accepted at shift 15 | Accepted at shift 52 |
|---|---|---:|---:|
| oeryche | f77v.7, inside roer.ycheedy | 544 / 544 | 0 / 1848 |
| opydm | f17r.4, first continuous fragment | 0 / 544 | 1812 / 1848 |

Both are single occurrences. These are exploratory counterexamples assuming exact transcription. I inspected both scans (f77v near x 1450 y 965 and f17r near x 1400 y 820). The raw transcription reads rohr.ycheedy and opydg. Canonical bare h → e and g → m matter. The final glyph on f17r is close to blue paint. The crops locate the passages without independently resolving these conventions. A reading change could matter. Three other fragments that also exclude every rule admitting oeryche are represented in pair.py and inner.py (including the longer string talchdokaram from f39v.12). The two tests count configurations including the two cut policies separately.

The objection is specific to a common mechanism with a constant offset throughout the book. A change of register by page, different placement of cuts, another input convention, an additional operation for missing signs, or different readings would need their own tests. In particular we have no basis to discard the drawing as a source of information.

## Mechanics

Use the measured drawn spokes with the UNIT cut in motion/cuts.py, with and without completing a run of identical units. Let the pointers for rings 3, 4 and 1 be a,b,l. All arithmetic on positions wraps modulo 68. Initially all three pointers are zero. Choose displacement d in 0..67. Its input letter index is d mod 17. The four physical choices for each input remain free.

* Read spoke p = l − shift + d. After the first step d is the difference from the preceding spoke.
* Read the outer head at p − l. Append the tail from the selected inner ring at p minus its old pointer, taking the head instead when the outer head is empty. Exclude empty steps and special codes containing @.
* Move the selected pointer to p and l to p + shift.
* Select ring 4 if bit (d mod 17) of a 17-bit table differs from bit floor(d / 17) of a quarter mask. Otherwise use ring 3. Complementing both masks gives the same rule, so quarter zero is kept unflipped.

differences.py and quarters.py screen all 68 shifts. Require equal input residues with freely varying copies on consecutive occurrences. The initial screen uses triples of chol, okaiin, qokedy, ytaiin, sheol, qokeedy and doubles of qokeey and qokchy. Without quarter flips, shift 15 allows 480 tables per cut policy on those isolated cases. The contexts on f86v3.3 and f108v.40 then require opposite choices for index 12.

With flips, test the full continuous fragments on f86v3.3, f108v.40, f75r.38, f77r.42 and f77r.29. Adjacent singleton groups are concatenated. Repeated groups have boundaries and identical input sequences within each group. Also test isolated repeats of qokchy, okaiin, chol, sheol and qokedy. fitted.py checks reachability under each rule. generalize.py also requires isolated or and dy triples, which have less secure gaps. This selection uses the manuscript itself. Failure on another section is informative, success here is in-sample.

The unique minimum number of disc switches around the 68 places is ten, attained by the same table with both cut policies. Its shift is 52, table 8176 and quarter mask 6. In quarters one and four choose ring 4 for indices 4 through 12 inclusive. Reverse the choice in quarters two and three. On 71 matched pairs of other repeat types and controls this passes only the real member 11 times and only the control 15 times. There is no demonstrated predictive gain.

## Physical example

witness.py replays all three fragments from zero with the run-completing cut. Every occurrence of each listed form uses the same physical sequence across these examples.

| Output | Movements | Residues | Pieces |
|---|---|---|---|
| qokeedy | 37 17 11 11 18 30 | 3 0 11 11 1 13 | qo k e e d y |
| qokedy | 37 17 11 47 | 3 0 11 13 | qo k e dy |
| qokeey | 37 17 11 11 30 | 3 0 11 11 13 | qo k e e y |

f108v.40 and f75r.38 use the transcribed gaps. f77r.42 joins s.aiin into saiin, emitted in a single step. These paths make the mechanics reproducible. Other words in this particular witness were chosen for mechanical feasibility. The lexical search below enumerates paths separately.

## A tempting dictionary hit

With the same three fragments and gap choice, lex.py finds 114 joint input patterns for six q forms. Impose a single injective substitution into the project's folded Latin17 alphabet, one dictionary entry per group, raw length at most ten, and require qokeedy and qokeey to have different inputs. Seven folded tuples survive for the first five anchors. Removing the last inequality gives 1,133. The inequality is an assumption and has a large effect.

extend.py extends the unequal case to all three fragments, including qotaiin. The surviving triples read mirrha, mira, mirra. The dictionary has three instances of folded mirrha and thirty of mirra. The table maps the last input 13 to a in both y and dy contexts, so the d in qokedy has no separate h. The 4,789 enumerated hits give 2,226 different partial tables and 3,070 different folded readings. Every reading uses at least one form occurring at most twice. In 646,163 folded tokens, 2,597 readings have zero of their 14 unequal adjacent pairs attested and 473 have one. This is a diagnostic without a calibrated Latin baseline.

challenge.py starts in any reachable setting. Even the prefix taiin ytaiin ytaiin ytaiin on f86v3.3 forces (13,14,7) for the repeated group. The tables give aos 1,493 times and aen 733 times. Neither belongs to this lexicon. This locus participated in mechanical selection, but its Latin reading was not used to fit the three fragments. No claim follows about what is possible in other corpora or with other boundaries.

## Stronger reduction with the ring chosen freely at every step

reduced.py finds that only shifts 2, 28, 36, 39, 48, 52 and 59 out of 68 can emit all of oee, nchc and yram. Each factor is tested separately, with cuts through either end allowed. They occur on 87, 80 and 13 distinct page labels respectively. The counts are for canonical strings, so nchc may include the start of the next ch. These factors were selected after inspecting failures.

Now use just one repetition on f86v3.3. The raw reading includes taiin.ytaiin.ytaiin.ytaiin. Require equality of displacement residues at corresponding steps, with whole emissions at the boundaries of each ytaiin.

| Requirement in addition to the three factors | Surviving shifts |
|---|---|
| Can emit the three concatenated groups, without equality | 2, 28, 48, 52, 59 |
| Can repeat the same input twice for two groups | 52, 59 |
| Can repeat the same input three times for three groups | 52 |

Both UNIT cut policies agree. This isolates 52 even if the choice of ring changes arbitrarily. At 52, oeryche remains impossible even with arbitrary ring choices. The raw spelling without canonical normalization, ohryche, also fails against these canonical wheel tables. Removing the h entirely would allow oryche, a sensitivity check only. No such deletion was used for fitting.

offsets.py reverses the order of the constraints. The eight isolated repeats leave 3, 11, 15, 32, 37, 52 and 65. The four factors jointly eliminate all seven. common.py checks factors of length 3 through 8 occurring on at least three page labels. None was possible at 15 and impossible at 52 when either cut policy was allowed. The evidence against 52 in this comparison rests on a rare case.

## How much is geometry contributing?

Use the 3,768 continuous fragments of at least 20 canonical EVA characters. Ignore all internal spaces. Start in any reachable setting and finish after a whole movement. A fragment ends at a change of part, uncertainty, missing reading or line end. Several fragments can share a locus.

| UNIT, run completion | Whole fragments | Mean after 19 within-fragment word shuffles | Mean with endpoints fixed |
|---|---:|---:|---:|
| Symmetric rule at 52 | 792 | 802.6 | 791.6 |
| Free choice at 52 | 1226 | 1224.4 | 1225.3 |
| Free choice at 15 | 1167 | 1166.9 | 1169.8 |
| Any outer and inner pieces, independent at each step | 1230 | | |

Only four loose successes fail under free choice at 52 with run completion. residual.py identifies f77v.7, f81v.14, f86v6.2 and f104v.27. bottleneck.py retains the repeated sheol constraint on the last one and leaves 29 settings across both cut policies. inner.py drops this additional constraint and permits both endpoints inside movements. Then 66 settings pass those four fragments and none also passes the first continuous fragment of f34r.6. pair.py extracts shorter conflicts. verify_pair.py checks individual state graphs independently of the parallel mask calculation.

Under the loose UNIT bound, 2,537 fragments already contain an impossible factor of length at most four. The string ain alone occurs in 1,072 fragments. Allowing ii to be shortened or lengthened by one within an emission raises the loose score to 1,750 and the free score at shift 52 to 1,744. The symmetric score rises to 1,151 compared with means 1,157.5 and 1,140.7 for the shuffle controls. This does not resolve order. strokes.py checks whether minim counts vary with context. The d versus k difference within page and next character has a small conditional tail probability but the direction across pages is 44 versus 36 with ties omitted. The count is unsafe as a deterministic indicator.

For comparison, codebooks.py tests the previous ring-4 shift-32 seven-movement route under the stricter assumption of a fixed uniquely decodable 17-piece code. The best of 2,532 tables covers 19 fragments with run completion and 20 without.

## Reproduction

Run in data/ with the project Python environment. Temporary results go in a fresh directory. Some searches take several minutes.

~~~sh
A=results/2026-12-13_astra
D=$A/2026-12-13_delta
P=$A/2026-12-13_phase
export PYTHONPATH=$D:$P:$A/2026-12-13_motion:../scripts
T=$(mktemp -d)
python3 "$D/test_delta.py"
python3 "$D/witness.py"
python3 "$D/reduced.py"
python3 "$D/offsets.py"
python3 "$D/quarters.py" > "$T/quarters"
python3 "$D/fitted.py" > "$T/fit"
python3 "$D/generalize.py" "$T/fit" > "$T/models"
python3 "$D/inner.py" "$T/models"
python3 "$D/pair.py" "$T/models"
python3 "$D/verify_pair.py" "$T/models"
python3 "$D/bottleneck.py" "$T/models" > "$T/subset"
g++ -O3 -std=c++17 "$P/read.cpp" -o "$T/read"
for job in order_check residual minims survivors certificate
do
    python3 "$D/$job.py" "$T/read" "$T/subset"
done
python3 "$D/ceiling.py"
python3 "$D/lex.py"
python3 "$D/extend.py" "$T/keys"
for job in language_check challenge next_latin
do
    python3 "$D/$job.py" "$T/keys"
done
~~~

## Transcription sensitivity

one_edit.py permits one character insertion, deletion or substitution anywhere within a continuous canonical fragment. It intersects forward and reverse reachable sets before and after the edit, including states inside emissions. The end of the fragment must complete a movement. This is edit distance on EVA characters. It is not a palaeographic error model. One character can be part of a larger sign. The data are unchanged.

| Run-completing UNIT cuts | Exact | Exactly one edit | At least two |
|---|---:|---:|---:|
| Unrestricted pieces | 1230 | 1135 | 1403 |
| Free inner ring at 52 | 1226 | 1135 | 1407 |
| Symmetric rule at 52 | 792 | 943 | 2033 |

All four cases found by residual.py can be read under free ring choice after one edit each. The four misses versus the relaxed baseline after allowing one edit are therefore different cases. rohr.py tests the whole f77v.7 fragment while varying only the canonical roer. Of 176 edits, 51 work with a free inner ring and eight with the symmetric rule. Shortening roer to ror or roe only works in the free case. The abundance of possible changes precludes choosing a correction from feasibility alone.

read_error.py holds all 2,226 substitution tables fixed. It changes exactly one canonical character in the first four groups of f86v3.3, retaining group boundaries and equality of the three underlying repeated inputs. Among 611 distinct pairs of input sequences for the leading and repeated groups only (13,14,7) occurs for the repeated group. Even dropping the entire leading taiin leaves only this input in isolated.py. The triple alone rules out these tables under the same dictionary and one-word assumption.

Reproduce with the variables, keys and read binary built above. Output files use the suffix _run.txt. The code 2 in one_edit_run.txt denotes two or more edits.

~~~sh
python3 "$D/one_edit.py"
python3 "$D/rohr.py" "$T/read"
python3 "$D/read_error.py" "$T/keys"
python3 "$D/isolated.py" "$T/keys"
~~~

## Correction after comparing transcriptions

**The two-string contradiction depends on the ZL reading.** In the [parallel transcriptions of f77v.7](https://simoneresearch.com/research/voynich/explorer/f77v/) both IT2a and RF1b have rchr in the position where ZL has rohr. IT2a also reads chr for chs later in the fragment. RF1b additionally splits one group, irrelevant here since the test joins the fragment. The change from canonical roer to rchr costs two EVA character substitutions. It is an attested alternative outside the one-edit neighbourhood. This comparison does not amount to two independent votes. At [f17r.4](https://simoneresearch.com/research/voynich/explorer/f17r/) all three have opydg. At [f86v3.3](https://simoneresearch.com/research/voynich/explorer/f86v3/) all three have the same initial triple after taiin.

attested.py keeps the 2,392 previously screened rules fixed. It changes f77v.7 only. The other loci use the original local readings. The first four booleans per rule describe the original fragment, the single group change, the two group changes and the first complete fragment of f17r.4. The table counts configurations, not probabilities.

| f77v.7 version | Whole f77v.7 at 52 | Also whole f17r.4 fragment | Also three other exceptions | Also five further fragments |
|---|---:|---:|---:|---:|
| Original | 0 | 0 | 0 | 0 |
| Change roer to rchr | 234 | 212 | 5 | 3 |
| Both IT2a changes | 236 | 214 | 5 | 3 |

The last columns cumulatively add f81v.14, f86v6.2 and f104v.27, then the first continuous fragments of f34r.6, f83r.53, f113v.24, f39v.12 and f84v.6. Keep equal input residues on adjacent repeated groups in these eight fragments. The printed counts after label and offset are the short factor pair, whole f77v.7, whole f77v.7 with the opydm factor, both full fragments, then each additional fragment in order. All three survivors use plain UNIT cuts and offset 52. The previous symmetric rule still fails on the whole revised f77v.7.

recheck.py independently constructs their graphs and tests the original uncorrected corpus. At best 1,064 of 3,768 long fragments pass. For table 3272 one of 19 whole shuffles and one of 19 endpoint-preserving shuffles equalled or exceeded 1,063. This is exploratory after selection. No model is accepted from that comparison.

Run after the reproduction commands above.

~~~sh
python3 "$D/attested.py" "$T/models" > "$T/attested"
python3 "$D/recheck.py" "$T/read" "$T/attested"
for key in 3272 3528 35272
do
    python3 "$D/transfer_keys.py" "$key"
done
~~~

transfer_keys.py retests all three rules with a shared folded Latin alphabet. Keep distinct qokeedy and qokeey inputs. Require six q forms across the aligned fragments together with the repeated ytaiin input. For tables 3272, 3528 and 35272 respectively, 16, 188 and 221 input-pattern and mapping combinations pass this stage. Of those, 0, 23 and 77 can extend to the entire f86v3.3 fragment on its own. None can also read all surrounding groups on f108v.40, f75r.38 and f77r.42 under the same alphabet. The original boundary and dictionary assumptions remain in force. Missing counters in transfer_keys_run.txt are zero.

## Where the folded dictionary fails

localize.py keeps the six q forms and ytaiin fixed at each candidate assignment found by transfer_keys.py. The 16 + 188 + 221 cases count paths and partial mappings, not independent samples. None can extend even to f108v.40 alone with all its neighbours in the dictionary. All three [transcriptions of f108v.40](https://simoneresearch.com/research/voynich/explorer/f108v/) agree on the groups.

Keeping all movements, exempt just one neighbouring group from dictionary membership. Exempting daiin or otedy admits zero cases. Exempting sheeal admits 4 + 30 + 46 on that fragment. Allowing two dictionary words within sheeal admits eight under table 3528. Those eight extend to the three aligned fragments plus the prefix of f86v3.3 through or ar. None extend to the complete fourth fragment under either ytas or ytar.

With the sheeal exemption, nine cases extend to the four fragments with ytas and one with ytar. None extends to f77r.29 even with a free reachable start and just qokeedy tied to the previous input. This locus was used in mechanical selection. The printed examples are first witnesses only. Each lists the six q forms, daiin, otedy, ldy, saiin, al and the six groups of the fourth fragment. Question marks represent unassigned letters. Missing counts are zero.

rare.py checks the only two sheeal groups in this reading. Require their immediate neighbours to be writable and the same input for sheeal. Start f108v.40 at zero and the f82r.25 window at any reachable setting. Tables 3272, 3528 and 35272 respectively allow zero, two and one common inputs. This test is mechanical and does not enforce the Latin assignments.

Run localize.py and rare.py with the environment above. See localize_run.txt and rare_run.txt.

## Cross-page follow-up

[Shared inputs, copy choices and one blank movement on f104r.17](SHARED.md) includes the complete repeated-group screen, matched context controls and absolute replay.

## Choosing among the four physical copies

[Two consecutive inputs and a compulsory change of copy](FORECAST.md) covers the local doublet in qokeeyrchedy, a related loop, alternative transcriptions, the Latin check and the limits of uniform or fixed-order selection.

[Initial markers and the number of strokes](INITIAL.md) tests a shared initial d, separates an extra r from the proposed doublet and checks a compulsory half-turn.

[The same relative state and movement with different stroke counts](MINIM.md) gives two pairs of short windows, a replay with absolute pointers and a page-held-out check of all 19,683 assignments of stroke lengths to cuts.
