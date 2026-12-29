# A direct key for the f57v centre was not found in 24 dictionary checks (I532)

```toml
date = 2026-12-15
name = "centrekey"
family = "astra"
what = "Audit I97 and I98 and repeat the direct-key question with current centre units."
question = "Can one canonical unit stand for one distinct folded letter across the centre?"
measure = "At least six of eight or seven of nine entries under one key."
null = "One deal of units for each subset, with lengths fixed."
control = "Ten positive sets of matching lengths per modern combination. Audit the old coverage separately."
script = "data/results/2026-12-15_centrekey/centre.py"
verdict = "undecided"
result = "Zero of 24 centre combinations passed. The same search detected 240/240 positive sets. The I98 archive contains 74 of the cited 80 ring checks. Six new gap checks also found no key."
facts = ["I532"]
scripts = ["data/results/2026-12-15_centrekey/centre.py", "data/results/2026-12-15_centrekey/shuffled.py"]
commit = "45f3a2b0"
files = ["centre_run.txt", "shuffled_run.txt"]
data_in_git = true
filled = "15 Dec 2026"
```

**No shared one-to-one key reached the dictionary threshold in any of 24 centre tests.** Eight of the nine current entries have a Latin repetition pattern individually. The same key has to work across entries. This exploratory audit was chosen after reading the October archive. There was no preregistration. The result says little about an encrypted legend, abbreviations, proper names, unusual segmentation or a diagram drawn as a worked example.

## What the archive supports

* I97. The [centre log](../2026-10-12_f57v_centre_languages/f57v_centre_languages_run.txt) records 60 searches, ten lexicons by six readings. Each allowed two of eight entries to miss. None reached six. We reran all six readings for Latin, medieval Italian and Italian.
* I98. The [main log](../2026-10-12_f66r_wheel_languages/f66r_wheel_languages_run.txt) and [Old French log](../2026-10-12_f66r_wheel_languages_ofr/f66r_wheel_languages_ofr_run.txt) document **74 of the 80** comparisons cited for ring 3 and the set combining ring 4, centre and dairal. Nine languages have four readings each on two sets, Castilian has only the as-written reading on both sets. The missing six are Castilian with sh merged into ch, the a family grouped with that merger, and benches expanded, each on both sets. The two sets overlap other tests. The threshold was fourteen of seventeen.
* [New runs](centre_run.txt) use the archived search functions and their hard-coded October strings with the present period files. All four ring readings were run on both sets for Latin, medieval Italian, Italian and Castilian. No mapping reached the threshold and no target search hit the node cap. Lexicon sizes match the old headers. The six gap checks are new runs, with no original output for comparison. We did not reproduce the October null draws. No detection calibration is claimed for those six. The old 2–8-letter vocabulary cannot supply clean plants for all their length profiles, which include one- and ten-unit items.
* A partial hit in I98 is easy to overread. On the second half of ring 1 the Italian lexicon reached 11/14 under the grouped a family with sh merged into ch. Four of ten book samples in that log reached the same threshold. This audit leaves I97 and I98 intact.

## Present reading and search

[Script](centre.py). Read `box.sources.wheel.centre()` with the default CANON units. The eight I97 entries and the nine current items differ by `okear`, which is on the same ray as `ocfhor`. I98 already included it in its ring 4 set. A third subset keeps okear and removes the entire `aralarar` item, read from `ara?arar` in the project. Its units ar, al, ar, ar have no matching pattern in the battery's Latin dictionary. The reading note in [f57v_reading.py](../../../scripts/f57v_reading.py) mentions corpus frequencies in that choice. Each subset contains one cfh in ocfhor, zero cth, zero ckh and zero cph. Here cfh is one unit.

Use the isomorphism index of `box.battery.decrypt` for the individual counts. For a common key, combine the existing exact pattern search with the battery's 29,847 Latin forms or the three October lexicons. Use both project 17-letter folds on each. They merge different letters, e.g. latin17 retains h and merges p with f, folded17 drops h and retains p. These are engineering conventions. They can lose historical spelling distinctions, including accented characters. The direct-key model assigns each of the 14 observed units a distinct folded letter. No VM path, starting phase, physical placement or message order is assumed. The full battery solver expects row positions that a direct transcription does not supply.

| Subset | Required dictionary hits | Lexicons × folds | Fits | Positive sets detected | Shuffled fits |
|---|---:|---:|---:|---:|---:|
| Eight from I97 | 6/8 | 4 × 2 | 0/8 | 80/80 | 0/8 |
| Nine current entries | 7/9 | 4 × 2 | 0/8 | 80/80 | 0/8 |
| Current without aralarar | 6/8 | 4 × 2 | 0/8 | 80/80 | 0/8 |

The shared-key checks use the same search over injective maps and allow two misses in every subset. Each positive set uses folded dictionary forms of the exact target lengths and one random permutation of 17 letters (Python Random seed 532). Detection means some solution passed, with no claim of key uniqueness or generalization to words missing from the dictionary. [Shuffled check](shuffled_run.txt) deals all units of each subset back into its original lengths once (seed 53201) and shares that one deal across its eight tests. The 24 checks are dependent. Neither real nor shuffled target searches reached the cap.

## Implication for the drawing

The test uses the identities and repetitions of units. Changing the positions of inscriptions while retaining the same entries would leave the result identical. Thus it cannot distinguish the working layout from another example of the same procedure. A discriminating comparison would need predictions sensitive to position, made from other manuscript pages before consulting the positions on f57v, and a check that a known planted layout can be recovered up to the permitted symmetries.

## Reproduction

From the repository root in the project Python environment.

```bash
set -eo pipefail
cd data
D="$PWD/results/2026-12-15_centrekey"
W=$(mktemp -d)
export PYTHONPATH="$PWD/../scripts:$PWD/../scripts/archive:$PWD/../scripts/archive/analysis" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for script in centre shuffled; do python3 "$D/$script.py" > "$W/${script}_run.txt"; cmp "$D/${script}_run.txt" "$W/${script}_run.txt"; done
```
