# 2026-11-24 e_placeholder

```toml
name = "e_placeholder"
date = 2026-11-24
what = "S8 (heretic K3): a run of `e` as a placeholder for signs of the row that the text does not write (`v x 169v 170 171 172`, with the reading `c` also place 16); `kee` = `k`, `x`, `v`. Limit of a run before and after each written sign of the row = number of unwritten neighbours in the row, against all rearrangements of the row with the same number of written and unwritten places"
question = "Is a run of `e` at a written sign of the row at most as long as that sign has unwritten neighbours in the f57v row, and does the f57v row stand better in this than rearranged rows?"
measure = "V = share of runs of `e` (occurrences) longer than the limit; limit of a run between X and Y = limit after X + limit before Y (axis: the larger of them); a run without a written sign of the row beside it is not counted. Orientation (axis): left (both sides take left neighbours, the heretic's reading), right, mirror, cross. Place 16 (axis): e (written), c (unwritten), e+self (e written and one `e` of the run is the sign itself, limit + 1). Reading (axis): canon, ee (`ch` = `ee`, bench `cXh` = `X ee`)."
null = "5,000 rearrangements of the 17 places of the row on a circle per line (the same number of written and unwritten places); p = rank of the f57v row; p corrected = best of four orientations against the best of four in each draw"
control = "registration box.control beforehand (sha c0867ff3…, 04:38:51Z), rule p <= 0.01 for the canon, 16=e, left, sum; plant: words of ZL A / B, each run cut to the limit of a SECRET random row (cutting to 0 deletes the run): p <= 0.01 in 9 of 10; negatives: unplanted text 0 of 10, runs moved to random gaps of the same word 0 of 10; passed. The first registration (377178ba) failed on the negative `garbled` (2 of 10), which shuffled only lengths and left where the runs stand; listing in the file v1"
script = "workbench/b0/2026-11-24_znak/e_placeholder.py (common.py), description of the breaks e_breaks.py"
commit = "see git log"
verdict = "partly: in language A it holds against the null (p 0.0016, corrected 0.004), in B and on its pages weak (p 0.10 and 0.044); the direct prediction V = 0 does not hold anywhere (A 0.10, B 0.35); in B it breaks on `ch`/`sh` + `e` + `d`"
result = "canon, 16=e, left, sum: V his pages / A / B 0.288 / 0.104 / 0.346, null 0.604 / 0.623 / 0.626, p 0.044 / 0.0016 / 0.099 (f57v row 8th of 5,000 in A), corrected p 0.107 / 0.004 / 0.248; hands 1 / 2 / 3: p 0.002 / 0.19 / 0.047; 16=c: V 0.270 / 0.072 / 0.327, p 0.068 / 0.0004 / 0.140; reading ee: V 0.531 / 0.431 / 0.498 (16=e), 0.367 / 0.197 / 0.443 (16=c)"
facts = ["I380"]
files = ["e_placeholder_run.txt", "e_placeholder_v1_run.txt", "e_breaks_run.txt"]
data_in_git = true
filled = "subagent of the wheel agent (worktree znak_1124), 24 Nov 2026"
```

