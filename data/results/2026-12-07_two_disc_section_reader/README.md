# 2026-12-07 two_disc_section_reader

```toml
name = "two_disc_section_reader"
date = 2026-12-07
what = "A wheel of two discs with geometry: rings 1 and 2 stand, the inner disc (rings 3 and 4) is set for a section of text (paragraph, block of the f66r column) by a mark onto a sign of the row and stands; a letter is found on the row of seventeen and what lies on its ray is copied: a piece of the item of ring 1 above it and a piece of the item of ring 3 or 4 below it. Encipherer and decipherer from one table (`box.wheel.two_discs`)"
question = "Does one turn of the inner disc per section write the words of the section from single rays, is it the drawn geometry (what lies under what) that does it, or would any wheel with these items do it, and can a section of the manuscript be read this way?"
measure = "description: sum over sections of the number of words that the best turn of a section writes, for the shape of the copy and the mark of the disc; reader: C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters)"
null = "same code, 20 draws each: `matched` (items of rings 1, 3 and 4 dealt among the places of items with the same number of signs, items with a mark stand), section boundaries shifted on a page (`shift`) and the words of a page dealt among sections (`deal`); for the reader `line` (inner words of a line in a new order), `matched` (the same text read with a dealt wheel) and `borders` (shifted section boundaries)"
control = "the component holds the table of the wheel and the line f66r.54 (I290) in tests; plant: Latin written by the same encipherer to the shape of the manuscript, the turn drawn for each section. Full plant (every word is a word of the encipherer): hand 2, 12 pages, in five views 62 of 62 turns found and 0.985 to 1.000 letters back, read in three views, in two one draw of one null is missing (one and two draws). Sparse plant (the encipherer writes only as many words of a section as the reader reads in the manuscript, 5 to 16%): of 20 cells 2 read (each on another hand and in another view, both only with the unread words skipped), with a second seed not one"
script = "workbench/b0/2026-12-07_disky/disc_describe.py (description), disc_show.py (demo, breaks), disc_reader.py (reader, plant, nulls), disc_pool.py (pieces for the pool), shared disc_common.py; component scripts/box/wheel/two_discs.py"
commit = "see git log"
verdict = "as a whole procedure no: the encipherer writes with one turn per section 12% of the words (with the nest 19%), a wheel with dealt items 11% (17%), shifted section boundaries the same; reading of the manuscript undecided and not run, because at the share of words that the encipherer can do in the manuscript (5 to 16%) the reader does not reliably find planted Latin: of 20 sparse plants two passed and not one repeated with a second seed"
result = "f57r + f88v + f66r (507 words, 20 sections), shape head of ring 1 + end of ring 3 or 4 measured by the number of row signs: 62 words against 55.7 on the dealt wheel (at most 62, above 19 of 20) and 61.2 with shifted boundaries; with the nest of one neighbouring item 98 against 87.8 (at most 93, above 20 of 20), the difference is carried by `qokeody` and `qokeeody` from `qokar` + `oteeody` (I290). Regardless of geometry only 40 to 47% of the words have a head on ring 1 and an end on ring 3 or 4. Added 8 Dec 2026 (I425): the nest counted the neighbour through the whole item; with the neighbour as a single row sign 91 against 79.5 and words in `-eody` do not carry the difference (5 against 4.8)"
facts = ["I424"]
files = ["describe_run.txt", "show_lines_run.txt", "show_breaks_run.txt", "show_excess_run.txt", "profile_run.txt", "plant.jsonl", "gate_run.txt"]
data_in_git = true
filled = "builder (branch disky_1207), 7 Dec 2026"
```

**Where the assignment came from.** A hypothesis of the outer reader of 4 and 5 Dec 2026 (`remotefox/remotefox_otoceni_a_uprava.md`), not RemoteFox's thesis. His sentence it starts from (4 Dec 2026): "well if the main part of the message selects the base of the word then it's a rotation on a disc, no?"; on the evening of 7 Dec, to what the reader proposed: "yeah, try everything she wanted to try". Everything else (two discs `12|34`, the turn holds per section, what is copied from a ray) is an axis. It follows I290 (one position of the wheel composes the line `f66r.54`), I296 (the shape of I290 is not a rule of a line), I402 (procedures reading an item of one circle by the sign of another), I417 and I418 (the switch `-eody` / `-edy`). The table form of the same hypothesis measured in parallel (shift per section without geometry) is a different result; here is only what the table cannot do: what lies under what at which turn.

