# 2026-11-16 bench sieve

```toml
name = "bench_sieve"
date = 2026-11-16
what = "A bench at the start of a word (I330) as a sieve of scribe programs: a program writes forward a text in the shape of language A and the text goes through the sieve `box.language.bench_seam`. The first family with a state across the seam: a short program of 1 to 3 steps × the operation that writes the bench × the rule that moves the beak after a written piece × where a line begins."
question = "Does some short program with a state write a bench at the start of a word like the manuscript: after `-n`, `-r`, `-s` almost always, after `-y`, `-o` rarely, the first word of a line never?"
measure = "The profile of the written text (the share of starts with a bench after `n, r, s`, after `y, o` and first in a line), the sieve `passes` with thresholds as they stand, and the distance of the profile from language A (the sum of differences of the three shares)."
null = "The same code with the rule `aim:random` (the same turning, drawn once per cell of the book, blind to the written sign) and a member without a state (`off`)."
control = "A planted member (the rule I330 written by construction into the table `aim:table`: after a piece on `n`, `r`, `s` the beak to the place where gallows fall into a bench, otherwise and at the start of a line to the place where they do not) passes (1.00 / 0.00 / 0.00) and is the first of 559 members of six bases; its text with the words of pages shuffled does not pass (0 of 20); the same program without a state does not pass; the null 0 of 12. Tests `tests/bruteforcers/test_bench_sieve.py`."
script = "scripts/bruteforcers/short_programs/bench_sieve.py list | control | run | summary | confirm | jobs"
commit = "see git log"
verdict = "withdrawn for the candidate: the member that held the rule was an artefact of an error in `steps.py` (fixed 17 Nov); the family as a whole does not stand above the null."
result = "The whole family (1,072 parts, 3,215 bases, 298,995 members): the sieve is passed by 539 of 289,350 members with a state (0.0019), 19 of 6,430 with random aiming (0.0030) and 2 of 3,215 without a state; with a loss of letters up to 0.30 it is 21 / 0 / 0. With another draw 1 of 21 holds: `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line`, on 20 draws after `-n`, `-r`, `-s` median 0.81, after `-y`, `-o` 0.25, first in a line 0.05, the direction in 20 of 20, by the sieve 11 of 20, shuffled 0 of 400; the same step with `aim:random` 4 of 20 and without a state 1 of 20. The local sample of 16 Nov (14 bases): 4 of 1,302 members, with another draw unstably. The sieve also lets through programs that hardly write a bench."
facts = ["I331"]
files = ["control_run.txt", "local_part0000_run.txt", "local_part0311_run.txt", "local_part0000.json", "local_part0311.json", "local_summary_run.txt", "confirm_first_run.txt", "confirm_local_run.txt", "pool_summary_run.txt", "pool_summary_all_run.txt", "pool_confirm_run.txt", "pool_confirm_top_run.txt"]
data_in_git = true
filled = "by hand (the sieve agent, 16 Nov 2026)"
```

## Bug in `steps.py` (found 17 Nov, written up 20 Nov)

The quarter jumps `next2`, `prev2` and `opposite2` in `scripts/bruteforcers/short_programs/steps.py` did not check whether there is a sign of the row under the thread at all. After a step that falls between two signs of the row (`opposite`), the item was −1 and the jump landed on the place (−1 + jump) mod 68, for `prev2` on the place 50; the program wrote there although there is nothing to write. Fixed on 17 Nov 2026 (commits `ba662a78`, `643f8c14`): a jump from a gap writes nothing.

The candidate `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line` is exactly such a program: all 1,437 benches that it wrote were `cfh` and 1,436 of them from the state 50. It therefore held the bench rule I330 thanks to the bug. After the fix it can write 10 of 17 letters and does not pass the sieve (3 draws). I331 is withdrawn, I332 stays with a note that it reads the text of a program with a bug and says nothing about the wheel. RemoteFox 20 Nov 2026 ~01:25 (the controller's chat, from the controller's message) to the controller's sentence "I331/I332 remain open: I propose to withdraw I331 and leave I332 with a note that it says nothing about the wheel.": "ok, agreed".

