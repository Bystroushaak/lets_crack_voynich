# 2026-10-06 wheel_alphabet

```toml
name = "wheel_alphabet"
date = 2026-10-06
datum_zdroj = "git: commit b88ea1f3, which added the oldest file"
family = ""
what = "Is the set of signs on the wheel the same as the set of signs that stand at the edge in the book?"
question = "Is the wheel on f57v the alphabet of settings? (RemoteFox, 6 Oct 2026)"
measure = "T: how many kinds of G are sorted alike (in W and in S, or in neither)."
null = "a random subset of G of the size of W instead of W. T depends only on how many kinds W and S share, so the share of subsets with T as large or larger is the tail of the hypergeometric distribution, counted exactly."
control = "thresholds the grid of STOCKS x ENDS x MARGINS x LABEL_SHARES x LABEL_RATIOS, T and both nulls for each sets S without one of the four sets, and each set alone fifth set a glyph standing alone as a word (at least 20 times, or in 1 % of its occurrences); nearly a tautology (what can be drawn alone on a wheel can be written alone), so only beside the measure other wheels ring 2 only, ring 4 only, with the single marks of rings 1 and 3, with the glyphs of the pieces standing among the singles of ring 4, and only kinds standing there twice and more other stocks G without the kinds that are runs or ligatures (ii, iii, benched gallows), and G of the single characters of the transcription only (al…"
script = "scripts/archive/analysis/wheel_alphabet.py"
scripts = ["scripts/archive/analysis/wheel_alphabet.py"]
commit = "b88ea1f3"
verdict = "holds"
result = "holds (agreement of the sets); the interpretation \"alphabet of settings\" is open. T = 21 of 23 kinds (`a` and `n` do not agree); a random subset gives the same agreement in 0.0098 %, one drawn by frequency in 0.0035 %; the twelve most frequent signs would give T = 15. · I44: The set of signs on the sign rings of f57v is the same as the set of signs that stand at the edge in the book (before a line, before a paragraph, first in a label, last in a word); whether it is a setting of a device, or full letters against strokes and ligatures, the test does not tell (stock of 23 kinds of glyphs with at least 100 occurrences; on the wheel (single signs of ring 2 and 4) 12: `o y a d l k r t s p m f`; setting 12: `o y d l k r n t s p m f`; classed alike T = 21 of 23, `a` and `n` do not agree. Column f49v T 18, column f66r T 19; lone signs of the other circular texts T 15, of labels without f49v, f66r and f57v T 16; with the threshold \"sign at least twice\" f49v T 14, f66r T 16, circular texts T 16, labels T 17 (0.92 %), all labels T 18 and T 19: the columns do not stand out above other lists (review of 7 Oct))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the set of signs on the wheel the same as the set of signs that stand at the edge in the book?; docs/fakta/fakta.toml I44"
facts = ["I44"]
files = ["wheel_alphabet_run.txt"]
data_in_git = true
filled = "auto"
```

Is the set of signs on the wheel the same as the set of signs that stand at the edge in the book?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_alphabet_run.txt](wheel_alphabet_run.txt).
