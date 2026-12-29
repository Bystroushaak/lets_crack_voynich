# 2026-12-05 selection_sieve

**This is the axis against the project's standing "no filler" assumption:** it tests whether only a subset of the words is read and the rest are guiding steps. It is built as a deliberately different axis, not as a new standard.

```toml
name = "selection_sieve"
date = 2026-12-05
what = "Selection sieve: the many-to-1 reader from `2026-12-05_homofon_reader` applied only to the words that pass a filter (starting with `qo-`, with a gallows, with a bench, ending in `-dy`, after `daiin` / `dal` / `ol` / `ar` / `aiin`)"
question = "Is only a subset of the words read (each selected word one letter according to its class) and the rest are guiding steps?"
measure = "as for the reader: the C and E batteries on held-out pages of the stream of selected words"
null = "same code, 20 draws each, every draw with its own search and solver: `order` (the selected words of a line permuted among themselves), `subset` (a random set of types with the same number of types and the same frequency profile, same regime)"
control = "gate on the filtered length: Latin written only into the selected words, the other words from the manuscript. In both hands only one view out of ten passes: gallows, K48"
script = "workbench/b0/2026-12-05_homofon/sieve_run.py (shared sieve_common.py, reader homofon_common.py; demo sieve_show.py); null `subset_like` in scripts/box/control/line_nulls.py"
commit = "see git log"
verdict = "no for the \"gallows\" filter (K48, 12 pages, both hands); undecided for `qo-`, the bench, `-dy` and \"after `daiin` …\" (the gate failed, not measured on the manuscript)"
result = "gallows K48: hand 2 C −4.73 (z −0.8 / −0.6, above 1 and 4 of 20 draws), E 0.34 (above 0 and 0); hand 3 C −4.61 (z +0.5 / +0.8, above 16 and 16), E 0.38 (above 4 and 5). Plant of the same view: C −3.80 and −4.00 (z 5.5 / 4.2 and 5.4 / 3.3), E 0.58 and 0.55, all above 20 of 20"
facts = ["I420"]
files = ["registration.json", "gate.jsonl", "manuscript.jsonl", "manuscript_run.txt", "show_run.txt"]
data_in_git = true
filled = "builder (branch homofon_1205), 5 Dec 2026"
```

**Where the assignment came from.** The assignment was relayed by the outer reader; its wording is unverified.

## Filters and stream

Each filter separately, on the first reading of `box.sources`; the text of 12 pages of each hand as for the reader (hand 2 f75r to f80v, 4,481 words; hand 3 f103r to f108v, 5,589 words), pages split alternately, the axis "leave out words outside K", K48 and K64, unit pair (stem N4, edit), Latin.

| filter | what it selects | hand 2: words / types | hand 3: words / types |
|---|---|---|---|
| `qo` | the word starts with `q o` | 1,070 / 157 | 964 / 234 |
| `gallows` | the word has `k t p f` (a bench gallows is a different unit and is not counted); for the first word of a paragraph the initial gallows is cut off first | 1,956 / 571 | 2,784 / 1,057 |
| `bench` | the word has `ch`, `sh`, `cth`, `ckh`, `cph` or `cfh` | 1,675 / 570 | 2,144 / 952 |
| `dy` | the word ends in `d y` | 1,249 / 241 | 1,128 / 313 |
| `after` | the word stands in the line right after `daiin`, `dal`, `ol`, `ar` or `aiin` | 250 / 125 | 305 / 191 |

The word counts are from the manuscript for all filters. The type counts are from the manuscript only for the gallows (`manuscript_run.txt`); for the other four filters, which did not run on the manuscript, they are from the lines of the K48 gate (`gate.jsonl`), that is from the text with the plant, where the faces of the classes merge a few types (for the gallows it gives 569 and 1,055 instead of 571 and 1,057).

Stream = the selected words in order, by lines and pages; the reader reads it as a text (classes = the K most frequent among the selected words of the training pages).

## Nulls

- **`order`:** the same subset, the selected words of each line permuted among themselves. 52 to 79% of the words end up somewhere other than before (for `after` only 24 to 27%: there are one to two selected words per line).
- **`subset`:** a random set of types with the same number of types and frequency profile as the filter's set (`line_nulls.subset_like`), in the same regime (for `after` five different trigger types with the same frequencies). It keeps the number of types, their frequencies and the number of tokens (for `qo`, the bench and `-dy` exactly, for the gallows 1,992 against 1,956).
- > !! **Limit of the `subset` null, seen on the gate before the manuscript.** The most frequent types have a frequency that no other type has, so the draw takes them from the filter itself: the null keeps 42 to 75% of the filter's tokens (for the gallows 65 to 70%). So it is "partly the same subset". It guards what it has (the filter does not win by selecting fewer or more frequent types) and is harder than a subset without overlap; the plant at the gallows beat it nevertheless and no cell of the gate failed on it alone. I did not build a subset without overlap (for the most frequent types the frequencies would not match).

