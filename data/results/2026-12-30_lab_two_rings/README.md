# two_rings: two rings against each other, inscriptions unknown (CP-SAT)

```toml
date = "2026-12-30"
name = "lab_two_rings"
family = "astrolab_lab"
what = "Two rings of 36 places under one thread, inscriptions unknown (CP-SAT); a word is an outer item, an inner item, or an outer item followed by the inner item under the same thread. The program says how far the inner disc may turn between neighbouring words (held for the line, fixed step after every word, learned K turns, free). Cells two-rings-one-thread-turn-held-for-the-line (proposed to be excluded) and two-rings-one-thread-fixed-step-after-every-word (added, open)."
question = "RemoteFox, 30 Dec 2026: the whole wheel should be a model inside the solver, not a table. The drawn inscriptions do not write the text (I296, I302, I307), so they are the unknown here. Does a turn of the inner disc held for the line, or a fixed step after every word, write the text?"
measure = "Number of words of the clean prose (f66r, f85r1; 637 words, 68 lines) the best wheel writes, CP-SAT places the items, an independent reader recounts the words; floor: a wheel of whole words only (72 most frequent words write 283; any turn 478)."
null = "The words of each page dealt among its lines (lengths of lines kept), solved by the same code."
control = "A text written by a hidden wheel comes back whole for the held turn and for the fixed step (637). Failed: place o there, back, or nothing (238 of 637) and two learned moves (176), about which the run says nothing. A hidden wheel that wrote only half of the words is not found by the procedure (218 against 370, dealt 216); a quarter 256 against 249 (dealt 248)."
script = "data/results/2026-12-30_lab_two_rings/machine.py"
verdict = "no"
result = "A turn held for the line writes 286 of 637 words against 282, 289 and 283 for the dealt text, a fixed step after every word 223 against 221, 235 and 213 (floor 283): the wheel found writes no more than a list of words and it does not matter which words stand together in a line, so the held turn as the way the whole text arises is excluded for any inscriptions; the fixed step stays open because the solver stayed below the floor."
facts = []
scripts = ["data/results/2026-12-30_lab_two_rings/machine.py"]
files = ["data/results/2026-12-30_lab_two_rings/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_two_rings), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_table_size` (which imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`). It needs CP-SAT (ortools), which the project venv does not have (recipe in the head of `machine.py`).

**Cells:** `two-rings-one-thread-turn-held-for-the-line` - proposed to be excluded (`f66r.54`; prose of f66r and f85r1 whole); `two-rings-one-thread-fixed-step-after-every-word` - added, open

**Question.** RemoteFox, 30 Dec: the whole wheel should be a model inside the solver, not a table. The drawn inscriptions do not write the text (I296, I302, I307), so they are the unknown here. Two rings of 36 places, one thread. A word is an item outside, an item inside, or an item outside followed by an item inside under the same thread. The program says how far the inner disc may turn between neighbouring words; every line starts at a turn of its own.

**Detail.** `f66r.54`: the wheel found writes `qokeody` as `qok` + `eody` (turn 11), `qokar` and `okedy` as whole items. It does not write `qokeeody`, `sheky` and `kodary`. At one turn there is a single ending against `qok`; `qokeeody` next to `qokeody` needs the disc turned, or a choice of the sign under the thread.

**Numbers** (637 words, 68 lines; CP-SAT searches, the reader recounts the words; the best wheel is not proved):

| program | text | words of the page dealt among lines | planted text | planted, dealt |
|---|---|---|---|---|
| turn held for the line | 286 | 282, 289, 283 | 637 | 165 |
| fixed step after every word | 223 | 221, 235, 213 | 637 | 150 |

- Floor: the 72 most frequent whole words as items write 283. Without a program (any turn) 478.
- Unseen lines (wheel found on 34 lines, read 34 others): 113 of 325, with dealt words 111 to 118, with any turn 140.

**Control.** A text written by a hidden wheel comes back whole for the held turn and for the fixed step. Failed: "place o there, back, or nothing" (238 of 637) and two learned moves (176); the run says nothing about them. A hidden wheel that wrote only half of the words is not found by the procedure (218 against 370, dealt 216); a quarter 256 against 249 (dealt 248).

**Conclusion.** A turn held for the line as the way the whole text arises: no, for any inscriptions. The wheel found writes no more than a list of words and it does not matter which words stand together in a line. A half share the run does not see, that is not excluded. Fixed step: text as dealt, but the solver stayed below the floor of 283, therefore open.

**Limits.** 36 places, each item once, a piece is a whole item (no cut inside an item and no choice of the sign under the thread), clean prose only, the bench and one stroke undone as in the table. It needs CP-SAT, which the project venv does not have (uv, ortools 9.15; recipe in the head of `machine.py`). The word "wheel" here means a machine with inscriptions chosen by the solver, not the drawn f57v wheel; the run says nothing about f57v.

**Next.** Choice of the sign under the thread, an item on several places, a cut inside an item; a stronger search for movable programs.