**Result:** ne as a whole procedure. With one turn of the inner disc per section the encipherer writes at most 62 words of 507 (12%), a wheel with dealt items 55.7 (at most 62) and the same text with shifted section boundaries 61.2: a section as a unit of turn is not visible in the text, and the drawn geometry gives six words more than a random one. With the nest (also the neighbouring item before and after the ray) 98 words against 87.8 (at most 93); that difference stands above all 20 dealt wheels and is carried by `qokeody` (7 against 0.2) and `qokeeody` (3 against 0.1), that is `qok` from `qokar` + `eody` / `eeody` from `oteeody`: the demo of I290, this time also on `f57r.1–5` and `f88v.15–20`. Reading of the manuscript undecided and not run: of 20 sparse plants (the encipherer writes only as many words as it can in the manuscript) the reader read two and not one with a second seed.

**Limits:** only the wheel `12|34` (ring 2 does not turn against ring 1); a word at most from two pieces of one ray (three pieces r1 + r3 + r4 are counted only as a ceiling without geometry); first reading of the word from `box.sources`; the wheel has no bench gallows, the encipherer does not write a word with one; the description rests on three pages (507 words), the probe of the reader on hand 2 (12 pages), the gate on both hands; nulls after 20 draws, one seed of the plant per cell (two for the only cell that passed); plant in Latin only; the rule "above all 20 draws" has for one measure of many a weak weight (here 21 rows shape × nest). The null `matched` does not move everything: `oteeody` is the only item of seven signs on ring 4 and stands in place in all 20 dealt wheels (`qokar` moves in 19 of 20), just as the 29 single-sign items of ring 4 only change among themselves; the difference for `qokeody` therefore measures the place of `qokar` against the standing `oteeody`, not both.

**Added 8 Dec 2026.** The check of the component in the result [`2026-12-08_skip_step_two_discs`](../2026-12-08_skip_step_two_discs/README.md) (I425) showed two things; the numbers and outputs stay here as they were measured.

- **The nest counted the neighbour through the whole item.** For the neighbouring item all the row signs above it were taken, not one outermost: the neighbour `qokar` gave the end `kar` instead of `r`, and so `qokeody` arose. With one outermost sign (`count="edge"`) the nest ± 1 on 507 words with the mark `drawn` is 91 against `matched` 79.5 (with the old count in the same run 97 against 87.4; according to the README of the new result 91 stands above all 20 draws, its output does not carry the number of draws at the sum), but words in `-eody` do not carry the difference: 5 against 4.8, with the old count 11 against 7.8. The sentence "the difference is carried by `qokeody` and `qokeeody`" in the result, in the header and in the sections below holds only for the old count.
- **The shape of I290 does not write `qokeeody` without the nest.** The cut at the sign under the ray (`head.without` + `tail.with`) does not write it without the nest at any of the 68 turns of any of the three marks; the test of the component covered it by uniting two shapes and is rewritten for each shape separately. `qokeeody` is written by the cut by the row at turn 65 from the ray `r` of the fourth quadrant and with a tolerance of ± half a place of the row (`slack=0.5`) the same ray also writes `qokeody`; the shape of I290 writes `qokeeody` only with the tolerance, on the mark `v3` at turn 61.

## Encipherer and decipherer

Component `scripts/box/wheel/two_discs.py`, tests `tests/box/wheel/test_two_discs.py`.