## Gate on the filtered length

`gate.jsonl`: Latin written only into the selected words (`sieve_common.planted`), the other words from the manuscript; rule as for the reader (both C and E above all 20 draws of both nulls). Text | z against `order` / `subset` | above how many of 20:

| filter, K | hand | held-out letters | letters back | C | E | read |
|---|---|---|---|---|---|---|
| `qo` 48 | 2 | 424 | 0.88 | −4.23 \| +1.6 / +0.8 \| 20 / 19 | 0.52 \| 19 / 20 | no |
| `qo` 48 | 3 | 359 | 0.79 | −4.32 \| +0.8 / +0.7 \| 18 / 19 | 0.44 \| 14 / 14 | no |
| `qo` 64 | 2 / 3 | 432 / 363 | 0.93 / 0.68 | 17 / 20 and 20 / 20 | 9 / 7 and 9 / 11 | no / no |
| `gallows` 48 | 2 | 542 | 0.84 | −3.80 \| +5.5 / +4.2 \| 20 / 20 | 0.58 \| 20 / 20 | **yes** |
| `gallows` 48 | 3 | 571 | 0.79 | −4.00 \| +5.4 / +3.3 \| 20 / 20 | 0.55 \| 20 / 20 | **yes** |
| `gallows` 64 | 2 / 3 | 571 / 661 | 0.89 / 0.77 | 20 / 20 and 20 / 20 | 20 / 20 and 17 / 14 | yes / no |
| `bench` 48 | 2 / 3 | 410 / 422 | 0.82 / 0.85 | 20 / 20 and 20 / 20 | 19 / 17 and 19 / 16 | no / no |
| `bench` 64 | 2 / 3 | 425 / 457 | 0.81 / 0.66 | 20 / 20 and 20 / 20 | 19 / 17 and 20 / 19 | no / no |
| `dy` 48 | 2 / 3 | 478 / 345 | 0.71 / 0.92 | 20 / 20 and 20 / 20 | 18 / 16 and 20 / 20 | no / yes |
| `dy` 64 | 2 / 3 | 490 / 367 | 0.83 / 0.79 | 20 / 20 and 20 / 20 | 19 / 18 and 14 / 11 | no / no |
| `after` 48 and 64 | 2 / 3 | 65 to 74 | 0.00 to 0.20 | 3 to 17 | 9 to 20 | no |

- The key search returns almost everywhere (0.66 to 0.93), except for `after`. The gate fails on the battery: 345 to 490 held-out letters are too few for E (for the reader it passed only at ~1,000 letters). **The measure is blind at the stream length of `qo`, `bench`, `dy` and `after`**; those filters are not run on the manuscript and the verdict for them is "undecided".
- Only `gallows` K48 passes in both hands. The family I wanted to judge as a whole (5 filters × 2 K = 10 views) has thereby shrunk to one view.

## Registration and the verdict in advance

`registration.json` (sha256 `3b0f2b1f…`, after the gate, before the manuscript, with file fingerprints). Number of views stated in advance: 10 (20 cells). Only a view read against both nulls in both hands counts as read, and its lowest z must in addition be an outlier against the whole family (at least 3.5 robust deviations above the median); the best filter is not chosen after seeing the view. Because only a single view goes to the manuscript, the family has no spread and the outlier criterion cannot be met: the verdict can only be "no" (not read in both hands) or "undecided" (read, but the family too small). This is written in the registration before the run.

## Manuscript

`manuscript.jsonl`, `manuscript_run.txt`; filter `gallows`, K48:

| hand | selected words / types | held-out letters | C \| z `order` / `subset` \| above | E \| z \| above | reader's `order` |
|---|---|---|---|---|---|
| 2 | 1,956 / 571 | 550 | −4.73 \| −0.8 / −0.6 \| 1 / 4 | 0.34 \| −1.2 / −1.1 \| 0 / 0 | z +0.2 / +0.3, above 15 / 13 |
| 3 | 2,784 / 1,057 | 565 | −4.61 \| +0.5 / +0.8 \| 16 / 16 | 0.38 \| −0.4 / −0.3 \| 4 / 5 | z +0.3 / +0.1, above 13 / 11 |

