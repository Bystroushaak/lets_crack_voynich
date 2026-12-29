# 2026-10-18 kostra_alphabet_silent_vowels

```toml
name = "kostra_alphabet_silent_vowels"
date = 2026-10-18
datum_zdroj = "git: commit f0e2509a, which added the oldest file"
family = "kostra_alphabet"
what = "Silent letters for tier 3 of the skeleton: the Latin alphabet without vowels (I132)"
question = "Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row. The key is not searched: the Latin letters stand on the row of seventeen of ring 2 in alphabetical order (remotefox_teorie.md, \"Latin on the row\": `a b c d e f g i l m n o p r s t v`, place k = the k-th letter), so a configuration that floors 1 and 2 left standing either decodes the manuscript into a language or it does not. Exhaustive: every alphabet variant, both orientations, every offset of the page settings."
measure = "not written"
null = "every null gets the same 14008 attempts (prescore, TOP by Viterbi), chosen on its own even pages, scored on its own odd pages: the unwinding on NULL_WHEELS shuffled wheels (lamac_sito.shuffled_wheel) with the same readings, and the real unwinding with as many random orders of the alphabets' letters on the row. Stands out = even, odd and every hand's odd below every null's by MARGIN. Not standing out rules nothing out unless the branch's control passed."
control = "per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text in BASE, enciphered with the row key (letter at place k, copy drawn per letter) into CONTROL_PAGES pages of the form, judged the same way: it must stand out and the Viterbi path of the chosen reading must read RIGHT of the written letters of the odd pages as their true letter (from the truth of the encipherment)."
script = "scripts/archive/kostra_alphabet.py"
scripts = ["scripts/archive/kostra_alphabet.py"]
commit = "f0e2509a"
verdict = "holds"
result = "holds. With the silent set of vowels the check passed in 12 of 13 forms of the seam (letters correct 31 to 57 %, bits on odd pages 2.76 to 3.26 against the lowest null 2.90 to 3.43; `seamrevov80` did not pass, 45 % of letters, distance from the hand's null below 0.05). Without the set the same planted text did not pass in any of the 4 measured seams (letters correct 2 to 13 %). Calibration on 4,000 letters of Latin held aside: both detectors without the set hold the text as a language even when every vowel drops out with a probability of 0.1 / 0.3 / 0.6 (distance from the 5 % quantile of the nulls trigram +1.16 / +0.96 / +0.69, bigrams of tier 3 +0.95 / +0.85 / +0.72 against +1.24 / +0.99 without dropout) and even without all vowels (+0.29 / +0.59); with the set at complete omission +0.38 / +0.30. Sparse dropout thus does not need the set, complete omission breaks the reading of letters without the set, not the language detector itself."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Silent letters for tier 3 of the skeleton: the Latin alphabet without vowels (I132)"
facts = []
files = ["kostra_alphabet_silent_vowels_run.txt"]
data_in_git = true
filled = "auto"
```

Silent letters for tier 3 of the skeleton: the Latin alphabet without vowels (I132)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_alphabet_silent_vowels_run.txt](kostra_alphabet_silent_vowels_run.txt).
