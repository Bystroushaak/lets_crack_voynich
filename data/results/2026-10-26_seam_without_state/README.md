# 2026-10-26 seam_without_state

```toml
name = "seam_without_state"
date = 2026-10-26
datum_zdroj = "git: commit adf78dc3, which added the oldest file"
family = ""
what = "Seam without state (I214)"
question = "Is the manuscript's seam (the link of the last unit of a word to the first unit of the next word, I145 / D18) stronger than what Latin carries through a cipher WITHOUT state? (RemoteFox, 26 Oct 2026: \"the seam you get even if you do not turn, don't you? you just go on by the same rules\".) A stateless cipher (a fixed exchange letter -> unit or letter -> item of the wheel, with or without homophones, a setting fixed per page) only passes on the link of Latin \"last letter of a word -> first letter of the next\"; by the data processing inequality its seam is at most that link (the last unit is a function of the last letter and of a draw independent of the text, the first unit likewise). A seam s…"
measure = "the edge of word_link_bound (I208), its code imported, so the same estimator: the plug-in mutual information (bits) of the last unit of a word and the first unit of the next word, pairs inside a line, on the lines WITHOUT their first and last word (the rule of measuring, I208: the line's edge words bias the word link), minus the mean of DRAWS in-line nulls (the bias correction); 10,000 tokens a row (the size of a hand). Nothing across a line break (E1)."
null = "not written"
control = "box.control: the rule registered in the header before any measurement. The ceiling of stateless is CEILING = 0.15 bit, fixed before this run from I208 (the highest Latin text there, raw letters, 0.145). holds = \"ceiling z >= 3\": the hand's edge over the ceiling by 3 sd of its in-line null. Checks: K d, the carrying machine (d) clearly over the ceiling (ceiling z >= 3 in at least 0.9 of the texts; otherwise the measure does not see state and the verdict is \"under resolution\"); K ceiling, every stateless machine and the Latin letters under the ceiling in every text (otherwise the registered ceiling is wrong); K null, the permuted (d) texts edge z >= 3 in at most 0.1. Power: 0.25 of the median…"
script = "scripts/analysis/sev/seam_without_state.py"
scripts = ["scripts/analysis/sev/seam_without_state.py"]
commit = "adf78dc3"
verdict = "holds"
result = "holds for hands 2 and 3, hand 1 undecided. Seam of the hands 0.106 / 0.221 / 0.240 bit. Latin 17 letters 0.031 [0.008 0.110], substitution to the place of the row 0.024, with the setting by page 0.008, wheel homophones 0.024, whole items 0.002; highest raw Latin 0.145. Hands 2 and 3 are above everything including the verses and the glossary (1.5× to 1.7× the highest Latin, 7× to 10× the median): no letter-by-letter cipher without state produces the seam. Hand 1 is below the verse Macer floridus (0.111), just above the glossary Alphita (0.099, z ~2), above the other prose. The check passed: a machine with the position carried over the word 0.282 [0.224 0.392], the same with a reset at the word 0.011; its axiom \"seam = state of the wheel from the end of the previous word\" in numbers. Whole items without state erase the seam (0.002): \"whole words\" live only with a state carried over the word boundary. · I214: The seam of hands 2 and 3 is not produced by any letter-by-letter cipher without state: it is above the ceiling of all substitutions, wheel homophones, setting by page and whole items, above Latin including verses and the glossary; a machine with the position carried over the word gives it. Hand 1 undecided. A cipher with a syllabic or code unit without state can bear the seam. (seam (`edge`, without the edge words of the line, 10,000 tokens) hands 0.106 / 0.221 / 0.240; ceiling registered in advance 0.15 (raw Latin max 0.145); Latin 17 letters 0.031 [0.008 0.110], substitution to the row 0.024, setting by page 0.008, wheel homophones 0.024, whole items 0.002; position carried over the word 0.282 [0.224 0.392], reset at the word 0.011; hand 1 below Macer floridus (verses, 0.111), n…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Seam without state (I214); docs/fakta/fakta.toml I214"
facts = ["I214"]
files = ["seam_without_state_run.txt"]
data_in_git = true
filled = "auto"
```

Seam without state (I214)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [seam_without_state_run.txt](seam_without_state_run.txt).
