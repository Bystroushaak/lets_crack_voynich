# 2026-10-28 qline_moves

```toml
name = "qline_moves"
date = 2026-10-28
datum_zdroj = "git: commit 8be288d6, which added the oldest file"
family = ""
what = "Grammar of moves on the q-lines of f66r (I242)"
question = "are the lines of f66r with three or more q-words composed from pieces of the wheel f57v by a small grammar of moves that starts at qokar on every q-word, more than the same lines are with qokar moved elsewhere?"
measure = "not written"
null = "a: the same lines on the wheels where the item qokar swaps place with another word-item of ring 1 lying elsewhere: more than 30 degrees from qokar and from its opposite (all 19 such items; a swap into its own neighbourhood keeps the neighbourhood the test is about); the item and the rest of the wheel unchanged, only qokar's position on its ring, and the anchor points to it; same code. \"z a\" = (score - mean) / sd over them. Measure (value): the gain of the real qokar = score on the real wheel - mean score over null a. Its null: the gain of 20 negative texts of the same shape (random words with the same lengths, the letter frequencies of f66r and q-words at the same places): the place of qoka…"
control = "not written"
script = "scripts/analysis/f66r/qline_moves.py"
scripts = ["scripts/analysis/f66r/qline_moves.py"]
commit = "8be288d6"
verdict = "weak / with reservations"
result = "weak. The grammar \"both, jump 2\" (verdict): gain +60.3 against negatives +38.2 ± 11.6, z +1.91, power 0.17 (z and +1.59; explained 66 of 75 words). The check passed: plant (Latin on 17 letters, 4 % errors) z ≥ 3 in 10 of 10, negative in 1 of 10. Beside it: across only by thread z +3.23 (jump 1|2 +3.13), by ruler +0.51: \"across = thread\" is a candidate out of 6 grammars without correction. Sign at the line: the start from `qokar` at lines with the sign `y` loses 8 / 10 / 8 points (other signs mean 6.44), `y` as a jump to `qokar` does not fit; the start from items that read as the sign of the line helps nowhere. · I242: Grammar of moves from `qokar` on the q-lines of f66r: weak. RemoteFox's grammar \"across, piece, jump\" (every `q` = a jump to `qokar`) explains the 8 q-lines of f66r on the true wheel only a little better than with `qokar` moved, no more than negative texts of the same shape. \"Across = thread\" a candidate (6 grammars without correction); `y` at the line as a jump to `qokar` does not fit on 3 lines. (gain of the true `qokar` +60.3 against negatives +38.2 ± 11.6, z +1.91, power 0.17 (z and +1.59; explained 66 of 75 words); thread, jump 2 z +3.23, ruler z +0.51; the start from `qokar` at lines with the sign `y` loses 8 / 10 / 8 points (other signs mean 6.44))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Grammar of moves on the q-lines of f66r (I242); docs/fakta/fakta.toml I242"
facts = ["I242"]
files = ["qline_moves_run.txt"]
data_in_git = true
filled = "auto"
```

Grammar of moves on the q-lines of f66r (I242)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [qline_moves_run.txt](qline_moves_run.txt).
