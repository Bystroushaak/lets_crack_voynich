# 2026-10-06 type_neighbours

```toml
name = "type_neighbours"
date = 2026-10-06
datum_zdroj = "git: commit bf736773, which added the oldest file"
family = ""
what = "Do frequent word forms have their own neighbours beyond the seam, and is it a matter of the word or of its form?"
question = "Do common word types have neighbours of their own above the seam, and is it the word or its shape that has them?"
measure = "For the TOP commonest types u and the word v at distance d to the right inside the line (v among the TOP types or \"other\"): G = 2 * sum N(u, v) * ln(N(u, v) / E(u, v)), E the mean of the null. The tie is the excess of G over the null, in thousandths of a bit per occurrence of the TOP types; z against the sd of the null. Direction: how unequal N(u, v) and N(v, u) are, above the null."
null = "The words permuted only among places whose word has the same key, inside the paragraph (or the page): edges first and last glyph (the seam, the null of order_beyond_seam.py) ending first glyph, the ending of word_parts and the last glyph frame beginning, first glyph of the core, ending and last glyph frame+e the same and the number of e (0, 1, 2 and more) A tie made by an arbitrary table is blind to glyphs and survives every key as far as words are still moved; a tie made by a rule on the shapes of neighbouring words dies when the null keeps the shape."
control = "not written"
script = "scripts/archive/analysis/type_neighbours.py"
scripts = ["scripts/archive/analysis/type_neighbours.py"]
commit = "bf736773"
verdict = "weak / with reservations"
result = "weak. The measure shows linkage beyond the seam in all forms of the text and in all hands: frequent forms say about the next word 21 to 47 thousandths of a bit per occurrence (3.5 to 18.7 deviations), between full words 13 to 28. A large part of it, however, is made by words from the edges of the line; among inner words 18.1 remains for hand 1, 29.8 for hand 2 and 7.6 thousandths of a bit per pair for hand 3. The original claim of three quarters from the form does not hold. · F23: Frequent word forms have neighbours beyond the seam, but to a large part it is made by words from the edges of the line, not by order (150 most frequent forms, linkage to the word 1 / 2 / 3 places further above the null that holds the seam inside the paragraph, thousandths of a bit per occurrence, five forms × hands 1, 2, 3 and 2 with 3: 21 to 47 / −4 to 26 / 1 to 15 (for the neighbour 3.5 to 18.7 deviations); between full words 13 to 28. Under the null inside the page 67.1 (hands 2 and 3); a table blind to the form in six deals without nulls 124 to 145, with a quarter of nulls 62 to 80, with half 26 to 45. Under the fine null (frame and the count of `e`; it shuffles 11 % of places) manuscript 6.6, tables 21 to 29 / 4 to 12 / 1 to 7)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Do frequent word forms have their own neighbours beyond the seam, and is it a matter of the word or of its form?; docs/fakta/fakta.toml F23"
facts = ["F23"]
files = ["type_neighbours_run.txt"]
data_in_git = true
filled = "auto"
```

Do frequent word forms have their own neighbours beyond the seam, and is it a matter of the word or of its form?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [type_neighbours_run.txt](type_neighbours_run.txt).