- **A place** is one of the 68 signs of the row (ring 2), place mod 17 is the letter, place divided by 17 the quadrant. **The ray** of a place goes through the centre of its sign.
- **The turn** of the inner disc is given by a sign, not by degrees: the mark of the disc lies on the centre of the row sign at the place `turn` (0 to 67). The mark is an axis: `drawn` (the point of the disc that lies on the drawing under the first `o`; turn 0 is the drawing), `v3` and `v4` (the bare `v` of rings 3 and 4).
- **What lies on the ray** (`Lying`): the item, the sign of the item under the ray and two counts on the row that survive a redrawing of the wheel: how many row signs lie above the item up to the ray and how many from the ray to its end. A ray in a gap between items meets nothing.
- **The shape** (`Shape`) says what is copied: from ring 1 nothing / the row sign itself / the whole item / head / end; from the inner disc nothing / the whole item / head / end, from ring 3, 4, or either. The head and end are measured by the count on the row (`row`), by the sign under the ray inclusive (`with`) or exclusive (`without`). 197 shapes in all. Word = outer piece + inner piece.
- **The nest** (`reach`): an item one (two) before and after the ray is met too, as if the ray lay on its nearer outermost sign.
- **The table** of one turn and shape: place → words. `write(letter, quadrant)` is the encipherer, `read(word)` the decipherer: the letters whose places write the word. One letter = read, more = ambiguous.
- **Unambiguity** (share of words of the table written at the places of two and more letters, `describe_run.txt`): a cut by the row 0.08, a cut by the sign under the ray 0.01, whole + whole 0.13, row sign + end 0.00; with the nest of one item 0.67, 0.29 and 0.78, with two 0.79, 0.49 and 0.89. The nest thus writes more, but the reader no longer recognises the letter.

## Description in place (without verdict)

`describe_run.txt`. Sections: two paragraphs of `f57r`, three paragraphs of `f88v`, fifteen blocks of the column `f66r`; 507 words. For a shape and mark each section takes the turn that writes most of its words; the measure is the sum over sections.

| shape (ring 3 or 4) | mark | drawn wheel | `matched` mean / at most | above how many of 20 | boundaries shifted |
|---|---|---|---|---|---|
| (a) whole item + whole item | `v4` | 25 | 19.5 / 28 | 14 | 23.5 |
| (b) head + end, by count on the row | `drawn` | 62 | 55.7 / 62 | 19 | 61.2 |
| (b) head + end, sign under the ray (shape of I290) | `v3` | 43 | 45.8 / 51 | 3 | 43.8 |
| (c) row sign + end | `drawn` | 36 | 35.3 / 41 | 11 | 35.0 |
| (c) row sign + whole item | `v4` | 32 | 34.2 / 36 | 1 | 31.5 |
| only the item of ring 1 | `drawn` | 14 | 19.0 / 25 | 2 | 14.0 |
| only the item of ring 3 or 4 | `drawn` | 40 | 40.0 / 40 | 0 | 40.0 |
| best of all 197 shapes and 3 marks (each wheel its own) | | 62 | 58.7 / 62 | 19 | 61.3 |
| (b) by count on the row, nest ± 1 | best of three (with the mark `drawn` 97 against 87.1, table below) | 98 | 87.8 / 93 | 20 | |
| (b) by count on the row, nest ± 2 | best of three | 115 | 98.3 / 107 | 20 | |
| (b) sign under the ray, nest ± 1 / ± 2 | `v3` | 82 / 93 | 79.4 / 84 and 89.1 / 96 | 14 and 18 | |
| (a) whole + whole, nest ± 1 / ± 2 | `v4` | 42 / 44 | 42.5 / 44 and 44.2 / 45 | 2 and 4 | |

Ceiling of the family (any turn, shape and mark for each word separately): 219 words of 507, dealt wheels 199.8 (at most 221).

Section → best turn → coverage → the same on `matched`, shape (b) by count on the row, mark `drawn`; without the nest and with the nest ± 1:

