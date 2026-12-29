# 2026-10-21 kostra_p3v4

```toml
name = "kostra_p3v4"
date = 2026-10-21
datum_zdroj = "git: commit 642696ed, which added the oldest file"
family = "kostra_alphabet"
what = "Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row."
question = "Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row. The key is not searched: the Latin letters stand on the row of seventeen of ring 2 in alphabetical order (remotefox_teorie.md, \"Latin on the row\": `a b c d e f g i l m n o p r s t v`, place k = the k-th letter), so a configuration that floors 1 and 2 left standing either decodes the manuscript into a language or it does not. Exhaustive: every alphabet variant, both orientations, every offset of the page settings."
measure = "not written"
null = "every null gets the same 14008 attempts (prescore, TOP by Viterbi), chosen on its own even pages, scored on its own odd pages: the unwinding on NULL_WHEELS shuffled wheels (lamac_sito.shuffled_wheel) with the same readings, and the real unwinding with as many random orders of the alphabets' letters on the row. Stands out = even, odd and every hand's odd below every null's by MARGIN. Not standing out rules nothing out unless the branch's control passed."
control = "per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text in BASE, enciphered with the row key (letter at place k, copy drawn per letter) into CONTROL_PAGES pages of the form, judged the same way: it must stand out and the Viterbi path of the chosen reading must read RIGHT of the written letters of the odd pages as their true letter (from the truth of the encipherment)."
script = "scripts/archive/kostra_alphabet.py"
scripts = ["scripts/archive/kostra_alphabet.py"]
commit = "642696ed"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_p3v4_jobs.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row.

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [kostra_p3v4_jobs.txt](kostra_p3v4_jobs.txt).
