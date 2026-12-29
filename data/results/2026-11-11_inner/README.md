# Does the wheel move inside the word? Four ideas in an hour (11 Nov 2026)

```toml
name = "inner"
date = 2026-11-11
what = "The words that the wheel `12|3|4` (wiring 1,2,2,0, the sign under the mark is skipped) does not write at one position (256 of 1,082 without bench), tried with four shapes: a chain of sections with an autokey inside the word (three keys), two sections with a fixed turn of one disc, `ch` after a gallows as a spelled-out bench, and the sign under the mark as a separate piece."
question = "What ties the movement of the wheel inside the word, when a free turn writes everything?"
measure = "The number of words written by the given shape next to a null by the same code (key drawn from the same distribution; shuffled alphabet; other angles; other signs)."
null = "Chain: a key changed from word to word to a sign drawn as often as the keys come (20 draws), next to it a shuffled alphabet and the best single held sign. Turn: other angles of the grid; the null with spliced words is biased and is not read. Sign under the mark: other signs by the same code."
control = "Planted text no. `tests/analysis/test_line_ways.py` (chain against a manual breakdown), `tests/box/wheel/test_ways.py` (sign under the mark against the real wheel)."
script = "scripts/analysis/kolo/line_ways.py chain|turns|gain, switches --on and --on-signs; modules scripts/box/wheel/ways.py (Wired on), scripts/box/wheel/knife.py (On, lain)"
commit = "322a50dd"
verdict = "autokey inside the word: no for these three keys (weak); a fixed human turn: no; the bench written out: no; the sign under a mark as a piece: a weak trace for `ch` and `sh` (reading, small counts, without plant)"
result = "f66r, f58r, f49v, f85r1 in his reading. Chain, 256 words, by ring: key = the sign just written 109 / 67 / 97 / 77 against 113.0 / 65.3 / 99.8 / 108.9. Turn by 1–4 signs of the row, a quarter, a half does not stand out above the other angles. Sign under the mark as a piece: words with `ch` inside whole 40 → 51 %, other signs +4 to +6 points; for 11 of 18 newly written the piece is `ch`, for `sh` 4 of 4, for the seven other signs 3 of 110."
facts = ["I311", "I312"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

RemoteFox 11 Nov 17:54: "just try X ideas, you have a time budget of ~ an hour and then give me some summary". Starting point: the shape "all pieces of the word at one position of the wheel" has a floor at around a fifth of the words (`../2026-11-11_between/`), a free turn inside the word writes everything (`../2026-11-11_taken/`).

## 1. Autokey inside the word (`chain`): no

A word is two to three sections of one piece each. The first stands anywhere, each further one is written with the mark of one ring on the sign determined by the key. 256 words that are not written at one position. Written | key drawn from the same distribution (range of 20 draws) | best single held sign:

| key | ring 1 | ring 2 | ring 3 | ring 4 |
|---|---|---|---|---|
| the sign just written | 109 \| 113.0 (110–120) \| 123 | 67 \| 65.3 (59–72) \| 141 | 97 \| 99.8 (94–106) \| 130 | 77 \| 108.9 (101–117) \| 145 |
| the sign with which the section begins | 125 \| 112.1 (109–117) \| 123 | 71 \| 81.5 (72–98) \| 141 | 92 \| 101.5 (95–106) \| 130 | 90 \| 125.5 (122–131) \| 145 |
| the sign that lay under the mark of the previous piece | 98 \| 94.0 (87–103) \| 114 | 102 \| 105.6 (99–112) \| 131 | 105 \| 92.0 (85–98) \| 116 | 118 \| 121.2 (116–126) \| 131 |

- The deviations go both ways. The two positive ones (125 on ring 1, 105 on ring 3) have a trivial explanation: when the previous piece is from the same ring, the mark on its sign already lies there and the wheel does not move.
- One held sign writes almost always more than the key.
- The mark of one ring holds only one mutual position of two discs; the pieces from the other rings are free. The test is therefore weak.

## 2. Fixed human turn (`turns`): no

A word in two sections cut anywhere, with one disc turned between them. How many of the 256 words each turn writes (grid of half a degree): best 144 to 147, median 118 to 123. A turn by 1 to 4 signs of the row in both directions, a quarter and a half lie in the middle of the distribution (of 33 values two in the top 6 %: disc 1 by two signs and by a quarter). The null with spliced words (second section from another word of the same length) comes out higher than the text (166 to 173) and is biased: a splice can lose the hard place of the word. I do not read it.

## 3. `kch`, `tch` as a spelled-out bench: no (probe)

`ch` after a gallows read as `e`: whole 44 → 66 of 109 words (61 %). `ch` after another sign: 21 → 31 of 57 (54 %). Skipping `ch` gives about 75 % in both cases. Adjacency of a gallows changes nothing. A probe over `ways.Wired` and `line_ways.unbenched`, there is no command in the repo.

## 4. Sign under the mark as a piece (`--on`): weak trace at `ch` and `sh`

The solver discards the sign on which the mark lies. Here it is a separate piece of one sign (`ways.Wired(on=True)`). Words with the sign inside written whole at one position, without that piece → with it; and for how many of the newly written the piece is exactly that sign:

| sign | words | without | with the piece | newly written where the piece is that sign |
|---|---|---|---|---|
| `ch` | 164 | 65 (40 %) | 83 (51 %) | 11 of 18 |
| `sh` | 58 | 23 (40 %) | 27 (47 %) | 4 of 4 |
| `k` | 237 | 156 (66 %) | 166 (70 %) | 1 of 10 |
| `t` | 162 | 108 (67 %) | 117 (72 %) | 0 of 9 |
| `e` | 355 | 233 (66 %) | 254 (72 %) | 0 of 21 |
| `o` | 420 | 260 (62 %) | 286 (68 %) | 1 of 26 |
| `d` | 289 | 184 (64 %) | 203 (70 %) | 0 of 19 |
| `l` | 174 | 97 (56 %) | 105 (60 %) | 0 of 8 |
| `a` | 441 | 349 (79 %) | 366 (83 %) | 1 of 17 |

- On the pages (`wirings --on`, 1,2,2,0): members without a way 257 → 209, breaks 454 → 371. But there are four times more ways (17,779 → 69,487) and fewer words with a single way (92 → 27): it is a looser solver.
- The difference between `ch`/`sh` and the others is in the last column. A sober explanation: `k`, `t`, `e`, `o`, `d`, `l`, `a` stand on the wheel also as separate items, so they do not need the new piece; `ch` and `sh` hardly stand alone. A piece from the middle between two marks gave a bare `ch` too and added only two words; this one added eighteen, because it holds one mutual position instead of two.
- The counts are small. The numbers are from `line_ways.py gain --on` (`gain_on_four_pages_run.txt`); `taken --on` did not finish within the limit.

## 5. Only `ch` and `sh` are written under the mark: weak

A narrower form of point 4 (`line_ways.py gain --on --on-signs ch,sh`). For `ch` the new piece is `ch` itself in 5 of 11 newly written words, for `sh` in 3 of 3, for the other signs in none. Members without a way 257 → 230, breaks 454 → 420, ways only an eighth more (17,779 → 19,933). Words with `ch` inside whole 40 → 46 %, with `sh` 40 → 45 %; but also `k` 66 → 69 % and `t` 67 → 71 %, so the difference against the other signs is small. `qokchdy` and `okchdy` are still not written.

On words: `chotchy` and `chokchy` (3× each) can be written at one position as `ch` under the mark on `pchchy` + `ot` / `ok` from ring 3 + `chy`, the end of the same `pchchy` from the same mark. Printout `gain_on_ch_sh_four_pages_run.txt`.

## Hypothesis onward (the wheel agent)

The rule "the sign under the mark is skipped" need not hold always. His sentence of 8 Nov ("if there is something here in this circle at the beak, then you take single signs. if not, then you copy the right part. if so, then you skip the sign") says that what happens to the sign at the mark depends on what lies there. To try: the sign under the mark is written only when it is `ch` or `sh` (or only on ring 3), otherwise it is skipped. That is narrower than `--on` and can be measured against the same words.

## Printouts

- `chain_last_one_piece_run.txt`, `chain_first_one_piece_run.txt`, `chain_under_run.txt`
- `turns_four_pages_run.txt`
- `wirings_on_four_pages_run.txt`, `gain_on_four_pages_run.txt`, `gain_on_ch_sh_four_pages_run.txt`
