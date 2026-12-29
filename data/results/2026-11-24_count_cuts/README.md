# 2026-11-24 count_cuts

```toml
name = "count_cuts"
date = 2026-11-24
what = "Count cut: a letter sets the beak (the mark of a disc) onto a sign of the row, the beak chooses an item of ring 1, 3 or 4 and the COUNT of its signs is copied, not what the thread cuts off; a test of one place (f66r line 5, I290) and the lines around it, of his four pages and of the wheel dealt `matched`"
question = "Does a procedure with a count cut write `qokeeody` and `qokeody` side by side with a single turn (I290), with no change the line below it and the lines with `-edy` above it, and does it write more of his pages on the drawn wheel than on a wheel with items dealt among places of equally long items? Does the count give something that the thread does not?"
measure = "Number of words of a line written at the best turn of the held disc (one per line); for the best 20 members by line 5 + 6 the share of words of his four pages, words in `-eody` and in `-edy` separately, and words that only the count writes / only the thread (thread counterpart: the same knives with `head` / `tail`)."
null = "Wheel dealt `matched` (`box.wheel.dealt_items`: an item without a mark lands at the place of another item with the same number of signs), by the same code including the selection of members by the anchor: with the letter at 68 places five draws (disc 3) and two (disc 4), with a fixed quadrant 4 three and three."
control = "none: without planted text and without the battery; it is a test of one place and the lines around it, not brute force"
script = "scripts/bruteforcers/short_programs/count_cuts.py (anchor, show, --matched); kinds of cut in scripts/box/wheel/dialing.py (BY_COUNT, row_count_table); exploration in the machine `two` by the scripts workbench/b0/2026-11-24_pocet/demo_*.py (only indicative, see Limits)"
commit = "see git log"
verdict = "weak no: in the machine form `two` (one quadrant, role one / next) it already fails at line 6; with roles by place in the word and the letter at 68 places, line 5 passes (8/8, line 6 5/8), but the dealt wheel `matched` writes the anchor equally and its pages equally or more; a constant count writes less than the thread"
result = "68 places: the anchor is written by 18,750 / 19,450 members (disc 3 / 4), dealt 15,540 to 18,760; his pages, best of 20 members: drawn 0.458 / 0.504 (disc 3 / 4), dealt 0.502 to 0.545; fixed quadrant 4: 0.302 / 0.317 against 0.264 to 0.283 (one draw of three without a member); -eody 23 to 24 of 34, -edy 28 to 38 of 99; constant count 0.35 against thread 0.43, count on the row 0.46"
facts = ["I370", "I371"]
files = ["anchor_*_run.txt", "show_*_run.txt", "demo_*_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree pocet_1124), 24 Nov 2026"
```

