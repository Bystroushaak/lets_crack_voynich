# 2026-10-12 f66r_column_languages_ofr

```toml
name = "f66r_column_languages_ofr"
date = 2026-10-12
datum_zdroj = "git: commit 9b168f65, which added the oldest file"
family = ""
what = "Is the column of words on f66r Latin transcribed sign for letter?"
question = "Could the fifteen words of the left column of f66r be words of some European language written in Latin script and transcribed sign for letter into the script of the book, and would we recognise it? (RemoteFox, 12 Oct 2026: \"latinka\" meant the script, not the language; try medieval Italian, German, Czech.)"
measure = "does some mapping make 13 or more of the 15 words lexicon words (at most two words outside the lexicon), and the best coverage found. Null: 20 sets of fifteen distinct words of the paragraph text with the column's lengths. Control: 10 sets of fifteen lexicon words of the same lengths enciphered by a random injective sign mapping. Signs are the glyphs of lines.GLYPHS; the column is read as the ZL transcription has it."
null = "not written"
control = "not written"
script = "scripts/archive/f66r_column_languages.py"
scripts = ["scripts/archive/f66r_column_languages.py"]
commit = "9b168f65"
verdict = "no"
result = "no. In seventeen languages no substitution gives 13 or more words of 15; in Castilian and Aragonese (the largest dictionaries, 51 and 33 thousand words) the column gives 13 of 15 (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), by two substitutions that agree in almost nothing. Null: 0 of 19 in all languages, for Castilian 1 of 150 and for Aragonese 0 of 150. Check: 15 of 15."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the column of words on f66r Latin transcribed sign for letter?"
facts = []
files = ["f66r_column_languages_ofr_run.txt"]
data_in_git = true
filled = "auto"
```

Is the column of words on f66r Latin transcribed sign for letter?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [f66r_column_languages_ofr_run.txt](f66r_column_languages_ofr_run.txt).
