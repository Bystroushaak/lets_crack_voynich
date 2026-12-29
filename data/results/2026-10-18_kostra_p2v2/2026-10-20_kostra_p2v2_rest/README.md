# 2026-10-20 kostra_p2v2_rest

```toml
name = "kostra_p2v2_rest"
date = 2026-10-20
datum_zdroj = "git: commit cf122db9, which added the oldest file"
family = "kostra_p2v2"
what = "The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1…"
question = "The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1 to 5 of the stateful breaker build on it (kostra_fingerprints, kostra_unwind, kostra_alphabet, kostra_inscription, kostra_anneal). Everything below is a hypothesis of RemoteFox: it sets the order of the runs, never what is ruled out; only a measurement with a passed control rules out."
measure = "not written"
null = "not written"
control = "check(skeleton): a plain text enciphered by the skeleton itself (random key and page settings) must unwind at its true settings with every word parsed and the true items among the candidates; run for every branch by tests/test_kostra.py."
script = "scripts/archive/kostra.py"
scripts = ["scripts/archive/kostra.py"]
commit = "cf122db9"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["kostra_p2v2_rest_jobs.txt"]
data_in_git = false
filled = "auto, výsledek nezapsán"
```

The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: `kostra_p2v2_rest_jobs.txt`.
