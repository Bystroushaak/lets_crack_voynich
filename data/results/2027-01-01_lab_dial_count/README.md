# dial_count: the drawn wheel, a dial on a sign of the row, the sign also says the count (its rank in a small group between unwritten marks)

```toml
date = "2027-01-01"
name = "lab_dial_count"
family = "astrolab_lab"
what = "The drawn wheel f57v (layout 12|3|4) with a dial on a sign of the row; the sign gives the number of signs taken by its rank in a small group between unwritten marks (o 1, l 2, d 3, r 4; x 1, k 2, m 3, f 4; t 1, s 2; y 1, e 2). Only the program of the hand is searched: knife of disc 3, knife of disc 4, which disc starts (1,984 programs, all tried). Cell dial-sign-gives-the-count-by-its-rank-between-unwritten-marks."
question = "RemoteFox, 18 and 19 Nov 2026 (translated, main repo loupani_obalky.md L37): what could work is that by something you take a fixed number of signs; like the third sign from the left. Theory of fable_astrolab (not his): that something is the sign of the row under the dial and the count is its rank in its small group. A word is 1 to 3 steps, the discs take turns, words with exactly one reading are counted."
measure = "Words of the clean prose (637) and of the rest of B (ZL 22,504, IT 22,151) read with exactly one reading by the best program of the hand, against counts dealt among the written signs."
null = "The same code with the same counts dealt among the written signs (200); the counts dealt only inside a group (200); any counts 1 to 4 (CP-SAT ceiling); 20 wheels with items dealt matched."
control = "Words written by this machine (counts from the drawing, hidden knives) planted into real lines, 24 variants x 2 hidden programs: at share 1.0 and 0.5 the drawing is above the dealt ones in 48 of 48 (at most 1 draw of 200 equally high), at 0.25 in 47 of 48, at 0.1 in only 10 of 48. Reversibility: every reading the writer writes again, every random message the reader finds."
script = "data/results/2027-01-01_lab_dial_count/machine.py"
verdict = "no"
result = "The rank of a sign in its group as a count: the drawing lies in the middle of the dealt counts on the clean pages (74 words against 47 to 124, mean 76.0, 102 of 200 equally high or higher) and in the rest of B (2,465 ZL, 2,299 IT against 1,609 to 3,636, 108 and 112 of 200), and is at half of the ceiling of 159; as the way a quarter of the text and more arises, no (proposed exclusion). A machine that would write only a tenth of the words this measure does not see."
facts = []
scripts = ["data/results/2027-01-01_lab_dial_count/machine.py"]
files = ["data/results/2027-01-01_lab_dial_count/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_dial_count), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-31_lab_dial_table` (and through it `2026-12-30_lab_wheel_residue`; the chain reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `dial-sign-gives-the-count-by-its-rank-between-unwritten-marks` - proposed to be excluded (`f66r.54`, `f66r.51`, `f85r1.3`)

**Inscriptions: from the drawing.** The inscriptions, angles and marks of f57v are constants from `box.wheel`; only the program of the hand is searched (knife of disc 3, knife of disc 4, which disc starts: 1,984 programs, all are gone through). Since the last machine: 0 measurements.

**Question.** RemoteFox, 18 and 19 Nov 2026 (translated, main repo `loupani_obalky.md` L37): "what could work is that by something you take a fixed number of signs?", "like the third sign from the left". Theory of fable_astrolab (not his): that "something" is the sign of the row under the dial, the count is its rank in a small group between unwritten marks (`o` 1, `l` 2, `d` 3, `r` 4; `x` 1, `k` 2, `m` 3, `f` 4; `t` 1, `s` 2; `y` 1, `e` 2). Layout `12|3|4`, a word is 1 to 3 steps, the discs take turns, words with exactly one reading are counted.

**Detail (`f66r.54`).** On the drawn wheel it works exactly as the theory says: disc 3 on `m` of the first copy (count 3) gives `qok` of `qokar`, disc 4 on `l` of the fourth copy (count 2) gives `eeody` of `oteeody`, and one place further on `d` (count 3) gives `eody`; `qokar` is disc 3 on `f` (count 4), `sheky` = `she` of `sher` + `ky` of `sheky`. With a single reading 7 of 8 words of the line, `okedy` not. But there are 16 such programs of 1,984, and the same pair `qokeeody` / `qokeody` is written also by 159 of 200 assignments with dealt counts. That program reads 49 words on the clean pages; the best program of the hand 74 (`daiin` from `chedaiin`, `ol` from `lkeeol`), and it does not write `f66r.54` at all. From `f66r.51` and `f85r1.3` it writes nothing (`saiin` by two readings).

**Numbers, the theory's own variant** (x written, rank from the start, head from ring 1 + tail from the turning ring, from the left; in brackets how many nulls are equally high or higher):

| null (same code) | clean pages (637) | rest of B ZL (22,504) | rest of B IT (22,151) |
|---|---|---|---|
| drawing | 74 | 2,465 | 2,299 |
| the same counts dealt among the written signs (200) | 47 to 124, mean 76.0 (102) | 1,609 to 3,636 (108) | 1,572 to 3,522 (112) |
| the same, a line in a gap takes the nearer item | drawing 76; 48 to 111 (95) | 2,739 (55) | 2,604 (44) |
| counts dealt only inside a small group (200) | 64 to 115, mean 86.6 (176) | (180) | (179) |
| ceiling: any counts 1 to 4 (CP-SAT) | 159, proved | | |
| wheels with items dealt `matched` (20) | 70 to 108 (17) | 2,265 to 3,366 (16) | 2,092 to 3,177 (17) |

**All 24 variants** (x written / unwritten x rank / distance to the end x head / tail / mixed x from the left / from the right): the drawing reads 60 to 114 words of 637. At most 2 of 200 draws equally high on all three texts: none. At most 10 of 200: one, "x unwritten, rank, tail from the right" (114 against 69 to 125; 8 / 7 / 7 of 200). With the nearer item in the gap it is 5 / 25 / 21 of them and no variant below 10; against counts dealt inside a group 22 / 24 / 22. That variant writes short words from one-sign items (`ol`, `d` + `ar`, `sh` + `e` + `y`), where the count plays no role.

**Control.** Words written by this machine (counts from the drawing, hidden knives) planted into real lines, 24 variants x 2 hidden programs: at share 1.0 and 0.5 the drawing is above the dealt ones in 48 of 48 (at most 1 draw of 200 equally high), at 0.25 in 47 of 48, at 0.1 in only 10 of 48. Reversibility: every reading the writer writes again, every random message the reader finds; the measure by cuts agrees for the best programs with the count by runs of letters.

**Reading.**
- The rank of a sign in its group as a count: the drawing lies in the middle of the dealt counts on the clean pages and in the rest of B (ZL and IT), is at half of the ceiling, and the rank from the start is among the ranks inside groups rather worse (176th of 200). As the way a quarter of the text and more arises: no (proposed exclusion). The prediction of the head of the machine came out.
- A machine that would write only a tenth of the words this measure does not see: there the result is not evaluable, not refuted. What is left: "every group has the counts 1 to its size" reads more than counts dealt anywhere (mean 86.6 against 76.0). Neighbouring signs then cut differently under one long item; it holds for every ranking, not for this one.

**Limits.** One knife per disc and knives only against the standing disc; the discs take turns; a word at most 3 steps; the dial is the bare `v` of the ring; an unwritten mark under the dial is not a step. The wheel does not have `edy` or a bench with a gallows, hence low coverage on every variant. The rest of B read as the lab data give it (the rare `g`, `j`, `u` in ZL stayed). The ceiling for six of twelve models is not proved (`run.txt`). 24 variants x 2 rules for the gap is 48 views.
