# 2026-11-13 dial_sieve

```toml
name = "dial_sieve"
date = 2026-11-13
what = "Two rotating discs set by letters on the wheel 12|3|4 (RemoteFox 10 Nov: the beak is set on a letter, further marks and turns of further discs say what is cut off from which word): each disc has a mark that is placed on the sign of a letter in one quarter of the row, the discs alternate, after a letter one piece under one knife is copied. The programs that write the start of line 5 of f66r, and what the same programs write elsewhere."
question = "Which programs of this shape write `qokeeody qokeody qokeody qokar` in a row, and does the same hold one line lower and on further pages?"
measure = "A word is written when its signs are pieces of some row of letters from the position at which the word before it ended (free at the start of a line and after an unwritten word). Without a key and without a language: a necessary condition without filler. A word with a bench gallows is counted separately and frees the position. The mark lies anywhere on the sign of the letter (`--on sign`) or on its middle (`--on middle`)."
null = "None: it is an enumeration of what the shape writes. A count over the pages without a dealt wheel or dealt lines does not say whether it is more than chance."
control = "tests/analysis/test_dial_sweep.py, tests/box/wheel/test_dialing.py (table against a wheel turned by hand; `qok` from `qokar` with the beak r3 on `d` q4; `eeody` with the mark 171' r4 on `o`, `eody` on the neighbouring `172`), tests/analysis/test_dial_sieve.py."
script = "scripts/analysis/kolo/dial_sweep.py (run, jobs, summary, read); scripts/analysis/kolo/dial_sieve.py (line, read, list, run, jobs, summary); scripts/box/wheel/dialing.py"
commit = "see git log"
verdict = "no, even with the null: marks at drawn angles give over the whole form the same as special signs as marks (5 draws), so the readable alphabets are not a finding about the marks; the break at `ch` does not stand on marks and holds. Earlier: no for the form \"two discs, one knife and one kind of piece per disc\": of 4,198,400 procedures none has at once at least 0.7 words of the pages and at least 0.5 distinguishable letters; readable alphabets write half of the words and do not write mainly words with `ch`. The first batch `dial_sieve.py run` (a quadrant of the row fixed for a disc for the whole line) did not run, only its trial part ran: it is not a result"
result = "Of 67,174,400 programs of the shape, 284 with the mark on the middle of the sign and 28,702 with the mark anywhere on the sign write the first four words of line 5 in a row (17,321 procedures regardless of quarters; 10,040 programs write the whole line). A program with two pieces (`qok` by the knife r3 on r1, the second piece by the fixed beak r1 on r4) writes `qokeeody qokeody qokeody`, not `qokar`, and on four pages 206 of 1,082 words without bench (0.19). Programs by one sign write up to 0.76 of words, but with them the reader distinguishes the letter at fewer than half of the positions."
facts = ["I314", "I315", "I316", "I317", "I318", "I319"]
files = ["dial_sweep_run.txt", "dial_sweep_without_run.txt", "dial_sweep_read_line5_program_run.txt", "dial_sweep_read_readable_run.txt", "dial_sweep_read_most_of_both_run.txt", "dial_sieve_line_f66r54_run.txt", "dial_sieve_line_f66r54_sign_run.txt", "dial_sieve_list_run.txt", "dial_sieve_read_line5_program_run.txt", "dial_sieve_read_one_sign_program_run.txt", "probe_run.txt", "dial_sweep_against_run.txt", "dial_sweep_grow_run.txt", "dial_sweep_read_grown_run.txt", "dial_sweep_without_grown_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 13 Nov 2026)"
```

**Why.** RemoteFox on 13 Nov agreed to the wheel agent's proposal ("i agree with the proposal"): a letter sets the mark of its disc on its sign of the row, the second disc stays where the previous letter left it, and a piece is copied that the mark of one disc cuts out on the ring of the other (or a fixed mark on the ring of the rotating disc). The method is his from 8 Nov: a hypothesis from one place, unchanged one line lower.