What it does to the rest: in the family there are at most 453 of 3,215 such bases (an estimate by name: `opposite` followed by `next2`, `prev2` or `opposite2`); those ran with the bug, the negative verdict of the family (as a whole it does not stand above random aiming) does not lean on them and holds for the others. We do not repeat the family because of it. The saved list of bases `scripts/bench_sieve.json` needs to be regenerated before the next run (the registration of the family changed with the fix).

## Why

RemoteFox 16 Nov 2026: "well look, we have those batteries of tests that recognise a language, can we get in the foreseeable future to the point where we can try programs that crack the wheel?" and after the wheel agent's plan: "yeah, take steps toward this, i am giving you a free hand to simply work until you get to the point that we can start the brute force." On benches 14 Nov: "you keep ignoring cth and other benches; they tell you something. setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account"; 16 Nov: "benches imho are not just for fun … sometimes in the book they stand next to gallows and obviously it means something".

Today's I330 is the first hard rule with a state across the seam. Here it is turned into a sieve that a program passes before it goes to the language battery, and the first family of programs with a state.

> ?? What is an axis of the agents, not RemoteFox's choice: that a bench at the start of a word is a state after the previous word; which rule moves the state; which operation writes the bench; where a line begins; the thresholds of the sieve.

## What the machines can do and what had to be built

- Writing forward with a state (`wheel_rules.write`, `core.forward`) can emit a bench at the start of a word according to the state after the previous word: the program's book is a table position of the beak × letter → piece, and the piece can be a bench `[X]`.
- A bench is written by the step `bench2` (the last step of the program: where the thread falls into a gap, the sign of the row under the thread into a bench) and the operation `sign_bench` from `instructions.py` (where the thread falls on `v` or a numbered sign). Both give one piece per letter and position. `sign_bench_any` and `bench_row` are the scribe's choice (more pieces per cell); writing forward always takes the first, so they do not belong to the family. The bench switch in `vm2/program0.py` is a different machine (layer 4) and is not used here.
- The operations from `instructions.py` could be combined with the state rules only partly: `wheel_rules.bind` now accepts the book of an operation without a state (`book=`). Operations with their own state (`bench_ring`, `sign_switch`: a bench or a sign switches the output ring) cannot be combined, the program of rules has a single register.
- Built in the components: `wheel_rules.bind(book=)`, `wheel_rules.writer` (the machine once for many texts), `Written.turns` (the position after each word), `wheel_rules.eva` (units → a word in EVA, `[t]` → `cth`); `core.forward` looks up the table of a letter once per line, not per word.

## Family

Member = base | rule | line.

- **Base:** a program from `steps.programs` (one fixed quadrant, output an item, a sign or a run of marks), the bench operation (`bench2`, or `sign_bench`) and the beak (four). Books that write both a bench and a bare gallows at the start of a piece remained, one per different book: 3,215 of 163,200.
- **Rule** (93 members per base with a line): the beak on the sign just written (8 ways), on the place of the copied piece, on the sign of the letter just enciphered (5), each alone and with a step by one place further or back along the word; a turn alone after a word by 1, −1 and a quarter; `aim:random` as the null; `off` without a state.
- **Line:** the state runs over the whole page, or returns at every line to the start of the page.
- Tables (autokey, `aim:table`) are not in the list: 68 values per key is a search, not an enumeration. The planted member is a table written by hand.

The wheel agent's candidate (RemoteFox did not approve it): in the row `v` stands right after `r` and `170` right after `s`; the beak on the last written sign, one place further, and a numbered sign there gives the next word a bench. In the family it is by name (`turn:word:1,aim:last.*` with `sign_bench`), beside it the step −1 and 0.

## Check (`control_run.txt`)

