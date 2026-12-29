# 2026-11-17 bench battery

```toml
name = "bench_battery"
date = 2026-11-17
what = "The candidate of the family `bench_sieve` (the only member that writes forward a bench at the start of a word similarly to the manuscript) reads the manuscript backwards and the reading goes through the decryption battery `box.battery`; beside it the same step with `aim:random` and without a state."
question = "Does the manuscript read backwards by the member `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line` look like a language, or is the match in benches only a match in one property?"
measure = "The share of words that the member reads (the others are a slip), and the stages of the battery on the read places of the row: A (languages in 17 classes), C (Latin after a free substitution, bits per letter), d1, d2, E. A page is a section, one key per book, without a shift of the row per section."
null = "By the same code from the same reading: `dealt` (the places of a page dealt among its read words) and `words` (the read words of a page whole, in a new order). Beside it the same step with `aim:random` and without a state (`off`) by the same command."
control = "A text in the shape of language A written by the same member (without filler, without scribe errors): it reads 1.000 words, returns 0.511 of plaintext letters, finds the start of a page on 113 of 114 pages and nowhere reads worse than from the true one; C over `dealt` z 12.3, over `words` z 5.0. The same text with the words of pages shuffled: 0.737 words, C over `words` z −2.5. All six conditions written before the run hold. Tests `tests/bruteforcers/test_bench_sieve.py`, `tests/bruteforcers/test_wheel_rules.py`, `tests/box/battery/test_decrypt.py`."
script = "scripts/bruteforcers/short_programs/bench_sieve.py battery_control | battery"
commit = "see git log"
verdict = "no: the candidate does not read the manuscript as language; it reads a quarter of the words, less than the same step with random aiming, and does not stand above the null of whole words. The candidate was an artefact of an error in `steps.py` (I331 withdrawn), so this reading says nothing about the wheel."
result = "Language A (ZL, 11,337 words): the candidate reads 0.259 of words, `aim:random` 0.512, without a state 0.241; C over `words` z 0.2 / 0.4 / 0.8, over `dealt` z 21.5 / 14.0 / 18.6. Four pages in RemoteFox's reading (1,137 words): words 0.182 / 0.515 / 0.177; C over `words` z −0.1 / 3.0 / 0.5."
facts = ["I332"]
files = ["battery_control_run.txt", "battery_A_place_run.txt", "battery_A_random_run.txt", "battery_A_off_run.txt", "battery_pages_run.txt"]
data_in_git = true
filled = "by hand (the battery agent, 17 Nov 2026)"
```

## Bug in `steps.py` (found 17 Nov, written up 20 Nov)

The quarter jumps `next2`, `prev2` and `opposite2` in `scripts/bruteforcers/short_programs/steps.py` did not check whether there is a sign of the row under the thread at all. After a step that falls between two signs of the row (`opposite`), the item was −1 and the jump landed on the place (−1 + jump) mod 68, for `prev2` on the place 50; the program wrote there although there is nothing to write. Fixed on 17 Nov 2026 (commits `ba662a78`, `643f8c14`): a jump from a gap writes nothing.

The member read, `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line`, makes such a jump (all 1,437 benches `cfh`, 1,436 from the state 50), so here the battery read the text of a program with a bug: the result "ne" stands, but says nothing about the wheel. After the fix the candidate can write 10 of 17 letters and does not pass the bench sieve (I331 is withdrawn, `data/results/2026-11-16_bench_sieve/`). The comparison member with random aiming has the same step, the same holds for it; the member without a state too. The reading is not repeated because of it. RemoteFox 20 Nov 2026 ~01:25 (the controller's chat, from the controller's message) to the controller's sentence "I331/I332 remain open: I propose to withdraw I331 and leave I332 with a note that it says nothing about the wheel.": "ok, agreed".

## Why

RemoteFox 16 Nov 2026 ~15:30: "well look, we have those batteries of tests that recognise a language, can we get in the foreseeable future to the point where we can try programs that crack the wheel?" and "yeah, take steps toward this, i am giving you a free hand to simply work until you get to the point that we can start the brute force."

The family `bench_sieve` ([result](../2026-11-16_bench_sieve/README.md)) found one program that writes forward a bench at the start of a word similarly to the manuscript. That is a match in one property. Here that program reads the manuscript backwards and the battery says whether a language comes out of it.

## What had to be built

The way from a short program with a state to the battery went from existing parts, three small pieces were missing:

- `wheel_rules.read_from`: reading with a given start, not a chosen one. It reads with the same machine with which `write` writes (the program in the mode `write`), so the text is read by exactly the program that wrote it. A line as a section = a member that begins every line anew.
- `box.battery.decrypt`: the null `words` (`Reading.dealt_words`, `measure(null="words")`) and a switch of the row shift per section (`measure(shifts=False)`; the member has no shift and with 114 sections the solver would try each against each).
- `bench_sieve.py battery_control` and `battery`: a page is read from each of the 68 starts and the one with the highest flat reading value is taken (the start of a page is the reader's key, as the draw of the start is the scribe's key). `written_text` now keeps the plaintext letters of each word.