**Shape.** Wheel `12|3|4`: rings 1 and 2 stand, 3 and 4 each turn on its own. The setting mark is a special sign of the ring (r3: `x`, `v` from `vo`, `172`, `v`; r4: `v`, `170`, `x`, `171'`, `x`). After the letter of a disc a part is copied: the knife that the disc has on one side, the kind of piece (the whole item, the sign under the mark, a piece before or after the mark with the sign under it, without it, or where there is more of it). 320 settings × 2 orders of discs × 320 × 328 parts = 67,174,400 programs.

**The trace from line 5** (direct computation, test). Under the fixed beak `v` r1:0 lies `oteeody` on ring 4. With the mark `171'` (r4:17) anywhere on the `o` of the third quarter of the row the beak lies on `t` and `eeody` remains after it; with the mark on the neighbouring `172` of the second quarter the beak passes the end of `t` and both `e`: `eeody`, `eody`, `ody`. With the beak `v` r4:1 as the mark: `eeody` on `t` of the first quarter, `eody` on the neighbouring `169v`, `ar` on `v` or `x` of the second quarter. The signs of ring 4 are 1.2 to 2.5° wide and the mark sits on a sign of the row to within about 1° of the middle, so the exact middle is sharper than the hand and the scan, and the default is the mark anywhere on the sign.

**The program from line 5 one line lower** (`dial_sieve_read_line5_program_run.txt`, key `92.3.19.86`). Ring 3 is set by the beak `vo` on a sign of the fourth quarter and a piece of ring 1 before it is copied without the sign under it; ring 4 is set by the beak `v` on a sign of the first quarter and a piece under `v` r1:0 after it is copied without the sign under it.

| disc | sign of the row → piece |
|---|---|
| ring 3 | `l` → `q`, `d` → `qo` / `qok`, `r` → `qoka`, `v` → `o` / `ok`, `x` → `oka`, `k` → `o` / `ok` / `oka`, `169v` → `sh` / `shk`, `t` → `shk` / `shke` / `shkea`, `s` → `d` / `dy`, `170` → `dyd` / `dyda`, `e` → `sh` / `she`, `172` → `s`, `o` → `dara`; `m`, `p`, `171`, `y` nothing |
| ring 4 | `t` → `eeody` / `teeody`, `169v` → `dy` / `eody` / `ody`, `171` → `eky` / `ky`, `172` → `al` / `dal`, `f` and `170` → `y`; the other 11 signs nothing |

On f66r it writes `qokeeody qokeody qokeody` (line 5), `okal`, `qokal`, `okeody`, `qokeody`, `qokaldy`, `qoky`, `oky`, `shky`, `shdy`, `shedy`, `dyky`, `dal`, `dalshedy`. It does not write `qokar` (the piece `ar` lies only in the second quarter), `daiin`, anything with `ch`, `ol`, `okedy`, `chedy`, `dar`. Over four pages with quarters free along the line 206 of 1,082 words without bench in a row, the longest row 3 words, the start of a line (3 words) for 1 of 134; with marks on the middles the letter can be written at half of the positions.

**Search over the whole shape.** With the mark on the middle (`dial_sieve_line_f66r54_run.txt`, 13.5 min): 284 programs; the best thirty write one sign per letter and write in a row at most 447 of 1,082 words (0.41). With the mark anywhere on the sign (`dial_sieve_line_f66r54_sign_run.txt`, 31 min): 28,702 programs, of them one line further 4 words 12,827, 6 words 4,806, 7 words 1,029, the whole line 10,040. The best program by one sign (`dial_sieve_read_one_sign_program_run.txt`, key `91.4.9.65`) writes with tolerance 0.76 of the words of the pages, but the reader distinguishes the letter at only 0.45 of positions; it does not write `ch`, `aiin`, `p`.

