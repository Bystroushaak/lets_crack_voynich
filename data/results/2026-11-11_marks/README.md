# What the marks lie on when a word is written (11 Nov 2026)

```toml
name = "marks"
date = 2026-11-11
what = "The second hour of ideas. For each word that has a way left after striking, it reads on which sign the mark of each disc lies on each ring of another disc (wheel `12|3|4`, wiring 1,2,2,0, the sign under the mark is skipped). Plus three probes: `q`-words by the position of the disc of ring 4, one sign inserted into a word that is not written, and a second mark on that inserted sign."
question = "Can one read from a written word where the marks stood? Which disc turns between words? Is `-eedy` the end of `oteeody` with the `o` skipped under a second mark?"
measure = "Members of readings to one sign for each mark and ring; share of neighbours in the line that read the same sign; number of words helped by an inserted sign, and where the other marks lie at that position."
null = "For neighbours: the same words dealt anew by page, by the same code (20 draws). For the inserted sign: the same mark on another sign of the same piece. For more marks: the same number of marks on other signs of the same discs (20 draws)."
control = "Planted text no. `tests/analysis/test_line_ways.py` (line 5 f66r: `x` on `d` of the row for six words), `tests/box/wheel/test_ways.py`."
script = "scripts/analysis/kolo/line_ways.py marks|beaks, module scripts/box/wheel/ways.py (Wired.pointing, Wired.lies, Wired more, writes); the probes in `put_in_probe_run.txt` have no command"
commit = "2211032a"
verdict = "which disc turns is a property of the solver, not of the text; a skipped sign under the second mark: no; all special signs as marks at once: no; `-eedy` is not on the wheel (observation)"
result = "f66r, f58r, f49v, f85r1 in his reading, 918 members with a way. One mark on one ring is read to one sign by 75 to 228 members. Neighbours reading the same sign: text 8 to 91 % by mark, dealt words the same (e.g. 78 % against 78 %, range 72–86). An inserted sign writes 96 of 256 unwritten words; inside a piece it is `o` (18 words) and `e` (14), mainly `-ee[o]dy`. No special sign of the third disc systematically lies on the inserted sign (at most 4 of 38 words). All special signs of the discs as marks at once: 122 of 256 against 121.8 (110–130) for marks anywhere."
facts = ["I313"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

RemoteFox 11 Nov 18:46: "ok, you have another hour". Follows `../2026-11-11_inner/`.

## 1. What the marks lie on (`marks`)

For each word the printout says on which sign the mark of which disc lies (`d1>r2:d` = mark of disc 1 on `d` of ring 2), when all the positions that remained after striking agree on it. Disc 0 carries rings 1 and 2, disc 1 ring 3, disc 2 ring 4.

Line 5 of f66r:

| word | disc 1 on ring 1 | disc 1 on the row | disc 0 on ring 4 | disc 2 on the row |
|---|---|---|---|---|
| `qokeeody` | `a` (`qokar`) | `d` | `t` (`oteeody`) | `t` |
| `qokeody` | `a` | `d` | `e` | 169v |
| `qokeody` | `a` | `d` | `e` | 169v |
| `qokar` | `a` | `d` | undetermined | undetermined |
| `sheky` | `a` | `d` | undetermined | undetermined |
| `qokeeody` | `a` | `d` | `t` | `t` |

Six words in a row have the mark of the disc of ring 3 on `d` of the row; the disc of ring 4 moves by one sign there and back (`t` and 169v are neighbours in the row).

Over four pages:

- **`q`-words pin the disc of ring 3.** `q` is on the wheel only in `qokar`, so the mark that cuts `qo` or `qok` always lies on `k` or `a` of `qokar`, i.e. above `d` of the row: `d` is read on the row by 66 of 218 read members. The rest of the `q`-word is then determined only by the disc of ring 4.
- **Which disc turns between words, I cannot tell from this.** Neighbours read the same sign at the mark of disc 0 on ring 4 in 54 of 69 pairs (78 %) and at the mark of disc 1 on ring 4 in 3 of 37 (8 %). Dealt words give the same: 78 % (72–86) and 14 % (5–24). It is a property of the solver. The only deviation: the mark of disc 2 on the row 70 % against 80 % (73–86), without f66r 64 % against 78 % (69–83); small counts, I do not read it.

## 2. `q`-words by the position of the disc of ring 4 (probe)

Of 112 `q`-words the wheel does not write 48 at one position, among them the most common ones (`qokchdy` 4×, `qokeedy` 2×, `qotedy` 2×). Another 41 leave the position free. The rest lie all around the circle; neighbouring positions with similar words are visible only for `oteeody`: `qokeeody` (mark on `t`), `qokeody` (on `e`), `qokaldy` (on `o`).

## 3. Inserted sign (probe)

The wheel has no item ending in `-edy` or `-eedy`; it has `-eody` (`oteeody`), `-ody` (`karody`), `-dy` (`dshdy`). Inserting one sign writes 96 of the 256 unwritten words. When the inserted sign stands inside a piece, it is `o` (18 words) or `e` (14): `chee[o]dy` 3×, `shee[o]dy` 3×, `qokee[o]dy` 2×, `olkee[o]dy` 2×, `opche[o]dy`, `qokee[o]dar`.

RemoteFox 8 Nov: "if there is something here in this circle at the beak, then you take single signs. if not, then you copy the right part. if so, then you skip the sign". Test: at the position that writes the word with the inserted sign, does a mark of the third disc lie on that sign? With the marks of the solver no (0 of 46 words, the mark does not lie on that item at all). With every special sign of the third disc as a mark: the best lies on the inserted sign for 4 of 38 words and for 3 to 4 on another sign of the same piece. **No.**

## 4. All special signs of a disc as marks at once (`beaks`): ne

`qokeedy` can be assembled from pieces that are on the wheel: `q` + `okee` (the start of `okeey` or `okees` on ring 1) + `dy`. The solver does not allow it, because `q` and `okee` are both from ring 1 and one mark cannot cut two items of the same ring at once. But a disc carries more special signs (disc 0 27, disc 1 4, disc 2 5). When all are marks at once, the ring is cut in several places simultaneously and the spacings are fixed, given by the drawing.

Of the 256 words that one mark per disc does not write, all special signs as marks write | the same number of marks on other signs of the same discs (20 draws):

| marks | written | null |
|---|---|---|
| discs 1 and 2 | 122 | 121.8 (110–130) |
| discs 0, 1 and 2 | 131 | 129.2 (123–135) |
| discs 1 and 2, without f66r (209 words) | 94 | 92.6 (84–101) |

More marks write about half of the remaining words, but marks anywhere do the same. The spacings of the special signs therefore carry nothing. The same in a tighter form came out on 10 Nov (`../2026-11-10_knife_sieve/`).

## What it says

- The `marks` printout is a tool for looking: "the wheel stood like this" can be said by the sign under each mark.
- Skipping the sign under a second mark or more marks at once is not confirmed by this model of the wheel. `-eedy` remains as a place where the text differs from the wheel by one sign.
- In two hours eight shapes fell for how the wheel moves or cuts inside a word. What holds is only the floor: a fifth of the words the wheel does not write at one position, and mainly the most common ones (`qokeedy`, `qokchdy`, `chedy` with `ch` inside, `-eedy`).

## 5. One turn for the family `-eedy` / `-edy` (probe): ne

31 unwritten words end in `-edy` or `-eedy` (`cheedy` 3×, `sheedy` 3×, `qokeedy` 2×, `qotedy` 2×, `qotchedy` 2×, `olkeedy` 2×). Split before `dy`, the start at one position, `dy` after a turn of one disc. The best turn writes 22 (disc 0), 19 (disc 1), 19 (disc 2) words of 31. The same `dy` behind random starts of other unwritten words: 21.1 (16–26), 20.3 (16–25), 20.8 (16–24). `dy` is on the wheel in so many places that a fixed turn determines nothing.

## Where next (the wheel agent)

Short pieces (`dy`, `y`, `o`, `ch` under a mark) lie everywhere on the wheel, so every shape that allows them at a second position writes almost anything, and every one that does not allow them leaves a fifth of the words unwritten. Between those two walls I tried eight shapes in two hours and none holds. I would not try another shape blindly. What I have is the `marks` printout, with which one can say "the wheel stood like this" for each word, and a list of places where the text differs least from the wheel: `-eedy` against `-eody`, `ch` inside a word. Those places are worth going through with the scan in hand.

## What it does not say

- Probes 2, 3 and 5 have no command in the repo; the numbers are from `put_in_probe_run.txt`.
- One wiring and one rule. There is no planted check.

## Printouts

- `marks_four_pages_run.txt`, `marks_without_f66r_run.txt`
- `put_in_probe_run.txt`
- `beaks_discs_1_2_run.txt`, `beaks_discs_0_1_2_run.txt`, `beaks_discs_1_2_without_f66r_run.txt`
