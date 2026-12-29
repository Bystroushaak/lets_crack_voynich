# 2026-10-21 lamac_ramstav_cap1_castilian

```toml
name = "lamac_ramstav_cap1_castilian"
date = 2026-10-21
datum_zdroj = "git: commit 9f5c08bd, which added the oldest file"
family = "lamac_ramstav"
what = "The frame is the state, the core the content, cap1 (I149)"
question = "Is the sequence of the cores of the words (word order, lines whole) a language under a fixed key?"
measure = "not written"
null = "the cores shuffled only among the words of one hand with the same front frame and the same place in the line (--place-cap: places past it are one place): the frames, the seam, the place in the line, the pages, the empty cores and the count of every core type (and of every class x core) stay. The run prints the share of cores the shuffle moves and asserts that the counts stay."
control = "(--check) the real lines of the sample, their frames real, the cores replaced: a held-out plain text of the language, one letter a word with a core, through a fixed key letter -> core (the commonest cores of the manuscript, a random assignment), a share F of those words filler (a core drawn from the manuscript's cores, no letter), 4 % of the written cores wrong (another core of the key), 2 % of the letters left out (the scribe skips a word); the empty cores stay empty and carry nothing. F = 0.3 and 0.5, and the manuscript with its cores shuffled once as the null shuffles them (gain must be ~0). The breaker must give a gain clearly above 0 and at least ~12 of the 16 commonest letters back."
script = "scripts/archive/lamac_ramstav.py"
scripts = ["scripts/archive/lamac_ramstav.py"]
commit = "9f5c08bd"
verdict = "no / holds"
result = "no. The check finds a planted key at 30% filler in 8 of 8 languages, at 50% in 5 of 8, a shuffled text nothing. The manuscript: gain −0.019 to +0.011 at a null range of 0.003 to 0.011, all 9 languages within the null range. · I149: The frame is the state, the core the content (cracker core → letter in the wheel alphabet, variant `cap1`): no in 9 languages (check: a planted key at 30% filler 8 of 8 languages, at 50% 5 of 8, a shuffled text 0; the manuscript gain −0.019 to +0.011 at a null range of 0.003 to 0.011, in all 9 languages within the null range)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The frame is the state, the core the content, cap1 (I149); docs/fakta/fakta.toml I149"
facts = ["I149"]
files = ["lamac_ramstav_cap1_castilian_run.txt"]
data_in_git = true
filled = "auto"
```

The frame is the state, the core the content, cap1 (I149)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [lamac_ramstav_cap1_castilian_run.txt](lamac_ramstav_cap1_castilian_run.txt).