| section | words | `-eody` / `-edy` | turn | writes | `matched` mean / at most | turn with the nest | writes | `matched` mean / at most | what it writes with the nest |
|---|---|---|---|---|---|---|---|---|---|
| `f57r.1–5` | 41 | 13 / 0 | 2, 30 | 3 | 3.00 / 4 | 65 | 6 | 5.50 / 6 | `dy shey qokeeody qokeody sheey daiin` |
| `f57r.6–11` | 46 | 0 / 11 | 6, 20 | 4 | 4.10 / 5 | 6, 7, 16, 18, 19… | 5 | 5.40 / 6 | `dy dal sar al daiin` |
| `f88v.6–10` | 39 | 2 / 0 | 10, 42, 53 | 3 | 3.10 / 4 | 42 | 5 | 5.15 / 6 | `aiin`×2 `shor key dar` |
| `f88v.15–20` | 46 | 11 / 1 | 36, 50 | 5 | 3.85 / 5 | 1, 67 | 9 | 5.15 / 7 | `sheo`×2 `sheody qokeody`×3 `dal ol dy` |
| `f88v.21–26` | 46 | 3 / 2 | 19 | 6 | 4.80 / 7 | 16, 19, 20 | 8 | 8.75 / 11 | `ain qoky daiin`×3 `aiin saiin shy` |
| `f66r.50–51 rary` | 18 | 0 / 5 | 12, 14, 23, 25, 35 | 1 | 1.25 / 3 | 2, 3, 4, 12, 13… | 1 | 1.35 / 3 | `qokal` |
| `f66r.52–53 sals` | 19 | 0 / 4 | 5 | 2 | 1.45 / 2 | 0, 5, 27, 28, 29… | 2 | 2.00 / 2 | `shdy dar` |
| `f66r.54–56 qor` | 19 | 7 / 1 | 8, 65 | 2 | 1.15 / 2 | 65 | 4 | 2.05 / 4 | `qokeeody`×2 `qokeody`×2 |
| `f66r.57–58 dary` | 20 | 1 / 0 | 5 | 3 | 3.00 / 4 | 1, 62, 67 | 5 | 4.95 / 6 | `dol qokeody das shky dar` |
| `f66r.59–60 ykeol` | 18 | 0 / 2 | 6, 7, 9, 13, 16, 18… | 1 | 1.10 / 2 | 18 | 3 | 1.70 / 3 | `shor sheodal qoty` |
| `f66r.61–62 saly` | 18 | 0 / 3 | 19 | 3 | 2.95 / 4 | 6, 7, 8, 16, 18… | 3 | 3.05 / 4 | `daiin`×2 `ol` |
| `f66r.63–64 salf` | 19 | 0 / 1 | 34, 48, 53 | 2 | 1.55 / 2 | 51 | 3 | 2.55 / 4 | `dar sheol shed` |
| `f66r.65–66 fary` | 17 | 2 / 3 | 6 | 4 | 3.20 / 4 | 6, 7, 8, 14, 15… | 5 | 5.15 / 7 | `shedy`×2 `ry dal al` |
| `f66r.67–68 qotesy` | 21 | 3 / 2 | 6 | 5 | 4.70 / 6 | 6, 7 | 9 | 7.75 / 9 | `shedy`×2 `ol daiin`×2 `dal dol shy dor` |
| `f66r.69–71 ykaly` | 30 | 4 / 3 | 47 | 6 | 4.70 / 6 | 4, 5, 6, 49 | 8 | 8.15 / 10 | `oky ol qoky sheol shol`×2 `kal dal` |
| `f66r.72–73 doly` | 20 | 1 / 4 | 47 | 4 | 2.65 / 4 | 4, 15, 16, 36, 37… | 5 | 4.15 / 5 | `ol ld qoky shey dor` |
| `f66r.74–75 saiin` | 20 | 2 / 3 | 16, 19, 47 | 3 | 2.65 / 4 | 22 | 6 | 4.50 / 5 | `qoky daiin sheor ol ar rol` |
| `f66r.76–77 qokal` | 19 | 1 / 2 | 12, 16, 47, 51, 62 | 2 | 1.85 / 3 | 4, 6, 19, 20, 48… | 4 | 3.90 / 6 | `sheol ar qokal qoky` |
| `f66r.78–79 qolsa` | 17 | 0 / 7 | 4, 5, 10, 11, 15, 17… | 1 | 1.65 / 2 | 5, 6, 7, 8, 10… | 3 | 2.95 / 4 | `dor sheol kody` |
| `f66r.80–81 raral` | 14 | 0 / 2 | 10, 55, 56 | 2 | 1.65 / 2 | 18, 58 | 3 | 2.95 / 4 | `daiin shey raiin` |
| sum | 507 | | | 62 | 54.3 / 62 | | 97 | 87.1 / 93 | |

