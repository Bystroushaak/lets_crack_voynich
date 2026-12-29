# 2026-10-01 parts_hmm

```toml
name = "parts_hmm"
date = 2026-10-01
datum_zdroj = "mtime of the oldest file (in git only since the initial import 3c3488a4)"
family = ""
what = "Attack on \"part of a word = letter\""
question = "Attack on a verbose homophonic cipher: every part of a Voynich word writes one plaintext letter."
measure = "not written"
null = "not written"
control = "that must stay low: - the same language read backwards (same strength of letter coupling, wrong direction), - the content-free generator gen_a.py read the same way (word structure alone must not look like language). Calibration that must come out high: Italian enciphered with the symbol inventory of Voynich B, every symbol type dealt to a random letter (heavy homophony), laid out in Voynich's own slot pattern."
script = "scripts/archive/parts_hmm.py"
scripts = ["scripts/archive/parts_hmm.py"]
commit = "3c3488a4"
verdict = "holds"
result = "holds. Voynich +0.13 to +0.19, content-free generator +0.14 to +0.17, simulated cipher +0.035 to +0.044. The couplings of the parts are word construction, no trace of letters."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Útok na „část slova = písmeno“"
facts = []
files = ["parts_hmm.tsv"]
data_in_git = true
filled = "auto"
```

Attack on "part of a word = letter"

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [parts_hmm.tsv](parts_hmm.tsv).
