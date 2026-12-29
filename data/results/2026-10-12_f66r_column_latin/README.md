# 2026-10-12 f66r_column_latin

```toml
name = "f66r_column_latin"
date = 2026-10-12
datum_zdroj = "git: commit 2fde68b8, which added the oldest file"
family = ""
what = "Is the column of words on f66r Latin transcribed sign for letter?"
question = "is there a one-to-one mapping sign -> Latin letter under which the column words become words of a medieval Latin lexicon, and is such a mapping rarer for the column than for fifteen words of the book taken at random (null) and as common as for fifteen real Latin words enciphered by a random substitution (control)?"
measure = "the largest number of the fifteen words that one mapping turns into lexicon words (coverage), and how many mappings reach it. Signs are the glyphs of lines.GLYPHS (ch, sh, ckh, a run of i as one glyph); the word `y` may optionally stand for the abbreviation \"us\" (variant). Lexicon: the 25 Latin texts of data/period, letters only, u=v, i=j, frequency >= 2, length 2..8. Free variants are not merged (the column is read as written)."
null = "30 sets of fifteen distinct words of the paragraph text with the same lengths as the column words."
control = "15 sets of fifteen distinct lexicon words with the same lengths, enciphered by a random injective sign mapping (so the search has to find them back)."
script = "scripts/archive/f66r_column_latin.py"
scripts = ["scripts/archive/f66r_column_latin.py"]
commit = "2fde68b8"
verdict = "no"
result = "no. In seventeen languages no substitution gives 13 or more words of 15; in Castilian and Aragonese (the largest dictionaries, 51 and 33 thousand words) the column gives 13 of 15 (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), by two substitutions that agree in almost nothing. Null: 0 of 19 in all languages, for Castilian 1 of 150 and for Aragonese 0 of 150. Check: 15 of 15."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the column of words on f66r Latin transcribed sign for letter?"
facts = []
files = ["f66r_column_latin_run.txt"]
data_in_git = true
filled = "auto"
```

Is the column of words on f66r Latin transcribed sign for letter?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_column_latin_run.txt](f66r_column_latin_run.txt).