| text | after `n, r, s` | after `y, o` | first in a line | passes |
|---|---|---|---|---|
| language A | 0.83 (309 of 371) | 0.30 (227 of 750) | 0.02 (5 of 294) | yes |
| planted member | 1.00 (639 of 639) | 0.00 (0 of 1,147) | 0.00 (0 of 633) | yes, first of 559 |
| its text, the words of pages shuffled | 0.17 | 0.18 | 0.15 | 0 of 20 |
| the same program without a state | 0.23 (209 of 906) | 0.37 (66 of 180) | 0.25 (58 of 234) | no |
| 540 members with a state from five other bases | | | | 0 |
| the null (`aim:random`), 12 members | | | | 0 |

The planted member: `q1+below+bench2+item`, beak of family 2; after a piece ending in `n`, `r`, `s` the beak to place 55, otherwise and at the start of a line to place 9. A sample line: `tchor daiin cth shxchety tchor aiin daiin daiin otal`.

## Local sample of the family

14 bases (three separately, parts 0 and 311 of 624 by six and five), 1,302 members. Four members of three bases passed the sieve:

| member | after `n, r, s` | after `y, o` | first in a line | letters lost | other draws |
|---|---|---|---|---|---|
| `q1+thread4+item`, `sign_bench`, beak 0, `aim:plain.q1`, line from the start (the same `aim:place`) | 0.68 (54 of 79) | 0.23 (44 of 192) | 0.07 (25 of 363) | 0.46 | 2 of 6 |
| `q2+thread4+next4+find4+run`, `sign_bench`, beak 1, `aim:plain.q4`, line from the start | 0.62 (63 of 102) | 0.01 (1 of 70) | 0.00 (0 of 28) | 0.81 | 1 of 4 |
| `q4+opposite+prev2+thread4+item`, `sign_bench`, beak 1, `aim:plain.q3` and one place back, line from the start | 0.25 (337 of 1,346) | 0.08 (19 of 232) | 0.03 (8 of 317) | 0.56 | 1 of 4 |

The shuffled text never passed (0 of 280), so what passed is the seam, not a setting of the page. The null 0 of 28, members without a state 0 of 14.

## What it says

The sieve recognises a program that writes the rule and rejects the same program without a state and its shuffled text. Of the first 1,302 members four passed and none stably: with the same program and another key they mostly do not pass. All four aim the beak at the sign of the plaintext letter, not at what was written.

> ?? A hypothesis of the sieve agent: the sieve judges a pair program and key, not the program alone. For rules driven by the plaintext letter the key decides which letters are gallows and after which endings they stand; brute force should therefore take a member that passes as a candidate with that key and confirm it with more draws before the language battery.

**Limits:**

- The family did not run: 14 of 3,215 bases. "Did not pass" holds for the sample, not for the family.
- One draw per member. Passing depends on the draw, so one run of the family underestimates and overestimates the share of those that passed; `confirm` decides.
- Programs lose 15 to 85 % of the plaintext letters (a letter that cannot be written in the position is skipped). The sieve does not look at that; a member with a loss of 0.81 is not a cipher that a reader reads, and it passed. A condition on the loss belongs in the sieve, I did not set the threshold.
- The shape of the text is language A in the ZL transcription; the sieve needs at least 20 starts in each group.
- Writing by lines finishes a line before the next begins; `wheel_rules.write` on a whole page starts again after every skipped letter, so in the last word of a line it can differ.
- The scribe's choice (`bench_row`, `sign_bench_any`, quadrant `any`), operations with a ring state and tables are not in the family.

**Files:** `control_run.txt` (check), `local_part0000_run.txt`, `local_part0311_run.txt` and their `.json` (two parts), `local_summary_run.txt` (summary of the parts), `confirm_first_run.txt`, `confirm_local_run.txt` (other draws and shuffling). Job file `data/bench_sieve_jobs.txt` (1,072 lines), list of bases `scripts/bench_sieve.json`.

