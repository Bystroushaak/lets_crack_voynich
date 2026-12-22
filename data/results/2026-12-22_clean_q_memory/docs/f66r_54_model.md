# f66r.54: the state behind `q`

22 December 2026. The state is there and lasts one word. The model built on it fails.

## How far the ending of a word acts

`counts_q_memory.py`, language B, words in `(q)o` with a tall sign. Share of words with `q` when the word at the given distance ends in `y`, minus the share when it ends in the family `a` (within the same tall sign and, except at -1, the same ending of the word just before):

| distance | difference | words shuffled in the line |
|---|---|---|
| -4 | +0.01 | +0.07 |
| -3 | +0.03 | +0.07 |
| -2 | -0.01 | +0.08 |
| **-1** | **+0.40** | +0.08 |
| +1 to +4 | 0.00 to +0.02 | +0.07 |

- The ending acts forwards only, and on the next word only. Every word overwrites the state.
- It is no property of a stretch of text: that would show on both sides and at larger distances. In shuffled lines the small difference at every distance remains because lines with many words in `y` also have many `q`; in the real order the word just before accounts for it.
- It acts on `q` and not on the tall sign. Among words without `q` the share of `ot` against `ok` is 0.49 after `y`, 0.53 after `aiin`, 0.50 after `ar`, 0.48 after `al`.

The last point answers a prediction from the wheel. There `daiin|otey` and `aiin|otal`, but `qokar|okal` and `okal|okal`, stand side by side. A hand that reads on after the family `a` would write more `ot` after `aiin` and more `ok` after `ar` and `al`. It does not.

Limits: only the last sign of the word before is measured, not the rest of it (I605: `sh` at its start also raises `q`). Mostly ZL.

## Model 7: `q` is written when the finger passes it

`models/f66r_54_passing_q.py`. The finger rests on the last sign written. It goes round ring 1 in one direction to the next place where the word begins, then to the next place of its last sign. If it passed the only `q` of the ring before reaching the beginning, the word gets a `q`. The place of the finger is the whole state, and nothing is chosen.

- manuscript: `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`
- written: `okeeody okeody okeody qokar sheky okeeody okedy kodary` (clockwise, best start: 2 of 5 decided words after the first)

Share of decided words written right, every line started at `q`:

| | clockwise | anticlockwise |
|---|---|---|
| f85r1 and f66r | 0.448; items dealt 0.477, 370 of 500 reach it | 0.393; dealt 0.472, 498 of 500 |
| other pages of language B | 0.447; dealt 0.453, 102 of 200 | 0.396; dealt 0.437, 195 of 200 |

The plain rule "`q` after `y`" gets 0.644 and 0.679 (I653).

**Condition:** `ok` stands on ring 1 in so many places that the finger reaches one before it passes `q`. A path to the nearest place cannot write `q` in most words, as the text needs after `y`.

## What a next model has to do

1. Keep a state that every word sets anew and that the next word uses up.
2. Let that state act on `q` and leave the tall sign alone.
3. Leave a choice: after `y` a quarter of the words in `ok` and half of those in `ot` have no `q`.

Hypothesis (untested): the `q` belongs to the space and not to the word. It is a joint between two words, written after the second word is already chosen. The remaining choice is then either free or the place where something is encoded.