Answers to the questions of the assignment:

- **A different turn for `-eody` than for the neighbouring `-edy`?** Without the nest not in anything that could be read: the best turn of a section writes 1 to 6 short words (`dy`, `dal`, `ol`, `daiin`) and a dealt wheel the same. With the nest yes, but narrowly: all three sections of the `-eody` regime (`f57r.1–5`, the block `qor` on `f66r`, `f88v.15–20`) take the turn at which `oteeody` lies under `qokar` or right beside it (the mark on the `y` of the fourth quadrant, that is the inner disc three row signs back: turn 65, 65 and 67 / 1), the neighbouring sections with `-edy` elsewhere (6, 7, 16 to 20). But that turn writes from the words in `-eody` only `qokeody` and `qokeeody` and one `sheody`: 2 of 13 words in `-eody` in `f57r.1–5`, 4 of 7 in the block `qor`, 4 of 11 in `f88v.15–20` (`qokeody` three times and `sheody`). `cheody`, `okeody`, `oteody`, `cheeody` it does not write; `sheody` and `okeody` are written by the dealt wheel even more often than by the drawn one (3.6 against 1 and 2.0 against 0, `show_excess_run.txt`).
- **Does `oteeody` lie in the path of reading at it?** Yes, every written ending `-eody` / `-eeody` is from `oteeody` (ring 4). But the `dy` of the words `shedy` and `shdy` in the blocks without `-eody` is from the same item (`she|r` + `oteeo|dy`): `oteeody` is in the path in both regimes and the regime does not distinguish.
- **Is the turn of a block of `f66r` related to the margin word?** No. Only two margin words are an item of the wheel (`saly`, ring 1 above `l d` of the first quadrant; `saiin`, ring 1 above `172` of the fourth quadrant) and the best turns of their blocks (19; 16, 19, 47) do not fall on those places. The other thirteen are neither an item nor the head of an item.
- **Section boundaries:** shifted boundaries give 61.2 against 62 (best shape and mark for each draw separately: 61.3 against 62). That words written by one turn lie together exactly in the sections, the text does not show.

### Demo: what the encipherer writes and what not

`show_lines_run.txt`, shape (b) by count on the row, mark `drawn`, without the nest; `[-]` = does not write. After the word the row sign and quadrant, the item of ring 1 and the item of the inner disc.

- `f57r.1–5`, turn 2 (mark on the `d` of the first quadrant), 3 words of 41: `sheody` (twice; `169v` q4: `sh|keal` + `ot|eeody`), `dy` (`170` q2: `d|aiir` + `y`). It does not write: `poeeockhey odain cheop shocfhey sheep eodam daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody dchos cheocthy qoteeody octhody okeeody chteody qokcho daiin cheeodam`.
- `f57r.6` (second paragraph, turn 6), 1 word of 9: `dy`; it does not write `tcheodal okam chckhey okchdy doctho opchey kedaiin oforam`.
- `f66r.50–51` (block `rary`, turn 12), 1 word of 18: `qokal` (`r` q4: `qok|ar` + `deeod|al`). It does not write `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals sair shekey qokeedar okal okedy qokeedy okedy qokshd`.
- `f66r.52–53` (block `sals`, turn 5), 2 of 19: `shdy` (`y` q4: `sh|er` + `oteeo|dy`), `dar` (`m` q2: `d|dal` + `dked|ar`). It does not write `ykshedy chady cthdy qokees cheeo okchody chekeey chedy chckhy qotedy chdy chedy qotedal chcpheor ykady qotey kolar`.
- `f66r.54–55` (block `qor`, turn 8), 2 of 16: `qokar`, `dyky`. It does not write `qokeeody qokeody qokeody sheky qokeeody okedy kodary ykeeody choekeey okeody chekeody qokeey chctho rotaiin`. With the nest (turn 65): `qokeeody` (`r` q4: `qokar` + `oteeody`), `qokeody` twice (`v` q4) and the second `qokeeody`; `qokar`, `sheky` and the whole line `.55` not.

### Where exactly it breaks

`show_breaks_run.txt`, without geometry: a word needs a **head** (the beginning of an item of ring 1) and an **end** (the end of an item of ring 3 or 4). Any head with any end:

