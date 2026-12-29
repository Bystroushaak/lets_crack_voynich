# 2026-10-07 line_start_under

```toml
name = "line_start_under"
date = 2026-10-07
datum_zdroj = "git: commit 3a34ce24, which added the oldest file"
family = ""
what = "Does the start of a line avoid the start of the line above it, and which part of it?"
question = "Does the start of a line avoid the start of the line above, and which part of it does?"
measure = "Pairs of lines one under the other inside a paragraph (the opening line of a paragraph left out). The number of pairs with the same value, against the values dealt anew among the lines of the page (SHUFFLES times): awaited number, its spread, z. The same two lines apart."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/line_start_under.py"
scripts = ["scripts/archive/analysis/line_start_under.py"]
commit = "3a34ce24"
verdict = "holds"
result = "holds. A line does not begin with the same sign as the line above it, in all three hands and strongly: 230 identical pairs of 3,150 (7.3 %) against the expected 434, so −11.4 deviations; by hands −8.2 / −6.8 / −4.5 (hands 1 / 2 / 3). The avoidance belongs to the first sign of the line as such, not to the extra sign: that one avoids only weakly (38 against 50) and whether a line has an extra sign does not alternate one below another (+0.2). Two lines lower the sign returns more often (393 against 345, +3.1). The checks passed (plain dealing +0.7, planted avoidance −23.0). · I46: The first sign of a line avoids the first sign of the line above it in all three hands; this belongs to the first sign of the line as such, not to a sign added extra (pairs of lines one below another, excluded only those where the lower line opens a paragraph (711 of 3,150 pairs have as the upper line the first line of a paragraph; without them by the review 215 of 2,495, expected 412, −12.1 deviations), all hands: whole first sign the same 230 of 3,150 (expected 434 ± 18; −11.4 deviations); after removing the extra sign 309 (445; −7.7); only lines without an extra sign 125 of 1,717 (264; −10.5); extra sign for pairs that both have it, 38 of 204 (50; −2.1); whether the line has an extra sign: 1,921 (1,917; +0.2). Hands 1 / 2 / 3, whole first sign: −8.2 / −6.8 / −4.5; hand 1 the same in 5.0 % of pairs. Two lines lower 393 against 345 (+3.1))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Does the start of a line avoid the start of the line above it, and which part of it?; docs/fakta/fakta.toml I46"
facts = ["I46"]
files = ["line_start_under_run.txt"]
data_in_git = true
filled = "auto"
```

Does the start of a line avoid the start of the line above it, and which part of it?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [line_start_under_run.txt](line_start_under_run.txt).
