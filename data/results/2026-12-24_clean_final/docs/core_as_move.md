# The letter as the move of the wheel, the core as its place

23 December 2026. Undecided. The text has every trace this model asks for, but the known seam between words leaves the same ones.

## Model 15

`models/core_as_move.py`. The thesis that the message is in the movement of the wheel is RemoteFox's ("souhlasim s tim pohybem kola, to je moje teze", 23 December 2026; on 4 November, quoted in I338: turn the wheel after every sign you write, the sign tells by how much). That a word only says where the wheel stands, and one letter a word, is the agent's wording and choice. The article `NOT_A_HOAX.md` of the larger project adds that the front of a word is supplied by the place the word before has left, and that the core carries the fresh input.

- Seventeen places in a circle. A letter turns the wheel on by its number of places.
- The core of a word (what stands behind `qo`, `o` or `y` before a tall sign) belongs to the new place.
- The front is a trace and carries nothing. Every line starts from a place of its own.
- The reader takes the difference between the places of two neighbours. The first word of a line gives the place and no letter.

It reads back what it writes when every place has its own cores. With the frequencies of the manuscript a common core fills several places, and the reader cannot tell them apart; this is not solved.

## What it foretells

Latin letters are not equally common, so whatever the order of the places is:

1. a core tells something about the next one, and nothing about the next but one;
2. the whole core does so, not only its last sign;
3. cores follow one another round a circle, so that a line read backwards looks different.

`counts_core_as_move.py`, language B, 18263 words in 1964 lines (IT in brackets):

| | manuscript | Latin planted with the cores of the manuscript | texts with the seam only |
|---|---|---|---|
| 1. core, next core, bits | 0.076 (0.065) | 0.046 | |
| next but one | 0.005 (0.006) | | |
| 2. rest of the core beside its last sign | 0.033 (0.028), 0 of 100 | 0.044, seen in 24 of 24 | -0.002 |
| 3. flow round, 12 cores | 2.11 (2.07); lines turned 0.72 | seen in 24 of 24 | **2.33; 72 of 96 reach 2.11** |
| flow round, 24 cores | 1.76 (1.69); lines turned 0.83 | seen in 24 of 24 | 1.73; 36 of 96 |

All three are there. But the last column is the control that counts. In those texts every core is drawn from the cores that follow the same last sign near by, and nothing moves.

- **Point 3 is no evidence.** The seam alone makes the same flow.
- **Point 2 is weak.** Beside the last two signs the rest of the core still tells 0.015 bits (0.017), and words two and three further on already share 0.008 through the likeness of near words (I394). Less than one hundredth of a bit is left.

**Condition:** what a word tells about the next one lies in its last two signs. If a word shows the place of the wheel, the place is shown there, and the rest of the core is free of it.

Nearest earlier work: I338, a word as a shift of the wheel, which fell on the same control, a text built only from the links of neighbours; also I442, I156, I306, I358 to I360, I619 (list by the controller).

Limits: seventeen places and steps by the frequency of Latin letters; cores as cut above; 40 commonest cores, the rest as one; no planted text in which the place is told by the last signs only.

## Hypothesis for the next model (untested)

The seam and the move may be the same thing: the last two signs are the place the wheel is left in, and the next core is the letter counted from there. Then the cores after `-y` and those after `-n` are the same letters counted from two places, that is the same frequencies in another order. This can be compared without knowing the order.
