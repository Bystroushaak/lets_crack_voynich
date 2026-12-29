# 2026-11-03 ei_wheel

```toml
name = "ei_wheel"
date = 2026-11-03
what = "Babble from the wheel: neighbouring words differing only in the count of e or i, where their pieces stand on the wheel (the same item, opposite, neighbour, ray) against a dealt wheel; the first letter of a quadrant as a prefix; the seam -y → q; the e/i step by state in VM2 and tolerance of scribe errors on a plant"
question = "Does the wheel explain neighbouring words of the type qokeedy / qokedy (do their pieces stand opposite or beside each other more than on a dealt wheel)? Does the first letter of a quadrant of ring 1 behave as a prefix of a word? Does the cracker read a text written with an e/i step and a text with scribe errors?"
measure = "Pairs: neighbouring words of the same paragraph, equal after removing all e and i, different; relation = some decomposition of both words into wheel pieces whose differing piece stands on the same item / opposite / beside / on a ray. Prefix: words = P + a whole item (P = s, sh, o, q). Plant: legible except for duplicates and exactly, reserve of the truth against the found key in bits (reserve.py)."
null = "Wheel with items dealt anew within the rings (2,000 draws, the same gauge); for the prefix shifted quadrant boundaries and random items; for the seam dealt items and a turned ring; for q words shuffled within a line."
control = "Plants ei_practical.py: program of the gate and q1+find4+thread1+item with the step e+1 per letter and opposite per word, shape of f58r, Latin outside the models; reader exact, with tolerance and with a free variant of the step; round trip of the e/i step for all clocks in the tests (tests/bruteforcers/test_short_programs_ei.py)."
script = "scripts/bruteforcers/short_programs/ei_wheel.py"
commit = "195bcfd3"
verdict = "partly"
result = "Whole items opposite explain only okey/okeey (r1:12 and r1:37; the only such pair of the wheel, p 0.04 against a dealt wheel) and 12 neighbouring pairs of words in the book; shorter pieces reach opposite and the neighbour as often on a dealt wheel (z +0.82 and +0.08), so opposite as a general explanation no. Only q behaves as a prefix: after a word in -y a word begins with q 1.81× more often (0.275 against 0.152). The seam -y → qokar across okeey is one place (8.5 % of dealt wheels have it too)."
facts = ["I265", "I266"]
files = ["ei_wheel_run.txt", "ei_wheel_pairs.jsonl", "book/ei_wheel_run.txt", "book/ei_wheel_pairs.jsonl", "quarter_prefix_run.txt", "y_seam_run.txt", "ei_count_run.txt", "ei_practical_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, wave 1, 3 Nov 2026)"
```

**What was done.** RemoteFox 3 Nov: "we have to find something that generates both qokeedy and qokedy next to each other, because in the text it is definitely there even one after the other", "that is not an error … on the contrary it shows us something about how the wheel is used". From words to the wheel: where on the wheel the pieces of pairs of neighbouring words stand that differ only in the count of `e` or `i`; whether the first letter of a quadrant of ring 1 (`s`, `sh`, `o`, `q`) serves as a prefix; whether the seam `-y` → `q` goes through `okeey` → `qokar`. From the wheel to words: the e/i step by state (`ei_step.py`: `e+1`, `e-1`, `i+1`, `i-1`, `opposite` per paragraph, letter, word, line or quadrant of the path; 165 steps per fixed quadrant, 235 per path; VM2 holds the state in the register `E` beside the setting and the path) and tolerance of scribe errors in the reading (`reading.SCRIBE_TOLERANCE`, off by default). Text: his reading of f49v, f58r, f66r, f85r1, elsewhere ZL; `sh` and `ch` signs of the wheel.

**Result.**

