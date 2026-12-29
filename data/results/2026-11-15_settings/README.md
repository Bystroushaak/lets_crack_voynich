# 2026-11-15 settings

```toml
name = "settings"
date = 2026-11-15
what = "The turn of the wheel read back from each word separately, without a link to neighbours: words with at most three ways in the solver without a program (`box.wheel.ways`, wheel `12|3|4`, wiring 1,2,2,0, up to three pieces at one position, a bench read as a bare gallows), each way with the item from which the piece is cut and the signs on which the marks lie."
question = "Is the same end of words with a different start (`tchedy`, `kchedy`, `pchedy`, `olchedy`) cut from one item at one setting? Are words with few ways places where we really know the position of the wheel?"
measure = "A printout of words ordered by ends; for each way the pieces, items and the sign under the cut."
null = "none; a printout"
control = "none; planted text no. Test `tests/analysis/test_line_ways.py` (line 5 of f66r: `qokeeody` and `qokeody` differ by one sign of `oteeody`)."
script = "scripts/analysis/kolo/line_ways.py settings"
commit = "see git log"
verdict = "no for both questions: the same ending is not one setting and a word with few ways mostly holds a free piece of one sign, not a position of the wheel"
result = "126 words with one to three ways (223 ways). 93 of them have a piece of a single sign in every way. The family `-chedy`: five words take `ched` from `chedaiin` (ring 3) and `y` from anywhere, two (`tchedy`, `pchedy`) `che` from `chety` and `dy` from `dydas` or `karody`."
facts = ["I335"]
files = ["settings_four_pages_run.txt"]
data_in_git = true
filled = "by hand (the wheel agent, 15 Nov 2026)"
```

## Why

The printout `steps` of 14 Nov ([a bench read through](../2026-11-14_bench_through/README.md)) said that for 23 of 31 neighbouring pairs of words with at most three ways one disc is not enough, and without a turn came out only three pairs. RemoteFox 15 Nov 2026 (the wheel agent's chat): "the right question is why this piece is an exception, or whether we have the right theory right".

Those three pairs are the same word twice (`qokeeody qokeody`, `qokeody qokeody`, `chokeey chekey`). What remained was to look at what the solver assembles words from that have the same end and a different start, and whether "few ways" means "a known position".

## What is visible

Four pages in his reading (f66r, f58r, f49v, f85r1). The notation of a way: `ched = before r3 chedaiin[a]` is the piece `ched` from the item `chedaiin` of ring 3 before the mark, the mark lies on `a`.

**The same end is not one setting.** The wheel has no item with the end `-edy`, so the solver glues the end:

| word | way |
|---|---|
| `kchedy` | `k` + `ched` from `chedaiin` + `y` (ring 4, the row or `okeey`) |
| `okchedy` | `ok` from `okey` or `okal` + `ched` from `chedaiin` + `y` |
| `okalchedy` | `okal` + `ched` from `chedaiin` + `y` from the row |
| `olchedy` | `ol` from `ofol` + `ched` from `chedaiin` + `y` from the row |
| `otchedy` (4×) | `ot` from `otey` + `ched` from `chedaiin` + `y` from `otey` |
| `tchedy` | `t` from the row + `che` from `chety` + `dy` from `dydas` |
| `pchedy` (2×) | `p` from the row + `che` from `chety` + `dy` from `karody` |

`tchedy` and `kchedy`, neighbours in the text differing by one sign, are therefore assembled by the solver from completely different items. That is why "one disc is not enough" between them. About the wheel it says nothing.

**A word with few ways is mostly not a word with a known position.** 93 of 126 words have in every way a piece of a single sign (`y`, `d`, `o`, `e`, `p`, `t` from the row or from ring 4). Such a piece lies on the wheel in many places and the word is pinned only by the fact that exactly one of them fits with the other two pieces. The selection "both words have at most three ways" in `steps` thus did not select places where we know the position.

**Where the position is really read** are words of two long pieces: the start of an item before the mark and the end of another item after the mark.

| word | start | end |
|---|---|---|
| `qokeeody` (2×) | `qok` from `qokar` | `eeody` from `oteeody` |
| `qokeody` (4×) | `qok` from `qokar` | `eody` from `oteeody` |
| `shckheody` | `shk` from `shkeal` | `eody` from `oteeody` |
| `qoteeod` | `q` from `qokar` | `oteeod` from `oteeody` |
| `qokeol` | `qok` from `qokar` | `eol` from `lkeeol` |
| `qokchey` | `qok` from `qokar` | `chey` from `ofchey` |
| `qotcho` | `qo` from `qokar` | `tcho` from `tchor` |
| `chokeey` | `ch` from `chedaiin` | `okeey` whole |
| `cheeky` | `che` from `chety` | `eky` from `sheky` |
| `pchof` | `pch` from `pchchy` | `of` from `ofchey` |
| `sharam`, `ofaram` | `sh`, `of` | `aram` from `daram` |
| `odalaly`, `shekaly` | `odal`, `shek` | `aly` from `saly` |

It is the shape of line 5 (FAKTA I290): the left part of one item up to the mark and the right part of another from the mark. `shckheody` is a word with a bench that, with a bench read as `k`, is written the same as `qokeody`: a different start (`shk` from `shkeal`), the same end at the same mark.

## What follows from it

- The result of `steps` on 31 pairs (14 Nov) does not say that the wheel moves between neighbours by several discs. It says that the solver assembles words from free short pieces and each differently.
- "A word = two settings" is in this solver the same as "a word of two pieces": a piece from an item that is on the wheel once is a setting (a mark on one sign of that item). By itself it is not a new test; how many words two long pieces write was measured on 10 Nov (few).
- What remains is the place where the text differs from the wheel least, known from 11 Nov: the end `-edy` / `-eedy` against `-eody` / `-eeody` of the item `oteeody`.

## Limits

- One layout, one wiring, one rule for the sign under the mark; all assumptions of the solver.
- The number 93 of 126 is computed from the printout (a piece of one sign of the wheel in every way, `ch` and `sh` as one sign), without a null; until 19 Nov it said 94 here, recomputed when I335 was written.

Run (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py settings --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 --bench-as bare > results/2026-11-15_settings/settings_four_pages_run.txt`
