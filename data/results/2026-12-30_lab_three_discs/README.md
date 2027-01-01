# three_discs: three rings, each on its own disc, inscriptions unknown (CP-SAT)

```toml
date = "2026-12-30"
name = "lab_three_discs"
family = "astrolab_lab"
what = "Three rings of 36 places, each a disc of its own, one thread, inscriptions unknown (found by CP-SAT). A word is one to three items under the same thread from the outside inwards; the program is a layout: rings written together (12|3) keep their mutual turn for the whole line, the groups turn freely against each other between words. Cell three-discs-pair-held-for-the-line-third-free."
question = "RemoteFox, 30 Dec 2026 (on the run two_rings): how does a disc rotate, more discs rotate. Which rings keep together during a line?"
measure = "Number of words of the clean prose (f66r, f85r1; 637 words, 68 lines) the best wheel writes per layout; CP-SAT places the items, an independent reader counts the words again. Floor: whole words only as items (108 most frequent words write 335)."
null = "The words of each page dealt among its lines (lengths of lines kept), solved by the same code; with a word repeated in a line kept repeated."
control = "A text written by a hidden wheel under the same layout must come back: only 12|3 passed (637), the other three layouts did not pass and are not judged."
script = "data/results/2026-12-30_lab_three_discs/machine.py"
verdict = "no"
result = "Under the layout 12|3 the wheel writes 564 of 637 words against 536 and 547 for the dealt text, but a later run (held_pair_seam_null, 1 Jan 2027) showed that this lead stood on one fit and disappears against a null that keeps the seam and the paragraph; the cell is excluded in the table. Once one disc turns freely the machine writes almost everything (615 with nothing held) and holding can be got around."
facts = []
scripts = ["data/results/2026-12-30_lab_three_discs/machine.py"]
files = ["data/results/2026-12-30_lab_three_discs/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_three_discs), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_two_rings` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). The verdict `no` is the current state of the cell in `TABLE.toml` (excluded by the later run `2027-01-01_lab_held_pair_seam_null`); the run itself reported it as open. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `three-discs-pair-held-for-the-line-third-free` - added, open (`f66r.68`); later excluded, see the correction below.

**Question.** RemoteFox, 30 Dec 2026, on the run `two_rings`: "how does a disc rotate, more discs rotate". Here every ring is a disc of its own: three rings of 36 places, one thread, inscriptions unknown. A word is one to three items under the same thread, from the outside inwards, a ring may be skipped. The program is a layout: rings written together (`12|3`) keep their mutual turn for the whole line; groups turn freely against each other between words.

**Detail.** `f66r.68` (`sair,ol daiin daiin dal dol cheody dairaly dairal dolar,shy,do{{r|s}}`): at one turn of the pair 1-2, `d` lies against `ol` and `daiir` against `al`; from that come `dol`, `dolar`, `dairal`, `dairaly`, differing only in the item of the free third ring. At least two words share such a held pair in 35 of 68 lines.

**Numbers** (637 words, 68 lines; CP-SAT searches, the reader recounts, the best wheel is not proved):

| layout | text | words of the page dealt among lines | planted text | planted, dealt |
|---|---|---|---|---|
| `12\|3` | 564 | 536, 547; with repeats kept together 541, 536, 533, 531 | 637 | 353 |
| `1\|23` | 553 | 512, 520; with repeats 523, 513 | 383, failed | 352 |
| `13\|2` | 497 | 498, 508 | 385, failed | 358 |
| `123` | 303 | 298, 302 | 184, failed | 173 |

- Floor: the 108 most frequent whole words write 335. Nothing held (`1|2|3`): 615.
- `12|3`: of the 564 words, 112 touch the held pair; 290 are ring 1 + ring 3, which turn freely against each other.

**Control.** Only `12|3` passed (the hidden wheel comes back whole). The other three layouts failed and are not judged.

**Conclusion.** Once one disc turns freely the machine writes almost everything and the holding can be got around: it is the trap I666 inside a model with unknown inscriptions. Still, the text under `12|3` beats the dealt one by 17 to 33 words, and repeating the same word in a line is not the reason. It is carried by twins in a line with a common beginning. Whether different stems of the same line also sit against each other is not separated.

**Limits.** Each item once, a piece is a whole item, 36 places, clean prose only; the turn of the free disc is recognised by the reader only from the fact that the decomposition of the word is unambiguous (not measured). It also runs in the lab venv. The word "wheel" here means a machine with inscriptions chosen by the solver, not the drawn f57v wheel; the run says nothing about f57v. "From the outside inwards" for free rings is only the order of compartments in a word, not a direction of the hand on the wheel.

**Next.** The turn of the free disc word by word is what would carry a message: write it out and ask how many values it takes and whether the decomposition is unambiguous. Fix the anchoring so that the control passes for `1|23` and `13|2`.

**Correction of 1 Jan 2027.** The lead of `12|3` over the dealt text stood on one fit and disappears against a null that keeps the seam and the paragraph: run `2027-01-01_lab_held_pair_seam_null`.
