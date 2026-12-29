# Two marks as knives, without a thread (10 Nov 2026)

```toml
name = "knife_sieve"
date = 2026-11-10
what = "A program of two parts without a thread: a mark on one disc cuts an item of a ring on another disc, word = a piece of the first part + a piece of the second at one turn of the inner disc; the same two parts for every word. A wheel of two discs (`1|234`, `12|34`, `123|4`), marks = 36 special signs and beaks (`v`, `x`, 169v, 170, 171, 171', 172), the sign under the mark before it / after it / omit."
question = "Does any pair of marks of the wheel write the words of the pages, word by word, and do special signs do it better than marks standing anywhere?"
measure = "Per program the number of words (tokens) that it writes at some turn (a grid of 0.05°, the turn free for every word); then the best program line by line by exact arcs: the longest run in a line, how many neighbouring written words share the turn"
null = "The same code, every mark shifted to an angle drawn uniformly on its ring (20 draws per layout and rule); the best program of the real marks next to the best program of each draw"
control = "Without a plant: the sieve is against the exact arcs `box.wheel.knife.writes` (test `tests/analysis/test_knife_sieve.py`), the knife against the core of the cut (`tests/box/wheel/test_knife.py`)"
script = "scripts/analysis/kolo/knife_sieve.py sieve, module scripts/box/wheel/knife.py"
commit = "dcd3a813"
verdict = "no"
result = "The best pair of special signs writes 90 to 114 of 1,135 words (f66r, f58r, f49v, f85r1), the best pair of marks at random angles 77 to 116 (medians 88 to 113); in none of the nine runs do the real marks exceed the random ones. With pieces of two or more signs 43 to 52 against 37 to 52. The longest run in a line 3 to 4 words, neighbouring written words share the turn in 2 of 10."
facts = ["I301"]
data_in_git = true
filled = "by hand (wheel agent, 10 Nov 2026)"
```

## What was tried

RemoteFox 10 Nov 2026: "maybe there is no thread … maybe as you rotate you have a beak on something and you cut off some part according to where the beak is?"; "it doesn't have to be a beak. maybe it's the letter that we mark as "x", or 169v; the assignment is not whether a beak sits there, but whether something sits there"; "well then try it on more lines".

The most rigid form of that idea: two fixed marks, each cuts one fixed ring and takes a fixed kind of piece (the whole item, the piece before the mark, the piece after it), and between words only one disc may turn. Where it came from: on l. 5 of f66r the beak `vo` of ring 3 laid on the `a` in `qokar` the null beak `v` of ring 1 on `t e e` in `oteeody`, so `qok` + `eeody` / `eody` comes out from one turn by less than 3° (`tests/box/wheel/test_knife.py`).

## What came out

Pages in his reading, 1,135 words in 134 lines. The column "null" is the best program of a draw of marks at random angles (smallest to largest, median); "draws ≥" is how many of the 20 draws reached the best program of the real marks.

| discs | the sign under the mark | programs | best real | null | draws ≥ |
|---|---|---|---|---|---|
| `1\|234` | before | 15,876 | 103 | 102 to 116, 108 | 19 |
| `1\|234` | after | 15,876 | 113 | 101 to 113, 109 | 5 |
| `1\|234` | omit | 15,876 | 112 | 105 to 112, 112 | 14 |
| `12\|34` | before | 46,656 | 106 | 95 to 116, 113 | 17 |
| `12\|34` | after | 46,656 | 114 | 99 to 114, 112 | 2 |
| `12\|34` | omit | 46,656 | 103 | 98 to 112, 109 | 18 |
| `123\|4` | before | 19,044 | 90 | 80 to 107, 93 | 14 |
| `123\|4` | after | 19,044 | 101 | 81 to 101, 88 | 1 |
| `123\|4` | omit | 19,044 | 98 | 77 to 112, 93 | 3 |

Two runs where the real marks stand at the upper edge of the null (`123|4` after, `12|34` after) are, with nine runs, what chance gives. With pieces of two or more signs (`sieve_four_pages_min2_run.txt`) the ceiling is 43 to 52 words and the null reaches it almost always; 47 of that are words that are a whole item of ring 3 (the program "a piece before + a piece after the same mark" is a whole item, the mark does not matter).

What the programs write are mainly frequent short words (`shedy`, `dar`, `daiin`, `ol`, `qoky`), each time from the same place. A run in a line does not exceed 4 words.

## What this says and what not

- **It says:** two fixed marks with one turning disc do not write the text and special signs in that role are not better than a mark anywhere. It is another rigid shape, the same wall as one thread per word.
- **It says nothing about three discs.** RemoteFox 10 Nov: "with two discs you'll hardly pull it off, the illustration at the bottom of 66 suggests that the discs are 3; one static, and two on it". Three parts have two free turns; `box.wheel.knife.turns` does not solve them yet.
- **It says nothing about a mark that changes by a state** (another knife according to what lies elsewhere), nor about a word of three pieces or of one.
- The count with a free turn for every word is a necessary condition, not a reading; hence next to it the run in a line and the shared turn.

## Files

- `sieve_four_pages_run.txt`: all nine runs, pieces from one sign, the best program of each run read line by line.
- `sieve_four_pages_min2_run.txt`: the same with pieces from two signs.

Run (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/knife_sieve.py sieve --pages f66r,f58r,f49v,f85r1 --read 1`