**A batch for the pool.** `scripts/dial_sieve_anchor.json`: 17,321 procedures (marks, order of discs, parts; quarters free) of which some program writes the first four words of line 5. `dial_sieve.py run` counts each over four pages: the best quarters one line further, words in a row, starts of lines, and the capacity (with marks on the middles: at how many positions the letter writes something and at how many the reader distinguishes it). The verification run `probe_run.txt`: 6 procedures 185 s, 114 MB. Job file `data/dial_sieve_jobs.txt`, 600 parts. The batch did not run, only the verification part ran; instead the whole shape ran below.

**The whole shape, a letter on any copy of the sign** (`dial_sweep.py`, pool, 200 parts, ~11 core-hours; `dial_sweep_run.txt`). The first batch (`dial_sieve.py run`, a quarter of the row fixed for a disc for the whole line) was the wheel agent's choice against the canon (point 5, RemoteFox 20 Oct: "one letter has 4 items on circle 2") and did not run; only its verification part ran. In the second the scribe may place the mark at every letter on any of the four copies of the sign; the positions are a 68 × 68 matrix of places. Of 4,198,400 procedures 107,753 write the first four words of line 5 in a row; those have a score over four pages (1,082 words without bench) and a capacity with marks on the middles of the signs.

| words of the pages at least \ distinguishable letters at least | 0 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| 0.3 | 99,451 | 92,367 | 82,005 | 53,548 | 681 |
| 0.5 | 31,028 | 23,944 | 14,717 | 2,267 | 15 |
| 0.7 | 7,120 | 1,367 | 0 | 0 | 0 |
| 0.8 | 7,072 | 1,359 | 0 | 0 | 0 |
| 0.9 | 4,256 | 465 | 0 | 0 | 0 |

The most words 0.998, the most distinguishable letters 0.971, the most of both at once (the smaller of the two shares) 0.658. What writes over 0.7 of words, the reader distinguishes under 0.5; it is one sign per letter. The procedures with the most of both (`17.4.252.1`: 0.658 of words, 0.71 distinguished) take after a letter of ring 4 one sign of ring 1 under the mark of ring 4, and after a letter of ring 3 the start of an item of ring 3 under the fixed mark of the row.

**A readable alphabet that writes half of the book** (`dial_sweep_read_readable_run.txt`, key `15.4.183.66`; fifteen procedures have words ≥ 0.5 and distinguishable letters ≥ 0.9). A word begins with ring 4: after its letter the start of an item of ring 1 before the mark `x` r4:33 is copied including the sign under it (30 pieces: `a d da daii dar dda def dka dshd dyda ka karo o of oke okee op ote p pchch q qoka r rk s sal sh she shk soef`), after a letter of ring 3 the end of an item of ring 3 after the fixed mark `172` of the row (28 pieces: `aiin ar chey chor d dar edaiin edar eeod eodal es ety f iin in keeol l n o ol or r ro ros s tal tey y`). Each of the 17 letters can be written (1.00), the reader distinguishes 0.94 of them, it writes 546 of 1,082 words (0.505): `pdaiin`, `okal okedy qokal okedy`, `qokeeody qokeody qokeody qokar`, `dsheol okaiin sheodaiin`, `dol kaody qokeody qopaiin dair das okyd`, `dsholdaiir dalky shky qoky`. It does not write 536 words and at the top are only words with `ch`: `chol` 10, `chedy` 8, `chor` 8, `chdy` 6, `chy` 5, `cheey` 5, `chal` 5, `cheky`, `cheor`, `cheol`, `otchedy`, `otchdy`, `choky`, `qokchdy` 4 each.

**The break is `ch`** (a test with a control: the same procedure, with one sign removed from the words; the gain against 546):

| removed sign | readable alphabet `15.4.183.66` | program from line 5 `5.3.19.86` (base 356) |
|---|---|---|
| `ch` | +165 (0.657) | +103 (0.424) |
| `e` | +50 | +37 |
| `q` | +22 | +26 |
| `t` | +19 | +5 |
| `k` | +2 | −15 |
| `sh` | −32 | −7 |
| `d`, `y`, `l`, `r`, `s` | −8 to −27 | −59 to +23 |
| `a` | −73 | −109 |
| `o` | −158 | −63 |

