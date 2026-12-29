# I510. Joint bench commands (exploratory, post hoc after I509)

```toml
date = 2026-12-15
name = "benchchain"
family = "astra"
what = "Propagate all quarter-turn command sequences over complete stretches containing at least two benches"
question = "Does the joint fit restrict the mapping more than shuffling bench identities does?"
measure = "Number of surviving mappings, maximum coverage and recovery of a planted bijection."
null = "Refit all 24 bijections after permuting bench identities within hand or within stretch. Compare seven settings and one equal-length deal."
control = "Test a planted mapping, verify every command sequence character by character and recheck alternate witness readings."
script = "data/results/2026-12-15_benchchain/chains.py"
verdict = "partly"
result = "Two mappings survive on the 229 possible stretches. Only seven stretches constrain the mapping. Shuffles commonly match the best coverage and planted recovery is only 27 of 200."
facts = ["I510"]
scripts = ["data/results/2026-12-15_benchchain/audit_chains.py", "data/results/2026-12-15_benchchain/chains.py", "data/results/2026-12-15_benchchain/readings.py", "data/results/2026-12-15_benchchain/restrictions.py", "data/results/2026-12-15_benchchain/scan_check.py"]
commit = "69a24bf8"
files = ["audit_chains_run.txt", "chains_run.txt", "keys.tsv", "readings_run.txt", "restrictions_run.txt", "scan_check_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**The conditional solution at (13,32) is a zero gap change for ckh and a half-turn for cth.** It depends on seven informative stretches, fails to distinguish the two other bench forms and gives no convincing advantage over shuffled letters. Key identification is undecided. All 24 keys fail exact coverage of the entire panel because 56 stretches admit no command sequence.

### Joint paths

After the [local test](../2026-12-15_benchturn/README.md), I fixed the [criteria](criteria.md) in `6194c484` and `72c63bcb` before propagation. Include all 285 unmarked stretches outside f57v containing at least two within-group benches, 634 commands in total. Replace each bench with a silent command and normalize the n family to aiin within each group. Keep continuous paths from start to finish, including over group separators. Only the two outer ends may be clipped. Each command changes the relative gap by a multiple of 17 and preserves the last ring. Require a move boundary there. A zero command still requires that boundary. Free input differences are allowed at every ordinary move.

[All 9,360 command sequences](audit_chains_run.txt) agree with a second implementation carrying the unprinted remainder of each move one character at a time. This includes 18 stretches with an empty segment. A key assigns four different shifts to k,t,p,f. Key `0213` means 0, 34, 17 and 51 positions respectively.

| Offsets | Possible stretches of 285 | All sequences work | Keys covering the possible set |
|---|---:|---:|---:|
| (13,32) | 229 | 222 | 2 |
| (15,52) | 230 | 229 | 24 |
| (16,52) | 229 | 225 | 10 |
| (17,52) | 230 | 230 | 24 |
| (52,52) | 230 | 229 | 18 |
| (59,52) | 230 | 230 | 24 |
| (61,52) | 230 | 230 | 24 |
| Matched deal at (13,32) | 196 | 195 | 18 |

These are the original setting and the six winners of [I504](../2026-12-14_intersection/README.md). The original has the fewest survivors of these seven. The denominator varies by setting. No comparison to the other 4,617 settings is implied. See [all key scores](keys.tsv) and the [full log](chains_run.txt).

### Three witnesses suffice

Of the three local candidates `0132`, `0213`, `0231`, only the last two cover the possible set. They differ by exchanging p and f. None of the seven informative stretches contains either of these bench types. In the [post hoc check](restrictions_run.txt), k and t can even use the same shift. The following three conditions still leave just the pair (0,2) in quarter turns.

1. On f21r.9, all three t benches together exclude 1 for t.
2. On f111v.8, the t and k benches together permit only 1 or 2 for t. This fixes t at 2.
3. On the second unmarked stretch of f8v.14, setting t to 2 forces k to 0.

The [f8v.14](https://simoneresearch.com/research/voynich/explorer/f8v/) suffix and [f21r.9](https://simoneresearch.com/research/voynich/explorer/f21r/) agree in the three displayed transliterations once separators are ignored. On [f111v.8](https://simoneresearch.com/research/voynich/explorer/f111v/), substituting RF1b's `al` for `ol` leaves the condition unchanged. A second witness for step 2 is [f49v.6](https://simoneresearch.com/research/voynich/explorer/f49v/) in ZL3b. Its second `cthey` is `cthy` in the [project owner's reading](../../../remotefox/cteni/f49v.txt) and IT2a. Without that e the line admits all four t values. The [six checks](readings_run.txt) include omitting f49v.6 entirely. These comparisons concern the witness stretches only, with the original ZL boundaries. The transcriptions share source material.

### How much depends on the transcription?

The local scans show the stem dividing f8v.14 and three benched forms near the right of f21r.9. I could not verify every adjacent stroke by eye. The [sensitivity check](scan_check_run.txt) restores the group immediately after the stem and separately joins both sides. Both versions give the same restriction. The three witnesses all contain a first `cthey`. Removing its e at one site at a time weakens the three-stretch argument in every case. These are hypothetical edits. None is a proposed correction to the source.

Using the owner's f49v.6 and all seven informative stretches, the unchanged pair is (0,2). Removing that e on f21r.9 permits three pairs and on f111v.8 permits four. Removing it on f8v.14 permits two if equal commands are allowed and one if they must differ. A single disagreement is a reason to compare scores with an error allowance before excluding a candidate.

### Why these constraints cannot identify the key

Allowing disagreements changes the number of viable mappings. The [key table](keys.tsv) gives two exact fits, six with at most one disagreement, sixteen with at most two and all 24 with at most three. All 24 mappings fit a majority of those seven and at least 226 of the 229 feasible stretches. The other 222 feasible stretches cannot discriminate among commands.

Of 999 shuffles within hand, 365 leave no conditional survivor, 134 leave one and 292 leave two. Thus 791 leave at most two and 634 leave at least one. Within stretches, 603 leave none, 308 leave two and 88 leave four. Thus 911 leave at most two and 396 leave at least one. On the separate panel, the corresponding at-most-two counts are 296 and 513. The [log](chains_run.txt) gives the full distributions. The count of two is common under both controls.

The best original coverage is 229, against 226 for assigning zero everywhere. After refitting all keys on each of 999 draws, the upper tail is 0.635 for identity shuffles within hand and 0.397 for shuffles within stretch. The latter preserve every stretch's mix of bench types. The separate panel excludes all stretches with a candidate isolated site. Of 108 stretches, 91 admit some path, 87 admit every sequence and the same two keys cover all 91. Corresponding tails are 0.866 and 1.000.

On writable stretches plant the fixed key `0132` by choosing an admissible sequence uniformly and assigning the corresponding letters to the observed command locations. Unique recovery succeeds in 27 of 200 panels and only 2 of 200 separate panels, below the required 180. Most stretches carry no information in this test. The result is a local restriction of the assumed reader. Whether the manuscript uses bench commands remains open.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_benchchain"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/chains.py" "$W" > "$W/chains_run.txt"
python3 "$D/audit_chains.py" "$W" > "$W/audit_chains_run.txt"
python3 "$D/restrictions.py" "$W" > "$W/restrictions_run.txt"
python3 "$D/readings.py" "$W" > "$W/readings_run.txt"
python3 "$D/scan_check.py" > "$W/scan_check_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
