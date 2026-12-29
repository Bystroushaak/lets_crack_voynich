# 2026-11-14 bench_letter

```toml
name = "bench_letter"
date = 2026-11-14
what = "A bench as a setting: is the gallows in a bench the letter that the reader sees, i.e. a sign of the row on which the mark of a disc is placed, and the piece right after the bench its piece? The family of two rotating discs of 13 Nov."
question = "Is the piece written in a word right after a bench the one that the procedure writes with the mark of a disc exactly on the sign from the bench, and not on another sign of the row?"
measure = "For a `dial_sweep.py` procedure and a rotating disc: the pieces that the disc copies after its letter when its mark lies on some copy of a sign of the row (the second disc anywhere). A bench is written when the rest of its word begins with such a piece of the sign from the bench (`k` place 7, `t` place 11, `f`/`p` place 9); the second form `--whole`: the rest of the word is such a piece entirely."
null = "The gallows of the benches read as other signs of the row: every assignment of three different signs of 17 to the triple `k`, `t`, `f`/`p` (4,080 assignments); the share of assignments that write at least as many benches. Over the procedures: the distribution of that share against the uniform one and against the same with the gallows dealt anew among the remainders of words."
control = "tests/analysis/test_bench_letter.py; planted text no"
script = "scripts/analysis/kolo/bench_letter.py"
commit = "see git log"
verdict = "weak no: the signs from benches are not among the best percentage of assignments for any procedure and disc; without planted text, it holds for the family of two discs from 13 Nov"
result = "2,318 pairs procedure and disc (1,159 seeds), 53 benches. The piece as the start of the rest of a word: a share ≤ 0.01 is had by no pair (uniformly there would be 23, with dealt signs 2), ≤ 0.05 by 119 (116; 85), median 0.604 (dealt 0.712), the smallest share 0.019. The piece as the whole rest of a word: ≤ 0.01 none (dealt 1), ≤ 0.05 by 27 (dealt 69), 769 pairs write no bench, the smallest share 0.022."
facts = ["I323"]
files = ["bench_letter_run.txt", "bench_letter_whole_run.txt"]
data_in_git = true
filled = "by hand (write-up, 14 Nov 2026)"
```

**Question.** RemoteFox 14 Nov 2026 (the wheel agent's chat): "you keep ignoring cth and other benches; they tell you something. setting, a different disc than normal, another quadrant, something like that. it needs to be evaluated and taken into account". The quarter and the disc were tried by `dial_quarters` (`data/results/2026-11-14_dial_quarters/`); this is "the setting". In the family of 13 Nov a letter sets the mark of its disc on its sign of the row and a piece is copied; the letter itself is not written. A bench shows a gallows that is a sign of the row. If it is the letter that is exceptionally visible, then the signs after the bench in the word begin with a piece that its disc copies with the mark on that sign. I251 of 1 Nov left the reading "the plaintext is in the bench" open; over today's family it has not been tried.

**Verdict: weak ne.** The signs that stand in the benches do not differ from other triples of signs of the row: for none of the 1,159 procedures and neither of the two discs are they among the best percent of assignments. If the gallows in a bench were a letter of one of those procedures, its own reading would stand first of 4,080 for it. The test has no planted text and holds only for this family.

**Numbers** (53 benches with signs after them in the word: `k` 15, `t` 23, `f`/`p` 15; 2,318 pairs procedure and disc; "uniformly" = how many pairs would have such a share under a wrong reading; "dealt" = the gallows dealt anew among the remainders of words, one dealing per pair):

The piece as the start of the rest of a word (`bench_letter_run.txt`):

| share of assignments at least as good | benches | uniformly | dealt |
|---|---|---|---|
| ≤ 0.001 | 0 | 2.3 | 0 |
| ≤ 0.01 | 0 | 23.2 | 2 |
| ≤ 0.05 | 119 | 115.9 | 85 |
| ≤ 0.2 | 456 | 463.6 | 322 |
| ≤ 0.5 | 745 | 1,159.0 | 742 |

Median 0.604, dealt 0.712; 17 pairs write no bench. The smallest share 0.019 (`14.4.101.18`, ring 4: 19 benches of 53, the most under any assignment 23; it writes `t` → `y` 10×, `t` → `dy` 3×).

The piece as the whole rest of a word (`bench_letter_whole_run.txt`):

| share of assignments at least as good | benches | uniformly | dealt |
|---|---|---|---|
| ≤ 0.001 | 0 | 2.3 | 0 |
| ≤ 0.01 | 0 | 23.2 | 1 |
| ≤ 0.05 | 27 | 115.9 | 69 |
| ≤ 0.2 | 307 | 463.6 | 276 |
| ≤ 0.5 | 462 | 1,159.0 | 492 |

769 pairs write no bench (share 1). The smallest share 0.022 (`0.4.111.50`, ring 3: 22 benches of 53, the most under any assignment 27; `t` → `y` 10×, `k` → `y` 7×, `t` → `ey` 3×, `k` → `ey` 2×; with dealt signs 0.031).

**On words.** The best procedures write after `k` and after `t` the same piece `y` (and `ey`, `dy`); the words concerned are `chckhy`, `chcthy`, `shcthy`, `qocthy` (from the bench printout `data/results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`; the printouts of this test name only pieces, not words). That is what the bench printout says (`data/results/2026-11-14_paragraph_start/`): what follows in the word does not depend on whether the bench has `k` or `t`. The mark on place 7 and the mark on place 11 would have to give the same pieces; on the wheel other pairs of places give them too, so the own reading does not stand out.

**Limits.** Planted text no. A family of two discs with one to two knives per disc, seeds of 13 Nov; the second disc is free, so the test says nothing about a procedure where the piece after a bench is determined by the position of both discs at once. `p` and `f` read as one place of the row (9), any copy. The effect of a bench on the next word has not been tried (in this family the position after a word does not restrict the next word, I316).

**Commands** (from `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_letter.py run --seeds ../scripts/dial_sweep_seeds.json > results/2026-11-14_bench_letter/bench_letter_run.txt`; the same with `--whole` into `bench_letter_whole_run.txt`.
