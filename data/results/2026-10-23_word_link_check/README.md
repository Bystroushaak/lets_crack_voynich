# 2026-10-23 word_link_check

```toml
[family]
id = "word_link_check"
date = 2026-10-23
title = "series of the script scripts/archive/analysis/word_link_check.py"
description = "The check of word_link.py (the link word -> next word inside a line against the in-line permutation, with the guard of diversity and the band of period languages), its value on the manuscript, and th…"
zdroj = "series of runs of the same script (scripts/archive/analysis/word_link_check.py)"
listy = ["2026-10-23_word_link_check_machines", "2026-10-23_word_link_check_remotefox", "2026-10-23_word_link_check_seeded_remotefox", "2026-10-23_word_link_retro", "2026-10-23_word_link_sieve"]
files = ["word_link_check_run.txt"]
verdict = "holds / weak / with reservations"
result = "holds as a measure of state, not of the key. The mutual information of neighboring words in a line (whole words, inside without the edge units, core without two, length, top 20 words, predictability of the next word) above the null on the same text: shuffling of words in the line, or the seam null (every word replaced by a word with the same edges). A safeguard sorts the readings against the band of 9 period languages of the same shape: `degenerate` (below the band of variety, mush of a few words), `garbage` (above the band, a cycle), `language`, `none`. On 23 planted machines of the sieve the share of `language` falls with the correctness of the reading: full key 21, half 9, quarter 8, nothing 5; key 0 % with the true state gives 21 again (renaming the letters does not change the link), state 0 % with the true key 5. So the measure recognizes that state and turn fit but the key does not. Natural words of languages come out `language` in 23 of 27, a goulash of half-words (letters cut to the lengths of the words of the manuscript) in only 5 of 27: a language chopped otherwise than by words is not betrayed by the measure. Into the sieve: M28 (inside against the seam null) planted machines 23 of 23 in 100 % of draws, cuts 13 of 102 random machines (mainly the unit word) → into the next check of the sieve yes; M28c (core) failed the check (30 to 100 %); M28w (whole words) cuts 2 of 102 like M13, nothing extra. · I162: Word → next word link in a line (`word_link`: whole words, inside without the edge units, core, length, top 20, predictability; null shuffling in the line or the seam null; safeguard `degenerate` / `garbage` / `language` / `none` against the band of period languages) as a measure of read text works, but is… · weak. Five pages (f66r, f49v, f58r, f85r1, f85r2) against the seam null ~0 (word −0.034, inside +0.014, core +0.035 bit). The whole book (32,819 words) is above the seam null (word +0.039, z 6.4; inside +0.069, z 10.1; length +0.011, z 15.0), but only a fraction of period languages (whole words +0.09 to +0.65)…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word → word link (`word_link`) as a measure of read text (I162); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word → word link on the manuscript and backwards (I163); docs/fakta/fakta.toml I162; docs/fakta/fakta.toml I163"
facts = ["I162", "I163"]
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-23 | [word_link_check_machines](2026-10-23_word_link_check_machines/README.md) | holds | I162 |
| 2026-10-23 | [word_link_check_remotefox](2026-10-23_word_link_check_remotefox/README.md) | — | — |
| 2026-10-23 | [word_link_check_seeded_remotefox](2026-10-23_word_link_check_seeded_remotefox/README.md) | — | — |
| 2026-10-23 | [word_link_retro](2026-10-23_word_link_retro/README.md) | weak / with a caveat | I163 |
| 2026-10-23 | [word_link_sieve](2026-10-23_word_link_sieve/README.md) | holds | I162 |

Files: [word_link_check_run.txt](word_link_check_run.txt).