| | `f57r` + `f88v` + `f66r` | hand 2, 12 pages | hand 3, 12 pages |
|---|---|---|---|
| head + end exist | 0.400 | 0.465 | 0.395 |
| a whole single item | 0.028 | 0.042 | 0.040 |
| head only on rings 3 and 4 (`chedy`, `cheody`, `chol`, `cheey`, `oteedy`) | 0.124 | 0.092 | 0.131 |
| for no head is there an end (`qokeedy`, `qokedy`, `qokeey`, `qoteedy`, `lchedy`, `sheedy`, bench gallows) | 0.428 | 0.395 | 0.428 |
| the head is on no ring | 0.020 | 0.006 | 0.006 |

- **Ring 1 has no item that begins with `ch`** (the first signs of its 51 items: `o` 13, `d` 10, `s` 7, `v` 3, `r` 3, `sh` 3, `a`, `l`, `y`, `k` 2 each, `m`, `f`, `p`, `q` 1 each). `chedy` (128 times on 12 pages of hand 2), `cheody`, `chol`, `cheey` therefore have no outer stem; `ch` begins only `chedaiin` and `chety` on ring 3.
- **The sequence `e d y` is in no item of the wheel.** Endings in `dy` on the inner disc are only `dy`, `ody`, `eody`, `eeody` (all from `oteeody`). A word in `-edy` can be written only by a cut between `e` and `dy`, that is by a head ending in `e` (`she|r`, `oke|es`, `ote|y`). `qok-` has a single item, `qokar`, and that does not give a head in `e`: `qokedy` and `qokeedy` (103 each on 12 pages of hand 2) cannot be written at all. `qokeody` and `qokeeody` can. The wheel has for `qok-` endings with `o` and does not have endings without `o`.
- **What would repair it, counted only as a ceiling without geometry:** an end also from the end of an item of ring 1 raises the share to 0.45 to 0.50 (`qokeey` is added), three pieces from one ray (head r1 + end r3 + end r4) to 0.49 to 0.55 (`qokeey`, `qotar`, `qotaiin`, `lkaiin`). Neither repairs `chedy`, `qokedy` or `qokeedy`. None of this is built or measured against `matched`; it is the limit of what an extension of the shape could give.

## Reader: strength probe

`plant.jsonl`, `gate_run.txt`, `profile_run.txt`. The reader (`disc_reader.read`): for each section the turn at which most of its words are read as exactly one letter; a word that no place writes or that places of two letters write is unread. The letters go to the battery as `decrypt.Reading` (section = paragraph, a read word one place), `decrypt.solve(shifts=False)` relabels the 17 places freely, `decrypt.segment` divides into Latin forms. Rule: read = C and E above all 20 draws of each of the three nulls.

How the plant differs from the manuscript (hand 2, 12 pages, 4,481 words, 1,138 different, mean 4.94 EVA signs; the most frequent `ol shedy qokain chedy qokeedy qokedy`):

| view | manuscript: words read at the best turn of a section | plant: different words | mean length | words of the plant that the text has | words with a sign that the text does not write | line of the plant |
|---|---|---|---|---|---|---|
| (a) whole + whole, `v4` | 0.044 | 850 | 7.53 | 0.021 | 0.173 | `sherokeeod dshdykedar sherf sardeeodal sherf dshdyotodal` |
| (b) by count on the row, `drawn` | 0.129 | 619 | 3.28 | 0.221 | 0.108 | `dr oodar dr ak dr oodar dar dd oodar dkodal` |
| (b) sign under the ray, `v3` | 0.100 | 814 | 5.04 | 0.124 | 0.121 | `okteeody dty aes dydal okteeody dty okteeody dty` |
| (c) row sign + end, `drawn` | 0.085 | 648 | 3.97 | 0.148 | 0.392 | `171o dsh 171n sf 171ody dt 171n tin dsh 172iin` |
| (b) by count on the row, nest ± 1 | 0.110 | 823 | 3.49 | 0.162 | 0.139 | `oor ain so171' aiin oar dddar pchn dty ot oaiin` |