For both readable alphabets `ch` is the only sign whose removal helps markedly; `sh` does not. For the procedure by one sign (`17.4.252.1`) it is otherwise `e` (+156) and `r` (+92) that help, `ch` +15. That fits with I306, I308 and I312 of 11 Nov (the words that no layout writes have mainly `ch` inside; the wheel has `ch` in 6 places, the text 382×).

**The order of words plays no role.** For none of the 107,753 procedures is there a word that could be written only from the new position: a word of two or more pieces sets both discs anew, so the position from the previous word restricts nothing. The link "the second disc stayed where the previous letter left it" acts only inside a word. The null of dealt lines (`summary --deals 20`) therefore gives for all listed procedures exactly the count of the text and measures nothing; a null that would say something here is a dealt wheel, and that is not computed.

**Limits.** Words with a bench are 53 of 1,135 on four pages. A word always begins with the same disc and each disc has one knife: those are the wheel agent's choices, not his words. A mark anywhere on the sign leaves several pieces in a cell of the table, so the reading is not unambiguous there; it is the wider side of a necessary condition. The anchor is one line; a procedure that does not write line 5 is not in the batch.

**Commands for the tables above** (from `data/`, `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py …`):

- `summary checkpoints/dial_sweep_0*.json --deals 20 --show 25 > results/2026-11-13_dial_sieve/dial_sweep_run.txt`: the table words × distinguishable letters and the best procedures.
- `without --keys 15.4.183.66,5.3.19.86,17.4.252.1 > …/dial_sweep_without_run.txt`: the table "The break is `ch`" (one sign removed from the words, each word alone from a free position; signs `ch sh e o d k y l a t q r s i n`). For the readable alphabet `ch` +165, `e` +50, `q` +22, `t` +19, `i` +8, `k` +2, `s` −5, `d` −8, `y` −14, `l` −20, `r` −27, `sh` −32, `n` −49, `a` −73, `o` −158.
- `read --key 15.4.183.66 > …/dial_sweep_read_readable_run.txt`, `read --key 5.3.19.86 > …/dial_sweep_read_line5_program_run.txt`, `read --key 17.4.252.1 > …/dial_sweep_read_most_of_both_run.txt`: what the procedure writes line by line; the second line of the printout is its score and capacity.

**Stricter readability** (from 19:50, `dial_sweep.capacity`, the third number `sure`): of all pairs letter–piece the share of those where the piece is not written by any other letter. "Distinguished" (`apart`) asks only for one own piece per letter, which is not enough for a procedure with more parts per disc. The readable alphabet `15.4.183.66`: writable 1.00, distinguishable 0.94, own pieces 0.79. The program from line 5 `5.3.19.86`: 0.85 / 0.76 / 0.77. The procedure by one sign `17.4.252.1`: 1.00 / 0.71 / 0.42. The checkpoints `dial_sweep_0*.json` lack the third number (they were made before it); the summary takes `apart` for them.

**Growth** (`dial_sweep.py seeds`, `grow`; `scripts/dial_sweep_seeds.json`, `data/dial_sweep_grow_jobs.txt`). Seeds: procedures with words ≥ 0.5 and distinguishable letters ≥ 0.7, one representative from identical scores, 1,159. To each one more part is tried on one of the discs (RemoteFox 8 Nov: of the steps of copying "there will definitely be more of them"); which part is taken for a letter stays open and the piece tells the reader. A test on one seed (`0.3.3.29`, 543 words): 628 of 646 grown procedures write more, at most 782 words (0.723) with distinguishable 0.81 and own pieces 0.69.

