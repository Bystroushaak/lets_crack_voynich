# 2026-10-16 fingerprints

```toml
name = "fingerprints"
date = 2026-10-16
datum_zdroj = "git: commit b1a1ac72, which added the oldest file"
family = "sito_stateful"
what = "The sieve with state (RemoteFox, 16 Oct 2026): can a wheel that TURNS while the scribe writes make Old French into a text of the manuscript's shape, where the stateless sieve could not (data/results/…"
question = "For the 200 programs of the sito_check sample, every turning rule of the Stateful Wheel (f66r_stateful_wheel.rules_for(\"words\"): static, +k clicks after every letter, +k after every unit, the input walking a quarter of its ring after every letter or unit, +/- item, row place of the glyph written, length of the piece, alphabet index of the letter), three plaintext units and five rewrites of the word ends: how many of the 36 measures fall in the manuscript's ranges, and how far over the null?"
measure = "metrics.measured on the stack \"careful\", both sides in the alphabet of the wheel (canon_alphabet.to_wheel), against the ranges of the ODD pages of B (ranges from odd, q1, q3: metrics.HELD_OUT), book words = words of the odd pages. Control: the even pages fall into them."
null = "the same program, rule, unit, key and rewrite on the wheel with every ring's text shuffled among its arcs (lamac_sito.shuffled_wheel); the verdict is gain = inside - null_inside, never the bare count."
control = "(--control) a planted stateful cipher (PLANT_PROGRAM under PLANT_RULE, unit word) of plain window 1 is the reference (ranges from it and its halves, as sito_check); the sieve runs plain window 2 over the plant program under every rule and the 200 programs under the plant rule: the plant must come first, MARGIN measures ahead and MARGIN over its null; printed beside: its rank by book words over the null (lamac_sito.ranking_key), the plant program among the programs under the plant rule, the plant rule among the rules of the plant program. --plant-program / --plant-rule plant another configuration (static = the stateless control: the harness must find that one). Then the same planted cipher a…"
script = "scripts/archive/sito_stateful.py"
scripts = ["scripts/archive/sito_stateful.py"]
commit = "b1a1ac72"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["fingerprints_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

The sieve with state (RemoteFox, 16 Oct 2026): can a wheel that TURNS while the scribe writes make Old French into a text of the manuscript's shape, where the stateless sieve could not (data/results/…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [fingerprints_run.txt](fingerprints_run.txt).
