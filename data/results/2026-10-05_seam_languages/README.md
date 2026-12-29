# 2026-10-05 seam_languages

```toml
name = "seam_languages"
date = 2026-10-05
datum_zdroj = "git: commit d0cedfea, which added the oldest file"
family = ""
what = "Six languages with a seam like the manuscript: is it the same phenomenon?"
question = "The six languages with a seam in the range of the manuscript: is it the same thing? (RemoteFox, 5 Oct 2026)"
measure = "of the seam: metrics.seam_bits on the words laid in lines as long as those of B (the stored measure), and for parts of a text the same quantity on a list of boundaries: the information between the last and the first glyph in bits, less its mean over SHUFFLES lists with the right sides shuffled inside blocks of BLOCK boundaries. The conditional measures of depth take the same statistic on the words shuffled inside blocks."
null = "and controls: the words shuffled (no seam may be left); the other works of the same language; for the syllable signs the syllables shuffled inside every word (the length of the word stays, the place of a syllable in its word goes); the manuscript through the same functions as the languages."
control = "not written"
script = "scripts/archive/analysis/seam_languages.py"
scripts = ["scripts/archive/analysis/seam_languages.py"]
commit = "d0cedfea"
verdict = ""
result = "the number is the same, the thing is not; none of the six agrees with the manuscript in all four properties of the seam. The seam of the manuscript is shallow (the second sign carries only 11 %) and spread out (without the 50 most frequent words 69 % remains); in the languages a whole next word follows the preceding word and the seam is carried by a few words (Welsh 87 %). The six have 5 to 12 measures of 36, the closest text without a seam 13."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Six languages with a seam like the manuscript: is it the same phenomenon?"
facts = []
files = ["seam_languages_run.txt"]
data_in_git = true
filled = "auto"
```

Six languages with a seam like the manuscript: is it the same phenomenon?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [seam_languages_run.txt](seam_languages_run.txt).
