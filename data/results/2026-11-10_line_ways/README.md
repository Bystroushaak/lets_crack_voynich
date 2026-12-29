# A line as a series of ways: what the wheel of three discs writes and what is left after striking out (10 Nov 2026)

```toml
name = "line_ways"
date = 2026-11-10
what = "Without a program: every word gets all the ways in which the wheel `12|3|4` writes it from one to three pieces of the rings at one position (a piece whole / before the mark / after it, the sign under the mark is omitted). Between neighbouring words at most one disc may turn; a way that cannot be reached from the neighbours is struck out."
question = "Which words have a single way (they say where the wheel stood), what is left after striking out and where does the series break?"
measure = "Per wiring (the disc whose mark cuts each of the rings 1 to 4; sixteen possibilities): the ways before and after, words without a way, words with a single way, breaks inside lines. One wiring read line by line with the sign under each cut."
null = "None: it is a reading, not a verdict."
control = "`tests/box/wheel/test_ways.py`: a way against the real wheel, the striking out against a search over all choices of ways, l. 5."
script = "scripts/analysis/kolo/line_ways.py, module scripts/box/wheel/ways.py"
commit = "da67f830"
verdict = "undecided"
result = "f66r, 287 words: with three pieces 64 to 93 words are not written by any way, the striking out removes roughly half of the ways (wiring 1,2,2,0: 4,324 to 1,991), there are 26 words with a single way and 58 after the striking out. Inside the lines the series breaks at 128 to 167 of 255 places. On l. 5 in the series of six words without a break five are pinned to a single way (`qokar` in the middle has seven); the continuous pinned stretch there is three words, the longest on the page is five words on l. 11 (`qopchy qoty chedaiir chees kardy`)."
facts = ["I303", "I304"]
data_in_git = true
filled = "by hand (wheel agent, 10 Nov 2026)"
```

## What was tried

RemoteFox 10 Nov 2026: "ideally I'd like some constraint solver or ideas how to eliminate options until only those remain that you can see are used in the text"; "line 5 won't be a coincidence, it's a specific behaviour … on the contrary you want to find a setting of the rotations such that it works out for the other lines too".

No program is chosen. The wheel `12|3|4` (rings 1 and 2 the base, ring 3 and ring 4 two discs), every ring is cut by the mark of one of the two foreign discs (the wiring). The place of the mark on its disc does not matter.

## L. 5 (wiring 1,2,2,0)

```
f66r.54  qokeeody 1>1  qokeody 1>1  qokeody 1>1  qokar 22>7  sheky 23>1  qokeeody 1>1  // okedy 23>16  kodary 7>7
      qokeeody   qok = before r1 qokar[a]  +  eeody = after r4 oteeody[t]
      qokeody    qok = before r1 qokar[a]  +  eody = after r4 oteeody[e]
      qokeody    qok = before r1 qokar[a]  +  eody = after r4 oteeody[e]
      sheky      sheky = whole r4 sheky[e]
      qokeeody   qok = before r1 qokar[a]  +  eeody = after r4 oteeody[t]
```

- `qokeeody` and `qokeody` have a single way on the whole wheel; nobody chose it.
- `sheky` has 23 ways and after the striking out a single one: the whole item `sheky` of ring 4, which on the wheel stands between `teodar` and `oteeody`.
- `qokar` is left with seven ways, among them `qok` from `qokar` + `ar` from `teodar`.
- The mark on ring 1 does not move at the five determined words (it stands on the `a` in `qokar`; of the seven ways of `qokar` it leaves it standing in `qok` + `ar` from `teodar`); under the second mark ring 4 turns over the neighbouring items `oteeody`, `teodar`, `sheky`.
- Before `okedy` the series breaks.

## The whole page

| | three pieces | two pieces |
|---|---|---|
| words without a way (of 287) | 64 to 93 | 112 to 128 |
| ways before and after the striking out (wiring 1,2,2,0) | 4,324 → 1,991 | 2,088 → 1,342 |
| words with a single way before and after | 26 → 58 | 24 → 45 |
| breaks inside lines (of 255 places) | 128 to 167 | 168 to 187 |

