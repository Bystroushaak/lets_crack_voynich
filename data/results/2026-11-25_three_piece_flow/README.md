# 2026-11-25 three_piece_flow

```toml
name = "three_piece_flow"
date = 2026-11-25
what = "Flow E: a word of three pieces, all by counting: beginning of an item of ring 1 or 3 + one sign of the row itself + ending of an item of ring 4. The whole procedure (writer, reader) in three shapes by the number of letters per word (E1, E2, E3), with the finger of beginnings fixed or staying where the previous word ended"
question = "Is the middle piece of the words of f66r (after cutting off the beginning of an item of rings 1 / 3 and the ending of an item of ring 4) one sign of the row that the text writes more often than on a wheel dealt as `matched`? Does flow E return its Latin, does its output look like f66r, and does it write the lines of f66r from one setting per line?"
measure = "Killer: words of f66r taken apart by the reader's rule without a setting (longest ending of an item of ring 4, then longest beginning of an item of rings 1 / 3 in the remainder), the number of words where exactly one sign of `o l d r k t s y e f p` remains. Next to it: words of a line written from one setting (ring of beginnings and two fingers, both pieces within 17 signs of the finger, letters free); back = share of groups of Latin letters that the reader's rule returns; features of the enciphered Latin in the shape of f66r."
null = "Killer: wheel dealt as `matched` ACROSS rings 1, 3, 4 (`box.wheel.dealt_items`, pooled), 100 draws. Dealing within a ring leaves each item its ring, so all beginnings and endings, and the analysis cannot be changed by it. Lines: 20 wheels dealt within the ring and 20 across."
control = "`box.control`, registration before measuring (sha256 of the rule in the output), refuting condition written verbatim. Planted text in the shape of f66r: share 0.5 of the words written by flow E3 from a setting drawn per line, the rest words of f66r dealt across the page. PASSED: the planted text above the dealt wheels in 6 of 6 (147 words against 117 ± 10, p 0.010 to 0.030), text written on a dealt wheel in 0 of 3. A probe before the live run only on planted texts; the first probe, which would also have printed the manuscript, was stopped and its output not read."
script = "workbench/b0/2026-11-25_flow/flow_three.py; builds on flow_count.py (bands, windows) and flow_common.py (wheel as a value, dealing)"
commit = "see git log"
verdict = "No (check passed, power 1.00): the middle piece is not a sign of the row more often than on a dealt wheel. Flow E moreover does not look like the book and as many words of f66r as it writes are also written by a dealt wheel."
result = "One written sign of the row in the middle: f66r 55 words of 289, wheel dealt across rings 58.3 ± 10.1 (p 0.69). Two pieces without a middle 107 (dealt 83.8 ± 18.0), run of one sign 4, other middle 115, without beginning 3, without ending 5. Lines of f66r from one setting: 93 / 80 / 57 of 289 (line / block / page), dealt within the ring 96.3 (p 0.76), across 86.3 (p 0.29). back: E3 median 0.737, max 0.966; E2 and E1 max 1.000. Enciphered Latin: book words 0.04 to 0.20, a sign that the text does not write in 0.39 to 0.48 of the words, length 7.7 to 8.3 against 5.39."
facts = ["I403"]
files = ["three_run.txt"]
data_in_git = true
filled = "builder (worktree flow_1125), 25 Nov 2026"
```

**Where this comes from.** Flow E is a hypothesis of the agents from the break of flows A to D ([thread_beak_flow](../2026-11-25_thread_beak_flow/README.md)), not his words. It relies on two sentences of his from 25 Nov 2026 (chat of the wheel agent): "maybe you have some specific output words, so from qokar you copy qo or qok sometimes more times, because you don't jump randomly along circle 1" and on the assumption that a word carries two to four letters (according to the brief of the wheel agent; I did not see the literal wording).

## Flow E as a whole procedure

- **a) entry.** The letter is the number of its sign in the row, 0 to 16. The row is a counter, nothing is aligned by it.
- **b) between.** On each circle a finger on the mark; counting goes by signs of the circle from the finger. Shape `moving`: the finger of beginnings stays where the beginning of the previous word ended.
- **c) what to copy.** Word = beginning (item of ring 1 or 3 up to the counted-off sign) + middle (the sign of the row with that number) + ending (item of ring 4 from the counted-off sign). E3: three letters per word, one for each piece. E2: the first letter the beginning, the second the middle and the ending. E1: one letter all three pieces.
- **d) back.** The reader cuts off the longest ending of an item of ring 4 among the 17 from the finger, then the longest beginning of an item among the 17 from the second finger; the remainder is a sign of the row.
- **e) f66r.** The setting of a line is the ring of beginnings and two fingers.

