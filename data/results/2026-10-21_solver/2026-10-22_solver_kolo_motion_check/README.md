# 2026-10-22 solver_kolo_motion_check

```toml
name = "solver_kolo_motion_check"
date = 2026-10-22
datum_zdroj = "git: commit 4f332110, which added the oldest file"
family = "solver"
what = "Solver with a learned motion of the wheel (I156)"
question = "How does the position on the wheel move from one word to the next? (M1) one learned distribution of the shift, the same after every word; (M2) a learned distribution of the shift for every last unit of the word before (RemoteFox: the turn by the last letter of the word before). Which shifts dominate, and does the last unit choose them?"
measure = "bits per word; gain = bits of the free model (every word a jump, solver_kolo's) - bits of the motion model."
null = "solver_kolo's: (d) 19 shuffled wheels (the 17 places permuted alike in every quarter, rings 1, 3, 4 dealt), (b) the seam held, (c) the place in the line held, (a) words dealt in the line. A standing wheel is the same on a shuffled wheel (a permutation of places keeps \"the same place\"), so standing can never beat (d). For M2 null (b) keeps the pair \"last unit -> next first unit\" exactly: what the seam table alone carries is the same on (b), only the accumulation of shifts along the line is broken; so M2's verdict rests on the shuffled wheels and (b) says only whether more than the pair is there."
control = "(check) the lines of the manuscript, the first unit of a share F of the words (0.3, 0.5) rewritten by the sign of the row at the position of the machine, with slips of the scribe (shift - 1 or + 1, SLIP each; a word left out, OMIT; a wrong unit, COPY); the line starts at PLANT_START for START_SHARE of the lines. Mechanisms: step (k = 1 a word), table (the shift a random function of the last unit of the word before), stand (k = 0). M1 and M2 must read the planted motion off their table, the real wheel must beat the shuffled ones (not possible for stand, see Nulls). The prediction is printed before any number."
script = "scripts/archive/solver_kolo_motion.py"
scripts = ["scripts/archive/solver_kolo_motion.py"]
commit = "4f332110"
verdict = "weak / with reservations"
result = "weak. A motion between words by one table of shifts (M1) above shuffled wheels and the nulls of the seam and the place in 3 of 18 (hand 1 0 of 6, hand 2 1, hand 3 2; gain 0.037 to 0.040 bits per word, the nearest null lower by 0.0002 to 0.0024). The table by the last unit of the previous word (M2) has all rows the same as the merged table (hand 2 written: every row on top shift 7, merged 7 at 0.70), so the end of the previous word does not drive the motion; above shuffled wheels hand 2 in 5 of 6, but above the seam null only in 1, hand 3 in 4 of 6 above all nulls. A step per sign (M3a): hand 3 above the nulls in 3 of 6 forms with a gap of 0.007 to 0.020 bits at a gain of ~0.8, hands 1 and 2 nothing; on top shift 6 (0.42 to 0.46 in hand 3), that is the pair `o`→`k` (I157). · I156: Solver with a learned motion of the wheel (M1 table of shifts between words, M2 by the last unit of the word before, M3a step per sign): weak; the end of the previous word does not drive the motion (M1 above wheels, seam and place 3 of 18 (hand 1 0, hand 2 1, hand 3 2; gain 0.037 to 0.040, null lower by 0.0002 to 0.0024); M2 rows = the merged table, above the seam null hand 2 1 of 6, hand 3 4 of 6; M3a hand 3 3 of 6, gap 0.007 to 0.020 at a gain of ~0.8, on top shift 6 = `o`→`k`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Solver with a learned motion of the wheel (I156); docs/fakta/fakta.toml I156"
facts = ["I156"]
files = ["solver_kolo_motion_check_run.txt"]
data_in_git = true
filled = "auto"
```

Solver with a learned motion of the wheel (I156)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [solver_kolo_motion_check_run.txt](solver_kolo_motion_check_run.txt).
