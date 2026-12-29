# I522. No m-free substring in the panel separates the four offsets (exploratory, post hoc after I519–I521)

```toml
date = 2026-12-15
name = "suffixes"
family = "astra"
what = "Longest suffixes under four second offsets"
question = "Can any window length within an m-free piece distinguish offsets 33, 37, 52 and 65?"
measure = "Endpoints with different maximum suffix lengths"
null = "49 group shuffles and the matched I510 deal"
control = "All strings through length five, I521 comparison, direct state audit and legal panels at all four settings"
script = "data/results/2026-12-15_suffixes/endpoints.py"
verdict = "partly"
result = "All 152,921 endpoints agree across the four offsets. No calibration panel singles out its planted offset."
facts = ["I522"]
scripts = ["data/results/2026-12-15_suffixes/check_suffix.py", "data/results/2026-12-15_suffixes/endpoints.py", "data/results/2026-12-15_suffixes/layers.py", "data/results/2026-12-15_suffixes/suffix.cpp", "data/results/2026-12-15_suffixes/addback.py"]
commit = "40e155ec"
files = ["check_suffix_run.txt", "endpoints_run.txt", "layers_run.txt", "losses.tsv", "addback_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

[Criteria](criteria.md) at 1c1c1a9f. Keep the reader of [I521](../2026-12-15_nomb/README.md), with arbitrary first offset on each move and fixed second offset b. The question concerns the shortlist 33, 37, 52 and 65 only. This does not test the more restrictive model with both offsets fixed, or alternate letters at m.

## Table before corpus

[Enumeration](layers_run.txt). Count distinct lowercase strings excluding m, permitting clipped outer moves. A separating string works for at least one of the four settings and fails for at least one. All 390,625 possible strings of length four without m were checked against I521 for both tables.

| Length | Drawn readable | Drawn separating | Matched deal readable | Deal separating |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 19 | 0 | 19 | 0 |
| 2 | 276 | 0 | 276 | 0 |
| 3 | 4,132 | 0 | 4,137 | 0 |
| 4 | 61,990 | 1 | 62,133 | 7 |
| 5 | 929,930 | 401 | 933,087 | 787 |

## Corpus at all lengths

Within every I520 P stretch of at least four characters, split at each m without joining over it. For each endpoint compute the longest readable suffix in that piece. Because the reader accepts clipped moves at both ends, all shorter suffixes of a readable string are readable too. Comparing the maximum length at each endpoint therefore compares **every** substring within those pieces. Equality does not mean every string has a path.

[Results](endpoints_run.txt). The drawn and matched tables each show zero disagreements at all 152,921 endpoints across 5,071 stretches on 99 numerical folios. This includes 41,032, 49,047 and 57,057 endpoints in hands 1, 2 and 3. No candidate loses anywhere. The [loss table](losses.tsv) has only its header. There are no distinguishing string types or folios to corroborate. A separate [direct check](check_suffix_run.txt) verifies the threshold at 2,551 distinct prefixes on each table, at all four settings.

The 49 group shuffles on the drawn table give a mean of 1.102 differing endpoints, range 0 to 35. The matched deal has zero in every shuffle. All ten uniform input panels written at each of the four b values keep all four candidates tied, including the true one. Thus planted coverage is correct but discrimination fails. Under the stopping rule this closes the local search. Keep all four when allowing transcription errors at the [two keem witnesses](../2026-12-15_headfilter/README.md). This is a limitation of the relaxed reader on these data.

## Adding m back after scoring

[Post hoc check](addback_run.txt). Reinstating the 1,435 excluded four-character windows gives two disagreements, both keem. Joining back across m without dropping it gives 12 differing endpoints in the 153,703-character panel. All twelve are in the same two stretches. At f24r.11.1 position 15, the longest suffix lengths for 33, 37, 52 and 65 are 3, 3, 8 and 3. At f30r.3.1 position 41 they are 3, 3, 11 and 3. Indices start at zero. The only minimal separating suffix is keem at those two positions. Longer suffixes repeat the same exclusions. This check is descriptive and leaves the original verdict unchanged.

## Reproduction

From the repository root in the project Python environment.

```bash
cd data
D="$PWD/results/2026-12-15_suffixes"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-15_nomb:$PWD/results/2026-12-15_headfilter:$PWD/results/2026-12-15_laws:$PWD/results/2026-12-15_ligature:$PWD/results/2026-12-15_localcount:$PWD/results/2026-12-15_leaf:$PWD/results/2026-12-15_crossending:$PWD/results/2026-12-15_benchchain:$PWD/results/2026-12-15_benchturn:$PWD/results/2026-12-15_icount:$PWD/results/2026-12-14_intersection:$PWD/results/2026-12-14_forcing:$PWD/results/2026-12-14_anchors:$PWD/results/2026-12-14_double:$PWD/results/2026-12-14_outgoing:$PWD/results/2026-12-14_length:$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
P="$PWD/results/2026-12-15_nomb"
g++ -std=c++17 -O3 "$P/windows.cpp" -o "$W/windows"
python3 "$P/matrix.py" "$W"
g++ -std=c++17 -O3 -shared -fPIC "$D/suffix.cpp" -o "$W/suffix.so"
python3 "$D/layers.py" "$W" > "$W/layers_run.txt"
python3 "$D/endpoints.py" "$W" > "$W/endpoints_run.txt"
python3 "$D/check_suffix.py" "$W" > "$W/check_suffix_run.txt"
python3 "$D/addback.py" "$W" > "$W/addback_run.txt"
for path in "$D"/*_run.txt "$D"/*.tsv; do cmp "$path" "$W/${path##*/}"; done
```