**Verdict according to the registration: no** ("not so, and the gate read the plant of that view in both hands") for the words with a gallows, K48, 12 pages, both hands. The stream of words with a gallows lies within the nulls, in hand 2 even below them (E below all 40 draws): neither the order of the words with a gallows within a line nor the selection of exactly these words gives the battery anything that another subset of the same shape does not give. For `qo-`, the bench, `-dy` and "after `daiin` …": **undecided**, not measured.

What the solver writes (hand 2): "ueuatostrcdmamdueuccuadaeeuittatccoauocitttutaiimstiiiieuieettteeoiacmereuericuortassre".

## Demo on words

`show_run.txt`: three lines of f66r, the key of hand 2 (gallows, K48), next to the key of one draw of the `order` null. `-` = the filter does not read the word (under this axis a guiding step), `.` = the filter reads it, but its class is not among the 48 classes of the key. f66r is not a page of hand 2; no search was run on f66r.

```
f66r.54   slovo      čte filtr   třída                  klíč  nula
          qokeeody   ano         keoy + qo/e2/dy        .     .
          qokeody    ano         keoy + qo/e1/dy        .     .
          qokeody    ano         keoy + qo/e1/dy        .     .
          qokar      ano         kar + qo/e-/-          s     u
          sheky      ano         sheky + -/e1/y         n     f
          qokeeody   ano         keoy + qo/e2/dy        .     .
          okedy      ano         ky + o/e1/edy          c     d
          kodary     ano         kodary + -/e-/y        .     .
          klíč: ...sn.c.      nula: ...uf.d.
f66r.55   ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin
          čte filtr: ano ano ano ano ano ano NE ano   (`chctho` má jen lavici s vysokým znakem)
          klíč: ....s.-.      nula: ....u.-.         (jen `qokeey`)
f66r.56   dsheol okaiin sheodaiin
          čte filtr: NE ano NE
          klíč: -r-           nula: -u-
```

The "gallows" filter selects all eight words on `f66r.54`, so nothing is sieved there; the key of the bath section (hand 2) reads three of them and one of the seven selected words of `f66r.55`.

## Where it breaks and one hypothesis from the place in the text

- The sieve rests on the selected words being sparse and the rest steps. On `f66r.54` and `.55` 15 words out of 16 have a gallows: in the babbling lines the "gallows" filter is no sieve at all, and `f66r.56` (`dsheol okaiin sheodaiin`) on the contrary leaves one word out of three. So the selection changes from line to line, from "everything" to "almost nothing".
- > ?? Hypothesis (mine, not measured): the only word of `f66r.55` that the filter does not read is `chctho`, and it does have a gallows, only written into a bench (`cth`). If that one is counted too, every word of lines `.54` and `.55` carries a gallows; the bench gallows would then not be a "word without a gallows" but the same gallows in a different state (another disc or quadrant). A test in place: go through the lines of f66r and write down where the words entirely without a gallows stand (`dsheol` and `sheodaiin` on `.56`). If they stood only at the edge of a line or at the seam of a paragraph, the "word without a gallows" is a mark of place in the line, not a step or a letter; if they stood anywhere, the hypothesis fails.

## What I did not do or narrowed

- **Length and axes** according to the coordinator's narrowing after trial 1: only 12 pages, the axis "leave out", K48 / K64, unit pair without unification, Latin. I did not run a longer text (20 pages), on which the streams of `qo`, `bench` and `dy` would have ~1.7× more letters and the gate might have passed.
- **Four filters out of five are not measured on the manuscript** (the gate). A family verdict therefore did not take place; one view remained.
- **The `subset` null overlaps with the filter** (above).
- **Plant for `after`:** a selected word that is itself one of the five triggers stays from the manuscript (changing it would shift what is selected after it) and is read as noise.
- **Plant for the gallows:** the face of a class that has the gallows only at the beginning does not pass the filter at the place of the first word of a paragraph (a lost letter, a local error; a few places per section).
- One seed, one plant per cell, only the form of the plant `free` without errors.

## How to run it

From `data/`, one process; cells are appended to `.jsonl`, finished ones are skipped, after `--minutes` it ends (run again):

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py table --file manuscript > results/2026-12-05_selection_sieve/manuscript_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_show.py > results/2026-12-05_selection_sieve/show_run.txt
```

Tests from `data/` with the paths above: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-05_homofon/test_sieve_common.py -q` (7).

Computation: gate 48 min, manuscript 5.5 min, one process; about 0.9 core-hours (x86).
