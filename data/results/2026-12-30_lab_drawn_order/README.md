# drawn_order: four rings in the drawn order, 2 and 4 as written, 1 and 3 with unknown inscriptions (CP-SAT)

```toml
date = "2026-12-30"
name = "lab_drawn_order"
family = "astrolab_lab"
what = "Four rings in the order they are drawn on f57v: rings 2 and 4 carry their items as drawn, rings 1 and 3 have as many places as drawn (51 and 31) and their items are picked by CP-SAT. A word is one item from each ring used, from the outside inwards; the cell one-item-per-ring-in-the-drawn-order-rings-2-and-4-as-drawn."
question = "Does the text want its single signs where the drawing has them, second and fourth from the outside? (A word with a gallows by a bench wants one more sign for the middle than three rings hold, run wheel_residue.)"
measure = "Words of the clean prose (f66r, f85r1) with exactly one reading, and the same wheel on the rest of the B prose (ZL, IT)."
null = "The same four rings in each of the 23 other orders, the same solver and the same count."
control = "Text written by a hidden wheel of one order (637 words, every one with a single reading), fitted in all 24 orders: hidden 1-2-3-4 comes first with 637 and the second has 538; hidden 2-3-1-4 has 637 and the second 570. The real text has no such gap (536, 528, 528, 525, 514). Reversibility: what the reader finds the writer writes again (assert over all words of every fit)."
script = "data/results/2026-12-30_lab_drawn_order/machine.py"
verdict = "no"
result = "The drawn order 1-2-3-4 comes only fifth with 514 single-reading words of 637 (first 2-3-1-4 with 536; the hidden orders of the control stand 67 to 99 words apart, the real text 8), so the drawn order is not picked by the text; the extra sign of the words with a bench gallows is not taken from the row at the drawn place (the fourth ring does not write those words)."
facts = []
scripts = ["data/results/2026-12-30_lab_drawn_order/machine.py"]
files = ["data/results/2026-12-30_lab_drawn_order/run.txt", "data/results/2026-12-30_lab_drawn_order/wheels/"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_drawn_order), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It loads code of `2026-12-30_lab_wheel_residue` (which reaches `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/` through the loaded runs). The fitted wheels are in `wheels/` (30 small JSON files). Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `one-item-per-ring-in-the-drawn-order-rings-2-and-4-as-drawn` - proposed to be excluded (`f66r.54`, `f66r.73`)

**Question.** A word with a gallows by a bench wants one more sign for the middle than three rings hold (`wheel_residue`). On f57v single signs stand on two rings: ring 2 is the row, ring 4 is single signs except for five words; both carry gallows, neither carries a bench. Does the text want its single signs where the drawing has them, that is second and fourth from the outside? Rings 2 and 4 carry the items from the drawing, rings 1 and 3 have as many places as drawn (51 and 31) and CP-SAT picks their items. A word is one item from each ring used, from the outside inwards; the writer writes from the places under the thread, the reader looks them up backwards, and a word counts if it has exactly one reading.

**Detail.** `f66r.54` `qokeeody`: the wheel in the drawn order reads it through all four rings, `qo` (1) + `k` (row) + `eeod` (3) + `y` (4), and `qokar` as `qo` + `k` + `ar` (4). But the same wheel fitted without the words with a bench gallows does not write `chckhedy` from `f66r.73`, and the order 2-3-1-4 reads `f66r.54` equally well (`qok` + `eeod` + `y`).

**Numbers** (words with a single reading; null of the same freedom = the same four rings in 23 other orders):

| order from the outside in | clean prose (637) | rest of B, ZL (22,504) | rest of B, IT (22,151) |
|---|---|---|---|
| 2-3-1-4 (first) | 536 | 16,618 | 16,669 |
| 2-1-3-4 | 528 | 16,251 | 16,284 |
| 3-2-1-4 | 528 | 15,796 | 15,819 |
| 4-1-3-2 | 510 | 15,658 | 15,709 |
| **1-2-3-4 (as drawn), fifth** | 514 | 15,600 | 15,583 |
| 1-4-2-3 (last) | 437 | 13,072 | 13,048 |

**Control.** A text written by a hidden wheel of one order (637 words, each with a single reading), fitted in all 24 orders: hidden 1-2-3-4 comes first with 637 and the second has 538; hidden 2-3-1-4 has 637 and the second 570. The real text has no such gap: 536, 528, 528, 525, 514. Reversibility: what the reader finds, the writer writes again (assert over all words of every fit).

**Words with a bench gallows whole** (wheel fitted without them, rest of B ZL, types): drawn order 10 of 293 (written form 35 of 586), 2-1-3-4 41, 2-3-1-4 57, 3-2-1-4 none; of ordinary types the same wheels write 1,253 to 1,339 of 3,723.

**Reading.**
- The drawn order as a program "one item from every ring from the outside inwards" is not picked by the text, and no other order is either: the planted text has a gap of 67 to 99 words, the real one 8.
- The extra sign of the words with a bench is not taken from the row at the drawn place: the fourth ring does not write those words.
- Only one thing agrees with the drawing: ring 4 innermost. The first three orders have it so, and in all four pairs where rings 2 and 4 merely swap places, ring 4 inside wins (they differ mainly in `aiin` and `ar`). Without a sharp winner this does not carry the cell.

**Limits.** The fits are not proven best (upper bounds 546 to 570). Rings 1 and 3 are free regardless of what is drawn on them. A piece is a whole item. Outside rings 2 and 4 the "wheel" is a machine with inscriptions from the solver, not f57v; the order is tried here only on those two copied rings.