## Run of the whole family (17 Nov 2026, `pool_summary_run.txt`, `pool_summary_all_run.txt`)

All 1,072 parts finished (3,215 bases, 298,995 members, one registration). Language A for comparison: after `-n`, `-r`, `-s` 0.83, after `-y`, `-o` 0.30, first in a line 0.02.

| group | passed the sieve | share | of which with a loss of letters up to 0.30 |
|---|---|---|---|
| with a state | 539 of 289,350 | 0.0019 | 21 |
| null (`aim:random`) | 19 of 6,430 | 0.0030 | 0 |
| without a state (`off`) | 2 of 3,215 | 0.0006 | 0 |

**The family as a whole does not stand above the null:** random aiming passes the sieve more often than members with a state. The null at the loss filter says nothing (at the family's share 0.5 would come out of 6,430 null members).

**The sieve is leaky for programs that hardly write a bench.** The conditions of the sieve are ratios, so a member with shares 0.02 / 0.00 / 0.00 passes too. Of 21 members 15 have after `-n`, `-r`, `-s` a share under 0.35; those do not resemble the manuscript and for them the distance decides, not "passed". The next version of the sieve needs a lower bound on the share after `-n`, `-r`, `-s`.

## Confirmation (`pool_confirm_run.txt`, `pool_confirm_top_run.txt`)

21 members, each three times with another draw, each text 20× with the words of pages shuffled: a shuffled text passes 2× of 1,260. With another draw, however, 19 of 21 members pass only in the draw in which the run found them (1 of 3). Two of three pass twice; one of them hardly writes a bench (0.02 / 0.00 / 0.00).

One member remains: `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line`. On 20 draws (5 shufflings each):

| member | after `-n`, `-r`, `-s` (median, range) | after `-y`, `-o` | first in a line | more after `-n`, `-r`, `-s` than after `-y`, `-o` | passed the sieve |
|---|---|---|---|---|---|
| `…+sign`, `aim:place`, line | 0.81 (0.13 to 0.88) | 0.25 (0.03 to 0.51) | 0.05 (0.01 to 0.11) | 20 of 20 | 11 of 20 |
| `…+item`, `aim:place`, line | 0.53 (0.04 to 0.85) | 0.33 (0.00 to 0.64) | 0.03 (0.01 to 0.09) | 18 of 20 | 3 of 20 |
| `…+sign`, `aim:random` (null) | 0.02 (0.00 to 0.10) | 0.04 (0.01 to 0.06) | 0.04 (0.01 to 0.09) | 4 of 20 | 0 of 20 |
| `…+sign`, without a state | 0.01 (0.00 to 0.05) | 0.07 (0.00 to 0.15) | 0.03 (0.01 to 0.09) | 1 of 20 | 0 of 20 |

The shuffled text did not pass even once of 400. Loss of letters 0.17 to 0.30.

**What that member does.** The step: from the place of the letter opposite across the centre, the same sign on ring 2 in the previous quarter, one ring inward, one sign is copied. The bench: on the instruction the sign of the row under the thread is written in a bench (`sign_bench`). The state: `aim:place`, after every piece the beak is aimed where the piece just copied lies on the wheel; at the start of a line the state returns.

**What it says.** The direction of the rule I330 (a bench after `-n`, `-r`, `-s` often, after `-y`, `-o` rarely, at the start of a line almost never) can be written by one short program with a state, and by a state that is "where the beak points after the last copied piece". The same step with random aiming or without a state does not do it, so it is carried by the state, not by the step. It holds with other draws, so it is not a selection of one lucky text.

**Limits.** It is one member of 289,350 and the best of them: that it exists is expected; new is only that it holds with other draws and its null does not. The shares fluctuate (in 9 of 20 draws it does not pass the sieve). The program loses a quarter of the letters. About the manuscript it says nothing: the language battery tried it on 17 Nov and it did not pass (I332, `data/results/2026-11-17_bench_battery/`): it reads a quarter of the words of language A and Latin does not stand above words shuffled whole. The sieve measures only a bench at the start of a word.

**Files:** `pool_summary_run.txt` (loss filter 0.30), `pool_summary_all_run.txt` (without the filter), `pool_confirm_run.txt` (21 members, 3 draws), `pool_confirm_top_run.txt` (the member, a sibling, the null and without a state, 20 draws).

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 40 --most-lost 0.3 checkpoints/bench_sieve_*.json > results/2026-11-16_bench_sieve/pool_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 40 --most-lost 1.0 checkpoints/bench_sieve_*.json > results/2026-11-16_bench_sieve/pool_summary_all_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q4+opposite+prev2+find3+run|sign_bench|f0|turn:word:67,aim:place|line;q4+opposite+prev2+find3+run|sign_bench|f0|aim:place|line;q3+find4+run|sign_bench|f2|aim:last.same|line;q3+find4+run|sign_bench|f2|aim:lastrow.same|line;q1+find3+run|sign_bench|f0|turn:word:1,aim:plain.q1|line;q1+opposite+prev2+below+item|sign_bench|f0|aim:place|line;q1+opposite+opposite2+below+run|sign_bench|f2|turn:word:1,aim:plain.q4|line;q3+opposite+opposite2+below+sign|sign_bench|f0|turn:word:1,aim:plain.q4|line;q4+below+sign|sign_bench|f2|turn:word:1,aim:place|line;q4+below+sign|sign_bench|f2|turn:word:1,aim:plain.q4|line;q4+opposite+next2+find3+run|sign_bench|f1|aim:plain.q3|page;q1+below+run|sign_bench|f1|aim:lastrow.ahead|line;q4+opposite+next2+find3+item|sign_bench|f1|aim:plain.q3|page;q4+below+opposite+run|sign_bench|f1|turn:word:67,aim:lastrow.near|line;q4+below+opposite+sign|sign_bench|f1|aim:last.ahead|line;q4+below+opposite+sign|sign_bench|f1|aim:lastrow.ahead|line;q2+find4+item|sign_bench|f2|turn:word:1,aim:last.same|page;q2+find4+item|sign_bench|f2|turn:word:1,aim:lastrow.same|page;q1+opposite+next2+below+item|sign_bench|f0|turn:word:1,aim:plain.q1|line;q1+opposite+find3+item|sign_bench|f2|turn:word:1,aim:plain.q3|page' > results/2026-11-16_bench_sieve/pool_confirm_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 20 --shuffles 5 --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+item|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line;q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-16_bench_sieve/pool_confirm_top_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py control > results/2026-11-16_bench_sieve/control_run.txt
```

The printouts of the local sample of 16 Nov (`local_*`, `confirm_first_run.txt`, `confirm_local_run.txt`) were made before the last change of the family: they have an older registration (`0f1caddea0a26228`) and a split into 624 parts, with today's code they would come out with a different registration. The commands then:

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py run --part 0 --parts 624 --checkpoint results/2026-11-16_bench_sieve/local_part0000.json > results/2026-11-16_bench_sieve/local_part0000_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py run --part 311 --parts 624 --checkpoint results/2026-11-16_bench_sieve/local_part0311.json > results/2026-11-16_bench_sieve/local_part0311_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 8 results/2026-11-16_bench_sieve/local_part0000.json results/2026-11-16_bench_sieve/local_part0311.json > results/2026-11-16_bench_sieve/local_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 6 --members 'q1+thread4+item|sign_bench|f0|aim:plain.q1|line;q1+thread4+item|sign_bench|f0|aim:place|line' > results/2026-11-16_bench_sieve/confirm_first_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 4 --members 'q2+thread4+next4+find4+run|sign_bench|f1|aim:plain.q4|line;q4+opposite+prev2+thread4+item|sign_bench|f1|turn:word:67,aim:plain.q3|line' > results/2026-11-16_bench_sieve/confirm_local_run.txt
```
