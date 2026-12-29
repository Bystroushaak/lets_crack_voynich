# Words that no layout of the wheel writes (11 Nov 2026)

```toml
name = "never"
date = 2026-11-11
what = "A list of row members for which none of the 240 combinations of three-disc layout, rule for the sign under the mark and wiring has a way (a word of one to three pieces at one position). For each, what would write it: an extra piece, one skipped sign, two swapped neighbouring signs, and in how many combinations."
question = "Which words can never be written and what do they have in common?"
measure = "Number of combinations under which a member has no way; for members without a way in all 240 the kind of edit that helps in at least half of the combinations."
null = "None; it is a list of places to inspect. The comparison with the words that are written is in `../2026-11-11_left_out/`."
control = "Planted text no. `tests/analysis/test_line_ways.py`."
script = "scripts/analysis/kolo/line_ways.py never"
commit = "4e17b3f2"
verdict = "list: 161 members of 1,175 are written by no combination; they mostly share `ch` or `sh` inside the word (reading)"
result = "Of 1,175 row members: 559 are written by every combination, 310 by the majority, 145 by a minority, 161 by none (153 distinct, almost all once in the text). Of those 161, 58 % have `ch` or `sh` somewhere other than at the start (other words 14 %), 48 % have 7 or more signs (others 9 %). The most common single edit that helps: dropping `ch` inside (29 words), `ch` at the start (19), `e` inside (15), `sh` inside (14), `q` at the start (12)."
facts = ["I307"]
data_in_git = true
filled = "by hand (the wheel agent, 11 Nov 2026)"
```

Only the pages in his reading: f66r, f58r, f49v, f85r1.

## Why

RemoteFox 11 Nov ~15:20: "if words cannot be written ever, we dont understand something about the way this wheel is used and we have to somehow get to how it is supposed to work". After `../2026-11-11_layouts/` it is clear that no layout writes a fifth of the words; here is their list.

## What they have in common

The table is by words of the text (1,135: 160 never written and 975 others), not by row members (1,175, of which 161 never); computed on 11 Nov outside the printout.

| | never written (160) | others (975) |
|---|---|---|
| `ch` or `sh` somewhere other than at the start | 58 % | 14 % |
| `ch` anywhere | 56 % | 27 % |
| begins with `q` | 18 % | 10 % |
| 7 or more signs | 48 % | 9 % |
| average length in signs | 6.6 | 4.4 |

- An extra piece helps only nine words, so length alone is not it.
- No single edit helps 52 words. They are mainly long words that look like two words in a row (`dolarshydor`, `sholfosdaiin`, `chokchodaiin`, `qsakshodaiin`, `ypchdyldo`).
- Only 23 of them have no `ch`, `sh` or `q`.

## The wheel hardly offers `ch`

- In the text of four pages `ch` is the seventh most common sign: 382 of 5,348. `sh` 188, `q` 128.
- On the wheel `ch` stands in 7 places of 386: ring 1 `soefchees`, `pchchy` (twice); ring 3 `ofchey`, `chedaiin`, `chety`, `tchor`. `sh` in 7 places, `q` in one (`qokar`).
- The row of seventeen (ring 2) has no `ch`, `sh` or `q` at all. The other common letters (`o`, `l`, `d`, `r`, `k`, `t`, `y`, `e`) stand in it four times round and can be taken as one sign from anywhere.

## Printouts

- `never_four_pages_run.txt`: all 153 distinct words with what would write them.
