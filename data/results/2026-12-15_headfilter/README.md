# I520. Only 52 has zero local misses, but the deciding keem readings fall short of the support criterion (exploratory, post hoc after I519)

```toml
date = 2026-12-15
name = "headfilter"
family = "astra"
what = "Empty outer heads and the second offset"
question = "Which second offsets are compatible with all three local constraints?"
measure = "Counts of incompatible sites and folios per second offset"
null = "Group shuffles and uniform legal inputs at two settings, random placement of empty slots"
control = "Manual and alternate readings, internal triggers, same-page co-occurrence and error tolerances"
script = "data/results/2026-12-15_headfilter/witnesses.py"
verdict = "partly"
result = "52 misses none of 875 P sites, 33, 37 and 65 miss two each. Both are keem, one disputed. No third folio. A common second offset is an assumption."
facts = ["I520"]
scripts = ["data/results/2026-12-15_headfilter/geometry.py", "data/results/2026-12-15_headfilter/reference.py", "data/results/2026-12-15_headfilter/transcription.py", "data/results/2026-12-15_headfilter/witnesses.py"]
commit = "699afff2"
files = ["geometry_run.txt", "ranking.tsv", "reference_run.txt", "transcription_run.txt", "witnesses.tsv", "witnesses_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) and [supplement](supplement.md) separate the discovery sample from the rest of the P lines. The +4 search was motivated by the empty-head calculation. It is an exploratory search for a witness. [I504](../2026-12-14_intersection/README.md) already selected six pairs with second offset 52 on overlapping material. This is not independent confirmation.

## Why this filters b

At the [I519](../2026-12-15_laws/README.md) forced starts, enumeration gives **only** the following sources. The incoming and outgoing rings are both 4. Every qualifying move uses the empty outer head and emits one character. The inner slot j is known exactly in this case, not merely modulo 17.

| Final character | Slot j | Trigger types | Required outer head |
| --- | ---: | ---: | --- |
| m | 4 | 924 | empty at (4 − b) mod 68 |
| e | 11 | 779 | empty at (11 − b) mod 68 |
| f | 12 | 924 | empty at (12 − b) mod 68 |

With free heads no common b is required and the local differences alone leave all 68 values unranked. Assuming the same b governs these moves, each row admits 18 values. Slots 11 and 12 together leave **33, 37, 52 and 65**. Slot 4 restricts those four to **52**. The first offset is unconstrained by this calculation. [Direct enumeration](geometry_run.txt) checks all 68 values and every incoming gap. I510's matched deal has the same empty positions but only +11 laws. Its 390 hits leave 18 choices. For 9,999 random placements of 18 empty slots the mean counts of surviving settings are 4.56736 and 1.10571 for the pair and triple. A unique triple solution occurs 4,118 times. A small intersection is unsurprising.

## Corpus

Each window joins unmarked lowercase groups within the same P stretch in ZL3b-n outside f57v. [Sites](witnesses.tsv), [ranking](ranking.tsv), [denominators and tolerances](witnesses_run.txt). The ranking sorts by missed sites, then missed folios, then b. Ties in the first two columns of scores are equivalent. A site is an implication of the four characters under the model, even if a different part of its line is impossible.

| P sample | Windows | +4 | +11 | +12 | Misses for 33 / 37 / 52 / 65 |
| --- | ---: | ---: | ---: | ---: | --- |
| I519 subset, 706 stretches | 29,669 | 0 | 252 | 7 | 0 / 0 / 0 / 0 |
| Additional 4,365 stretches | 108,821 | 2 | 603 | 11 | 2 / 2 / 0 / 2 |
| Pooled | 138,490 | 2 | 855 | 18 | 2 / 2 / 0 / 2 |
| Pooled triggers inside one group | — | 2 | 776 | 14 | 2 / 2 / 0 / 2 |

Allowing one miss leaves 52 on the pooled ZL reading. Allowing two or three restores all four. All other b miss at least 18 sites. Slots 11 and 12 occur together on 16 pages and in three stretches. Slots 4 and 11 occur together on one page. No page tests all three. A page-dependent setting can therefore evade the pooled restriction.

## The two decisive readings

* [f24r.11 in the Voynich Explorer](https://simoneresearch.com/research/voynich/explorer/f24r/) has okeem in ZL3b and RF1b, but okeer in IT2a. Replacing m with r removes the trigger. RF1b incorporates ZL and does not provide an independent vote.
* [f30r.3](https://simoneresearch.com/research/voynich/explorer/f30r/) retains keem across all three versions. RF1b joins it to the previous group, which does not change the four characters.

I inspected the line regions in the project scans. Both show two short curves following the gallows. I would not resolve the disputed final sign of f24r by that inspection alone. On f30r the descending stroke approaches the illustration. Neither line has a separate owner reading in remotefox/cteni. Both sites belong to hand 1 and repeat the same trigger. The internal +12 readings on f66r.70 and f111r.36 do agree with the owner's transcriptions. [Sensitivity and coverage](transcription_run.txt) show that the words themselves fit the six I504 settings and (13,32). Both entire target stretches have other obstructions, including oi and ain, at all seven settings. The frozen requirement of three numerical folios of internal +4 support fails. Treat 52 as a candidate, not an identified setting.

## Reference distributions

[Controls](reference_run.txt). In the additional panel the average numbers of +4, +11 and +12 under 199 group shuffles are 2.1357, 605.2211 and 11.3819. Two internal keem occurrences survive every permutation. Uniform independent input differences over 50 length-matched panels give 11.14, 10.32 and 0 at (13,32), and 13.00, 10.86 and 11.86 at (15,52). The latter setting permits all three source slots but its simple writer produces far fewer +11 hits. The plaintext, writing policy and transcription affect the frequencies.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_headfilter"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/geometry.py" > "$W/geometry_run.txt"
python3 "$D/reference.py" > "$W/reference_run.txt"
python3 "$D/witnesses.py" "$W" > "$W/witnesses_run.txt"
python3 "$D/transcription.py" "$W" > "$W/transcription_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
