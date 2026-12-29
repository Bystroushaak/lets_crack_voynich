# 2026-10-18 kostra_p2v2

```toml
[family]
id = "kostra_p2v2"
date = 2026-10-18
title = "kostra p2v2 · before tags"
description = "kostra p2 v2 (before the reading tags)"
zdroj = "docs/distributed/rodiny/rodiny.toml"
listy = ["2026-10-18_kostra_p2v2_join", "2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g3_A", "2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g4_B", "2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g2-4_A", "2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_A", "2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_B", "2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2-4_A", "2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_A", "2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_B", "2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_A", "2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_B", "2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_A", "2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_B", "2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g3_A", "2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g3_A", "2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g4_B", "2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2-4_A", "2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2_A", "2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_A", "2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_B", "2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2-4_B", "2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2_B", "2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g3_B", "2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g4_B", "2026-10-20_kostra_p2v2_rest", "2026-10-20_kostra_p2v2_s8_g24_summary"]
files = ["kostra_p2v2_jobs.txt"]
verdict = "holds / undecided"
result = "holds. Floor 1 (fingerprints) passed in all 13 branches for a turn per word and per letter (power 11 to 12%, the same as in the old reading). Floor 2 (unwinding onto the places of the wheel, measure v2 without penalty) passed in 13 of 13: planted text 3.23 to 3.93 bits per letter against nulls 4.02 to 4.54, power 100% (one branch 75%). Floor 3 (Latin letters on the row, Viterbi) passed in 10 of 13: the planted text reads 44 to 57% of letters correctly and the bits lie under all nulls; three branches failed (7%, 33%, and 44% above one null). In the old reading floor 3 passed in 7 to 8 of 13 (I132). Floor 1 cuts off only 11 to 12% of bad steps (that is the power), so it is left out as a sieve; into the queue go, after the brute force, floor 2 over all configurations (`--all`, 3,072 tasks, suffix `_sb`) and after it floor 3 (1,776 tasks, without the three seam branches whose check failed). · undecided, nothing measurable. 512 of 512 parts finished (256 devices), 334 of 512 branches do not have enough writing items, 1,530 configurations of the manuscript; the highest coverage 0.4665 (`k2c34copy3proj_belowrnearest`, without seam, step 0), no configuration reached 0.5, so none is measured and \"stands out\" 0. The summary lines of the parts nevertheless mark them \"ruled out\" (1,206, the seam check passed) or \"weak\" (324, the check failed), because the summary does not take coverage into account; both groups are unmeasured. Seam checks in the parts: 220 of 476 passed. The counts of \"stands out\" in listings named `g2-4` belong to other families (the old floors `lamac_kostra_p2_*` with measure v1, the old grid p2v2 without the tag `_s8`, the joined devices `ko…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Checks of the floors of the skeleton in the alphabet of units (I139); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Floor 2 of the skeleton on a small grid, group 2 to 4 (I142)"
facts = []
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FAKTA |
|---|---|---|---|
| 2026-10-18 | [kostra_p2v2_join](2026-10-18_kostra_p2v2_join/README.md) | not measurable | — |
| 2026-10-19 | [kostra_p2v2_join_k2c23copy3wholernearest_g3_A](2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c23copy3wholernearest_g4_B](2026-10-19_kostra_p2v2_join_k2c23copy3wholernearest_g4_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c23copy4wholernearest_g2-4_A](2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g2-4_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c23copy4wholernearest_g3_A](2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c23copy4wholernearest_g3_B](2026-10-19_kostra_p2v2_join_k2c23copy4wholernearest_g3_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c34copy4wholernearest_g2-4_A](2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2-4_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c34copy4wholernearest_g2_A](2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c34copy4wholernearest_g2_B](2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g2_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c34copy4wholernearest_g3_A](2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k2c34copy4wholernearest_g3_B](2026-10-19_kostra_p2v2_join_k2c34copy4wholernearest_g3_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_A](2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_B](2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g2_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c23copy3proj_abovernearest_g3_A](2026-10-19_kostra_p2v2_join_k4c23copy3proj_abovernearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c23signs2signrnearest_g3_A](2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c23signs2signrnearest_g4_B](2026-10-19_kostra_p2v2_join_k4c23signs2signrnearest_g4_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34copy3wholernearest_g2-4_A](2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2-4_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34copy3wholernearest_g2_A](2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g2_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34copy3wholernearest_g3_A](2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_A/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34copy3wholernearest_g3_B](2026-10-19_kostra_p2v2_join_k4c34copy3wholernearest_g3_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34signs2signrnearest_g2-4_B](2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2-4_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34signs2signrnearest_g2_B](2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g2_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34signs2signrnearest_g3_B](2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g3_B/README.md) | — | — |
| 2026-10-19 | [kostra_p2v2_join_k4c34signs2signrnearest_g4_B](2026-10-19_kostra_p2v2_join_k4c34signs2signrnearest_g4_B/README.md) | — | — |
| 2026-10-20 | [kostra_p2v2_rest](2026-10-20_kostra_p2v2_rest/README.md) | — | — |
| 2026-10-20 | [kostra_p2v2_s8_g24_summary](2026-10-20_kostra_p2v2_s8_g24_summary/README.md) | undecided / with a caveat | I142 |

Files: [kostra_p2v2_jobs.txt](kostra_p2v2_jobs.txt).
