# f66r.51: is `q` the place where a lifted hand starts again?

22 December 2026. As a strict rule the model fails. What remains is a strong tendency, most of it known before (I266, I441, I536, I609).

## Anchor

`sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd` (read from the scan)

From `qokeedar` on, a word after `ar` or `al` starts with `o` and a word after `y` starts with `q`, six times out of six. Ring 1 has `qokar okal okal` side by side (222 to 247 degrees), and `q` nowhere else.

## Model 5: `y` lifts the hand, a lifted hand starts at `q`

`models/f66r_51_q_home.py`. After a word in `y` the hand starts again at `q`; after any other ending it goes on along the ring, where the next item starts with `o`. The `q` before `o` and a tall sign is then not part of the message. The model decides only such words. The message of the anchor line is `sair shekey okeedar okal okedy okeedy okal okedy okshd`.

The model writes the line and reads it back. It breaks on the first other line tried, f66r.54, at its last decided word: `qokeeody qokeody qokeody qokar sheky qokeeody >< okedy kodary`.

| | `q` as the rule says | words shuffled in the line |
|---|---|---|
| f85r1 and f66r | 105 of 163 (64 %) | 52 %, 3 of 2000 reach it |
| the other pages of language B | 4203 of 6190 (68 %) | 53 %, 0 of 200 reach it |

On the other pages 66 % of the decided words have `q` after `y`, and 20 to 26 % after `aiin`, `ar` and `ain`.

## The prediction of the wheel

Many breaks on the two pages are words in `ot` and `op` after `y`. The wheel has `q` only before `ok`, so `q` should stand before `k` and not before `t` or `p`. Share of words with `q` on the other pages of language B (`counts_q_home.py`; in brackets with the words shuffled in the line):

| tall sign | after `y` | after the rest |
|---|---|---|
| `k` | 75 % (67 %) of 2411 | 39 % (61 %) of 1226 |
| `t` | 50 % (40 %) of 1137 | 20 % (34 %) of 927 |
| `p` | 49 % (38 %) of 194 | 21 % (36 %) of 158 |

The direction is right, the rule is not: half of the words in `t` have `q` after `y`, and `qot` is not on the wheel at all. The ending before and the tall sign after act side by side; neither replaces the other.

## It is not `y` that is special

The same share by what stands before the word, line starts included (`counts_q_home.py`):

| before the word | words in `(q)ok` | words in `(q)ot` |
|---|---|---|
| line start | 76 % of 270 | 45 % of 78 |
| `y` | 75 % of 2411 | 50 % of 1137 |
| `o` or `d` | 76 % of 86 | 44 % of 54 |
| `l`, `r`, `s` or `n` | 47 % of 290 | 28 % of 174 |
| `aiin`, `ar`, `al` and the rest of the family | 32 % of 827 | 16 % of 686 |

After `y` a word starts as it does at the start of a line. The unusual group is the family `a`, which keeps `q` away. The reading "`y` lifts the hand" is therefore the wrong way round: a new start is the ordinary case, and after the family `a` something goes on.

**Condition:** `q` is not decided by the ending of the word before, nor by that ending together with the tall sign. A model has to write `qokeeody okedy` as well as `okedy qokeedy`, and it needs a source for `qot`.

## Hypothesis for the next model (untested)

The rule holds over whole stretches (f66r.51, and f66r.54 up to its last decided word) and then breaks. Either the breaks carry the message, one choice each, or the hand is lifted by something other than `y`, and `y` only goes with it. The next model should start from two lines read from the scan that have the same words before the decided one and differ in `q`.
