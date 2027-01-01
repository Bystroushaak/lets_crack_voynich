# self_setting: the drawn wheel with a free thread, the word itself should say where the wheel stands (a reader without a key)

```toml
date = "2027-01-01"
name = "lab_self_setting"
family = "astrolab_lab"
what = "The drawn wheel f57v (layout 12|3|4) with a free thread: a disc is set with its dial on the sign of the row (the letter), a thread is laid anywhere and the start of an item of ring 1 up to the thread and the rest of the disc's item from the thread is copied; the reader finds the thread from the first piece, the turn from the second and the letter under the dial. No table, no key, no state carried between words. Cell word-carries-its-own-setting-free-thread-letter-under-the-dial."
question = "Every link of the setting of one word to the next is closed on the text (held turn, step, position left by the previous word: L29, L30, I316, I319), so the setting must be fresh at every word and the word must carry it itself. Does the drawn wheel let a reader do that, and is the text written like that?"
measure = "Words of the clean prose (f66r, f85r1) the shape writes, and of those the words that read as exactly one letter; over all 18,224 states of the wheel the states whose word reads as one letter and the signs of the row that have one."
null = "200 wheels with the items of rings 1, 3, 4 dealt among places of items with as many signs (matched, marks and so the dials stay)."
control = "Both ways over every state (the reader returns the writer's letter among its letters); a planted text from states that read as one letter is read back whole and correctly on the drawn wheel (637), and on dealt wheels only 94 words correctly (no wheel of 200 more than 163). With own inscriptions on every item all 18,224 of 18,224 states read."
script = "data/results/2027-01-01_lab_self_setting/machine.py"
verdict = "no"
result = "As a cipher without a key the shape exists (the full alphabet on both discs, on every wheel), but the text is not written so: the shape writes 229 of 637 words, the reader gets one letter for 41 of 637 (6 %) and for 5 % of the rest of B, equal to the dealt wheels (41.2, 38 to 50), while a planted text gives 637; the cell is proposed to be excluded."
facts = []
scripts = ["data/results/2027-01-01_lab_self_setting/machine.py"]
files = ["data/results/2027-01-01_lab_self_setting/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2027-01-01_self_setting), author fable_astrolab, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_wheel_residue` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `word-carries-its-own-setting-free-thread-letter-under-the-dial` - proposed to be excluded (`f66r.54`)

**Inscriptions: from the drawing.** Items, signs and angles from `box.sources.wheel`; nothing on the rings is chosen. An exception is the marked control `--unique`.

**Question.** Every link of the setting of one word to the next is closed on the text (held turn, step, position from the previous word: L29, L30, I316, I319), so the setting must be fresh at every word and the word must carry it itself. RemoteFox, 23 Dec (skill `voynich-astrolab`), on the message lying in the movement of the wheel: "i agree with that movement of the wheel, that is my thesis"; that the word then says where the wheel stands is the agents' wording, not his. RemoteFox, 10 Nov (main repo, `dialing.py`): "what if you simply set something (i will say a beak, but maybe it is not a beak ...) on the letter you want to encipher". The plainest connection (the agent's): a disc (`12|3|4`, ring 3 or 4) is set with its dial on a sign of the row = the letter, the thread is laid anywhere, and the start of the item of ring 1 up to the thread and the rest of the disc's item from the thread are copied. The reader finds the thread from the first piece, the turn from the second and the letter under the dial. No table, no key, no state between words. `round_trip_prefix` from the pool had the line of the cut on a mark, that is on a letter; it did not have a free thread. It extends I335.

**Detail.** On `f66r.54` `qokeeody` and `qokeody` read as the same letter: `qok|ar` + `ot|eeody` and `ote|eody`, turn -29.8 deg and -31.0 deg, the dial of disc 4 on `@170`. Four words of the line would be four times one letter. But `qokar` has four possible letters, `sheky` and `okedy` three, `kodary` the shape does not write; `daiin` stands for 22 letters, `ol` for 30, `dar` for 27.

**Numbers** (clean prose 637 words; dealt wheels = 200 draws `matched`, marks and dials stay):

| | writes | reads as one letter | the same on dealt wheels |
|---|---|---|---|
| front from ring 1, pieces from 1 sign | 229 | 41 | 41.2 (38 to 50) |
| front from ring 1, pieces from 2 signs | 85 | 56 | 56.2 (56 to 63) |
| mirrored (front from the disc), from 1 / from 2 | 230 / 79 | 11 / 10 | 12.7 / 11.0 |
| rest of B, ZL 22,504 / IT 22,151 words | 7,501 / 7,551 | 1,164 / 1,179 | 1,182.6 / 1,198.9 (50 draws) |
| planted text (637 words from states with one letter) | 637 | 637, correct letter 637 | 634.2; correct letter 94.3 (47 to 163) |

There are 18,224 states of the wheel, 4,120 of them read as one letter (dealt 4,173) and every sign of the row on both discs has them (17 and 17). A wheel with an inscription of its own on every item: 18,224 of 18,224.

**Control.** There and back over all states: the reader always returns the writer's letter among its own. The planted text is read whole and correctly on the drawn wheel; on the dealt wheels 94 of 637 words correctly (no wheel of 200 more than 163). The control with own inscriptions shows that the ceiling is made by repeated pieces. The prediction of the head (a third written, about 40 readable, the drawn wheel in the middle of the dealt ones) came out.

**Reading.**
- As a cipher without a key the shape exists: from the states whose word stands on the wheel only once, the full alphabet on both discs goes, on every wheel.
- The text is not written like that: the shape writes a third of the words and the reader gets one letter for 41 of 637 (6 %), in the rest of B for 5 %. A planted text gives 637. Proposed exclusion.
- The count "reads as one letter" does not distinguish the drawn wheel from the dealt one even for the planted text (634 of 637): a word that is on the wheel once is on every dealing once. The judgement therefore stands on the planted text, not on the null; the position of the inscriptions is seen only by "correct letter", and for a real text we do not know it.

**Limits.** Exactly two pieces (a whole item alone, three pieces from two discs and `-edy` glued by signs the shape does not have). The dial is the bare `v` of the ring; the letter is the nearest sign of the row, without a half-place tolerance. The reader does not know which disc wrote (with that: 52). **Next.** The same with three pieces (two letters per word) would write more and read still worse; I am not building it.
