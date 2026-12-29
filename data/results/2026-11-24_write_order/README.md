# 2026-11-24 write_order

```toml
name = "write_order"
date = 2026-11-24
what = "S9 (heretic K2): the row as the order of writing; the signs of a word go ascending by the row read from a chosen start, where the order returns, one went over to the next copy of the row"
question = "Does a word ascend by the f57v row more than by random orders of 17 signs, when the start of the row is chosen (17 rotations)? Is the f57v row among the best orders? Do the returns fall on a space or on joints of pieces of the wheel (I347, I348)?"
measure = "A word as its signs of the row (other units left out, a repeated sign left out); A = share of neighbouring pairs that ascend from the start; passes = 1 + returns. A of the best start."
null = "4,000 random orders of 17 signs × 17 starts per line; corrected: the best start of the f57v row against the best start of each order (z, p); uncorrected: start `e` against random orders from the place `e`"
control = "registration box.control beforehand (sha 7eb3211b…, 04:52:48Z), rule z >= 3 for the canon, 16=e; plant: words of ZL A / B, the signs of the row of each word dealt at random into as many passes as the word has under the f57v row, each pass ordered by a SECRET order with a random start: z 3.0 to 4.0, 10 of 10, the ascent finds the secret order in 3 of 4 (the fourth with an equal A); negatives: unplanted text 0 of 10, each word with its own order 0 of 10; passed. A power probe with a plant cut by the returns of the f57v row failed (2 of 10), see changes in the registration"
script = "workbench/b0/2026-11-24_znak/write_order.py (common.py); items of the wheel ring_items_order.py"
commit = "see git log"
verdict = "weak: after the correction for the selection of the start from 1.2 to 1.7 (p 0.013 to 0.12), power at half the effect 0.03 to 0.14; the row of f57v is not among the best orders (the climb finds 0.74 to 0.87 against 0.73 to 0.76); the start `e` is always the best for the row of f57v"
result = "canon, 16=e: A from `e` his pages / A / B 0.740 / 0.726 / 0.755, null of the best start 0.628 / 0.639 / 0.641, z 1.60 / 1.66 / 1.34, p corrected 0.041 / 0.013 / 0.065, uncorrected from `e` 0.017 / 0.0017 / 0.0067; passes per word 1.49 / 1.43 / 1.46; return at a joint of pieces of the wheel 0.71 / 0.69 / 0.56 against the ascent 0.25 / 0.23 / 0.27 (random orders difference 0.23 / 0.24 / 0.15, z 2.0 / 1.7 / 1.1); items of rings 1, 3, 4 alone: 0.680 against 0.588 ± 0.051 (153 of 4,000)"
facts = ["I381"]
files = ["write_order_run.txt", "ring_items_order_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree znak_1124), 24 Nov 2026"
```

**Question.** The wheel agent (`odstup.md`, S9) at his instruction on 24 Nov 2026: "don't go in just one direction, make sure they all get tried". The heretic's hypothesis after looking: ascending pairs 0.812 (14 of 3,000 random orders), passes 1.61, a start chosen from 11 rotations, after correction p ~0.05 to 0.08. The b0 probe from 20 Nov (`workbench/b0/2026-11-20_row_sweeps/` in the branch `b0`, start `o`): 6 to 10 % of random orders as good.

**Result.**

- **Weak.** The uncorrected number of the heretic repeats (from `e` in A 0.0017, that is around the 7th of 4,000), but the start was chosen: after correction for 17 starts z 1.3 to 1.7 and p 0.013 (A), 0.065 (B), 0.041 (his pages). Hands 1 / 2 / 3: p 0.015 / 0.080 / 0.069. Planted text written exactly by the hypothesis gives z 3.0 to 4.0, so at half effect the test has a power of only 0.03 to 0.14: "ne" does not follow from it.
- **The f57v row is not among the best orders.** The ascent finds in A 0.736, in B 0.866 against the row 0.726 and 0.755. The distance of the found orders from the row is 0.25 to 0.48 of pairs reversed, where 0.5 is chance. The best order in B (canon, 16=e): `o l … t r f/p k e d s … y m`. It is the shape of a word (prefix `o`, gallows, `e`, `d`, ending `y`), not the row.
- **Start `e`:** for the f57v row the best start at 16=e is always `e` (place 16), at 16=c always `o`. The heretic's choice thus fits the data, but it is a selection.
- **Where the order returns.** Across a space the row continues upward only in 0.11 to 0.23 of cases, less than for random orders (z −0.6 to −1.9): a space is mostly a return. A return inside a word falls on a joint of pieces of the wheel (`windows.fewest`, I348) in 0.69 (A) and 0.71 (his pages), the ascent only in 0.23 to 0.25. For random orders the difference is 0.24, z +1.7 to +2.0; in B 0.56 against 0.27 and z +1.1.
- **The items of the wheel themselves ascend by the row from `e` equally weakly** (0.680 against 0.588 ± 0.051, 153 of 4,000, only 100 pairs). The ascent of the text can thus be inherited from the words of the wheel from which the book copies (S3).

**Sample f66r.54** (`qokeeody`): signs of the row `o k e o d y` (`q` outside the row); from `e` they have the order `o`=2, `k`=8, `e`=0, `o`=2, `d`=4, `y`=16, so `o k` ascends, `k→e` is a return, `e o d y` ascends: two passes. The return `k|e` falls exactly on the joint of pieces `qok|eeody` (I290, I348).

**New hypothesis from the anomaly.** A return of the row sits on a joint of pieces of the wheel more than a random order would give (A z +1.7, his pages +2.0), and the items of the wheel themselves ascend like text. Hypothesis: the ascent is not the order of writing, but an imprint of the inner order of the items of the wheel. A piece copied from one item ascends, because the item ascends; at the joint of two pieces the order breaks. To try: the ascent inside pieces (`fewest`) against the ascent at joints, with a null of the wheel dealt `matched`.

**Axes decided by the subagent (not him):** a repeated sign left out (not a return); `f`/`p` one place; place 16 `e` / `c` (at `c` `e` is outside the row); reading canon / ee; plant by dealing signs into passes, not by a cut according to the f57v row.

**Limits:**
- The plant has fewer passes (1.33) than the manuscript under the row (1.43 to 1.49), so it is stronger than it would be at the manuscript's number of returns.
- The null of joints is 200 orders with their best start, without planted text.
- There are few items of the wheel (100 pairs).

**Files:** (in this folder; scripts in `workbench/b0/2026-11-24_znak/`) `write_order_run.txt` (registration, check, variants, ascent, returns), `ring_items_order_run.txt` (items of the wheel).
