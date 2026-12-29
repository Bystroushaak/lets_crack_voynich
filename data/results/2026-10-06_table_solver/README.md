# 2026-10-06 table_solver

```toml
[family]
id = "table_solver"
date = 2026-10-06
title = "series of the script scripts/archive/table_solver.py"
description = "Solver of a table cipher: is the manuscript \"one letter per word, read from a table\", written in the order of speech?"
zdroj = "series of runs of the same script (scripts/archive/table_solver.py)"
listy = ["2026-10-06_table_solver_backwards", "2026-10-06_table_solver_backwards_bench", "2026-10-06_table_solver_bench", "2026-10-06_table_solver_bench_first", "2026-10-06_table_solver_careful", "2026-10-06_table_solver_careful_bench", "2026-10-06_table_solver_cleaned", "2026-10-06_table_solver_cleaned_bench", "2026-10-06_table_solver_fours", "2026-10-06_table_solver_fours_bench", "2026-10-06_table_solver_loose", "2026-10-06_table_solver_loose_bench", "2026-10-06_table_solver_standing", "2026-10-06_table_solver_standing_bench", "2026-10-06_table_solver_state", "2026-10-06_table_solver_state_bench", "2026-10-06_table_solver_tail", "2026-10-06_table_solver_tail_bench", "2026-10-06_table_solver_twos", "2026-10-06_table_solver_twos_bench"]
files = ["table_solver_run.txt", "table_solver_run_23.txt", "table_solver_run_first.txt"]
verdict = ""
result = "The gain on the real text does not differ from the gains on shuffled ones (of twelve cases it is once above all three shuffled and four times below all three) and the starts do not agree on the key (44 to 69 %, for a planted table 73 to 99 %). A planted table is found by the cracker up to 45 % null words (for hand 3 up to 30 %); its gain 1,542 to 7,329 is 2.4 to 4.7 times more than for the manuscript. The same in five forms of the text (11 cases of 48 above all shuffled, 16 below), for words without start (F29; 363 to 575 against 359 to 599) and after reversed swaps (F30; difference −135 to +60 nats): nothing. · F27: The cracker of a table \"letter per word\" gains nothing in the manuscript over shuffled text, in no hand and in none of the three languages (gain of the best key from three starts over a key that reads nothing, in nats; text as written; real text / shuffled with a seam (2×) / with a frame. Hand 1: Latin 589 / 637, 636 / 640; Italian 653 / 647, 678 / 639; German 637 / 653, 631 / 679. Hand 2: 398 / 194, 137 / 532; 220 / 288, 236 / 129; 306 / 528, 573 / 529. Hand 3: 675 / 714, 689 / 695; 641 / 780, 606 / 749; 747 / 762, 788 / 747. Hands 2 and 3 together: 184 / 557, 867 / 948; 415 / 353, 324 / 137; 1,011 / 1,012, 992 / 744. The real text does not lie above all three shuffled ones in any of nine cases for the hands separately and in one of three for hands 2 and 3 together (Italian, by 62 nats); the starts agree on 44 to 69 % of the real text (shuffled 37 to 68 %); in the key 55 to 73 % null words)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does the cracker find a table \"letter per word\" in the manuscript?; docs/fakta/fakta.toml F27"
facts = ["F27"]
filled = "auto"
```

Family wrapper: runs of one family of tasks or a series of the same script, each in its own folder.

| date | run | verdict | FACT |
|---|---|---|---|
| 2026-10-06 | [table_solver_backwards](2026-10-06_table_solver_backwards/README.md) | — | F30 |
| 2026-10-06 | [table_solver_backwards_bench](2026-10-06_table_solver_backwards_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_bench](2026-10-06_table_solver_bench/README.md) | — | F27 |
| 2026-10-06 | [table_solver_bench_first](2026-10-06_table_solver_bench_first/README.md) | — | — |
| 2026-10-06 | [table_solver_careful](2026-10-06_table_solver_careful/README.md) | — | — |
| 2026-10-06 | [table_solver_careful_bench](2026-10-06_table_solver_careful_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_cleaned](2026-10-06_table_solver_cleaned/README.md) | — | — |
| 2026-10-06 | [table_solver_cleaned_bench](2026-10-06_table_solver_cleaned_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_fours](2026-10-06_table_solver_fours/README.md) | — | F30 |
| 2026-10-06 | [table_solver_fours_bench](2026-10-06_table_solver_fours_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_loose](2026-10-06_table_solver_loose/README.md) | — | — |
| 2026-10-06 | [table_solver_loose_bench](2026-10-06_table_solver_loose_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_standing](2026-10-06_table_solver_standing/README.md) | — | — |
| 2026-10-06 | [table_solver_standing_bench](2026-10-06_table_solver_standing_bench/README.md) | — | — |
| 2026-10-06 | [table_solver_state](2026-10-06_table_solver_state/README.md) | — | I36 |
| 2026-10-06 | [table_solver_state_bench](2026-10-06_table_solver_state_bench/README.md) | — | I36 |
| 2026-10-06 | [table_solver_tail](2026-10-06_table_solver_tail/README.md) | — | F29 |
| 2026-10-06 | [table_solver_tail_bench](2026-10-06_table_solver_tail_bench/README.md) | — | F29 |
| 2026-10-06 | [table_solver_twos](2026-10-06_table_solver_twos/README.md) | — | F30 |
| 2026-10-06 | [table_solver_twos_bench](2026-10-06_table_solver_twos_bench/README.md) | — | — |

Files: [table_solver_run.txt](table_solver_run.txt), [table_solver_run_23.txt](table_solver_run_23.txt), [table_solver_run_first.txt](table_solver_run_first.txt).