Series without a break at the wiring 1,2,2,0 and three pieces: 39 of one word, 17 of two, 19 of three, 11 of four, 7 of five, one of six (l. 5) and one of seven (l. 19, `sair ol daiin daiin dal dol cheody`, but there almost nothing is pinned).

## What this says and does not say

- L. 5 is special in that three words there have a single way by themselves, without neighbours. It is not the longest determined stretch: three words in a row, then `qokar` with seven ways, then two more. Five determined words in a row are had by l. 11 (f66r.60), but there they are determined only by the striking out.
- Elsewhere the series breaks at roughly every second place and a quarter to a third of the words are not written by any way. The shape "a word = up to three pieces at one position, between words one disc" thus does not write the page.
- The counts depend on the rule for the sign under the mark (here omit), on the highest number of pieces and on the fact that a shorter composition has no priority.
- No null: it is not a claim that the wheel writes more than another wheel.

## The bench as an instruction (added in the evening)

RemoteFox 10 Nov 2026: "we have several theories about the bench; maybe it's a marking of a jump to another quadrant in ring 2, maybe it's a jump to another ring, maybe it's a setting of the rings somewhere else". A bench with a gallows is not on the wheel; the reading now takes it as an instruction: a word is written from the stretch before the bench and from the stretch after it, each at its own position, and the wheel is set again at the bench (`[cth]` in the printout). `--no-benches` reads the old way.

Four pages (f66r, f58r, f49v, f85r1), 53 benches (`cth` 18, `ckh` 13, `cph` 10, `cfh` 3), wiring 1,2,2,0:

- **Before the bench** stand `ch` 16×, `sh` 7×, `qo` 6×, the end of the previous word or the start of a line 11×, otherwise longer stems (`sheo`, `cho`, …).
- `ch` before the bench has a single way: a piece before the mark from ring 3, the mark on the `e` right after `ch` (the item `chety`, where that `e` is followed by `t`; the same letters are also given by `chedaiin`). `qo` has a single way: `qokar` of ring 1, the mark on `k`.
- **After the bench** stand `y` 18×, then `dy`, `ey`, `edy`. These are ends with a lot of ways, so the position after the bench is almost never determined.
- Two words with a bench are exactly items of the wheel when the bench is read as `e` + a gallows: `ch cth y` = `chety` (3×), `sh ckh y` = `sheky` (1×). `sh cth y` (3×) does not come out so.

The three theories cannot be told apart from this: for that we need to know the position before the bench and after it, and the one after it is not determined. What is seen: the bench comes after a stem that goes on the wheel from only one place, and that place has a gallows under the mark or right after it.

## Other pages (f80r, f85r1, f85r2; wiring 1,2,2,0, three pieces, the bench as an instruction)

Source: f85r1 is his reading; f80r and f85r2 do not have his reading filled in and go from the ZL transcription (the header of the printouts: `not filled yet (= ZL)`). What is said below about f80r holds over ZL.

| page | words and stretches | without a way | breaks inside lines | with a single way, before → after | the longest series without a break |
|---|---|---|---|---|---|
| f66r | 287 | 65 | 128 of 255 | 26 → 58 | 7 |
| f80r | 473 | 63 | 173 of 430 | 32 → 80 | 11 |
| f85r1 | 355 | 70 | 146 of 320 | 36 → 64 | 11 |
| f85r2 | 112 | 23 | 39 of 90 | 8 → 13 | 6 |

(f66r is here without benches as an instruction, as it ran first; with them it has 4 benches more as places of a new setting.)

