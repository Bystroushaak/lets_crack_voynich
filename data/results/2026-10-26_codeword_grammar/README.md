# 2026-10-26 codeword_grammar

```toml
name = "codeword_grammar"
date = 2026-10-26
datum_zdroj = "git: commit 7d74e12f, which added the oldest file"
family = ""
what = "Code words from the positional grammar: code plant (I206)"
question = "Can a coding of Latin built from a grammar that does NOT come out of the manuscript write text with the build of the manuscript? The words of the manuscript carry about 10 bits as types (I119, as Latin) but are spelled almost without rest by a positional grammar (spelling / H type 1.22 to 1.25, the ceiling of words drawn from the unit bigram; about 0.4 bits over H type a transition), and no letter-by-letter substitution gives that (1.2 to 1.8 bits a transition, low_entropy_substitution). Two candidates, one run, the whole profile, a pass rule fixed before the run."
measure = "not written"
null = "grammar B (the same code-word machine with the wheel's geometry taken out); the hands are not compared with a null, only with the candidates."
control = "N0 (letter -> unit, low_entropy_substitution) through this writer and these measures must NOT fit; the words drawn from the hands' unit bigram (low_entropy_substitution.bigram_words, the check of the ratio) must give bits/tr inside the hands' range widened by NEAR (0.1). The letter codes N0, P+, K1 to K5 of low_entropy_substitution (imported, its encoders and unit classes) go through this writer (seam table, PHI 0.25, the manuscript's units for the errors, as there) into the same table."
script = "scripts/analysis/slovo/codeword_grammar.py"
scripts = ["scripts/analysis/slovo/codeword_grammar.py"]
commit = "7d74e12f"
verdict = "no"
result = "no. No grid point fits in all 11 columns (the page colour fails by construction, written down in advance). Grammaticality of 0.33 to 0.47 bit above H of the type per transition like the hands (0.40 to 0.42; letter-by-letter substitutions 0.86 to 1.75) is given by every positional grammar: the wheel frames and a random grammar agree in 7 to 10 columns of 11, so the geometry of the wheel carries nothing. With the assignment by Zipf by length the code words come out short (2.8 to 3.4 units against 4.3 to 4.5), with H within 2.8 (hands 2.06 to 2.22) and an independent frame (s-e 0.09 to 0.11 against 0.18 to 0.23); syllable losslessly 3,724 types, H of type 10.9, 9 units. The assignment (length ↔ frequency) and the frame as a pair decide, not the composition from the wheel. · I206: Code words from a positional grammar (wheel frames / random, 12 points) and syllable → structured unit (2 points): no point fits in all 11 columns; grammaticality of 0.33 to 0.47 bit per transition like the hands is given by every positional grammar and the wheel frames carry nothing against the random one; with the assignment by Zipf by length the code words come out short (2.8 to 3.4) with H within 2.8 and an independent frame (s-e 0.09 to 0.11); syllable losslessly 3,724 types, H of type 10.9, 9 units. The assignment (length ↔ frequency) and the frame as a pair decide, not the composition from the wheel (hands: H within 2.214 / 2.060 / 2.219, length 4.32 / 4.49 / 4.49, types M1 2,278 / 1,678 / 2,304, H of type 9.55 / 9.05 / 9.96, bits per transition 0.421 / 0.411 / 0.404, s-e 0.197 / 0.225 / 0.179; A wheel frames (6 points, Latin medians): H within 2.80 to 2.86 (above), length 2.83 to 3.39 (below), bits per transition 0.33 and…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Code words from the positional grammar: code plant (I206); docs/fakta/fakta.toml I206"
facts = ["I206"]
files = ["codeword_grammar_run.txt"]
data_in_git = true
filled = "auto"
```

Code words from the positional grammar: code plant (I206)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [codeword_grammar_run.txt](codeword_grammar_run.txt).
