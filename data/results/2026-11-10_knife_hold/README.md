# Three discs: two set per line, the third carries the words (10 Nov 2026)

```toml
name = "knife_hold"
date = 2026-11-10
what = "A wheel of three discs (`1|2|34`, `1|23|4`, `12|3|4`). A program of two parts between different pairs of discs: a mark of one disc cuts a ring of another, the piece whole / before the mark / after it; the same two parts for every word. Two discs are set once per line, the third turns from word to word."
question = "How many words of a line can be written with a single setting of two discs when the third carries the words, and is it more than on a wheel with the items shuffled to other places?"
measure = "Per program and carrying disc: in every line the most words written at one setting (`knife.most_held`, exactly the arcs). held = the sum over lines that have at least two; lines = the lines with at least three; most = the best line"
null = "places: the same code, every item of every ring shifted to an angle drawn uniformly (the same items, so the same written words, only what lies under what changes). order: the words of the pages in a drawn order, lines of the same length. 20 draws each per layout and rule; every program next to its own null"
control = "Without a plant: the positions of the three discs against the real wheel, a step by one disc against brute force on a grid (`tests/box/wheel/test_knife.py`), the sieve against the exact computation `knife.stands` (`tests/analysis/test_knife_sieve.py`)"
script = "scripts/analysis/kolo/knife_sieve.py hold, module scripts/box/wheel/knife.py"
commit = "34dff025"
verdict = "no"
result = "The best program holds at one setting of a line 236 to 241 words of 1,135 (f66r, f58r, f49v, f85r1); the same program on the wheel with the items shuffled 231 to 260 (medians 231 to 240), with the words in random order 234 to 257. In none of the nine runs does the real wheel exceed the null. The best line 6 words, on the shuffled wheel 6 to 8."
facts = ["I302"]
data_in_git = true
filled = "by hand (wheel agent, 10 Nov 2026)"
```

## What was tried

RemoteFox 10 Nov 2026: "the illustration at the bottom of 66 suggests that the discs are 3; one static, and two on it"; "they are surely not set to an angle, but to a sign"; "of course if for every word you turn all the discs as you like, then you'll always get something, right"; "what if you simply set something … to the letter you want to encrypt … then some other beaks and rotations of other discs say what you should cut off from which word, you just copy it from those rings".

Where it came from: on l. 5 of f66r under `12|3|4` the `vo` of ring 3 stays standing on the `a` of the word `qokar` (on the same ray there is the `d` of the fourth quadrant of the row) and under the beak `v` of ring 1 only ring 4 turns: `t`, `e`, `e` in `oteeody` and `d` in `teodar` give `qokeeody qokeody qokeody qokar`. At that one setting five words of the line of eight come out (`tests/box/wheel/test_knife.py`, `tests/analysis/test_knife_sieve.py`).

Two things follow from the geometry of three discs and are in the tests:

- Two free turns satisfy two conditions of almost every word, so the number of written words says nothing.
- If both parts of the program lie between different pairs of discs, a shift of the mark along its disc just turns the whole image. Which mark cuts thus does not change what is written; it changes only how the setting is named. The family of programs is therefore small: the disc of the mark, the cut ring and the kind of piece, twice (378 programs per layout).

## What came out

Pages in his reading, 1,135 words in 134 lines. "held" of the best program; for the nulls the median and the highest value of the same program over 20 draws.

| discs | the sign under the mark | held | shuffled items | shuffled words | lines | shuffled items | shuffled words |
|---|---|---|---|---|---|---|---|
| `1\|2\|34` | before | 241 | 237, 254 | 240, 255 | 46 | 43, 50 | 40, 45 |
| `1\|2\|34` | after | 236 | 239, 251 | 234, 248 | 44 | 43, 48 | 40, 45 |
| `1\|2\|34` | omit | 237 | 234, 245 | 234, 254 | 43 | 42, 48 | 38, 44 |
| `1\|23\|4` | before | 241 | 239, 260 | 240, 252 | 46 | 45, 53 | 42, 48 |
| `1\|23\|4` | after | 236 | 231, 248 | 237, 248 | 44 | 43, 46 | 38, 48 |
| `1\|23\|4` | omit | 237 | 236, 247 | 236, 247 | 43 | 44, 47 | 39, 49 |
| `12\|3\|4` | before | 241 | 238, 253 | 240, 257 | 46 | 43, 51 | 40, 46 |
| `12\|3\|4` | after | 236 | 236, 249 | 237, 247 | 44 | 43, 49 | 39, 47 |
| `12\|3\|4` | omit | 237 | 240, 249 | 237, 251 | 43 | 44, 51 | 40, 47 |

- The best program is the same everywhere: a piece before the mark from ring 3 + a piece after the mark from ring 1. It writes 419 words and at one setting of a line it holds 236 to 241 of them; on the wheel with the items shuffled the same.
- Five words of a line at one setting (l. 5) is not above the null: the best line of the shuffled wheel has 6 to 8 words.
- The programs that cut ring 4 (the shape from l. 5) hold 129 to 136 words; the shuffled wheel 126 to 145.

## What this does not say

- A rigid shape was tried: a word is always two pieces from two fixed rings and the setting of the two discs holds for the whole line. The best program writes 37 % of the words, so it is not the rule of the scribe even as a necessary condition.
- It says nothing about a setting that changes by the written word (an autokey) or by the encrypted letter, nor about words of one or three pieces, nor about four discs.
- L. 5 remains a demonstration of one place: with this shape the shuffled wheel imitates it.

## Files

- `hold_four_pages_run.txt`: the whole printout, for each layout and rule the eight best programs with their own nulls and the best program read line by line (for each word what lies under both cuts and the row sign on the same ray).
