# 2026-10-12 content_stream_climb_skupiny

```toml
name = "content_stream_climb_skupiny"
date = 2026-10-12
datum_zdroj = "git: commit 686c17d7, which added the oldest file"
family = "content_stream_climb"
what = "Does the unbound part of the word carry a language, one letter per word?"
question = "Does the part of the word that the state does not bind carry a language, one letter per word? (RemoteFox, 12 Oct 2026: the key of a word is its start and gallows, bound to the seam and the place in the line (I103); the last glyph, the ending and the count of `e` are the least bound, so if the text is a cipher with one letter per word, the plaintext is there.)"
measure = "not written"
null = "not written"
control = "not written"
script = "scripts/archive/content_stream_climb.py"
scripts = ["scripts/archive/content_stream_climb.py"]
commit = "686c17d7"
verdict = "no"
result = "no. In all 16 streams the bits after the best substitution equal the shuffled stream (difference up to 0.05; hand 1 last glyph 3.30 against 3.29), the dictionary share 2 to 8 points above the shuffled one. Groups by first sign (30 streams): at most by 0.08; the only large difference (0.58 against 0.10, lines on `q`) is an artefact of Roman numerals in the `frm` dictionary."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the unbound part of the word carry a language, one letter per word?"
facts = []
files = ["content_stream_climb_skupiny_run.txt"]
data_in_git = true
filled = "auto"
```

Does the unbound part of the word carry a language, one letter per word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [content_stream_climb_skupiny_run.txt](content_stream_climb_skupiny_run.txt).
