# 2026-10-22 row_shift_geometry

```toml
name = "row_shift_geometry"
date = 2026-10-22
datum_zdroj = "git: commit d1564fd7, which added the oldest file"
family = ""
what = "Geometry of the row: `o l r k t` at places 0, 1, 3, 6, 10 (I157)"
question = "(A) geometry of the row x the pairs of the text: is the distribution of place(next) - place(this) mod 17 over neighbouring glyphs inside a word peaked on {1, 3, 6, 10} (or the complements {16, 14, 11, 7}) on the real row, above the shuffled rows? Which sign pairs carry each shift? (B) a growing step from the start of the word: is place(glyph k) - place(glyph 0) mod 17 = 1, 3, 6, 10 for k = 1, 2, 3, 4 (the triangular sequence), above the shuffled rows? B1 counts glyph positions as written (pairs with an off-row glyph at 0 or k dropped), B2 drops the off-row glyphs first. Variant from the start of the line: L1 the stream of glyphs of the line (the canonical reading of every word), L2 the firs…"
measure = "the share of every shift d in 0..16 (weighted pairs); for (A) the share of the set {1,3,6,10} and of its complements; for (B) the share of T_k at k. z = (real - mean of shuffled) / sd of shuffled, rank among them."
null = "19 shuffled rows: one permutation of the 17 places, solver_kolo.text_of(\"wheel<i>\") with solver_kolo.SEED, the very wheels of the motion solver. The text stays the same, so the null keeps every pair of the text."
control = "planted texts on the real row, half of the words of the manuscript (hands 1-3, clean) replaced by machine words of the same glyph length, scribe errors local (4 % a glyph a wrong sign of the row, 2 % a glyph left out): plant_grow (glyph k at start + T_k, start random a word: the step grows +1, +2, +3 ...) must be found by (B) at every k and shows (A) as the increments 1, 2, 3, 4, not as 1, 3, 6, 10; plant_pairs (the next place = this place + D[sign], D a fixed random table from {2, 4, 5, 9, 12, 13}) must be found by (A) on its D values and not by (B) beyond k = 1. An empty place of the row writes an off-row placeholder."
script = "scripts/archive/analysis/row_shift_geometry.py"
scripts = ["scripts/archive/analysis/row_shift_geometry.py"]
commit = "d1564fd7"
verdict = "a property of the wheel, not of the text / holds"
result = "a property of the wheel, not of the text. The shifts 1, 3, 6, 10 that the solver M3a learned are carried by the pairs `ol` (90 to 98 %), `or` (91 to 99 %), `ok` (96 to 99 %), `ot` (86 to 96 %): `o` stands in the row at place 0, `l`, `r`, `k`, `t` at 1, 3, 6, 10 (triangular numbers). The set of shifts {1, 3, 6, 10} on the true row does not stand out above 19 shuffled rows (0.173 to 0.206 against a median of 0.148 to 0.182, z −0.1 to +0.2) and the text has no growing step from the start of a word (z −1.2 to +1.8). The question whether it is intended: analysis of the wheel, the row of seventeen. · I157: The row of seventeen: `o l r k t` at places 0, 1, 3, 6, 10 (triangular numbers) is a property of the wheel, not of the text; the shifts 1, 3, 6, 10 of the solver are the pairs `ol`, `or`, `ok`, `ot` (shift 1 is carried by `ol` 90 to 98 %, 3 `or` 91 to 99 %, 6 `ok` 96 to 99 %, 10 `ot` 86 to 96 %; the set {1, 3, 6, 10} 0.173 to 0.206 against a median of 19 shuffled rows 0.148 to 0.182 (z −0.1 to +0.2); growing step from the start of a word z −1.2 to +1.8)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Geometry of the row: `o l r k t` at places 0, 1, 3, 6, 10 (I157); docs/fakta/fakta.toml I157"
facts = ["I157"]
files = ["row_shift_geometry_run.txt"]
data_in_git = true
filled = "auto"
```

Geometry of the row: `o l r k t` at places 0, 1, 3, 6, 10 (I157)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [row_shift_geometry_run.txt](row_shift_geometry_run.txt).
