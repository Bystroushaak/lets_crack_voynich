# 2026-10-26 low_entropy_substitution

```toml
name = "low_entropy_substitution"
date = 2026-10-26
datum_zdroj = "git: commit 4cafdb4e, which added the oldest file"
family = ""
what = "Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_opera…"
question = "Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_operations, f72eef44) and keeps the length of the word in units (hands 4.3 to 4.5) and the vocabulary (types M1 1 650 to 2 300 on 10 000 tokens, core_vocabulary)?"
measure = "not written"
null = "the negative check N0 (a fixed letter substitution must lie above the hands in H inside); the hands' rows are not compared with a null, only with the candidates."
control = "not written"
script = "scripts/analysis/slovo/low_entropy_substitution.py"
scripts = ["scripts/analysis/slovo/low_entropy_substitution.py"]
commit = "4cafdb4e"
verdict = "no / holds"
result = "I203: Letter-by-letter substitution of Latin with a fixed pattern does not give the entropy within the word, the length and the vocabulary of the manuscript at once: five shapes (+ `e`, glue, vowel → run of `e`, syllable → unit, ending → sign, ending + skeleton) (none hits at the same time H within 2.06 to 2.22, length 4.3 to 4.5 and types 1,678 to 2,304 (Latin, medians: letter → unit + `e` H 2.15, length 11.5; ending + skeleton length 3.86, H 3.21, types 3,113; vowel → run of `e` H 2.53, length 7.31); budget: the words of the manuscript carry ~10 bits as types (I119) like the words of Latin, but are spelled out for 11 to 12 bits against 20 to 28 for Latin under substitution; the difference is the shape of the vocabulary (bigram grammar), not the amount of information) · I204: The words of the manuscript carry 9.1 to 10.0 bits as types and are spelled out almost without remainder by a positional grammar: a unit of the manuscript's word carries 0.4 bit beyond what the word as a type needs; letter-by-letter substitutions of Latin 1.2 to 1.8, shortened codes 0.85 to 1.0 (H of type (Witten–Bell as I119) hands 9.55 / 9.05 / 9.96, Latin 10.1 to 12.5 (no loss of half bits); spelling cost 11.3 to 12.2 bits; ratio cost / H of type hands 1.235 / 1.249 / 1.223 = ceiling of words from the unit bigram (1.216); letter-by-letter substitutions 1.8 to 2.5 (letter → unit 2.08, + `e` 2.48, glue 2.21, vowel → run of `e` 1.90, ending → sign 1.83); syllable → unit 1.29 and ending + skeleton 1.42 only by shortening (H within 3.2 to 3.9, length 2.8 to 3.9); bits above H of type per transition, (cost − H of type) / (length + 1): hands 0.42 / 0.41 / 0.40, letter → unit 1.77, + `e` 1.…"
zdroj_vysledku = "docs/fakta/fakta.toml I203; docs/fakta/fakta.toml I204"
facts = ["I203", "I204"]
files = ["low_entropy_substitution_run.txt"]
data_in_git = true
filled = "auto"
```

Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_opera…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [low_entropy_substitution_run.txt](low_entropy_substitution_run.txt).
