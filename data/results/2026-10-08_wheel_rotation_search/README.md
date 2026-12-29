# 2026-10-08 wheel_rotation_search

```toml
name = "wheel_rotation_search"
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
verdict = "with reservations"
result = "The seam on the real wheel does not come out better than on a wheel with its signs dealt anew: rare cells 61 of 1,050, the shuffled wheels 51.4 on average. The only trace for hand 1: the fourth ring every second place, 908 hits against 582.8 expected on 7,396 seams (shuffled wheels 1.7 to 2.4 %), but it rests on the rule \"the word of the ring gives its first glyph\" (from single signs 17.7 to 35.7 %). · I75: The seam is not a step along a ring of the real wheel of f57v for hands 2, 3 and 5 (down to 7 to 13 % of words); for hand 1 a weak trace on the fourth ring, dependent on how the word of the ring is read; as two rings against one another weak (narrowed test: I80) (22,594 rules times relations on 30 texts (hands 1, 2, 3, 5 and all together × six forms): 35 rows, 1,050 cells; below 5 % there are 61, for wheels with the signs dealt anew 51.4 on average (25.5 %). Check: a planted step along the row found from 13 % of replaced words (7 % at the edge), two rings against one another only from 37 %, a state from the first sign of the line from 1.4 %. Traces: the start of the word from the row via the difference of the places of the ends of the two previous words 0.10 to 0.15 % (times 35 rows 3.5 to 5.3 %; the shift different in each hand); the 4th ring every second place and the seam of hand 1, 908 hits against 582.8 on 7,396 seams (1.7 to 2.4 %; outside the text the search not confirmed: the 1st ring of the wheel 11 of 51 against 7.2, f66r 19 of 219 against 19.3). A step along the ring for hand 1 in six forms 1.20 / 2.25 / 11.50 / 27.95 / 0.95 / 0.50 %, line 1.65 %, that is where the check reports a planted step in 7 to 13 % of words (hands 2 and 3: 52.50 to 81.30 %); read only from single signs, without the rule \"the word…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the seam a turn of the rings of the real wheel?; docs/fakta/fakta.toml I75"
facts = ["I75"]
files = ["wheel_rotation_search_run.txt"]
data_in_git = true
filled = "auto"
```

Is the seam a turn of the rings of the real wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_rotation_search_run.txt](wheel_rotation_search_run.txt).