**A null of marks** (19:55 to 20:10; individual procedures locally, 200 draws; the whole shape goes to the pool as `dial_sweep.py run --marks-draw N`, `data/dial_sweep_null_jobs.txt`, 5 draws). Every mark of the procedure (setting marks and knives) at an angle drawn uniformly along its ring, otherwise the same procedure:

| procedure | wheel as it is | marks anywhere: mean (range) | same or more of 200 |
|---|---|---|---|
| program from line 5 `5.3.19.86`, words | 356 | 396 (275 to 416) | 175 |
| program from line 5, distinguishable letters | 0.76 | 0.74 (0.59 to 0.85) | 91 |
| readable alphabet `15.4.183.66`, words | 546 | 499 (374 to 547) | 9 |
| readable alphabet, distinguishable letters | 0.94 | 0.75 (0.56 to 0.91) | 0 |
| readable alphabet, own pieces | 0.79 | 0.65 (0.47 to 0.83) | 4 |
| the most of both `17.4.252.1`, words | 712 | 677 (508 to 712) | 38 |
| grown `0.3.3+100.29`, words | 782 | 767 (674 to 782) | 43 |
| grown, own pieces | 0.69 | 0.64 (0.57 to 0.71) | 5 |

For the program from line 5 the beaks as marks are nothing special. The readable alphabet beats the draws, but it was selected as the best of 107,753, and selection does that by itself; an honest null selects in the same way among drawn marks (pool). Until then "the readable alphabet writes half of the book" is a description, not a finding about the wheel.

**The break at `ch` does not rest on the marks** (the same computation as `without`, marks at 30 drawn places): for the readable alphabet and for the program from line 5 `ch` is the sign with the largest gain in all 30 draws; the readable alphabet `ch` +148 on average (+109 to +170), next `e` +44 (+6 to +94), `q` +22, `t` +18; the program from line 5 `ch` +125 (+96 to +134), `e` +52. Pieces cut from rings 1, 3 and 4 at places given by the signs of the row therefore do not supply `ch`, wherever the marks lie: it is a property of the content of the rings against the text (the wheel has `ch` in 6 places, the text 382×). The computation is so far only in the wheel agent's chat (a probe over `dial_sweep.py`), with no command in the repo.

**Growth by one step, result** (pool, 100 parts, `data/checkpoints/dial_sweep_grow_*.json`; `dial_sweep_grow_run.txt`, `dial_sweep_read_grown_run.txt`, `dial_sweep_without_grown_run.txt`). From 1,159 seeds came 748,714 procedures with one further part, 682,940 write more words than their seed. "Distinguished" here is the smaller of the two numbers (letters with an own piece, share of own pieces).

| words of the pages at least \ distinguished at least | 0 | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| 0.5 | 682,940 | 681,751 | 479,114 | 66,899 | 0 |
| 0.7 | 43,189 | 42,686 | 40,101 | 767 | 0 |
| 0.8 | 1,145 | 799 | 21 | 0 | 0 |
| 0.9 | 352 | 6 | 0 | 0 | 0 |

The most of both at once 0.724 (before growth by the same stricter measure 0.505). The best procedure `1.4.110.35+60`: 783 of 1,082 words, a letter can be written at 0.96 of positions, 0.94 of letters have an own piece, own pieces 0.73. A word begins with a letter of ring 4 and after it either the start of an item of ring 1 before the mark `x` r4:14 is copied (25 pieces: `d daii dara dd de dka dshd dy dyd k karo o ok okee opaii ot pch qok rked s sal sh shk soe soefche`), or the start of an item of ring 3 before the mark `171'` r4:17 (53 pieces, among them `ch che ched cheda chet`, `dk dke dked dkeda`, `lk lke lkee lkeeo`, `of ofch ofche`, `ok oke okee okeeo`, `ot ota ote`, `sh she`, `t tch tcho`); after a letter of ring 3 the end of an item of ring 3 after the fixed mark `169v` of the row (28 pieces: `aiin ar aro dal dar edaiin eeodal eod es ey f fchey iin in kedar keeod l o ol or os r ro s tal tey ty y`). The added step is for all the best of the same kind: starts of items of ring 3, and those carry `ch`.

