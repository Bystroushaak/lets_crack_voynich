# 2026-11-06 beak

```toml
name = "beak"
date = 2026-11-06
what = "A piece into the beak (item 2 of the thread plan of the wheel): a letter = the signs of the output ring from the thread clockwise up to the nearest beak `v` of the same ring (`beak_v`), or `v` or a numbered sign (`beak_sign`), the stop is not written, 1–10 signs, without filler; VM operation `steps.Composer.span_book`, step 0: coverage of f58r and f66r."
question = "Do the programs \"into the beak\" write the words of f58r and f66r at all? Without filler the true program must write almost every word (plant 95–100 %, I283)."
measure = "`reading.Coverage`: the share of the words of the page that the book of the program writes (the best setting of the paragraph, state and order aside = an upper bound of every reading); and the stock of pieces into the beak of one ring and of all three, freely joined, a bound for every program, setting and key."
null = "none: without filler the coverage is a necessary condition and needs no null (I283)"
control = "The same function with all runs of 1–10 signs of three rings (free cuts, I262) writes 1.000 of the words of both pages; a plant of item 1 writes 0.95–1.00."
script = "scripts/bruteforcers/short_programs/beak_coverage.py; operation steps.py (span_book, BEAKS, SpanRing.stop, gap none)"
commit = "7c35c888"
verdict = "no in the space: q1–q4 and `any`, 1–3 steps, output ring 1/3/4, stop `v` or `v` + numbered sign"
result = "The programs into the beak write on f58r at most 4.8 % and on f66r 4.5 % of the words (plant 95–100 %), so none is the true one; not even the stock of pieces of all three rings together writes more than 7 to 16 %. A piece always ends with the same signs before the beak, and only a few words of the type `dal`, `aiin`, `ol` can be written."
facts = ["I285"]
files = ["beak_coverage_run.txt"]
data_in_git = true
```

**Operation.** A letter finds its place on the row (a fixed quadrant q1–q4) and 1–3 steps take it to the output ring 1, 3 or 4. From the thread it is copied clockwise up to the nearest stop of the same ring, the stop itself is not written. A piece longer than 10 signs or empty (the thread on the stop) means that the letter cannot be written in that setting. The stops are at r1 `v` 196.3°, 309.1° and 333.4°, at r3 `v` 174.8° and 293.9° (`@172;` 235.1°) and at r4 `v` 307.1° (`@170;` 2.0°, `@1171;` 79.6°). A piece does not depend on the next letter, so the book `[setting, 17, 18]` has the same piece in all columns and the strict reading and the plant of item 1 stay unchanged. The code of item 1 (`SpanRing`, `span_book`) is taken over, only the ending changed.

**Step 0, coverage** (`beak_coverage_run.txt`, his reading of f58r and f66r):

| | f58r | f66r |
|---|---|---|
| words | 373 | 287 |
| `beak_v`, programs (12,864, 582 books), `gap=none`: median / max | 0.003 / 0.040 | 0.000 / 0.038 |
| `beak_v`, rule `letter` (≥ 12 letters, 8 books): max | 0.021 | 0.014 |
| `beak_sign`, programs (12,864, 583 books), `gap=none`: median / max | 0.019 / 0.048 | 0.007 / 0.045 |
| `beak_sign`, rule `letter` (71 books): max | 0.035 | 0.038 |
| stock r1 / r3 / r4, `beak_v` | 0.048 / 0.048 / 0.003 | 0.007 / 0.045 / 0.000 |
| stock of all three rings, `beak_v` / `beak_sign` | 0.131 / 0.158 | 0.073 / 0.136 |
| check: all runs of 1–10 signs of three rings | 1.000 | 1.000 |
| babble of the manuscript: same / by a unit | 0.005 / 0.049 | 0.011 / 0.036 |

The stock is fixed for each ring: a piece into the beak is a suffix of the arc before the stop of the same ring, and that does not move when the disc turns. The bound therefore holds for every setting, key and `any`. The true program takes pieces from only one ring (at most 0.048). The writable words are on f58r `dal` (8×), `aiin` (6×), `s` (5×), `al`, `ol`, `dalal`, `olol`, on f66r `ol` (5×), `dal`, `daly`, `dalal`. In a setting at most 14 (`beak_v`) or 17 (`beak_sign`) of the 17 letters can be written.

**What follows.** Every piece ends with the sign that stands on the ring just before the stop (r3 `…dal`, `…daro`; r1 `…saiin`, `…ody`). A word of 2–4 letters would thus repeat that ending 2–4×. The manuscript is not written like that. The prediction from the assignment ("words end with what stands before `v`") holds only for the few words that can be written. A plant, a null and the pool were therefore not made.

**Limits:** only the ending clockwise; the stop `v` of the same ring, or `v` and a numbered sign of the same ring; "the beak of the same disc" (a stop from another ring of the same disc) not tried; input q1–q4, 1–3 steps without `bench2`; piece length 1–10; only f58r and f66r; the reading by the code before the switch of `sh`/`ch` to wheel signs (T139), as for item 1.

**Files:** `beak_coverage_run.txt`.
