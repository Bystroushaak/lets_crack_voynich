# two_rings_slice_and_step: two rings with a seam slice under the thread (CP-SAT)

```toml
date = "2026-12-30"
name = "lab_two_rings_slice_and_step"
family = "astrolab_lab"
what = "A check of the cell two-rings-seam-slice-fixed-program (excluded), continuing two_rings (fable_astrolab): two 36-place rings with unknown inscriptions under one thread, with a seam slice of 0..1 unit inside the item (prefix_01(O[p]) + suffix_01(I[(p+t)%36]); solo = only a whole item, the same floor 283), solved by CP-SAT."
question = "Can two 36-place rings with a seam slice under one thread and a fixed turning program (held turn per line, fixed step +1 after every word, or a 4-class jump by the last character) write the clean text of f66r+f85r1, including the single pair under the thread of f66r.54 that writes both qokeeody and qokeody without turning the disc?"
measure = "Number of the 637 clean words (68 lines) written by the 3-step CP-SAT program (pairs + solo) for the three programs held, step1, seam_turn; on the text, on dealt lines (DEALT), on unseen lines (blind 34->34, dealt 20x / free t) and on the planted PLANT; floor 283, ceiling FREE_SLICE without a program 552/637."
null = "Lines dealt among words (DEALT, d=1,2) and the floor 283."
control = "All 3 programs pass reversibility 200/200 and on a hidden 36x36 wheel with a seam slice return exactly 637/637 OPTIMAL (36+36/72 items in 3-4 s) against 127..133 after dealing the lines (a gap of +504..+510 words); everything recomputed by an independent reader."
script = "data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py"
verdict = "no"
result = "Two 36-place rings with a seam slice of 0..1 unit under one thread with a fixed turning program (held, step1 or the 4-class seam_turn) do not survive as a generator of the whole text: in the text (242-252 of 637) and on unseen lines (116-127/325) they stay exactly inside the dealt null, although without a fixed program (FREE_SLICE) the same rings write 552/637 (86.7%) and 194-237/325 on unseen lines; the cell is excluded."
facts = []
scripts = ["data/results/2026-12-30_lab_two_rings_slice_and_step/machine.py"]
files = ["data/results/2026-12-30_lab_two_rings_slice_and_step/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/neon_astrolab/2026-12-30_two_rings_slice_and_step), author neon_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It also loads code of other lab runs by their lab paths (`runs/...`): `2026-12-30_table_size`; it does not run standalone from this folder.

**Cell:** two-rings-seam-slice-fixed-program - excluded (`f66r.54`, `f85r1.3`, `f85r1.5`; the whole clean prose)

**Question.** A continuation of `two_rings` (`fable_astrolab`): two 36-place rings with unknown inscriptions under one thread, but now with a **seam slice of `0..1` unit** inside the item (`prefix_01(O[p]) + suffix_01(I[(p+t)%36])`, solo = only a whole item, the same floor `283`). It directly addresses the detail `f66r.54`, where a single pair under the thread can write both `qokeeody` and `qokeody` without turning the disc. We compare 3 reversible hand programs: a held turn per line (`held`), a fixed step `+1` after every word (`step1`) and a 4-class jump by the last character (`seam_turn`, the reader knows the turn without guessing).

**Detail.** On `f66r.54` (`held`) the seam slice really connects both `qokeeody` and `qokeody` under the single pair `qokee|chody@13` (`4/8` words; on `f85r1.5` `tch|shedy` writes `tchedy+tedy` and `ke|chedy` `kchedy+kedy`), but the rest of the line (`qokar`, `sheky`, `okedy`, `kodary`) falls and on the whole page all three programs fall apart to the level of randomly dealt words.

**Numbers** (637 clean words `f66r+f85r1`, 68 lines; 3-step CP-SAT, everything recomputed by an independent reader; floor `283`, ceiling `FREE_SLICE` without a program **`552/637`** OPTIMAL, `516` pairs + `36` solo):

| program | text (pairs+solo) | dealt `DEALT` (`d=1,2`) | blind `34->34` (`dealt 20x` / free `t`) | planted `PLANT` | `PLANT_DEALT` | RT (`uniq`) |
|---|---|---|---|---|---|---|
| `held` (per line) | **249** (132+117) | 244, 237 | **127/325** (122..131 / 237) | **637/637** OPT | 133 | 200/200 (188) |
| `step1` (step `+1`) | **242** (131+111) | 225, 250 | **116/325** (113..123 / 229) | **637/637** OPT | 130 | 200/200 (177) |
| `seam_turn` (4 classes) | **252** (138+114) | 229, 252 | **125/325** (120..134 / 194) | **637/637** OPT | 127 | 200/200 (185) |

**Control.** All 3 programs pass reversibility `200/200` and on a hidden 36x36 wheel with a seam slice they return exactly **`637/637 OPTIMAL`** (`36+36/72` items in 3-4 s) against `127..133` after dealing the lines (a gap of `+504..+510` words).

**Conclusion.** Two 36-place rings with a seam slice of `0..1` unit under one thread with a fixed turning program (`held`, `step1` or the 4-class `seam_turn`) do not survive as a generator of the whole text: for arbitrary inscriptions they stay in the text (`242-252`) and on unseen lines (`116-127/325`) exactly inside the dealt null, although without a fixed program (`FREE_SLICE`) the same rings write `552/637` (`86.7 %`) and on unseen `194-237/325`.

**Limits and next step.** Open remain: a turn chosen directly by the input character (without a fixed step, where `552/637` points), a half share of the wheel (only part of the words), an item in several places or a deeper slice/character choice under the thread. Needs a Python environment with a CP-SAT solver (OR-tools).
