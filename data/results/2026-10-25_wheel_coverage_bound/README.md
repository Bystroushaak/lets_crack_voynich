# 2026-10-25 wheel_coverage_bound

```toml
name = "wheel_coverage_bound"
date = 2026-10-25
datum_zdroj = "git: commit 6a6909af, which added the oldest file"
family = ""
what = "Upper bound of the wheel's coverage of the manuscript (I188)"
question = "I140 says the best brute-force programs write 0.11 to 0.18 of the manuscript's pieces at one turn. Is that the turn model (one turn per page or word, one emit per program), or the wheel's inventory itself? Here every freedom is granted: any item, any turn, any contiguous substring of an item's text, chosen anew for every piece. What is left uncovered no program of the wheel can write; what is covered is only a ceiling."
measure = "share of units covered (a word takes the reading of the canon that leaves the fewest units uncovered, then the fewest pieces), share of words written whole, pieces per written word, the uncovered units by count. Inventories: single-sign items of ring 4 / of any ring, the row of 17, whole items, substrings of items up to length 1 / 2 / 3 / any, substrings per ring."
null = "two kinds, 20 draws each: 'dealt' = the items' units dealt anew over items of the same lengths (breaks the word shape of the items, so it only shows that the items are words of the book, I88); 'book words' = every item replaced by a random word of hands 1 to 3 of the same length in units (keeps the shape, loses the wheel's own words): the fair null for \"does the wheel carry the text's longer pieces\"."
control = "of the measure, not of the wheel: the wheel's own text (rings 1 and 3) under whole items must be 100 %; hand 2 with the units of every word shuffled must need more pieces than hand 2 as written."
script = "scripts/analysis/kolo/wheel_coverage_bound.py"
scripts = ["scripts/analysis/kolo/wheel_coverage_bound.py"]
commit = "6a6909af"
verdict = "holds"
result = "the inventory of units of the wheel covers 98 to 99 % of the units of the text; longer pieces the wheel does not give better than random words of the book. Five pages / hands 1 / 2 / 3 with an arbitrary substring: units 98.9 / 98.3 / 98.1 / 97.4 %, whole words 95.1 / 93.9 / 92.1 / 88.9 %; uncovered are almost only variants of the family `a` (`ain`, `air`, `an`, `aiiin`; with the family `a` as one sign 0.2 to 0.8 % remain). Single-sign items of ring 4 alone cover 89 to 94 % of units, all single-sign items 91 to 95 %, the row of seventeen 84 to 88 %, whole items 92 to 95 % of units and 67 to 81 % of whole words. A whole word is composed on average from 2.02 / 1.82 / 1.93 / 1.96 pieces, the longest piece 3.06 to 3.12 units. Against a wheel where every item is replaced by a random word of hands 1 to 3 of the same length (20 draws), the wheel of f57v does not stand out: five pages z +0.7 (pieces per word) and −0.9 (longest piece), hand 2 z +4.8 and −3.7, so the wheel is worse (its words are rare in the book, I84, I182). The null with dealt units gives z −7.0 and +8.6, but it measures only that the items of the wheel are built like words of the book (I88). · I188: Upper bound of the wheel's coverage of the manuscript with a free choice of item, turn and substring: the inventory of units of the wheel covers 98 to 99 % of the units of the text, longer pieces the wheel does not give better than random words of the book; the coverage of programs 0.11 to 0.18 (I140) is a model of the turn and the output, not an inventory (five pages / hands 1 / 2 / 3: units 98.9 / 98.3 / 98.1 / 97.4 %, whole words 95.1 / 93.9 / 92.1 / 88.9 %; uncovered almost only `ain`, `air`, `an`, `aiiin` (with the family `a` as o…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Upper bound of the wheel's coverage of the manuscript (I188); docs/fakta/fakta.toml I188"
facts = ["I188"]
files = ["wheel_coverage_bound_run.txt"]
data_in_git = true
filled = "auto"
```

Upper bound of the wheel's coverage of the manuscript (I188)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [wheel_coverage_bound_run.txt](wheel_coverage_bound_run.txt).