A plant of the same encipherer does not resemble a book: only 2 to 22% of its words are words of the text, 11 to 39% carry a sign that the text never writes, and the words are short (3.3 signs) or long (7.5) against 4.9.

Two plants. **Full**: every word of the text is a word of the encipherer (a test of the tool). **Sparse**: a word of the encipherer is only as many words of a section as the reader reads in the manuscript in that section, the others stay words of the manuscript; that is the strength that the reader has on the manuscript. An unread word either breaks the run of letters (as the battery always does), or is skipped and the read letters of the section follow one another (then the rest of the text would be filler, which the project does not assume; kept alongside as the best case).

Probe, hand 2, 12 pages (`gate_run.txt`; number of draws of 20 above which the text stands, in the order `line` / `matched` / `borders`):

| view | plant | words read | letters back | turn found | C | C above | E | E above | verdict |
|---|---|---|---|---|---|---|---|---|---|
| (a) whole + whole, `v4` | full | 0.996 | 0.996 | 1.000 | −3.182 | 20 / 20 / 19 | 0.807 | 20 / 20 / 20 | ne by one draw |
| | sparse, breaks | 0.046 | 0.846 | 0.661 | −3.830 | 13 / 1 / 12 | 0.000 | 0 / 0 / 0 | ne |
| | sparse, skips | 0.045 | 0.856 | 0.629 | −3.894 | 17 / 18 / 18 | 0.182 | 2 / 11 / 2 | ne |
| (b) by count on the row, `drawn` | full | 0.992 | 0.992 | 1.000 | −3.198 | 20 / 20 / 20 | 0.789 | 20 / 20 / 20 | read |
| | sparse, breaks | 0.156 | 0.986 | 0.919 | −4.039 | 8 / 9 / 20 | 0.014 | 11 / 20 / 12 | ne |
| | sparse, skips | 0.151 | 0.925 | 0.823 | −4.451 | 20 / 20 / 19 | 0.406 | 15 / 20 / 14 | ne |
| (b) sign under the ray, `v3` | full | 0.994 | 0.994 | 1.000 | −3.405 | 20 / 20 / 18 | 0.713 | 20 / 20 / 20 | ne by two draws |
| | sparse, breaks | 0.109 | 0.980 | 0.903 | −3.913 | 15 / 0 / 20 | 0.000 | 0 / 0 / 0 | ne |
| | sparse, skips | 0.111 | 0.984 | 0.919 | −3.870 | 20 / 20 / 20 | 0.393 | 16 / 16 / 19 | ne |
| (c) row sign + end, `drawn` | full | 1.000 | 1.000 | 1.000 | −3.170 | 20 / 20 / 20 | 0.815 | 20 / 20 / 20 | read |
| | sparse, breaks | 0.094 | 0.955 | 0.742 | −3.831 | 19 / 1 / 10 | 0.000 | 0 / 0 / 0 | ne |
| | sparse, skips | 0.095 | 0.997 | 0.887 | −3.721 | 20 / 20 / 20 | 0.513 | 20 / 20 / 20 | read |
| (b) by count on the row, nest ± 1 | full | 0.985 | 0.985 | 1.000 | −3.187 | 20 / 20 / 20 | 0.789 | 20 / 20 / 20 | read |
| | sparse, breaks | 0.132 | 0.923 | 0.806 | −4.042 | 10 / 4 / 11 | 0.027 | 19 / 20 / 18 | ne |
| | sparse, skips | 0.132 | 0.903 | 0.790 | −4.176 | 20 / 20 / 20 | 0.424 | 19 / 20 / 20 | ne by one draw |

The reader itself works: it finds the turn of a section in all full plants (62 of 62) and even in sparse ones it returns 85 to 100% of the planted letters. But the battery does not recognise a language in them: when an unread word breaks the run, runs of one to two letters remain and E is zero; when the unread words are skipped, C mostly stands above the nulls, E does not. The only sparse cell of the probe that passed is (c) row sign + end with skipping.

The gate for that single view (a second seed on the same text and the other texts):

