# 2026-11-22 edy_line

```toml
name = "edy_line"
date = 2026-11-22
what = "Where and at how many positions T the best bases `pair` and `pairgap` write the word endings of his pages in `-eedy`, `-edy`, `-dy` (and beside them `-ey`, `-ol`, `-aiin`), on the drawn wheel against the dealt one (`dealt`) and against `matched`"
question = "Is `shedy` a prefix `she` + `d` (the start of an item of ring 4) + `y` (the end of an item of ring 1), both cut at one position of the wheel? Does the drawn wheel write the endings `-edy` at fewer positions or more of them than a dealt wheel?"
measure = "A decomposition of a word along its lattice by the roles of the book of the base; the end = the last piece with its T. Coverage: the fewest T at which the end of every word of the ending is written (greedily by occurrences); how many occurrences of the ending the drawn wheel writes."
null = "A freely dealt wheel (`dealt`) and `matched` (an item only to a place of an item with the same number of signs), 10 draws each, by the same code."
control = "The same path on all wheels; no planted text."
script = "scripts/analysis/kolo/pair_readable.py"
commit = "see git log"
verdict = "weak no: the best base `pair` writes 37 of 80 occurrences of `-edy`, all as prefix + `d` + `y` (the end `saly` of ring 1) at one T, `matched` 27.8 (2 of 10 draws equal or higher); over 12 bases the drawn wheel is above all or almost all draws of `matched` in 5, inside in the others; \"at one T\" is trivial (the same piece)"
result = "The best base pair: -edy 37 of 80 at T2 (`d`+`y`), matched 27.8, dealt 17.9. Six bases pair: 37 to 44 against matched 27.8 to 36.4 (draws the same or higher 0, 2, 3, 3, 5, 8). Six bases pairgap: 52 to 68 against matched 51.8 to 60.4 (1, 1, 1, 1, 6, 6). Unwritten 43: `ch`/`sh` inside a word, a bench, a prefix `chee`/`shee` missing."
facts = ["I365"]
files = ["edy_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** A hypothesis of the wheel agent, given to the subagent on 22 Nov 2026 07:25: `shedy` = `she` + `d` (the start of an item of ring 4) + `y` (the end of an item of ring 1), one line of a mark across rings 4 and 1; to verify that all `-edy` of his pages go at the same T, against a dealt wheel.

**Verdict: weak ne.** The wheel does not prefer the ending `-edy` so as to stand on one base; over 12 bases the drawn wheel is at the upper edge of the draws more often than the null would expect, but the bases are similar to each other and the selection is after looking.

- **The best base `pair`** (`two.near|pair|q3|dr3.18|hr4.1|pr3.18.head.1/r4.1.head.3/0011|ar3.18.head.4|br4.1.tail.1`): `-edy` 80 occurrences, written 37 (0.463), all at T2 as `d` + `y` (`y` = the end of `saly` of ring 1). The dealt wheel 17.9 (1 of 10 draws the same or higher), `matched` 27.8 (2 of 10). "At one T" is trivial: it is the same piece.
- **All 12 bases** (`-edy`, written of 80; the mean of `matched`; draws of `matched` the same or higher):

| base | drawn | `matched` | draws higher |
|---|---|---|---|
| `pair …dr3.18\|hr4.1…/0011` | 37 | 27.8 | 2 |
| `pair …dr3.18\|hr4.7…/0011` | 44 (T45, `e`+`dy`) | 33.1 | 0 |
| `pair …dr3.30\|hr4.1…/0101` | 37 | 32.3 | 5 |
| `pair …dr4.33\|hr3.25…/1100` | 37 (T27) | 30.1 | 3 |
| `pair …dr4.14\|hr3.18…/0101` | 39 | 29.1 | 3 |
| `pair …dr4.14\|hr3.30…/0101` | 37 | 36.4 | 8 |
| `pairgap …dr3.18\|hr4.7…/0011` | 52 (T9) | 51.8 | 6 |
| `pairgap …dr3.18\|hr4.1…/0011` | 52 | 51.8 | 6 |
| `pairgap …dr3.20\|hr4.7…/1010` | 57 (T9) | 54.2 | 1 |
| `pairgap …dr3.30\|hr4.1…/1010` | 68 | 58.2 | 1 |
| `pairgap …dr3.30\|hr4.1\|pr4.1.head.3…` | 68 | 60.4 | 1 |
| `pairgap …dr4.14\|hr3.30…/0101` | 57 | 54.2 | 1 |

- **What is not written** (43 of 80 for the best base `pair`): `ch`/`sh` inside a word (`otchedy`), benches (`cphedy`, `chcthedy`), a prefix `chee`/`shee` missing (`cheedy`, `sheedy`).
- **Side endings** for the best base `pair`: `-dy` 58 of 126 (T2 and T45), `-ey` 34 of 76 (T27, `e`+`y`), `-ol` 52 of 99 (T11, `o`+`l`), `-aiin` 87 of 104 (T42).
- **The subagent's hypothesis, not measured:** an ending stands on T where above a place of the row lies the end of an item of ring 1 (`-dy` T2 `saly`, `-ey` T27 `yty`, `-ol` T11 `l`, `-aiin` T42 `opaiin`), so the ending of a word is determined by the penultimate letter of the plaintext. It is in `docs/todo/todo.toml` as a task.

**Limits.**
- 12 bases selected by the gap of the envelope; 10 draws for the null; a comparison without a planted text.
- "The fewest T" is a greedy coverage, not the optimum.
- The end of a word is the last piece of one decomposition; a word with more decompositions counts when at least one works.

**Command** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py ends --ranked results/2026-11-22_envelope_turns_dealt/rank/ranked.json --ranked results/2026-11-22_envelope_turns_dealt/rank_pairgap/ranked.json --store results/2026-11-22_edy_line/store > results/2026-11-22_edy_line/edy_run.txt
```
