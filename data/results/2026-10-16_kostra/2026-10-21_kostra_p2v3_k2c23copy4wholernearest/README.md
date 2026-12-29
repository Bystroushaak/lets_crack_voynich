# 2026-10-21 kostra_p2v3_k2c23copy4wholernearest

```toml
name = "kostra_p2v3_k2c23copy4wholernearest"
date = 2026-10-21
datum_zdroj = "git: commit 52424f77, which added the oldest file"
family = "kostra"
what = "Tier 2 of the skeleton, measure v3, device k2c23copy4wholernearest (I144)"
question = "The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1 to 5 of the stateful breaker build on it (kostra_fingerprints, kostra_unwind, kostra_alphabet, kostra_inscription, kostra_anneal). Everything below is a hypothesis of RemoteFox: it sets the order of the runs, never what is ruled out; only a measurement with a passed control rules out."
measure = "not written"
null = "not written"
control = "check(skeleton): a plain text enciphered by the skeleton itself (random key and page settings) must unwind at its true settings with every word parsed and the true items among the candidates; run for every branch by tests/test_kostra.py."
script = "scripts/archive/kostra.py"
scripts = ["scripts/archive/kostra.py"]
commit = "52424f77"
verdict = "no / with reservations"
result = "no for this device and grid. The best d of the manuscript −0.080 (step 3, seam backwards), the best of every null wheel −0.100 to −0.078, p 0.83. Floor: d −0.014 to +0.068, median +0.005. The manuscript lies below the floor (below −0.014 in 21 of 40 configurations), but the null wheels go just as deep on the manuscript (31 of 40 minima): the shift below the floor is carried by the word order of the manuscript across seams, not by the assignment of the items of the wheel. The checks F 0 and F 0.25 passed in 5 of 5 seams, power 100 %. · I144: Tier 2 of the skeleton, measure v3, device `k2c23copy4wholernearest` (group 2 to 4, form B, small grid `_s8`): the manuscript does not unroll onto the wheel better than onto shuffled wheels; the shift below the floor of the shuffled text is carried by the word order across seams, not by the wheel (the best d of the manuscript −0.080, the best of every null wheel −0.100 to −0.078, p 0.83; floor (words shuffled across lines) d −0.014 to +0.068, median +0.005; below −0.014 the manuscript in 21 of 40 configurations, the minima of the null wheels in 31 of 40; checks F 0 and F 0.25 5 of 5 seams, power 100 %)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Tier 2 of the skeleton, measure v3, device k2c23copy4wholernearest (I144); docs/fakta/fakta.toml I144"
facts = ["I144"]
files = ["kostra_p2v3_k2c23copy4wholernearest_run.txt"]
data_in_git = true
filled = "auto"
```

Tier 2 of the skeleton, measure v3, device k2c23copy4wholernearest (I144)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p2v3_k2c23copy4wholernearest_run.txt](kostra_p2v3_k2c23copy4wholernearest_run.txt).