- f80r holds best: without a way 13 % and the series breaks at 40 % of places (f66r 22 % and 50 %).
- The pinned stretches are short there too: four words on f80r (`shedy qol shedy qokain`, f80r.35; `okchey qoky chedy qokain`, f80r.29), five on f85r1 l. 23 (`yteody ypar ches aiin chol`), at most two on f85r2. There, however, no word has a single way by itself; they are determined only by the striking out.
- The same places of the wheel return on all pages: `qokar` of ring 1 as the source of `q`, `qo`, `qok`, `qoka` (a cut at `o`, `k`, `a`, `r`), `she` from `shes` of ring 3, `dy` from `dshdy` of ring 1, `ch` / `che` from `chety` and `chedaiin` of ring 3.

## Words without a way: what they lack (six pages, wiring 1,2,2,0)

f66r, f80r, f85r1, f85r2, f58r, f49v: 338 words and stretches are not written by any way of three pieces. For each tried: one piece more, one sign dropped, two neighbouring signs swapped.

- For 76 a fourth piece helps, for 48 nothing of this helps.
- For most dropping one sign helps, but often any of several, which determines nothing. Exactly one edit helps 57 words:

| what helps | how many times |
|---|---|
| dropping `ch` inside a word | 17 |
| dropping the first `q` | 9 |
| dropping the first `ch` | 5 |
| dropping `e` inside | 4 |
| others (1 to 3 each) | 22 |

- `q` and `ch` are signs that the wheel has in only a few places (`q` only in `qokar`, `ch` in six items). A word like `qotchdy` (three times on three pages) wants `q` from `qokar` and at the same time another piece from the same ring; one mark cannot cut a ring in two places at once, so at one position of the wheel it does not come out.
- It is read as a limit of the shape "all pieces of a word at one position": for `q` and `ch` at the start it would be a special step with its own position.

## `q` and `ch` at the start of a word with their own position (11 Nov, six pages, wiring 1,2,2,0)

One relaxation (`--heads q,ch`): a word without a way that starts with `q` or `ch` is read as two members of the series, the head and the rest, each at its own position, and between them at most one disc may turn, as between two words. Nothing else was relaxed.

- There are 143 such words. For 104 both the head and the rest can be written, for 86 the wheel gets from the head to the rest by one disc (44 with `q`, 42 with `ch`). Words without a way decreased from 343 to 239 members of the series.
- **The join after `q` alone determines nothing.** For all 44 words disc 1 turns, and that follows from the geometry: `q` holds the mark of disc 1 on the `o` in `qokar`, the rest of the word needs another piece of ring 1 (otherwise the word would have a way even without the relaxation), so disc 1 must move. The other two mutual turns `q` leaves free.
- **Where disc 1 jumps from `qokar` has no pattern.** The rest is taken from `okal` (`qokalam`, `qokalor`, `qokail`), `oty` (`qokeedy`, `qotchy`), `otey` (`qotedy`, `qoteoly`), `opaiin` (`qopaiin`, `qopaim`), `dydas` (`qotchdy`), `dal` (`qotedal`), `saiin` (`qokeeodain`): each time elsewhere.
- For 18 words the join does not hold because it is bound by the word before the head: `qotchdy` comes out on f85r1 l. 8 and l. 32, on f85r2 l. 9 not.
- The counts "with a single way" (132 → 286 before the striking out) grow mechanically by this relaxation: `q` alone and `ch` alone always have a single way. The pinned stretches are not lengthened by anything that the head alone would not already determine.

What this says: `q` as a piece cut from `qokar` at its own position of the wheel writes the word, but it is freedom, not a rule; the jump after it predicts nothing. What it does not say: that `q` is not a special step. The rest after `q` starts almost always with `o` and is an ordinary word of ring 1 (`okal`, `opaiin`, `otey`, `oty`); `qo` is also the most frequent thing before a bench. A hypothesis to try (mine): `q` is not a piece but an instruction like the bench, and what stands after it should then be readable without it from the same position as the neighbouring words.

Printout: `heads_six_pages_run.txt`.

## Null: the words of a page dealt again (11 Nov, six pages, wiring 1,2,2,0, 20 draws)