After growth `ch` is not the break (removing `ch` +14, `e` +55, `d` +20, `k` +17). The 299 unwritten words are led by `cheky`, `otchedy`, `otchdy`, `qokchdy` (4 each), `cheedy`, `sheedy`, `otchy`, `chokchy` (3 each), `oteedy`, `qokeedy`, `qotedy`: `ch` in the middle of a word after another start and the endings `-edy` / `-eedy`, which the wheel does not have as an end of an item (it has `-eody`; the same on 11 Nov, I310).

**What growth is and is not.** A grown procedure is "start of a word of the wheel + end of a word of the wheel" with letters assigned to signs of the row. That most words of the book can be assembled this way is an old wall (the words of the book arise from the items of the wheel, the book carries the fingerprint of the wheel, I295); new is only that readability remains in the process. Whether that readability rests on special signs as marks, the null of marks will say; until then I do not launch another generation of growth, each only approaches the free shape.

**The null of marks over the whole shape, result** (pool, 5 draws × 200 parts, `data/checkpoints/dial_sweep_null{1..5}_*.json`; `dial_sweep.py against checkpoints/dial_sweep_0*.json checkpoints/dial_sweep_null*_*.json > …/dial_sweep_against_run.txt`). Each draw is the whole shape again (4,198,400 procedures) with all marks at angles drawn uniformly along the ring; both sides measured by letters with an own piece.

| | wheel as it is | draw 1 | draw 2 | draw 3 | draw 4 | draw 5 |
|---|---|---|---|---|---|---|
| write the start of line 5 | 107,753 | 111,708 | 103,068 | 100,753 | 106,483 | 105,796 |
| words ≥ 0.3, distinguishable ≥ 0.9 | 681 | 1,088 | 1,298 | 1,102 | 1,755 | 1,001 |
| words ≥ 0.5, distinguishable ≥ 0.5 | 14,717 | 15,994 | 15,457 | 14,663 | 17,107 | 13,834 |
| words ≥ 0.5, distinguishable ≥ 0.7 | 2,267 | 2,825 | 4,550 | 1,942 | 4,195 | 2,344 |
| words ≥ 0.5, distinguishable ≥ 0.9 | 15 | 13 | 52 | 5 | 60 | 7 |
| words ≥ 0.7, distinguishable ≥ 0.5 | 0 | 0 | 2 | 8 | 11 | 0 |
| the most of both at once | 0.658 | 0.658 | 0.658 | 0.658 | 0.658 | 0.658 |
| the most distinguishable at words ≥ 0.5 | 0.941 | 0.912 | 0.971 | 0.941 | 0.941 | 0.912 |

