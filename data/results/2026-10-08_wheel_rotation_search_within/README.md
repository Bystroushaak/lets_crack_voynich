# 2026-10-08 wheel_rotation_search_within

```toml
name = "wheel_rotation_search_within"
date = 2026-10-08
datum_zdroj = "git: commit 98d6702c, which added the oldest file"
family = ""
what = "Is the seam a turn of the rings of the real wheel?"
question = "Is the seam a turn of the rings of the wheel of f57v against one another? (RemoteFox, 8 Oct 2026: \"find the letters on the wheel and watch what happens when you rotate it so that different things line up, say the current sign and the last one of the word before, because we know from the statistics that they are tied\")"
measure = "For a rule and a text: hits minus the hits expected when the outputs are dealt anew inside the page (for the rules with a state: inside the page and the input that is read, so the seam itself is held), over the spread of that, sqrt(spread + 1). For a relation, a part of the family and a text: the best rule."
null = "The wheel with its signs dealt anew among their places (the row: its seventeen places, the same in all four quarters; rings 1, 3 and 4: their items), SCRAMBLES times, the same search on each. The share of scrambled wheels whose best rule is at least as good is the answer, and it already pays for the number of rules. This null holds everything the text does (the seam, the tall glyph after -y, the page), because the text is not touched; it asks only whether the real order of the signs matters. The three strongest findings are counted again with the outputs dealt anew in the text. With --within (added after the first full run, which showed the best rule of the rarest row to be a different one…"
control = "not written"
script = "scripts/archive/wheel_rotation_search.py"
scripts = ["scripts/archive/wheel_rotation_search.py"]
commit = "98d6702c"
verdict = ""
result = "The seam on the real wheel does not come out better than on a wheel with its signs dealt anew: rare cells 61 of 1,050, the shuffled wheels 51.4 on average. The only trace for hand 1: the fourth ring every second place, 908 hits against 582.8 expected on 7,396 seams (shuffled wheels 1.7 to 2.4 %), but it rests on the rule \"the word of the ring gives its first glyph\" (from single signs 17.7 to 35.7 %)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the seam a turn of the rings of the real wheel?"
facts = []
files = ["wheel_rotation_search_within_run.txt"]
data_in_git = true
filled = "auto"
```

Is the seam a turn of the rings of the real wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_rotation_search_within_run.txt](wheel_rotation_search_within_run.txt).