At the prompt of the other thread. The words of each page are dealt again over the places of that page, the lines keep their length, and the same code reads them (`line_ways.py dealt`).

| | text | dealt pages (20 draws) |
|---|---|---|
| words with a single remaining way | 280 | 253 to 301 |
| ways after the striking out | 15,417 | 14,500 to 16,327 |
| breaks inside lines | 624 | 653 to 700 |

- **The order does not carry the pinned words.** A dealt page has as many. The determined stretches are thus selected by the shape of the solver and the vocabulary of the page, not by what stands next to what. This holds also for l. 5 of f66r as a "fixed point": three words with a single way have a single way anywhere.
- **There are fewer breaks in the text than in any draw**, by about 7 %. Neighbouring words get to each other by one disc a little more often than random ones. The cheapest explanation is known: neighbours are similar more often than a random pair (the same word, a word differing by a sign), and similar words have common ways. That it is a step of the wheel does not follow from this.
- Limit: one wiring, one rule for the sign under the mark, three pieces; twenty draws.

Printout: `dealt_six_pages_run.txt`.

## Close neighbours: does one piece of the wheel make the change? (11 Nov, six pages, wiring 1,2,2,0)

The pairs of neighbouring words that differ by at most one sign were chosen by the other thread without the wheel (`analysis.kolo.small_steps`, branch `kroky`; 73 pairs of the text and the same tables for twenty dealings of words by pages). Here for each pair I ask (`line_ways.py moved`): is there a way of the first word and a way of the second from the same parts of the wheel that differ by a single piece, and does the wheel get from one to the other by turning at most one disc? And is that difference a cut shifted by one sign?

| | text | dealings (mean, range) |
|---|---|---|
| pairs | 73 | 61.6 (46 to 76) |
| differ by one piece | 32 | 28.2 (18 to 38) |
| of them a cut shifted by one sign | 8 | 6.5 (3 to 11) |
| the changed piece on ring 1 / 2 / 3 / 4 | 22 / 5 / 17 / 16 | 18.2 / 5.1 / 18.2 / 12.6 |

- **Nothing above the null.** Close neighbours are made by the wheel by one piece as often in the text as on the dealt pages, and no kind of change falls on one ring. The substitution `k`↔`t` inside: 4 of 9 pairs, on rings 1, 3 and 4 (dealing 2.0 of 7.2).
- A cut shifted by one sign in the text: `chdy`→`chedy`, `qokeeody`→`qokeody` (l. 5, only ring 4), `sheol`→`shol`, `okain`→`okaiin`, `ar`→`air`, `tal`→`al`, `chal`→`cheal`, `daiin`→`dain`. Most go on three rings at once, so the ring does not determine it.
- `qokedy`→`qokeedy`, `qokain`→`qotain`, `oty`→`qoty` do not come out at all: words with `q` have in this shape no way or a single one.
- Limit: 73 pairs is few and the dealing gives almost as many; one wiring, three pieces. It is "weak", not "excluded".

Printout: `moved_six_pages_run.txt` (the tables of pairs lie in the branch `kroky`, `data/results/2026-11-10_small_steps/near_pairs_six_pages*.tsv`).

## Files

- `moved_six_pages_run.txt`: close pairs of neighbours and the piece of the wheel by which they differ, the text against twenty dealings.
- `dealt_six_pages_run.txt`: the text and twenty dealings of words by pages, the same counts.
- `heads_six_pages_run.txt`: every word read as a head and a rest, with the disc that turned between them.
- `misses_six_pages_run.txt`: every word without a way with what would write it.

- `read_f80r_wiring_1220_run.txt`, `read_f85r1_wiring_1220_run.txt`, `read_f85r2_wiring_1220_run.txt`: further pages line by line.

- `benches_four_pages_run.txt`: every bench of the four pages with what is left before it and after it.

- `wirings_f66r_run.txt`, `wirings_f66r_most2_run.txt`: sixteen wirings, three and two pieces.
- `read_f66r_wiring_1220_run.txt`: the whole page line by line.
