# The beak of ring 3 on a row sign: the drawing is not arranged so that a word tells the letter

```toml
datum = "2026-12-23"
jmeno = "f57v_beak_letter"
rodina = "fable_astrolab"
co = "The beak of ring 3 on a sign of the row as the letter, discs 12|34, a word as a piece of ring 1 plus a piece of ring 3 or 4 under one thread, without the manuscript text."
otazka = "Does the drawn arrangement make words readable as one letter more often than dealt wheels?"
mira = "Words readable as one letter; the same word from other items on the same letter."
nula = "60 dealt wheels; plant with ring 1 four times around."
kontrola = "See the text below; checked by the wheel agent as noted in the facts."
skript = "data/results/2026-12-23_f57v_beak_letter/beak_letter.py"
verdikt = "no"
vysledek = "13.6 % against 15.4 % on dealt wheels (all 60 have more); copies of a row sign 78 to 103 deg apart."
fakta = ["I675"]
skripty = ["data/results/2026-12-23_f57v_beak_letter/beak_letter.py", "data/results/2026-12-23_f57v_beak_letter/near_turns.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


23 Dec 2026, thread `fable_astrolab`. Merged 24 Dec 2026, fact I675.

## Where it starts

RemoteFox reads a beak `v` as a pointer at what stands above it (in `data/results/2026-12-24_clean_final/docs/f57v_beaks.md` this
reading is listed as not tested): the beak of the row points at ring 1, the beak of ring 3 at the row, the beak of
ring 4 at ring 3. With the discs 12|34 two of the three are fixed in the drawing: the beaks of the row always
point at `soeos`, `ofol`, `pchchy`, `okal`, the beak of ring 4 always at `daiin`. Only the beak of ring 3 moves
over the row when the inner disc turns. His prior of 15 Dec 2026: every row sign is a letter, one turns to it.

This step uses no manuscript text for its verdict. It asks whether the drawing by itself is a configuration of
such a cipher that a reader could read.

## Machine (`beak_letter.py`)

The inner disc is turned until the beak `v` of ring 3 (294.0 deg) points at a row sign: 68 turns. A word is one
piece of ring 1 and one piece of ring 3 or 4 that lie under one thread at that turn, in either order. The writer
gives the words for a letter, the reader gives the letters of all turns at which a word can be cut; a word is
readable when that is one letter, and `assert read(word) == {letter}` holds for every readable word.

The drawn wheel has 88,970 ways for 28,470 words; 3,838 words are readable and every one of the 17 letters has
some. Readable words that stand on f85r1 and f66r: `lkeol` (d), `chetas` (x), `olkeey` (t), `dsheol`, `qoty`,
`pchof` (171), `olky`, `qokol` (y), once each.

## Result

| | drawn | 60 dealt wheels | dealt that reach the drawn |
|---|---|---|---|
| same word from other items puts the beak on the same letter | 0.0550 | mean 0.0568 (0.0540 to 0.0589) | 57 |
| words readable as one letter | 0.1356 | mean 0.1540 (0.1411 to 0.1685) | 60 |

No. The drawing is not arranged so that a word tells the letter under the beak of ring 3; it does so less than
wheels with the same items dealt among places of as many signs. Here the dealt wheels judge the arrangement of
the inscriptions, and that is the question asked.

Check (`plant_run.txt`): ring 1 made four-fold on purpose (the pieces over the first quarter of the row repeated
over the same signs of the other quarters) gives 0.0628 against at most 0.0588 on 20 dealt wheels. The count sees
a planted design, but weakly; a design in rings 3 and 4 was not planted.

## A property of the drawing found on the way: the row is not four equal quarters

Angle between the copies of one row sign, middle to middle (`box.sources.wheel.glyphs(2)`): from the first to the
second quarter 89.5 to 97.8 deg, second to third 84.6 to 91.1, third to fourth 78.5 to 84.5, fourth to first
88.6 to 103.0. Half a place of the row is 2.65 deg. Four beaks fixed 90 deg apart on one stiff disc therefore
never point at the same sign in all four quarters of the drawn row; they miss by up to two places. A first version
of this count assumed quarter turns and was wrong for that reason (its plant lost almost all readable words).

## Where it breaks (`near_turns.py`)

Said before the count: if the low numbers are design, the wheel is built for small moves, and the same word
should be rare at two turns close together, up to two or three places.

| places of the row between the two turns | drawn | dealt mean | dealt at or below drawn |
|---|---|---|---|
| 0 | 0.0232 | 0.0249 | 2 of 60 |
| 1 | 0.0315 | 0.0305 | 43 |
| 2 | 0.0303 | 0.0295 | 43 |
| 3 | 0.0314 | 0.0291 | 56 |
| 4 | 0.0305 | 0.0307 | 30 |
| 5 | 0.0344 | 0.0295 | 60 |
| 6 | 0.0306 | 0.0298 | 43 |
| 7 | 0.0306 | 0.0291 | 50 |
| 8 | 0.0285 | 0.0294 | 22 |
| 9 and more | 0.7290 | 0.7377 | 3 |

The prediction holds only for the same turn (bin 0). From one to eight places apart the drawn wheel has more
such pairs than dealt wheels, not fewer, and fewer far away. Ten bins were looked at, so the single bin that beats
all 60 dealt wheels (5 places) is not a finding by itself.

New hypothesis from the break: repetition on the drawing is local. The same word can be cut again a few places
further (like `okal okal` side by side on ring 1), not at the same turn and less often far away. A small move of
the hand would then write the same or a like word again. Not tested.

## Limits

- Words of exactly two pieces, one of ring 1 and one of ring 3 or 4; the row, the centre and the outside
  inscriptions are left out, and so are words of three pieces.
- The letter of a way is the row sign nearest to the beak at the middle turn; the window of a way is often wider
  than a place, which is why few words are readable on any wheel.
- Only the beak `v` of ring 3; `vo` and the beak of ring 4 were not tried. The count of meetings depends on the
  beak only through the borders between signs.
- One reading of the beaks (ring 3 at the row). His other two pointers are fixed under 12|34 and say nothing here.

## Nearest earlier work

I631 and I635 (settings inside the thread model; I631 says it does not test setting the beak to a sign of ring 2),
I314, I325, I326 (letter to its own piece at a fixed knife), `data/results/2026-12-24_clean_final/docs/f57v_beaks.md` (rings 3 and 4
tied beak over beak), I655 (pieces under the beaks at the drawn angles).

## Proposed entry for `remotefox/astra/machines.toml`

Beak `v` of ring 3 on a row sign = letter, discs 12|34, word = one piece of ring 1 + one of ring 3 or 4 under one
thread at that turn. Input: letter (row place 0 to 16). Carried state: the turn. Control: 60 dealt wheels, a
four-fold ring 1 planted. No manuscript text. Result: no; same word on the same letter 0.0550 against 0.0568.

## Files

`beak_letter.py`, `beak_letter_run.txt`, `plant_run.txt`, `near_turns.py`, `near_turns_run.txt`.
