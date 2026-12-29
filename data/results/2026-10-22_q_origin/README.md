# 2026-10-22 q_origin

```toml
[family]
id = "q_origin"
date = 2026-10-22
title = "series of the script scripts/analysis/q/q_origin.py"
description = "Where does the scribe get q at the start of a word?"
zdroj = "series of runs of the same script (scripts/analysis/q/q_origin.py)"
listy = ["2026-10-23_q_origin_remotefox", "2026-10-23_q_origin_seeded", "2026-10-23_q_origin_seeded_remotefox"]
files = ["q_origin_run.txt"]
verdict = "`q` is not a free prefix / holds"
result = "`q` is not a free prefix. On five pages (f66r, f49v, f58r, f85r1, f85r2; 441 words on `o`) `q` depends on the end of the previous word (0.111 bit, p < 0.003; after `-y` 61 % of words `q o` against 35 % of words `o`) and on the unit after `o` (0.214 bit; `q o k` 79, `q o t` 36, `q o p` 9 against `o t` 97, `o l` 62, `o k` 54, `o r` 27; `q o l` and `q o r` almost never). So the seam goes through `q`. Setting mark, rule and word link cannot be told apart at this size. · I160: `q` at the start of a word is not a free prefix: it depends on the end of the previous word (the seam goes through `q`) and on the unit after `o` (5 pages, 441 words on `o`: word ending before 0.111 bit, p < 0.003 (after `-y` 61 % of words `q o` against 35 % `o`); unit after `o` 0.214 bit (`q o k` 79, `q o t` 36, `q o l`/`q o r` almost never against `o l` 62, `o r` 27))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Where `q` at the start of a word comes from (I160); docs/fakta/fakta.toml I160"
facts = ["I160"]
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-23 | [q_origin_remotefox](2026-10-23_q_origin_remotefox/README.md) | — | — |
| 2026-10-23 | [q_origin_seeded](2026-10-23_q_origin_seeded/README.md) | — | — |
| 2026-10-23 | [q_origin_seeded_remotefox](2026-10-23_q_origin_seeded_remotefox/README.md) | — | — |

Files: [q_origin_run.txt](q_origin_run.txt).
