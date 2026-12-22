# f66r.54: does `q` belong to the space?

22 December 2026. The model writes one anchor line and fails as a rule. The page says more about the remaining choice than anything in the line that was tried.

## What the wheel offers

On ring 1 no item after an item in `y` begins with `o`, 0 of 10:

`saly|soeos okey|defo yty|s y|daiir otey|dshdy dshdy|dkals oty|pchchy pchchy|a karody|v okeey|daram`

After the family `a` it happens four times: `ar|okees daiir|otey qokar|okal okal|okal`. A hand that has written `y` and needs `ok` cannot read on along ring 1.

Limits: a freely dealt ring 1 has no such joint after `y` in 4 % of cases, so this is weak. Four of 14 after the family `a` is what dealing gives. Rings 3 and 4 do have `y|o` (`otey|ofchey`, `sheky|oteeody`).

## Model 8: `q` marks a missing joint

`models/f66r_54_broken_joint.py`. The hand rests behind the item whose tail agrees with the longest tail of the word just written. If the next item begins with `o`, it reads on. If not, it jumps to `qokar` and the next word begins with `qo`. A line starts with a jump. The message is the words without this `q`.

- f66r.51, ring 1: written and read back whole, 7 of 7: `sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd`
- f66r.54, ring 1: 4 of 5. Manuscript `sheky qokeeody okedy`, written `sheky qokeeody qokedy`.

Share of decided words with the right start (`counts_q_joint.py` for the other pages):

| | ring 1 | rings 1, 3 and 4 |
|---|---|---|
| f85r1 and f66r | 0.571; items dealt 0.507, 208 of 2000 reach it | 0.583; dealt 0.533, 164 of 2000 |
| other pages of language B | 0.575; dealt 0.490, 140 of 1000 | 0.594; dealt 0.503, 65 of 1000 |

The rule "`q` after `y`" gets 0.644 and 0.679 (I653). The model loses mostly on `aiin`: ring 1 has `opaiin|dal` and `saiin|v`, so it writes `q` there, and the manuscript mostly does not.

## A trace that did not hold

Among words with the same last sign and the same tall sign, a missing joint on ring 1 goes with 15 points more `q`; 4 of 1000 dealt wheels reach that. It rests on one contrast: after `dal` and `eal` 0.49 and 0.47 have `q` (72 words), after `al`, `kal` and `okal` about 0.30 (159 words). Inside one page the difference falls to 0.05, and 471 of 1000 dealt wheels reach it. This is no evidence for the place on the wheel.

## What is left to choose

`counts_q_choice.py`, language B, bits per decided word, words predicted from the others:

| known | bits |
|---|---|
| nothing | 1.00 |
| last sign before, tall sign | 0.85 |
| and the first sign of the word before | 0.84 |
| and the rest of the word, its place in the line, or the `q` of the word before | 0.85 |
| and the page | 0.80 |

- The first sign of the word before matters mainly for `sh` (I605): before words in `k`, 0.86 have `q` after `sh…y` against 0.71 after `ch…y`, and 0.59 after `sh…` with the family `a` against 0.42 after `ch…`.
- The page moves both groups together. After `y` the share goes from 0.41 (f105v) to 0.96 (f80v), after the family `a` from 0.06 (f105v) to 0.64 (f115r). Over 32 pages the two shares correlate at 0.6. f115r and f115v are alike (0.85 and 0.64; 0.81 and 0.62).

Limit: the fit is additive and sees only these properties. The 0.80 bits are what they do not explain, not a proof that the choice carries a message.

## What the page changes

`counts_q_pages.py`, 23 December 2026. The level of a page is its share of `q` minus the share expected from the group of the word before and the tall sign. Two sections are taken apart, because they differ as wholes.

| | f75 to f84 | f103 to f116 |
|---|---|---|
| level in `ok` with level in `ot`, correlation | +0.78, 0 of 5000 shuffles as strong | +0.76, 0 of 5000 |
| level in `ok` with the share of `ot` | -0.09, 3656 of 5000 | -0.02, 4635 of 5000 |
| difference between two sides of a leaf | 0.058, shuffled 0.151, 0 of 5000 as close | 0.095, shuffled 0.136, 243 of 5000 |
| difference between facing pages | 0.186, shuffled 0.151, 4416 of 5000 | 0.155, shuffled 0.136, 3845 of 5000 |
| difference between two leaves of a sheet, same side | 0.122, shuffled 0.152, 724 of 5000 | 0.109, shuffled 0.136, 654 of 5000 |

- The level acts on `q` alone, after every ending and before both tall signs.
- It stays when the leaf is turned over and does not go on to the facing page. That the leaf is the unit is known for other properties (H5).
- **Ruled out:** that on pages with little `q` the hand takes its beginnings from rings 3 and 4. These have `otey otal ofchey okeeod` and `otodal oteeody`, so little `q` would go with much `ot`. It does not.

The level of the leaf is I660, the remaining choice I659.

## The same word before does not give the same choice

`counts_q_same_word.py`, 23 December 2026. If a turn held for a leaf and the end of the last word decided `q`, the same word before would give the same choice everywhere on that leaf. It does not:

- after `qokeedy` on f108v: `qokeedy` in lines 38, 40 (twice), 45 and 52, but `okeedy` in lines 8 and 42
- after `shedy` on f84r: `qokedy` in lines 15, 22 and 24, but `okedy` in line 18
- after `qokeeody` in f66r.54, read from the scan: `qokeody`, and later in the line `okedy`

On one page the same word before and the same word after come out both ways in 49 of 166 cases that occur more than once.

| pairs of spots on one leaf | same choice | `q` dealt inside leaf, last sign and tall sign |
|---|---|---|
| same word before, same tall sign | 0.686 | 0.656, 1 of 1000 reach it |
| same word before, same word | 0.729 | 0.668, 1 of 1000 reach it |

The whole word before says a little more than its last sign, but far from everything. The model with one turn for each leaf was therefore not built: every model in which the leaf and the two words fix `q` falls with it.

Limit: mostly ZL, and a misread word before breaks a pair. Single examples outside f85r1 and f66r are not checked on the scan.

**Condition:** `q` is not a function of the leaf, the word before and the word itself. Besides the level of the leaf and the state of one word there is a third thing. It is no slow state running along the line either, because the `q` of the word before adds nothing. It carries something these words do not contain: the plaintext, or a state of the wheel not visible in them.

## What follows for the next model

Take `q` out of the wheel step and carry it as a separate choice of less than one bit per word (compare I354, where words without `q`, `ch` and the final `dy` fit the items better). The step on the wheel then has to explain the words without it.