Redrawing does not concern flow E: it takes only the order of the items and their signs.

## Example

The best setting of E3 (most back × book words): **finger of beginnings on `t` in `tchor` of ring 3, finger of ring 4 on the mark `y`**. Seventeen beginnings `t tch tcho tchor sh k ke ked kedar d dal 172 d daiin aiin o ot`, seventeen endings `y d as s teodar eodar odar dar ar otodal todal odal dal al sheky eky ky`.

```
f66r                                                 flow E3, finger of beginnings fixed
pdaiin oteedy opchedy chap chefchy shddy ypches …    otfeky o@171;y @172;yeky ot@169;var aiinyteodar dal@172;otodal …
sair shekey qokeedar okal okedy qokeedy qokal …      kedar@172;sheky @172;otodal daloodal tchofy @172;@170;odal shyeky …
ykshedy chady cthdy qokees cheeo okchody …           d@170;sheky dxdar kedardky dalsteodar tchokteodar dty @172;dar …
shdy qotedy chdy chedy qotedal chcpheor ykady …      dftodal tsas kedaroodal shdar @172;dy @172;ey tchofdal …
qokeeody qokeody qokeody qokar sheky qokeeody …      @172;vas tchvodal shydal @172;oodal omteodar tchoveky ked@172;ar …
ykeeody choekeey okeody chekeody qokeey dyky …       drar aiinvas otss ottal tdar dsteodar @172;feodar kedarrteodar
```

`@169;v`, `@170;`, `@171;`, `@172;` are numbered signs of the row. The output does not look like the book.

## 1. Killer (`three_run.txt`)

Words of f66r taken apart by the reader's rule without a setting:

| what remains in the middle | f66r | wheel dealt across rings (100 draws) |
|---|---|---|
| nothing (two pieces) | 107 | 83.8 ± 18.0 |
| **one written sign of the row** | **55** | **58.3 ± 10.1** (p 0.69) |
| run of one written sign (`ee`) | 4 | 3.1 ± 0.9 |
| other middle | 115 | 125.1 ± 12.6 |
| without beginning of an item | 3 | 6.6 ± 8.0 |
| without ending of an item | 5 | 12.1 ± 9.2 |

- **One sign of the row in the middle has 55 words, the dealt wheel gives 58.** The check passed (planted text 147 against 117), strength 1.00: no.
- Of those 55 the middle is `o` in 27 (`she·o·l`, `d·o·r`, `che·o·r`: the ending is the one-sign mark `l` or `r`), `e` in 11, `k` 5, `d` 4, `t` 3, `l` 2, `p` 1, `y` 1.
- **Only four words have the run `ee`**: `qok·ee·dar`, `qok·ee·dy`, `qok·ee·s`, `qok·ee·y`. `-edy` arises almost always as a beginning ending in `e` + `dy` (`oke·dy`, `che·dy`, `she·dy`), not as an `e` from the row.
- **Other middle (115 words)** is most often `che` (9), `ch` (6), `cth` (5), `ai`, `sh`, `aii`, `she` (4 each), `te`, `ol`, `al` (3 each). Sorted: 33 are the beginning of an item of ring 3 (`che`, `ch`, `sh`, `she`, `ke`, `te`, `ot`), 15 bench gallows, 18 another piece with `ch` or `sh`, 8 the ending of an item of ring 3, 5 the beginning of an item of ring 1, 36 others. This sorting is a description without a null.

## 2. Unambiguity back

Fingers tried: every beginning of an item of rings 1 and 3 × five marks of ring 4 with the most different endings (410 settings), key in order.

| shape | median | max | above 0.95 |
|---|---|---|---|
| E3 | 0.737 | 0.966 | 45 |
| E2 | 0.745 | 1.000 | 40 |
| E1 | 0.740 | 1.000 | 40 |

It fails where a piece stands twice in the window (`o`, `d`, `l`, `s`, `y` as one-sign items) and where the longest ending bites off the middle sign or the end of the beginning (`…d` + `ar` against `dar`). With a finger that moves, on text 0.79 against 0.86.

## 3. Does the output look like the book

| text | distinct words | book words | neighbour by one sign | `-edy` | `-eody` | length | `ch-` | `sh-` | with a sign the text does not write |
|---|---|---|---|---|---|---|---|---|---|
| f66r | 224 | 1.000 | 0.023 | 0.145 | 0.073 | 5.39 | 0.152 | 0.176 | 0.014 |
| E3, finger fixed | 223 | 0.069 | 0.016 | 0.000 | 0.000 | 8.07 | 0.000 | 0.100 | 0.481 |
| E3, finger moves | 284 | 0.048 | 0.000 | 0.000 | 0.000 | 8.17 | 0.090 | 0.055 | 0.464 |
| E2, finger fixed | 101 | 0.111 | 0.000 | 0.000 | 0.000 | 7.70 | 0.000 | 0.183 | 0.408 |
| E2, finger moves | 227 | 0.035 | 0.004 | 0.000 | 0.000 | 8.01 | 0.090 | 0.052 | 0.436 |
| E1, finger fixed | 17 | 0.201 | 0.000 | 0.000 | 0.000 | 8.27 | 0.000 | 0.000 | 0.391 |
| E1, finger moves | 226 | 0.038 | 0.000 | 0.000 | 0.000 | 7.91 | 0.000 | 0.066 | 0.405 |

