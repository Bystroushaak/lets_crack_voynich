# 2026-10-07 glyph_gaps

```toml
name = "glyph_gaps"
date = 2026-10-07
datum_zdroj = "git: commit 9c817f73, which added the oldest file"
family = ""
what = "Do lone signs in ordinary text stand apart like the marks on the wheel?"
question = "Do single glyphs in the running text stand apart, as the marks on the wheel of f57v do?"
measure = "For every line with an outline (data/line_boxes, pages with the status ok, lines in one piece) the ink inside the outline is summed by column and the runs of empty columns are the gaps, in units of the pitch of the lines of the page. The line is aligned by the spaces the transliteration is sure of only: as many of the widest gaps as there are sure spaces. Inside every stretch between two sure spaces the widest gaps left are taken for its uncertain spaces (so an uncertain space is measured at its widest reading), and the widest gap left after that is the widest gap inside a word."
null = "not written"
control = "The method is worth something only if the spaces the transliteration calls uncertain come out narrower than the sure ones and wider than gaps inside words. Lines where the sure spaces do not stand out (the narrowest taken gap under CLEAR times the widest gap left) are counted apart."
script = "scripts/archive/analysis/glyph_gaps.py"
scripts = ["scripts/archive/analysis/glyph_gaps.py"]
commit = "9c817f73"
verdict = "partly / with reservations"
result = "partly (narrowed after the review from \"no\"). Two thirds of the lone signs hang on the neighbouring word by an uncertain space, narrow on the scan as inside a word (0.11 to 0.13 of the line pitch). A third has both gaps certain and stands from its neighbours 0.34 of the pitch against 0.11 inside a word, somewhat closer than an ordinary word (certain gap between words 0.41). On f57v the marks stand the same against words (I60), the distance alone does not tell a mark from a short word. · I45: Lone signs in ordinary text: two thirds hang on the scans on the neighbouring word, a third stands apart as a word (narrowed after the review from \"do not stand apart like marks on the wheel\"); the uncertain space of the transcription is on the parchment as narrow as a gap inside a word (gap width in line pitches, median: certain between words 0.411 (7,876), certain next to a lone sign 0.340 (341), uncertain between words 0.127 (535), uncertain next to a lone sign 0.109 (228), widest gap inside a word 0.111 (8,346). Lone sign inside a line (263): apart on both sides 9 %, only from the word before 24 %, only from the word after 18 %, from none 49 %; words of two or more signs (7,556): 25 / 27 / 27 / 21 %. Hands 1 / 2 / 3: apart on both sides 10 / 4 / 10 % against 25 / 26 / 24 %. The difference 9 against 25 % is mainly the marking of the transcription: both gaps certain have 33 % of the lone signs inside a line (311 of 934) and 83 % of longer words (21,528 of 25,907). Only with both gaps certain: signs (107) apart on both sides 21 %, words (7,171) 29 %; the narrower of the two gaps in units of the middle certain gap of the line 0.75 against 0.82 (lower quarter 0.62 and 0.65): lone s…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Do lone signs in ordinary text stand apart like the marks on the wheel?; docs/fakta/fakta.toml I45"
facts = ["I45"]
files = ["glyph_gaps_run.txt"]
data_in_git = true
filled = "auto"
```

Do lone signs in ordinary text stand apart like the marks on the wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [glyph_gaps_run.txt](glyph_gaps_run.txt).