| text, sparse plant, (c) row sign + end, skips | words read | letters | letters back | turn found | C | C above | E | E above | verdict |
|---|---|---|---|---|---|---|---|---|---|
| hand 2, 12 pages, seed 0 (probe) | 0.095 | 425 | 0.997 | 0.887 | −3.721 | 20 / 20 / 20 | 0.513 | 20 / 20 / 20 | read |
| hand 2, 12 pages, seed 1 | 0.094 | 420 | 0.982 | 0.758 | −3.979 | 20 / 20 / 19 | 0.357 | 13 / 18 / 12 | ne |
| hand 3, 12 pages | 0.069 | 383 | 0.933 | 0.420 | −3.830 | 20 / 20 / 20 | 0.175 | 8 / 18 / 14 | ne |
| hand 2, 6 pages | 0.080 | 188 | 0.983 | 0.733 | −3.847 | 20 / 17 / 14 | 0.308 | 0 / 5 / 1 | ne |
| hand 3, 6 pages | 0.074 | 198 | 0.929 | 0.429 | −3.926 | 16 / 8 / 4 | 0.263 | 18 / 19 / 20 | ne |
| hand 2, 3 pages | 0.092 | 120 | 0.991 | 0.778 | −3.588 | 20 / 19 / 19 | 0.600 | 20 / 20 / 20 | ne by two draws |
| hand 3, 3 pages | 0.070 | 101 | 0.936 | 0.386 | −3.666 | 15 / 7 / 1 | 0.178 | 12 / 16 / 15 | ne |
| `f57r` + `f88v` + `f66r` | 0.087 | 44 | 0.972 | 0.350 | −3.259 | 18 / 13 / 19 | 0.182 | 1 / 13 / 14 | ne |

The pass did not repeat even with a second seed on the same text.

Alongside, view (b) by count on the row on hand 3 (12 pages, 5,589 words, 12% read): a sparse plant with breaking of the run ne (C −4.032 above 11 / 5 / 20, E 0.009 above 11 / 19 / 8); with skipping seed 0 read (C −4.101 and E 0.287 above all 60 draws), seed 1 ne (C −4.460 above 20 / 9 / 17, E 0.230 above 2 / 19 / 7). On hand 2 the same view with skipping did not pass (probe table).

Altogether 20 sparse plants: 2 read, each on another hand and in another view, both with skipping and not one with a second seed. **Reading of the manuscript is therefore undecided and was not run**, no registration was made (`disc_reader.py register` would write zero texts: a text is run under a view only when the read sparse plants of both seeds are there). The reader touched the manuscript only for the share of read words (table above) and for the places where a sparse plant writes; neither C nor E of the manuscript is computed. The rule "above all 20 draws of three nulls" is strict: two full plants fail on it by one and two draws of the null `borders`, which for a full plant remains largely readable (72 to 78% of the words read even after the boundaries are shifted).

## What follows from it (the builder's hypotheses, not measured)

> ?? The wheel has for the stem `qok-` a single item (`qokar`) and for the ending `-dy` a single item (`oteeody`), and that gives only endings with `o`. `qokeody` and `qokeeody` are thus the only words of the family `qok-…-dy` that can be copied from the wheel with one ray; `qokedy` and `qokeedy` cannot be copied from the wheel by any cut. If the wheel is an aid, then `-edy` arises by a step that leaves out the `o` of `oteeody` (his "if yes, then you skip a sign", 8 Nov 2026, about a step according to the state of the wheel), not by another turn: the regime `-eody` would be a copy without that step, the regime `-edy` a copy with it. That is a prediction that can be tried in place: in the `-eody` sections the endings should be `eody` / `eeody` from `oteeody` unchanged, in the `-edy` sections the same pieces without `o`.

> ?? Half of the words have no outer stem on ring 1 (`ch-`) and `ch` is only on ring 3. The split "the outer ring gives the stem, the inner disc the edit" therefore does not fit the family `ch-`; for it the stem would lie on the inner disc.

**Files:** `describe_run.txt` (description, nulls, sections, margin words, nests), `show_lines_run.txt` (demo by words), `show_breaks_run.txt` (breaks and ceilings), `show_excess_run.txt` (words that carry the difference against `matched`), `profile_run.txt` (plant against manuscript), `plant.jsonl` and `gate_run.txt` (strength probe).