- **The number of distinct words fits** (223 to 284 against 224) as soon as there are more letters per word or the finger moves. Nothing else fits.
- **The row as the middle writes signs that the text does not write**: seven of the 17 signs of the row (`v`, `x`, `m`, 169, 170, 171, 172) the text hardly has, and flow E puts them in 0.39 to 0.48 of the words.
- **No `-edy`, no `-eody`, no babble**; words half as long again as in the book.

## 4. Lines of f66r from one setting

93 words of 289 with a setting per line, 80 per block, 57 per page. Wheel dealt within the ring 96.3 (p 0.76), across 86.3 (p 0.29). The middle sign added 12 words against flow D (81 → 93) and 17 against the dealt wheel (79.2 → 96.3).

Line 5 (`f66r.54`) 7 of 8 (`kodary` is missing): ring 1 from `daram`, ring 4 from `d` in `teodar`. The words are counted here as beginning + sign + ending (for example `qok·e·eody`), so differently from the analysis without a setting, which takes them as two pieces (`qok··eeody`). The mark `teodar` from `d` returns on lines 4, 5, 12, 16, 18, 23, 27.

## `ch-`, `sh-` and the bench

- **Flow E writes `ch-` and `sh-` at the beginning** when the ring of beginnings is 3 (`ch`, `che`, `ched`, `chet` from `chedaiin` and `chety`; `sh`, `she` from `shes`) or 1 (`sh`, `she`, `shk` from `sh`, `sher`, `shkeal`). Of the 44 words of f66r in `ch-`, 19 come apart as two pieces, 7 with one sign of the row; of the 51 in `sh-`, 19 and 13.
- **It does not write `ch` and `sh` in the middle of a word** (`ok·ch·ody`, `qok·sh·d`, `op·che·dy`, `qo·che·ky`): that is 33 + 18 words of the "other middle". The smallest correction: the middle piece is not a sign of the row but the **beginning of an item of ring 3** (`ch`, `che`, `sh`, `she`, `ke`, `te`, `ot`).
- **Nothing writes the bench gallows** (15 + 3 words): the wheel does not have them. According to his sentences from 14 Nov, the bench is a setting or another disc; in the flow it would be an instruction (switch the ring, move the finger), not a copied piece. Not tried.

## A new whole flow from the break (our hypothesis, not built)

The break: the middle of a word is not from the row. What really stands in the middle is most often nothing (107 words), and when something, then a piece of an item of ring 3. The pieces of a word go along the circles from outside in.

- **a) entry.** The letter is a number 0 to 16 read off the row; the row is never copied.
- **b) between.** Three fingers, on rings 1, 3 and 4. After a word the finger moves to the place where it read (his "you do not jump randomly along circle 1").
- **c) what to copy.** Beginning of an item of ring 1 + piece of an item of ring 3 + ending of an item of ring 4, each by a count from its own finger. The number 0 means "nothing from this circle": that is how words of two pieces and of one arise.
- **d) back.** The reader cuts off the ending by ring 4, the beginning by ring 1, looks for the remainder on ring 3; each piece gives a number.
- **e) f66r.** The margin word and the column sign say where the fingers stand at the beginning of a block and a line.

It would be refuted by: the middle piece of the words of f66r is not a piece of an item of ring 3 more often than on a wheel dealt across rings (the same analysis, the same check). A weak spot in advance: the 107 words of two pieces want the number 0 at the middle letter in a third of the words, and the dealt wheel gives two pieces in 84 ± 18 words, so almost the same.

## Limits

- The analysis without a setting is greedy (longest ending, then longest beginning); a word with several readings takes the most favourable.
- The killer's null is dealing across rings, not within a ring, because the latter cannot change the analysis.
- Lines of f66r: letters free, the finger does not move within a line; 20 draws for the null.
- back only for the key in order and 410 settings (endings from five marks of ring 4); groups of letters weighted by the product of frequencies.
- The sorting of the "other middle" and the counts at `ch-` / `sh-` are a description without a null.
- His reading, `ch` and `sh` signs of the wheel, bench gallows outside the wheel.
- Cost: about 0.1 core-hours.