**Question.** RemoteFox on 24 Nov 2026 (wheel agent's chat): "that cutting kind of fucks up the fact that when you trace it, which you have to, because you won't cut up a little book … so you won't trace it exactly. so probably the threads are not cut, but by counting letters."; "I think the input is somehow turning the beak, probably on wheel 2. the discs are mixed into it. I don't know what you do in the middle"; "I like the hypotheses, then just try it right away".

The hypothesis of the wheel agent (not his words): an inexact copy of the wheel keeps which item lies above which sign of the row and how many signs it has, but not where the thread cuts it. A letter sets the beak onto a sign of the row, the beak chooses an item (in a gap the nearer one, `near`) and the count of signs is copied from it (the first n, the last n, the whole, without the first n, without the last n). A word is 2 to 4 such pieces, the first letter the head, the last the tail, the middle both.

**What kind of test this is.** A test of one place (f66r line 5, I290) and the lines around it **without planted text and without the battery**. It belongs in FAKTA with ⚠, not ✖.

**Line numbers** are in his numbering on paper: line 1 to 4 = `f66r.50` to `.53`, line 5 = `.54` (I290), line 6 = `.55`. Word endings (his reading from paper):

| | `-eody` | `-edy` |
|---|---|---|
| lines 1 to 4 (`f66r.50` to `.53`) | 0 | 9 |
| lines 5 to 6 (`f66r.54`, `.55`) | 7 | 1 |
| whole f66r | 21 | 42 |
| his four pages (`f49v`, `f58r`, `f66r`, `f85r1`) | 34 | 99 |

**Result.**

- **In the machine `two` the hypothesis breaks already at line 6** (`demo_*_run.txt`, indicative). With one quadrant and the roles `one` / `next` (the second letter has one kind of cut regardless of word length):
  - of 125,440 members with a constant n nobody writes `qokeeody` and `qokeody` both, not even with the turn free per word (`demo_search_*`, `demo_perword_run.txt`);
  - with a count on the row it works (108 members with a single turn per line);
  - line 6 at most 2/8 (3/8 with the turn free per word), for `next` even with a quadrant of its own for line 6 at most 3/8.

  The cause at line 6: `qokeeody` is 2 letters (the second = tail), `ykeeody` 3 (`y` + `k` + `eeody`, the second = head). And `qokeey` (a letter at `l d r` of the fourth quadrant under `qokar`) and `ykeeody` (`y` is on ring 1 only in `yty` above the second quadrant) stand on one line, so the quadrant does not go with the line.

- **Sample I290, clean member** `r4.14|r3.18|Pr4.14.firstrow.1|Mr3.18.lastrow.4|Zr3.18.lastrow.4|q4` (`show_row_ring4_q4_run.txt`). A letter turns ring 4 until `x` (r4:14) lies on the sign of the letter in the fourth quadrant; `x` of ring 3 holds line 5 on `r` of the second quadrant.
  - `qokeeody` = `qok` + `eeody`. `qok`: beak on `r` of the fourth quadrant, above it on ring 1 `qokar`, under `qokar` from the start to the beak the signs of the row `l d r`, so 3. `eeody`: beak on `d`, under the line `oteeody`, from the line to the end 5 signs of the row.
  - `qokeody` the same, the second letter on `l` (4 signs).
  - **The one was decided by the second letter**, the neighbouring signs of the row `d` and `l`. The thread would at the same places give `qokar` and `oteeody` / `teeody`, so ne.
  - Line 5 7/8 (`kodary` breaks), line 6 2/8, lines 1 to 4 1, 1, 1 and 3 words.
  - `qokar` does not fit sign to place: 5 signs under 3 places (`l d r`).

- **Roles by position in the word and the letter at 68 places** (`anchor_*_q1234_*`; P first letter head, M middle both, Z last tail):
  - drawn wheel: the anchor is written by a single turn by 18,750 / 19,450 members, 205 of them line 5 8/8 and line 6 5/8 (on line 6 `choekeey`, `chekeody`, `chctho` remain);
  - dealt wheel: the anchor is written by 15,540 to 18,760 members, 8/8 + 5/8 is had by 6 to 59 of them;
  - **his pages** (twenty members chosen by line 5 + 6): drawn 0.348 to 0.458 (disc 3) and 0.348 to 0.504 (disc 4), dealt in seven draws the best member 0.502 to 0.545 (the twenty 0.300 to 0.545). The dealt wheel writes the anchor equally and his pages equally or more, the procedure does not tell the wheel apart from it.
  - With a fixed quadrant 4 (`anchor_*_q4_*`): drawn 0.317 / 0.302, dealt 0.264 to 0.283; one draw of three has no member, because `qokar` fell out of the place above the fourth quadrant; line 6 at most 2/8.

- **Lines with `-edy`** (68 places, best members):
  - on his pages they write `-eody` 23 to 24 of 34, `-edy` 28 to 38 of 99;
  - lines 1 to 4 break mainly on the first letter: ring 1 above the fourth quadrant gives only `d dy k l o q qo qok s sh she shk`, so every word in `ch`, `y`, `p` fails (`chedy`, `chady`, `chdy`, `ykshedy`, `pdaiin`); `ch` is only on ring 3 (`chedaiin`, `chety`);
  - `qokee-` + other than `oteeody` (`qokeedy`, `qokeedar`, `qokees`) stops after `qok`;
  - where `-edy` is written it is `ke` (head of `kedar`) + `dy` (end of `oteeody`), for example `okedy`. Nothing is filled in.

- **Count against thread** (68 places, disc 3):
  - a constant count writes less than the thread counterpart: 0.348 to 0.368 against 0.434, words only by count 29 to 34, only by thread 91 to 128;
  - a count on the row about as much: up to 0.458 against 0.434, only by count 43, only by thread 16;
  - with a fixed quadrant 4 the count writes more than the thread (0.22 to 0.30 against 0.21).

**Axes decided by the agent (not him):**
- n as the number of signs of the row under the item (`firstrow`, `lastrow`) beside a constant n;
- wheel 12|3|4 and the geometry of the branch `two` (only the marks of the set and held disc, `near`);
- one turn of the held disc per line;
- the letter on its own sign of the fourth quadrant, or on any of the four;
- roles P/M/Z and 2 to 4 letters per word;
- the thread counterpart (`head` for the first, `tail` for the last, the middle by kind);
- words compared as EVA, `ch` and `sh` one sign, bench gallows outside the wheel;
- selection of the best 20 members by line 5 + 6 before measuring the pages.

**Limits:**
- Without planted text and without the battery.
- There are few draws of the dealt wheel (2 to 5).
- The pages are measured only by the 20 members chosen by line 5 + 6.
- The turn is free per line, and with 68 places and 68 turns the procedure is very loose.
- Not covered: the axis `q` (mark, jump), rules that turn inside a line, n from an item (table), from parity or from the previous letter, an empty piece, counting in canon units (family `a` one sign), the role "last letter" and the letter at 68 places in `wheel_rules` (without them the family does not go to the pool).
- The listings `demo_*_run.txt` are from exploratory scripts in `workbench/b0/2026-11-24_pocet/` (not components, without `box.report`), the numbers from them are only indicative.
- Another shape from the anomaly (not built): the first letter from ring 1 on the lines `qokar` / `-eody` and from ring 3 on lines with `-edy`, the ring by the turn of the line.

**Files:**
- `anchor_d<disk>_q<quadrants>_<drawn|matched N>_run.txt`: anchor, lines 5 and 6, his pages, `-eody` / `-edy`, thread;
- `show_*_run.txt`: lines 1 to 6 word by word, for each piece the place of the beak, item, kind of cut and what the thread would give;
- `demo_*_run.txt`: exploration in the machine `two` and the roles P/M/Z.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py anchor --disc 3 --quarters 1234
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py --matched 1 anchor --disc 3 --quarters 1234
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py show "r4.14|r3.18|Pr4.14.firstrow.1|Mr3.18.lastrow.4|Zr3.18.lastrow.4|q4"
PYTHONPATH=../scripts:../workbench/b0/2026-11-24_pocet ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_pocet/demo_z68.py 3
```