The real wheel lies in no row above the draws; in most rows it is inside their range or below it. The special signs of the wheel (beaks, `x`, 169v, 170, 171, 171', 172) as setting marks and knives therefore give nothing in this shape that a mark anywhere on the disc would not give. "The readable alphabet writes half of the book" is a property of the content of the rings and of the row (the words of the book arise from the items of the wheel, I295), not of the marks. The same holds for growth: it stands on the same alphabets.

**What holds after the null.** (1) The shape "two rotating discs, the mark of each on the sign of the letter (any copy), one knife and one kind of piece per disc" does not write the pages and its readable alphabets are not given by the marks: ne, with a null. (2) The break at `ch`: pieces cut from rings 1, 3, 4 at places given by the signs of the row do not supply `ch`, wherever the marks lie (30 of 30 draws); starts of items of ring 3 supply it at the start of a word, in the middle of a word not. (3) The endings `-edy` / `-eedy` the wheel does not have as an end of an item. (4) The position from the previous word restricts nothing in this shape.

**Limits of the null.** Five draws; only the angles of marks are drawn, the content of the rings and the row stay; measured by letters with an own piece (`apart`), because the first batch of the real wheel was made before the stricter number `sure`.

**Correction to "The order of words plays no role" (21:30).** The sentence holds only for procedures that write the start of line 5, and for a specific reason: among those 107,753 there is none whose first piece of a word is cut by a knife between both rotating discs (26,713 have such a knife, but always only at the second disc in a word, when both discs are freshly set). The words of line 5 begin with `q`, `q` is on the wheel only in `qokar` on ring 1, and ring 1 stands, so the first piece depends on one disc. About the shape in general it says nothing: a procedure whose first piece of a word would depend on the position of the second disc from the previous word is not in that set, because it would not write line 5. A consequence (the wheel agent's reading): none of the procedures that write line 5 can make a seam between words, and the book has a seam (I90, I145); the anchor on line 5 and the seam exclude each other in this shape.

**An item of the wheel without one sign** (RemoteFox 8 Nov: "if so, then you skip the sign"; the kind of piece `around` in `box.wheel.dialing`, a probe in the wheel agent's chat). Of 247 pairs (an item of three or more signs, an omitted sign) 50 give a word of the four pages (0.202): `oteeody` → `oteody` 3×, `oteedy` 2×; `tchor` → `chor` 8×; `sheky` → `shey` 7×; `ddal` → `dal` 15×; `sar` → `ar` 19×. Words of the text of the same lengths instead of items give 0.219 (1,000 draws, 5 % to 95 %: 0.182 to 0.263; 786 draws the same or more). Nothing above the null: here too only what is seen is that the book carries the fingerprint of the wheel (the words of the book arise from its items). Adding this kind of piece to the best grown procedure: 783 → 825 words, own pieces 0.73 → 0.80 (for comparison the whole item 845 words and 0.36, the sign under the mark 1,064 words and 0.30).

**Procedures in which the position from the previous word reaches into the next word** (pool, 120 parts, ~20 core-hours, `data/checkpoints/dial_sweep_chain_*.json`; `dial_sweep.py jobs --chained --parts 120`, `dial_sweep.py chained checkpoints/dial_sweep_chain_*.json --show 12 --deals 40 > …/dial_sweep_chained_run.txt`). The part of the shape that the anchor of line 5 excluded entirely (correction above): the first piece of a word is cut by a knife between both rotating discs. Without the anchor; 2,880 triples (marks, first disc, such a part of the first disc), each with every part of the second disc. The task keeps a procedure that writes at least 0.2 of words and in which the position forbids at least one word (it can be written from a free position, not from the one where the word before it ended), and counts for it the words in a row on five texts in which the words of each page are dealt anew along its lines. The threshold 0.2 and five dealings are the wheel agent's choices.

| | procedures |
|---|---|
| tried | 933,120 |
| writes fewer than 0.2 of words | 397,867 |
| writes more and the position forbids nothing | 524,182 |
| writes more and the position forbids at least one word | 11,071 |

For those 11,071 the position forbids at most 12 words of 1,082 (median 1, nine in ten at most 3). Words in a row, text minus the mean of its five dealings: median −0.8, least −6.0, most +2.0. The text above all five dealings for 46 procedures, below all for 3,840; under exchangeability both would be at most around 1,845 (ties lower the count). Where the position forbids at least 5 words (253 procedures), the text is above the dealings for none and below them for 180; at least 10 words (7 procedures): below the dealings 6. Twelve procedures with the text most above the dealings, recomputed on 40 further dealings: the same or more words in a row than the text are given by 7 to 18 dealings of 40.

The shape therefore does not see the order of words in the direction of the text: ne. The procedures share pieces (the same knife with a different part of the second disc), so the counts are not a test of each separately.

**What those procedures go against** (`dial_sweep.py chained … --forbidden 40`, the end of the printout `dial_sweep_chained_run.txt`; `dial_sweep.forbidden`, `neighbours`). For the 40 procedures with the text most below the dealings the position forbids almost only one kind of neighbourhood: a word in `-l` before a word in `sh-` (`dalal | shedy`, `dal | shedy`, `ol | shedy`, `olol | sheol`, `shdol | shey`, `dal | shol`, `sheodal | sholdy`, `okeal | sheody`); the same word twice among the 299 forbidden neighbourhoods is not there even once. Of the 299 forbidden neighbourhoods 264 are of the kind `-l | sh-`; the text has it on four pages 22× against 15.8 in the dealings (40 dealings, the same or more 2). The second kind, `-y | sh-` (26 forbidden), the text has, conversely, sparser than the dealings (26 against 42.7). The seam is visible on those pages directly too (a computation in the wheel agent's chat, 200 dealings, no command; the table of the seam itself is I90, I145 and is not recomputed): `-y | q-` 69 against 42.1 (0 of 200), `-r | sh/ch-` 75 against 48.8 (0 of 200), `-y | sh/ch-` 81 against 96.2 (198 of 200). Knives between the rotating discs in this form do not make the seam. In the whole shape every piece has its own letter and that is free; a seam would be made only by a step where one setting gives the end of one word and the start of the next (the wheel agent's hypothesis, not tried).

**Distinguishability of letters is not readability of words** (22:15; `dial_sweep.py readings --keys 1.4.110.35+60,15.4.183.66,5.3.19.86 [--either] [--on sign]`, `dial_sweep_readings_run.txt`; `dial_sweep.readings`). The numbers `apart` and `sure` above say that a letter has somewhere a piece that another letter does not write. Directly computed, in how many ways the reader with the wheel reads a word (a reading = a sequence of signs of the row under the marks, marks on the middles of signs, the discs alternate starting from either):

| procedure | writes words of 1,082 | of them with a single reading | median readings per word |
|---|---|---|---|
| program from line 5 `5.3.19.86` | 205 | 0.278 | 2 |
| the "readable alphabet" `15.4.183.66` | 412 | 0.243 | 4 |
| the best after growth `1.4.110.35+60` | 607 | 0.099 | 18 |
| the same, mark anywhere on the sign | 850 | 0.000 | 104 |

When a word always begins with the same disc, as the shape of the batches has it (without `--either`): 173 / 350 / 546 words, with a single reading 0.382 / 0.291 / 0.053, median 2 / 2 / 28. The word "readable" for the alphabets above therefore means only distinguishability of letters one by one; word by word none of them reads unambiguously, and the more words a procedure writes, the more readings each has. It does not change the conclusion about the shape, it strengthens it.

From probes outside the repo (`~/.cache/fable_kola/2026-11-13_readable/order_probe.py`, `order_rule_probe.py`, `rewrite_probe.py` and their printouts; they have no command in the repo, into FAKTA only with one): (1) strict alternation of discs after a letter is the wheel agent's choice and costs words: the best grown procedure writes with alternation from either disc 850 words, with any disc after any 983 (0.909), but only 21 of 983 have a single order of discs. (2) An order determined by the state of the wheel (the next disc depending on whether a sign lies under the mark on the ring it cuts; 215 conditions × 4 forms; RemoteFox 8 Nov 10:42:51, L16) gives a median of 965 words and a ceiling of 983; the same condition turned against the wheel gives the same (20 turns of 20). The position of a disc is given by the letter and that is free without a key, so a condition on the position can always be satisfied: a rule of choice by the state of the wheel cannot be refuted or selected on this layer. (3) A rewriting rule between a piece of the wheel and the text: none stands out; `ch` replaced by any sign helps similarly (`d` 198, `s` 164, `y` 162, `o` 157 words of 323), `-eody` → `-edy` (28 words) is not above `-eydy` (39) or `-esdy` (25); between `k` and `ch` or `q` and `o` inserting any sign helps equally (28 words for each of eight), which is the parity of the alternation of discs, not a missing sign.
