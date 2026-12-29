# Does an initial sign set the starting index?

```toml
name = "entry"
date = 2026-12-14
family = "astra"
what = "A possible entry instruction merged with an identical first output sign"
question = "Does one of three starting indices per initial sign predict the rest of the line on other folios?"
measure = "Additional attainable prefixes over a single shared starting index."
null = "Shuffle labels within fold, paragraph status and matching following glyphs. Also test independent markers and unmarked writing."
control = "Latin with known relative starts, forward enumeration and direct enumeration of triples."
script = "data/results/2026-12-14_entry/entry_fit.py"
scripts = ["data/results/2026-12-14_entry/entry.cpp", "data/results/2026-12-14_entry/entry_data.py", "data/results/2026-12-14_entry/entry_fit.py", "data/results/2026-12-14_entry/entry_q.py", "data/results/2026-12-14_entry/verify_entry.py"]
commit = "95a7d09e"
verdict = "no"
result = "At speed 13, q accounts for all 39 extra hits. With the fitted starts held fixed and q read only as a marker its contribution drops to minus 22."
facts = ["I468"]
files = ["entry_data_run.txt", "entry_fit_run.txt", "entry_q_run.txt", "verify_entry_run.txt"]
data_in_git = true
filled = "14 Dec 2026"
```

**Result** A marker table fitted on alternate folios adds 17 and 39 readable prefixes over one shared index at the two speeds. The gain comes from initial `q` and is also attainable under conditional label shuffling. A planted marker table gives much larger gains.

**Limits** This tests a specific relative starting index. The earlier [rate experiment](../2026-12-14_forced/README.md) concerned an absolute window position with known Latin input. Without knowing the preceding spoke or the plaintext, rotating all the pointers and the window together preserves the output. The absolute phase is then unidentifiable. Here a marker sets where the preceding spoke sits *inside* the 17-slot window, a relative quantity still visible to the reader. A different rule for initializing the inner pointers, a different line unit or an instruction about the absolute letter could behave differently.

## I468. One sign, possibly doing two jobs

Use the [nearest-copy wheel](../2026-12-14_epicycle/README.md) at offset 32 and fixed speeds 12 and 13. Select 3,598 reliable paragraph line beginnings with at least 16 normalized characters after a common initial sign. The twelve signs in order are `d y q o s p t sh ch k l f`. Ignore spaces inside the reliable part. As in the previous tests, a complete `ain`, `aiin` or `aiiin` becomes `N`.

Let M be the observed first sign and B the next twelve normalized characters. Test the following two ways the writer could have started the line.

- Write M as an instruction and then write B. This is possible in the combined model when B does not itself begin with M.
- Write M once when the same sign is both instruction and first output. Read M followed by B as payload. For example, with initial `d` and following `aiin`, the respective payloads begin with `aiin` and `daiin`.

The combined model takes the union of possible starts. A separate sensitivity test always strips M. Start with any relative inner pointer state, require a movement boundary before the payload and allow its last move to be clipped. The backward pass returns a 17-bit set of possible initial indices. A line with no path counts as a miss for all indices.

Alternate folios in first-seen order and keep the two sides together. On each training fold fit one shared index and a table using at most three indices, allowing each sign to pick its best of the three. Search all triples, breaking ties by enumeration order. Freeze both choices on the other fold, reverse the roles and pool hits. A gain is the marker table's hits less the shared index's hits.

Permute initial signs 99 times within fold, paragraph-opening status and the first one, two or four following glyphs. Rebuild the combined payload choices with the permuted sign and refit both rules. This preserves local associations to the extent matched and does not control every aspect of a line's language or hand. With four following glyphs fixed only 1,867 real rows are in strata with more than one possible marker.

| Speed | Shared | By sign | Gain | Shuffles at least as high with 1 / 2 / 4 glyphs matched |
|---|---:|---:|---:|---|
| 12 | 1,567 | 1,584 | 17 | 11 / 12 / 24 of 99 |
| 13 | 1,475 | 1,514 | 39 | 6 / 20 / 11 of 99 |

### Where the gain comes from

The following audit was motivated by the fitted table. Keep the two trained choices fixed. The sign `q` gets index 10 in all four fits. An emitted `q` requires displacement 16, 17 or 18. Since the window advances by a, an initial index above a cannot emit `q` on the first move. All fitted shared indices are above this threshold. They can succeed on these openings only by stripping the sign.

| Speed | Initial q lines | Shared hits | At index 10 after stripping | At index 10 allowing both readings | Gain on q | Gain elsewhere |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 484 | 242 | 193 | 262 | 20 | −3 |
| 13 | 484 | 214 | 192 | 253 | 39 | 0 |

At speed 13 the combined choice adds 61 hits over stripping at the same index, offsetting a loss of 22. At speed 12 it adds 69 against a loss of 49. Allowing an ordinary first `q` to be part of the output is enough to create this effect. Separately refitting after always stripping all markers gives gains of 20 and 53, reached by 7 and 18 of 99 one-glyph shuffles respectively. These last comparisons use new fitted indices.

### Known-answer checks

Mode 0 is the manuscript. In modes 1 to 3, take random passages of the folded Latin plant text with a shuffled alphabet, random legal inner ring, random absolute window origin and random relative inner state. Retry a sample if a letter cannot be written before there is enough text. In mode 1 assign the twelve markers cyclically to indices 0, 5, 12 at speed 12 or 1, 6, 11 at speed 13. When the payload already begins with its marker, store it once. In mode 2 use independent random indices with the same marker convention. In mode 3 take the first ordinary output glyph as the apparent marker, restricting it to the same list. The data generator checks that the original start is supported in all simulations.

The planted table adds 147 and 146 hits at speeds 12 and 13. None of the 99 one-glyph or two-glyph shuffles reaches these gains at either speed. With four matched glyphs the figures are 1 and 0. Independent markers give −3 and 2, while unmarked writing gives 56 and 41. The last control illustrates how a positive gain can arise from the output itself. Simulation and manuscript differ substantially in absolute coverage, so the control is a sensitivity check only.

**Files** `entry_data.py` prepares the four samples, `entry.cpp` reads possible starts, `entry_fit.py` fits and shuffles, and `entry_q.py` decomposes the initial-q contribution. `verify_entry.py` compares the backward masks with forward enumeration on 23 real examples per speed and verifies the fitted maxima on 20 generated count tables. The corresponding Python outputs are in `*_run.txt`.

## Reproduction

Run from `data/` in the project Python environment.

~~~bash
set -e
K="$PWD/results/2026-12-14_entry"
E="$PWD/results/2026-12-14_epicycle"
Z="$PWD/results/2026-12-13_astra"
J=$(mktemp -d)
export PYTHONPATH="$K:$E:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
g++ -std=c++17 -Wall -Wextra -O3 -march=native -I "$E" "$K/entry.cpp" -o "$J/entry"
python3 "$K/entry_data.py" "$J"
python3 "$K/entry_fit.py" "$J"
python3 "$K/entry_q.py" "$J"
python3 "$K/verify_entry.py" "$J"
~~~