**Question.** The wheel agent (`odstup.md`, S8) at his instruction on 24 Nov 2026 (wheel agent's chat): "don't go in just one direction, make sure they all get tried"; his sentence on it the same day: "the signs that are there and that the book does not write are very interesting; an input alphabet that is erased from the text of the book and is never taken" and "e/c on the wheel is maybe something completely different". The hypothesis is the heretic's (the reader agent's), voiced only after looking at the text, without a null.

**Prediction (recorded in the registration).** Row `o l d r v x k m f/p 169v t s 170 171 y e 172`, unwritten `v x 169v 170 171 172`. Limits of the left / right side (16=e): `o` 1 / 0, `l` 0 / 0, `d` 0 / 0, `r` 0 / 2, `k` 2 / 0, `m` 0 / 0, `f/p` 0 / 1, `t` 1 / 0, `s` 0 / 2, `y` 2 / 0; at 16=c `o` has 2 on the left (`172`, `c`) and `y` 2 on the right (`c`, `172`).

**Result.**

- **The f57v row stands among the best rearrangements in A** (8th of 5,000), even after the correction for the choice of orientation (0.004). In B (0.099) and on his four pages (0.044) not. Hand 1 (= A) 0.002, hands 2 and 3 0.19 and 0.047.
- **The direct prediction does not hold:** the hypothesis without filler and without scribe errors wants V = 0. The planted text has it, the manuscript does not: A 10 %, B 35 %, his pages 29 % of the runs are longer than the row allows. The variant e+self (one `e` is the sign of place 16) knocks V down to 3 to 6 %, but the null does too (12 to 16 %).
- **Where it breaks** (`e_breaks_run.txt`, canon, 16=e): in B the break is carried by `ch_d` + `e` (1,508), `sh_d` + `e` (748), `t_d` + `ee` (258), that is the ending `-edy` after `ch`/`sh`/`t`; `d` has both neighbours written (`l`, `r`), limit 0. In A there are 284 breaks of 2,727, most often `ch_o` / `sh_o` + `ee` (27, 18) and `ch_s` (16). `tee` does not fit (A: after `t` 134 / 64 / 11 runs of 1 / 2 / 3 `e`, limit 1).
- **After `p`/`f` there is no `e` only in the canon:** in the canon of A 7 runs (the heretic's "0 of 406" is with her tokenizer), but with `ch` = `ee` a run stands after `p`/`f` almost always (A 253 / 83 / 12 runs of 2 / 3 / 4 `e`). The support of the hypothesis is thus only that after `p`/`f` a run of `e` is written as `ch` or a bench (I173: bench 96 to 100 %). With `ch` and the bench as a run (reading ee) V is worse everywhere (A 0.431) and `tee` too.
- **Sample f66r.54 to .56** (his reading, canon): all runs fit. `qok|ee|ody`: after `k` 2 (`x`, `v`) + before `o` 1 (`172`) = 3, run 2; `qokeey`: after `k` 2 + before `y` 2 (`171`, `170`) = 4, run 2; `sheky`, `dsheol`: only one side on the row, limit 2 and 1, run 1. In the reading ee `choekeey` breaks (`ee` at the start before `o`, limit 1), `chekeody` (`eee` before `k`, limit 2) and `chctho` (`ee` before `t`, limit 1).

**Place 16.** When `e` itself is a sign of the row (16=e), `e` is on the row and in the text and the hypothesis changes: the run is then the sign 16 and after it the unwritten neighbours, so one `e` is always allowed (the variant e+self). Such a hypothesis is almost unfalsifiable (V 3 to 6 %, null 11 to 19 %) and hardly tells the f57v row from the rearranged ones (p 0.014 A, 0.046 B). The reading `c` (place 16 unwritten) gives the best agreement in A (V 0.072, p 0.0004).

**New hypothesis from the anomaly.** The break in B lies almost entirely on `ch`/`sh` + one `e` + `d` (2,256 of 3,523 breaks) and in A it is almost absent (`ch_d` 10). If `ch` is the spelling of the sign of place 16 (`c`, his reading of 26 Oct) and its unwritten right neighbour `172` may stand after it, that allows exactly one `e` after `ch`: `ch_d` has 1,508 runs of one `e` against 123 of two, `sh_d` 748 against 128. To try: limit after `ch` = 1 (right neighbour of place 16) and likewise find which unwritten neighbour belongs to `sh`.

**Axes decided by the subagent (not him):** orientation four times, joining the sides by sum or the larger, place 16 three times, reading canon / ee; `x` and `v` in the text as unwritten (not counted); a run at a sign outside the row (`ch`, `sh`, `q`, family `a`, bench in the canon) is not counted; the null rearranges all 17 places; plant by cutting the runs of the real text, not by a generator.

**Limits:**
- The heretic formed the hypothesis on language A; B is thus the more independent test and there it did not pass.
- The power at half effect (plant with half of the runs cut) is small: p 0.21 in the median (post hoc line), so "weak" in B is not "ne".
- The computation on ZL except his four pages (f49v, f58r, f66r, f85r1), which go in his reading. The hypothesis arose on the whole of A including f58r and f49v, so there is no text in A that she would not have seen; unseen is only B.

**Files:** (in this folder; scripts in `workbench/b0/2026-11-24_znak/`) `e_placeholder_run.txt` (registration, check, all variants, neighbours, sample), `e_placeholder_v1_run.txt` (first registration, failed negative), `e_breaks_run.txt` (breaks).