| what | number |
|---|---|
| neighbouring pairs only by `e`/`i` | book 234 of 30,918 (0.008); f58r 2 of 332, f76r 4 of 514, f66r 4 of 255 |
| whole items of the wheel differing only by `e`/`i` | 3; opposite only `okey` / `okeey` (r1:12, r1:37): 1 against the null 0.04, z +4.93, p 0.040 |
| book, pairs explained by whole items opposite | 12 against 0.1 (z +12.6) |
| book, shorter pieces opposite / beside | 219 / 220 of 234 against 192.4 / 219.2 (z +0.82 / +0.08) |
| P + a whole item (P = `s`, `sh`, `o`, `q`) | f58r 18 words against 25.8 and 24.8 (z +0.81, +0.91); f76r 59 (z +2.99, +3.44); f66r 15 (z +0.81, +0.79) |
| `q` at the beginning of a word after a word in `-y` | 3,483 of 12,652 (0.275) against 0.152 in the book: 1.81×; `o` 0.91×, `sh` 0.67×, `s` 0.87× |
| neighbours w / `q`+w | 94 against 64.1 with words shuffled within a line (z +4.3); `sh` 5 against 13.7 (z −3.0) |
| seam `-y` → `qokar` | `y` of the row under `okeey`, `qokar` two items further: a dealt wheel the same in 8.5 % of draws; across shifts k = −3 to +3 nothing above both nulls (at most +2: z +1.93 / +2.07); `y` of the wheel within 2 steps of `qokar` 11 of 26, a random place 12.0 (z −0.64) |
| what a program of the wave with an e/i step writes (`ei_count_run.txt`) | book 197 of 234 pairs (through whole pieces 147, through thread cuts 197, opposite 12), 37 no |

**The e/i step and tolerance on a plant** (`ei_practical_run.txt`, two seeds):

| plant | reader | true key, except for duplicates | found key | reserve of the truth |
|---|---|---|---|---|
| program of the gate | exact | 1.000 | 1.000 | 0 |
| program of the gate | with tolerance | 0.995 to 0.998 | 0.185 to 0.285 | +1,468 to +2,174 bits |
| program of the gate with scribe errors | exact | 0.751 to 0.757 | 0.711 to 0.747 | +5 to +20 |
| program of the gate with scribe errors | with tolerance | 0.950 to 0.951 | 0.199 to 0.224 | +1,861 to +1,987 |
| `find4` + step (opposite per word, `e+1` per letter) | exact | 0.538 to 0.782 | 0.045 to 0.771 | −31 to +12 |
| `find4` + step | with a free variant of the step | 0.961 to 1.000 | 0.948 to 1.000 | −10 to 0 |
| program of the gate without a step | with a free variant (opposite per paragraph) | 0.950 to 0.954 | 0.888 to 0.941 | −11 to −25 |

A plant with a step is read only by a reader that knows the variant; it then lets through also a false key 9 to 25 bits above the truth, but reads the same. Tolerance reads words with errors when the key is true; in the search for the key it breaks the search. A sensible use is two-stage: the key exactly, the reading with tolerance (the printout does not have this as a run).

**Limits.** Whole items of the wheel differing only by `e`/`i` number three, so the test of the wheel cannot be strong (prediction in the printout). The plants are only two programs and two seeds. f76r, f80r, f85r2, f111r are ZL (his reading is not there yet). The e/i step over the whole space is every program of the wave × 165 (fixed quadrant) or × 235 (path) steps; without narrowing it cannot go into the pool (wave 2).

**Files.** `ei_wheel_run.txt` and `ei_wheel_pairs.jsonl` (pages), `book/` (the whole book), `quarter_prefix_run.txt`, `y_seam_run.txt`, `ei_count_run.txt`, `ei_practical_run.txt`. Scripts `scripts/bruteforcers/short_programs/ei_wheel.py`, `quarter_prefix.py`, `y_seam.py`, `ei_step.py`, `ei_practical.py`, `ei_count.py`. Commits `5a24035d`, `195bcfd3`, `7ecb27b8`.