## Check (a unit test of the tool, says nothing about the manuscript)

The prediction is in the printout before the numbers. A text in the shape of language A (114 pages, 1,557 lines, 11,337 words, 40,467 plaintext letters, lost 0.28) written by the candidate:

| | words read | letters back | C | null `dealt` (z) | null `words` (z) |
|---|---|---|---|---|---|
| text | 1.000 | 0.511 | −4.353 | −4.472 (12.3) | −4.441 (5.0) |
| the words of pages shuffled | 0.737 | | −4.820 | −4.518 (−22.0) | −4.677 (−2.5) |

The check holds. The stages A (Latin), d1, d2 and E do not stand above the null even for the planted text, as the prediction expected (the key is a random permutation and the plaintext is not broken at word boundaries).

> !! Only half of the letters comes back. The candidate writes one sign per letter and at the same position of the disc writes the same sign for more letters; a reader with the same wheel does not distinguish them and the reading takes the first. A one-off look into the book of the candidate (outside the printouts): of 842 cells position × letter that write anything, 546 write only a sign that at the same position is also written by another letter. A procedure that the reader does not read unambiguously is not the cipher we are looking for.

## Manuscript

Language A, ZL (`box.sources.words(reading="zl", language="A")`, 114 pages, 11,337 words), z = over `dealt` / over `words`:

| member | words read | letters | C z | E (coverage) z | A Latin z | d1 z |
|---|---|---|---|---|---|---|
| candidate `aim:place` | 0.259 | 8,172 | 21.5 / 0.2 | 8.3 / −0.8 | 19.4 / 3.6 | 3.8 / – |
| `aim:random` | 0.512 | 20,299 | 14.0 / 0.4 | 2.9 / 0.7 | 2.9 / 0.7 | 1.0 / – |
| without a state `off` | 0.241 | 8,436 | 18.6 / 0.8 | 5.6 / 0.3 | 11.8 / 1.6 | 5.4 / – |

Four pages f66r, f58r, f49v, f85r1 in RemoteFox's reading (`box.sources.words(page=…)`, source `remotefox/cteni/*.txt`, 1,137 words):

| member | words read | letters | C z | E (coverage) z | A Latin z | d1 z |
|---|---|---|---|---|---|---|
| candidate `aim:place` | 0.182 | 640 | 24.2 / −0.1 | 0.0 / −1.0 | 5.0 / 0.7 | 1.5 / – |
| `aim:random` | 0.515 | 2,372 | 4.0 / 3.0 | 0.8 / 0.8 | 0.4 / −0.2 | −0.2 / – |
| without a state `off` | 0.177 | 657 | 8.4 / 0.5 | 8.6 / 3.1 | 1.3 / −1.4 | 1.3 / – |

**Result:** ne. The candidate reads a quarter of the words of language A (0.259) and a fifth of the four pages (0.182): the same as the same step without a state (0.241; 0.177) and half of what it reads with random aiming (0.512; 0.515). What it reads stands high above the places dealt among words (C z 21.5), but each of the three members has that (14.0; 18.6): it is the rigid inside of the words of the manuscript, not a language. Above words shuffled whole nothing stands (C z 0.2; the planted text 5.0). The state `aim:place` does not help the reading of the manuscript; the match in benches was a match in one property.

**Limits:**
- Where several letters write the same sign, the reading takes the first of them; the planted text thus returns by half and the battery still recognises it (C over `words` z 5.0), but a weaker language might not pass.
- z is from six nulls (A from forty), units of z cannot be taken exactly. C over `words` z 3.0 for `aim:random` on four pages is at the edge of the threshold of the check; on language A it is 0.4.
- The row "A best language" in the printouts selects the largest z of 27 languages and 34 positions of the alphabet and stands high even for the shuffled planted text (z 11.5 over `words`): it does not distinguish, it is not in the tables here.
- d1 over `words` has no variance (whole words have the same shapes), z does not.
- The solver B and the dictionary are only Latin.
- The start of a page is taken by the flat reading value (the fewest slips), not by the language.
- One member and two comparisons; about other members of the family it says nothing.
- The printout of the check was made before the change of printing the row "A best language" (two languages in one row); the numbers of the other rows do not change with the change.

**Files:** `battery_control_run.txt` (check), `battery_A_place_run.txt`, `battery_A_random_run.txt`, `battery_A_off_run.txt` (language A, member by member, so that a run fits into half an hour), `battery_pages_run.txt` (four pages, three members).

## Commands

From `data/`, one x86 core; the check 1,767 s, language A 585 + 941 + 540 s, four pages 152 s, memory peak 153 MB.

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery_control --member 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line' > results/2026-11-17_bench_battery/battery_control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line' > results/2026-11-17_bench_battery/battery_A_place_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line' > results/2026-11-17_bench_battery/battery_A_random_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-17_bench_battery/battery_A_off_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text pages --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line;q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-17_bench_battery/battery_pages_run.txt
```
