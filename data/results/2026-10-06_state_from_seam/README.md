# 2026-10-06 state_from_seam

```toml
name = "state_from_seam"
date = 2026-10-06
datum_zdroj = "git: commit 400b0e80, which added the oldest file"
family = ""
what = "Does the last sign of the preceding word turn the table? (state from the seam)"
question = "Is the table turned by the seam: does the last glyph of the word before decide how a word is read?"
measure = "Triples a b c of neighbouring inner words of a line. X is the class of the last glyph of a (the STATES commonest last glyphs and \"other\"), Y the type of b (one of the TOP commonest), Z the type of c (the TOP commonest and \"other\"). G of the table X x Z inside every stratum of Y, summed: what the last glyph of a tells of c once b is known. Thousandths of a bit per triple above the null. Mirrored: the lines read from the end and the state made by the first glyph, \"what the first glyph of c tells of a once b is known\"; which side of the seam is the one that changes is not known (FAKTA D6)."
null = "The states permuted among the triples of the same b: the tables X x Y (the seam) and Y x Z (the tie of neighbours) stay exactly as they are, so does the sparseness of the counts. What is left in the measure besides the cipher is what a line is made of (the colour of the line: the last glyph of a and the word c come from the same line), so the same is measured on the same lines with their inner words in random order (SCRAMBLES times); the order is the difference. The repetition of hand 2 at distance 2 is order too and counts: for hand 2 a difference is not yet a table."
control = "not written"
script = "scripts/archive/analysis/state_from_seam.py"
scripts = ["scripts/archive/analysis/state_from_seam.py"]
commit = "400b0e80"
verdict = ""
result = "For hands 2 and 3 it falls for a table with at most a quarter of null words (manuscript 8.7 thousandths of a bit per triple, 1.4 deviations, against a planted table 66.1 and 10.1; with a quarter of nulls 41.8 and 7.5), with half nulls it falls weakly (21.8 and 3.5). Hand 3 separately 4.7 (0.6), hand 2 13.1 (1.5); for hand 1 the test does not decide (16.3 to 19.7, 1.7 to 2.6 deviations, planted table there 13.4 to 40.4). A table with a state hides the linkage of neighbours, so the measurement of word order (F25) would not see it; this counting sees it. The cracker confirms the counting only for a table without nulls for hands 2 and 3. · I36: A table turned by the seam (a word read with a table determined by the last sign of the word before it) is not in the text of hands 2 and 3; for hand 1 undecided (what the last sign of word a says about word c given the known word b between them, thousandths of a bit per triple of inner words of a line above the null that swaps states between triples with the same b (deviations): hands 2 and 3 8.7 (1.4), after cleaning 10.6 (1.7); hand 2 13.1 (1.5); hand 3 4.7 (0.6); hand 1 16.3 (1.7), in five forms of the text 16.3 to 19.7 (1.7 to 2.6). Mirrored (the first sign of c about word a): 9.6 (1.8) / 17.3 (2.1) / 10.4 (1.5) / 18.9 (2.0). After cutting merged words hands 2 and 3 19.9 to 22.7 (3.8 to 4.9), mirrored 14.7 to 22.6)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the last sign of the preceding word turn the table? (state from the seam); docs/fakta/fakta.toml I36"
facts = ["I36"]
files = ["state_from_seam_run.txt"]
data_in_git = true
filled = "auto"
```

Does the last sign of the preceding word turn the table? (state from the seam)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [state_from_seam_run.txt](state_from_seam_run.txt).
