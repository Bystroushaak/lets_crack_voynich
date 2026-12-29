# 2026-10-28 line_sign_turn

```toml
name = "line_sign_turn"
date = 2026-10-28
datum_zdroj = "git: commit b1954848, which added the oldest file"
family = ""
what = "Turn of the disc by the sign at the line of f66r (I245)"
question = "does the sign beside a line of f66r set how far the inner disc of the wheel f57v is turned against the outer one while the line is written? RemoteFox 28 Oct 2026 (TODO T122): \"on other lines it maybe does not come out because another letter before the line turns the wheel differently\"; line f66r.54 (sign y, qor 1) is built from the ray of qokar on the wheel as drawn, so y should mean turn 0."
measure = "(b), the verdict: the turn predicted by the sign's place on the row of seventeen (ring 2): delta = s * (place(sign) - place(y)) + 17 k (mod 68), s = +-1 the direction, k = 0..3 one quarter for the whole page (8 models; the max over them in the statistic and in its null); y -> 17 k, so the line with y stands as drawn at k 0; signs off the row (sh, air, s, @195) give no prediction; r stands on places 4 and 12 (the line takes the better). P = sum over lines of g at the predicted delta. Null: the signs permuted among the 32 lines, PERMUTATIONS draws, same code; z = (P - mean) / sd. A best score per line over 68 deltas is no verdict (it rises by chance); the permuted signs keep every freedom of…"
null = "the permuted signs (above); the dealt wheels: qokar swapped with BOARDS items of ring 1 far from it (as qline_moves null a), the same consistency on the same lines with the real signs (rows beside). Control (box.control, registered before any measurement): plants = f66r-shaped texts (the 32 lines, their lengths, their signs) written by this grammar from Latin reduced to the 17 letters of f57v_device.fold with the turn of every line set by a fixed map sign -> delta (row signs by their place, k 0, s +; signs off the row a fixed random delta per plant; y -> 0), 4 % local scribal errors of the box (control.write); a keyed table picks q (about a fifth of the words), moves and pieces (qline_moves…"
control = "not written"
script = "scripts/analysis/f66r/line_sign_turn.py"
scripts = ["scripts/analysis/f66r/line_sign_turn.py"]
commit = "b1954848"
verdict = "weak / with reservations"
result = "weak, in practice no. f66r 12|34 z −0.23 (power 0.05), 1|234 +0.09, 123|4 +1.44. The check passed: plant (Latin, map sign → δ, 4 % local errors) z ≥ 3 in 10 of 10 (median 5.58), negative (δ anew for every line) in 0 of 10. The four lines with the sign `y` have no common turn (best δ 49 / 64 / 58 / 0); line 5 (f66r.54) fits best at δ 64 = −21°, which is an artifact of the scoring (`oteeody` under `qokar`). RemoteFox 29 Oct on this: \"four lines with the sign y want four different turns; this is data … what is very interesting is what those words on 66 before those signs are\" → the column word as a block setting: the lines with `y` lie in four blocks (`qor`, `rary`, `salf`, `fary`); the best δ of lines of the same block are closer to each other than with blocks dealt anew only by a hint (mean distance 10.9 against 12.8 ± 2.0 places, z −0.95 to −0.98 depending on the draw of the null; computed from the per-line table, not a registered measurement). · I245: The sign at the line of f66r as a turn of the inner disc: weak, in practice no (RemoteFox 28 Oct: \"a different letter before the line turns the wheel differently\"). Over the grammar thread + jump 2 from I242 the model of the position of the sign on the row (δ = ±(place − place of `y`) + 17k) does not predict the turn better than signs permuted among lines; the four lines with the sign `y` have no common turn. RemoteFox 29 Oct: the column word as a block setting; the turns within a block are closer to each other than at random only by a hint. (f66r 12|34 z −0.23 (power 0.05), 1|234 +0.09, 123|4 +1.44; plant median z 5.58 (3.45 to 6.72), negative 0.09; best δ of lines with `y` 49 / 64 / 58 / 0 (of 68); line 5…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Turn of the disc by the sign at the line of f66r (I245); docs/fakta/fakta.toml I245"
facts = ["I245"]
files = ["line_sign_turn_run.txt"]
data_in_git = true
filled = "auto"
```

Turn of the disc by the sign at the line of f66r (I245)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_sign_turn_run.txt](line_sign_turn_run.txt).
