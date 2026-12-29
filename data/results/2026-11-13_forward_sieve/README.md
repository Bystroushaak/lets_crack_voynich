# 2026-11-13 forward_sieve

```toml
name = "forward_sieve"
date = 2026-11-13
what = "A forward sieve without a key over short programs: what a program must be able to do to be a cipher of this book at all. Two batches: programs without state (a fixed table letter → piece, wave 1 and 34 fixed cuts) and a corner with state (the beak of a rotating part stays on the sign of the letter just enciphered, the piece of the next letter is what lies on the ring of that part on the line through its sign)."
question = "Does the program write every letter, does a reader with the same wheel and key distinguish them, and does the table write the words of its four pages?"
measure = "Without state (forward_sieve.py), per program and wheel setting: letters with a piece that the text bears (a space, a numbered sign and a beak are not a piece); letters that do not share a piece with another; a split of the row of signs into pieces in one way (Sardinas-Patterson); the share of the words of the pages that the table writes (reading.Coverage, section under the best setting). With state (seam_autokey.py coverage --rules plain.*): the share of the words of a page written in a row, the position carried across words, free at the start of a paragraph and after an unwritten word; next to it the same program without the step (bare) and the ceiling (any position at every piece)."
null = "None: they are necessary conditions (without filler, RemoteFox 6 Nov). For the state the comparison is a plant of the same program under the rule written by VM."
control = "tests/bruteforcers/test_forward_sieve.py (counts on manual tables, splits on known codes, coverage against reading.Coverage); tests/bruteforcers/test_seam_autokey.py and test_wheel_rules.py (a plant written by VM under the rule plain.* is fully covered and VM reads it fully)."
script = "scripts/bruteforcers/short_programs/forward_sieve.py; scripts/bruteforcers/short_programs/seam_autokey.py (rule plain.* in wheel_rules.py)"
commit = "see git log"
verdict = "no for a fixed table; no for a corner with a state (one turning part, one output ring)"
result = "Without state, 13,490 programs: what writes the words of the pages (one sign or unit under a thread, up to 91 % of words), the reader does not distinguish; what distinguishes at least 14 letters writes at most 21 % of words; all 17 letters distinguishably are had by one program and it writes 13 % of words. Corner with state, 107,368 programs (19,221 distinct tables): the best program writes in a row 58 to 71 % of the words of a page (without the step 55 to 64 %, ceiling up to 100 %), a plant of the same program 100 %; the plant thereby loses 18 to 30 % of letters into spaces."
facts = ["I299", "I300"]
files = ["forward_sieve_run.txt", "forward_sieve_rows_all.jsonl", "plain_corner_run.txt", "plain_corner_part0_run.txt", "plain_corner_part1_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 13 Nov 2026)"
```

**Why.** RemoteFox 13 Nov: the runs forward are to be repeated with today's tools ("with the old VM, so it makes sense to repeat it, and that is what we have the pool for"), the old pool results exclude nothing ("what the pool was looking for is kind of irrelevant"). The sieve is a step before the cracker: it does not look for a key, so it costs seconds per program; to that he: "in that case it would be worth stuffing all of them in there, no?". Text: his reading of f66r, f58r, f49v, f85r1.

**Without state** (`forward_sieve_run.txt`). Program = input (the sign of a letter in one quarter of the row or in any), one to three steps, output (a whole item, a sign, a run, 34 fixed cuts); one wheel setting per section (273 settings).

| condition | programs of 13,490 |
|---|---|
| writes all 17 letters under some setting | 2,163 |
| at least 14 letters, no two share a piece | 302 |
| the same and the row of signs splits into pieces in one way | 174 |
| all 17 letters, no two share a piece | 1 |
| writes at least half of the words of four pages (any setting) | 357 |
| writes at least 80 % of the words | 27 |

The curve, so that the conclusion does not hang on the boundary of 14 (a letter that shares a piece with another is lost for the reader, the setting stays):

| the reader distinguishes at least | programs with such a setting | most words of the pages | programs with ≥ 50 % of words |
|---|---|---|---|
| 10 letters | 5,776 | 0.603 (`q2+below+bench2+sign`) | 5 |
| 12 letters | 2,034 | 0.537 | 2 |
| 14 letters | 322 | 0.245 (`any+opposite+prev2+below+wnext2`) | 0 |
| 16 letters | 21 | 0.135 | 0 |
| 17 letters | 1 | 0.126 (`q1+below+bench2+waround3`) | 0 |

The words are written by programs that copy one sign or one unit under a thread (`any+find3+opposite+thread1+sign` 0.906; `any+above+bench2+unit` 0.874). For the outputs `sign` and `unit` no program has a readable setting: more letters give the same sign. Programs with a readable setting write at most 0.208 of words (`any+find4+opposite+thread1+waround3`), the only one with 17 distinguishable letters 0.126 (`q1+below+bench2+waround3`). The ceiling (all pieces of the wheel at once) is 1.000 on all four pages, because the step `bench2` writes a bench gallows as a sign of the row in the bench.

**Corner with state** (`plain_corner_run.txt`). The rule `plain.q1` to `plain.q4` and `plain.same`: after every written letter the beak of the rotating part is set on the sign of that letter (a copy in the given quarter, or in the one where the beak stands). Setting families as in `wheel_rules.py`: `12|34` with the beak `v` r4:1, `v` r3:30, `vo` r3:20 and `123|4` with the beak `v` r4:1.

| rule | f66r | f58r | f49v | f85r1 |
|---|---|---|---|---|
| `plain.q1` | 0.62 | 0.61 | 0.64 | 0.62 |
| `plain.q2` | 0.62 | 0.62 | 0.65 | 0.58 |
| `plain.q3` | 0.59 | 0.64 | 0.66 | 0.59 |
| `plain.q4` | 0.63 | 0.62 | 0.63 | 0.60 |
| `plain.same` | 0.66 | 0.68 | 0.71 | 0.64 |
| without the step | 0.62 | 0.64 | 0.62 | 0.55 |
| ceiling | 0.99 | 1.00 | 1.00 | 1.00 |

The numbers are the best program per page. The best are all with the output `sign` (`q1+above+thread3+bench2+sign`, `q2+below+opposite+bench2+sign`). A plant of the same program under the rule has 1.00 by the same measure; in writing it loses 18 to 30 % of letters of the Latin that fall into a space.

**Limits.** The corner is not his design of 10 Nov in full: one part turns, it is copied from one ring and the knife is only the line through the sign of the letter. A piece under a fixed mark, a word from two rings, marks other than the beak and two alternating discs in it are not there (line 5 of f66r, `qok` from ring 1 + `eeody` from ring 4, it will not write from the construction). Those are in `scripts/analysis/kolo/dial_sieve.py` over `box.wheel.dialing`. The boundary "at least 14 letters" is the wheel agent's choice; the curve by the number of distinguishable letters is in `forward_sieve_run.txt`. The plants in the summary of the corner with 4 % scribe errors (`plant_slips`) are printed by the old code; RemoteFox removed the scribe errors from the checks on 13 Nov, the lines `plant_clean` apply.
