# 2026-11-14 dial_quarters

```toml
name = "dial_quarters"
date = 2026-11-14
what = "A bench as a flag in the family of two rotating discs of 13 Nov (wheel `12|3|4`, a letter sets the mark of its disc on a sign of the row, the mark cuts a piece): does the quarter of the row in which the mark stands change at a bench, or the disc with which the word begins?"
question = "Does a procedure write more words when its state changes exactly at benches than when it changes at the same number of drawn words?"
measure = "Per word a table of the states in which the procedure writes it. State of the quarter: the quarter of the row of the mark of disc 3 and disc 4 (4 × 4), both marks stay in it. A change read twice: `next` (one rule for all pages: which mark goes one quarter further and in which direction; the start by page; the word at the change before it or after it) and `set` (at the change the quarters are set anew, anywhere; the section between changes in the best quarters). State of the disc (`--state first`): the disc with which the word begins, quarters free; a change switches it. Written words are counted, also words with a bench (the bench read as a flag, the gallows in it as a sign of the row)."
null = "The same number of changes per page on drawn words (200 draws). Beside it: no change, a change at every paragraph, at every line, the ceiling (state free for every word). Selection over procedures: the median of z over procedures for each draw read as text."
control = "tests/analysis/test_dial_quarters.py; planted text no"
script = "scripts/analysis/kolo/dial_quarters.py"
commit = "see git log"
verdict = "weak no: benches as places where the quadrant or the disc changes do not write more words than the same number of changes anywhere; without planted text, it holds for the family of two discs from 13 Nov and its 1,159 procedures"
result = "A quarter one further at a bench: median z −0.38, 47 of 200 draws read as text the same or worse; z ≥ 2 is had by 2 procedures of 1,159 (draw 6). Quarters set anew at a bench: median z −1.34, only 4 of 200 draws as low; the clustering of benches explains about a third, the rest is an open anomaly. A disc switched at a bench: median z +1.41, 20 of 200 draws the same or better; it is explained by the placement of the benches (in the majority state 65.6 % of words against 61.1 % for draws). A forced step by a quarter (`next`) writes fewer words than no change, at benches and at drawn words; with setting anew (`set`) changes add freedom and write more than no change."
facts = ["I322"]
files = ["dial_quarters_seeds_run.txt", "dial_quarters_seeds_part0_run.txt", "dial_quarters_seeds_part1_run.txt", "dial_quarters_seeds_part0.json", "dial_quarters_seeds_part1.json", "dial_quarters_seeds_placing_run.txt", "dial_quarters_first_run.txt", "dial_quarters_first.json", "dial_quarters_first_placing_run.txt", "dial_quarters_keys_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** RemoteFox 14 Nov 2026 (the wheel agent's chat): "you keep ignoring cth and other benches; they tell you something. setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account"; "if it could be tried forward, or brute-forced, then i am for it, but i want to get somewhere". The runs of 13 Nov (`2026-11-13_dial_sieve`) counted only over words without a bench and a bench only freed the position; a letter could stand on any of the four copies of its sign, and therefore a word had dozens of readings. Here the quarter is a state that holds from word to word and changes only where the text says so: at a bench. A reader who holds the state knows which copy is meant.

**What already stood.** A bench as a flag was measured on 1 Nov over the drawn wheel and the envelope (`scripts/analysis/kolo/bench_flag.py`, `data/results/2026-11-01_bench_flag/`): I251 (at a bench the wheel does not jump; "another quadrant" nor "resetting" no, "another circle" and "cleartext" open), I252 (a bench interrupts a run of units), earlier I215, I217, I241. The whole book in ZL and the reading `ch` = `ee`. Here the same is tried forward with rotating discs, on his four pages and in today's reading.

**Verdict: weak ne.** Not one of the three readings of a bench writes more words at benches than at drawn places. The test has no planted text, so it does not say that it would see a true flag; and it holds only for this family of procedures, which itself did not pass on 13 Nov (I314 to I320).

**Numbers** (1,159 procedures = seeds of 13 Nov, words ≥ 0.5 and distinguishable letters ≥ 0.7; 1,135 words, 53 benches: f66r 18, f58r 11, f49v 10, f85r1 14; 200 draws). "Draw" = the first draw read as if it were text, against the others.

State of the quarter (`dial_quarters_seeds_run.txt`):

| change | z ≥ 1 | z ≥ 2 | z ≤ −1 | z ≤ −2 | z ≤ −3 | median z | draws read as text with a median the same or lower |
|---|---|---|---|---|---|---|---|
| `next`, benches | 77 | 2 | 243 | 9 | 0 | −0.38 | 47 of 200 |
| `next`, draw | 105 | 6 | 143 | 10 | 0 | −0.13 | |
| `set`, benches | 4 | 0 | 795 | 229 | 16 | −1.34 | 4 of 200 |
| `set`, draw | 313 | 11 | 14 | 0 | 0 | +0.57 | |

State of the disc (`dial_quarters_first_run.txt`): switching at a bench (`next`) median z +1.41, z ≥ 1 is had by 1,151 procedures, z ≥ 2 none; 180 of 200 draws read as text have a median the same or lower, 20 the same or higher. `set` median +0.83, 56 of 200 draws the same or better.

**Where the shifts come from** (`dial_quarters.py placing`, `dial_quarters_seeds_placing_run.txt`, `dial_quarters_first_placing_run.txt`). One placement of changes moves all the procedures at once, so the median of benches is read against the medians of draws, not against zero.

- `set` for quarters: benches cluster (inequality of sections 0.154 against 0.131 for draws, only 19 of 200 draws at least as unequal; I251 has the same from the book) and unequal sections write less (correlation of inequality with the median z of a draw −0.41). A draw placed like the benches would have a median −0.39; the benches have −1.34. The rest is an open anomaly: sections between benches hold one quarter worse than sections between drawn places.
- `next` for the disc: with switching, the benches leave in the majority state of the page 65.6 % of words, draws 61.1 % (23 of 200 at least that many); correlation with the median z of a draw +0.68. A draw placed like the benches would have +0.86; the benches have +1.41, the difference is within noise. The word with a bench itself does not carry it: only from the opposite disc are written 5.8 % of words with a bench, 5.2 % of words with a bare gallows, 5.6 % of all words (145 procedures).

**On procedures** (`dial_quarters_keys_run.txt`, 200 draws; ceiling = state free for every word, "no change" = one pair of quarters per page):

| procedure | ceiling | no change | `next` benches | `next` draws | `set` benches | `set` draws | `set` at every line |
|---|---|---|---|---|---|---|---|
| program from line 5 `5.3.19.86` | 327 | 128 | 101 | 110.9 ± 4.0 | 164 | 166.3 ± 3.3 | 209 |
| `15.4.183.66` | 460 | 189 | 181 | 181.9 ± 4.0 | 236 | 243.9 ± 4.3 | 307 |
| after growth `1.4.110.35+60` | 722 | 437 | 385 | 391.1 ± 7.2 | 471 | 480.1 ± 4.6 | 546 |
| by one sign `5.4.9.65` | 951 | 792 | 690 | 701.6 ± 8.8 | 826 | 818.2 ± 3.7 | 864 |

Holding a quarter at all costs most words: the program from line 5 writes with a free quarter 327 words of 1,135, with one pair of quarters per page 128. A forced step by a quarter at a bench (`next`) writes fewer than no change (101 against 128); a step at drawn places does the same (110.9). With setting anew (`set`) it is the other way round, a change adds freedom: 164 at benches and 166.3 at drawn places against 128 without a change.

**Limits.** Planted text no: I do not know how strong a flag the test would see. A family of two discs with one to two knives per disc; seeds selected with a free quarter. A bench read as a flag with the gallows as a sign of the row is the wheel agent's choice (`--bench drop`, a bench without the gallows, not run). A third meaning, "a setting" on the sign that is in the bench, has not been tried: according to the bench printout (`2026-11-14_paragraph_start`) the rest of the word does not depend on whether the bench has `k` or `t`. The state "quarter and disc at once" not tried. The saved rows (`*.json`, 4 MB) are the input for `summary` and `placing`.

**Commands** (from `data/`, `D=results/2026-11-14_dial_quarters`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_quarters.py run --seeds ../scripts/dial_sweep_seeds.json --part 0 --parts 2 --out $D/dial_quarters_seeds_part0.json > $D/dial_quarters_seeds_part0_run.txt` (and `--part 1`); `… dial_quarters.py summary $D/dial_quarters_seeds_part0.json $D/dial_quarters_seeds_part1.json > $D/dial_quarters_seeds_run.txt`; `… dial_quarters.py placing $D/dial_quarters_seeds_part0.json $D/dial_quarters_seeds_part1.json > $D/dial_quarters_seeds_placing_run.txt`; `… dial_quarters.py run --state first --seeds ../scripts/dial_sweep_seeds.json --out $D/dial_quarters_first.json > $D/dial_quarters_first_run.txt`; `… dial_quarters.py placing $D/dial_quarters_first.json > $D/dial_quarters_first_placing_run.txt`; `… dial_quarters.py run --keys 5.3.19.86,15.4.183.66,1.4.110.35+60,5.4.9.65 > $D/dial_quarters_keys_run.txt`.
