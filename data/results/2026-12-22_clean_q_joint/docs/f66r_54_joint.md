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

**Condition:** the joint of the last item, read from the drawn rings, does not decide `q`. A model needs a setting for the page that raises or lowers `q` after every ending, and on top of it the state of one word.

## Hypothesis for the next model (untested)

The page sets how the wheel stands, and that decides how often the hand comes to `qokar`. The model should be started from two pages with the same words and opposite shares, for example f105v and f115r.
