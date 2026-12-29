# I511. One bench per stretch (exploratory, post hoc after I510)

```toml
date = 2026-12-15
name = "singlebench"
family = "astra"
what = "Test the two mappings from multiple benches on complete stretches with just one bench"
question = "Do the two frozen candidates outperform shuffled identities on the single-bench panel?"
measure = "Scores for 24 mappings, errors relative to the best, unique planted recovery and sensitivity to transcription."
null = "Permute central letters within hand and compare the better of the same two mappings. Also refit all 24."
control = "Independent character paths, matched deal, project readings where aligned, separate exclusion of labels and all non-P loci."
script = "data/results/2026-12-15_singlebench/single.py"
verdict = "partly"
result = "Both candidates pass 942 of 943 feasible stretches. Only six distinguish shifts. Neither candidate wins on this panel and planted recovery is 5 of 200 per key."
facts = ["I511"]
scripts = ["data/results/2026-12-15_singlebench/locus_check.py", "data/results/2026-12-15_singlebench/single.py"]
commit = "b27a179d"
files = ["locus_check_run.txt", "single_keys.tsv", "single_run.txt", "single_sites.tsv"]
data_in_git = true
filled = "15 Dec 2026"
```

**Only six stretches distinguish any shifts.** Of 1,169 single-bench stretches at (13,32), 226 admit no command and 937 admit all four. Among the six informative stretches, one allows two commands and five allow three. Both [I510](../2026-12-15_benchchain/README.md) candidates pass five of the six. The exception is f66v.12.1, where ckh admits every command except zero.

The [criteria](criteria.md) were fixed at `45331f7d`. We score the full unmarked stretch as in I510. A command shifts the relative gap by a multiple of 17 and retains the last ring. The order of digits in a mapping is ktpf. The two panels have no shared stretches. The same manuscript informed earlier studies including I509, which used short flanks.

| Central letter | Sites | Shift 0 | Shift 17 | Shift 34 | Shift 51 | Informative |
|---|---:|---:|---:|---:|---:|---:|
| k | 503 | 403 | 403 | 402 | 404 | 4 |
| t | 516 | 423 | 424 | 424 | 423 | 1 |
| p | 105 | 81 | 81 | 80 | 81 | 1 |
| f | 45 | 34 | 34 | 34 | 34 | 0 |

**The p and f comparison.** On the 150 sites where 0213 and 0231 assign different commands, both admit exactly the same 115. The one informative p site rules out a half-turn, which neither assigns to p.

Each passing stretch earns one point. Both candidates score 942 and tie for rank four with five others. The best three score 943. Ten mappings are within one point and 17 within two. Always using zero scores 941. Among 9,999 within-hand shuffles, the better of the same two candidates gives an upper p of 0.3260 with add-one correction. Refitting all 24 gives 1.0000 against the same target. Simulating each key by inverting uniform admissible commands yields unique recovery in only 5 of 200 panels for each. Identification is undecided. The combined score across the two studies is descriptive because I510 supplied the candidates. Both score 1,171 and five keys are within one point of the maximum.

The [score log](single_run.txt) includes the six alternative settings, a matched deal and character-by-character checks of all 4,676 decisions. See [all mappings](single_keys.tsv) and [individual stretches](single_sites.tsv). A dash in the admissible column means no shift works.

### Transcription and locus sensitivity

Replace a ZL stretch only when it represents a complete unmarked locus, its identifier and groups match the raw line, and the matching [local reading](../../../remotefox/cteni/) is unambiguous lowercase text with exactly one bench. Of 55 aligned readings, three change after normalization and two change admissibility. In f49v.24 the local ending is `chokam` in place of `chokag`. In f85r1.21 the opening is `daiin` in place of `daiir`. Both changes admit all four commands. Both candidates gain two points and keep the same ranks.

I checked whether potentially unreliable label readings could alter the ranking after the primary test. The [locus check](locus_check_run.txt) excludes all 54 stretches outside the P category across both panels, including 16 marked L. Each excluded stretch gave the same score to every key. The 1,400 P stretches retain all 13 informative cases and the same two pooled winners at 1,129. P is a transcription category. It does not certify continuous prose or the reliability of a reading.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_singlebench"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
python3 "$D/single.py" "$W" > "$W/single_run.txt"
python3 "$D/locus_check.py" > "$W/locus_check_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
