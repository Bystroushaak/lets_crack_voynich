# 2026-10-26 lamac_ramstav_fixed_control

```toml
name = "lamac_ramstav_fixed_control"
date = 2026-10-26
datum_zdroj = "git: commit 8b7debc5, which added the oldest file"
family = "lamac_ramstav"
what = "The frame is the state, the core reads a key turned by the frame class (I191)"
question = "Is the sequence of the cores of the words (word order, lines whole) a language under a fixed key?"
measure = "not written"
null = "the cores shuffled only among the words of one hand with the same front frame and the same place in the line (--place-cap: places past it are one place): the frames, the seam, the place in the line, the pages, the empty cores and the count of every core type (and of every class x core) stay. The run prints the share of cores the shuffle moves and asserts that the counts stay."
control = "(--check) the real lines of the sample, their frames real, the cores replaced: a held-out plain text of the language, one letter a word with a core, through a fixed key letter -> core (the commonest cores of the manuscript, a random assignment), a share F of those words filler (a core drawn from the manuscript's cores, no letter), 4 % of the written cores wrong (another core of the key), 2 % of the letters left out (the scribe skips a word); the empty cores stay empty and carry nothing. F = 0.3 and 0.5, and the manuscript with its cores shuffled once as the null shuffles them (gain must be ~0). The breaker must give a gain clearly above 0 and at least ~12 of the 16 commonest letters back."
script = "scripts/archive/lamac_ramstav.py"
scripts = ["scripts/archive/lamac_ramstav.py"]
commit = "8b7debc5"
verdict = "no"
result = "no up to 60% of filler words, above that the test is blind. Check: shift by row reads the planted text up to 60% of filler words, with a shuffled order of cells it reads 1 of 16 letters (the order carries); ring 3 and the grid on the edge. The manuscript is at null in all 29 runs (hands 1 to 3, hands 2+3 in 9 languages, five pages, pages separately). A fixed key without a shift (cap1 in the same skeleton): the found key reads the planted text up to 50% of filler words (13 of 16, 88% of letters, +0.215 over nulls with a variance of 0.014), at 70% not. · I191: The frame is the state, the core reads one key turned by the class of the front frame (`lamac_ramstav` shift: one key + 17 shifts, cells by row / ring 3 / grid sign × number of `e`): the manuscript reads nothing up to 60% of filler words, above that the test is blind (check: shift by row reads the planted text up to 60% of filler words, shuffled order of cells 1 of 16 letters (the order carries); ring 3 and the grid on the edge; the manuscript in all 29 runs (hands 1 to 3, hands 2+3 in 9 languages, five pages, pages separately) at null; cap1 in the same skeleton: the found key reads the planted text up to 50% of filler words (13 of 16, 88% of letters, +0.215 over nulls with a variance of 0.014), 70% not)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: The frame is the state, the core reads a key turned by the frame class (I191); docs/fakta/fakta.toml I191"
facts = ["I191"]
files = ["lamac_ramstav_fixed_control_run.txt"]
data_in_git = true
filled = "auto"
```

The frame is the state, the core reads a key turned by the frame class (I191)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [lamac_ramstav_fixed_control_run.txt](lamac_ramstav_fixed_control_run.txt).
