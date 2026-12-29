# 2026-10-23 kostra_p4c_readback

```toml
name = "kostra_p4c_readback"
date = 2026-10-23
datum_zdroj = "git: commit 803235df, which added the oldest file"
family = "kostra_p4c"
what = "Rosetta of f66r in the canon with one scribe's error, whole (I164)"
question = "does a configuration of kostra_p4c that composes the inscription with the manuscript's table of pairs (rings 1 and 3) read the other lines of f66r and the pages f58r, f49v, f85r1, f85r2 better than the configurations that compose it with a relabelled (null) table, and better than random keys?"
measure = "read share (letters of keyed items / all decrypted letters), Latin bits per letter (language_model Language('latin'), trigram, over runs of >= RUN_MIN read letters) against the same cut with the key's letters permuted (min over the pattern's readings on both sides), longest read runs, and the word -> word link (RemoteFox 23 Oct 2026): mutual information between consecutive decrypted words of a line (whole words, and their inside: letters of pieces not touching the first or last unit of the cipher word), minus the mean over shuffles of the next word within the page; the same on the cipher words (baseline ~0)."
null = "(a) the configurations that compose the inscription with a null table (same device, same number, drawn at random from all such), their keys searched and decrypted with that table; (b) random keys of the same size on the true configurations; (c) the key's letters permuted (LM only; the cut stays)."
control = "a Latin text of period/ (held-out part of the Latin model) enciphered by the first true configuration in the shape of the five pages (one cipher word per Latin word), the key extended to every letter by random items, units replaced by partners with p 1/2, local errors of the scribe at ERROR_RATE (wrong piece, left out, a unit copied wrong); decrypted with the full key, the inscription's 8-letter key and a key with half of the letters on wrong items; must read above the nulls on the same planted text."
script = "scripts/archive/analysis/kostra_p4c_readback.py"
scripts = ["scripts/archive/analysis/kostra_p4c_readback.py"]
commit = "803235df"
verdict = "weak"
result = "weak no / blind. Done 4,005 of 4,005 parts, 5,900,544 configurations. The inscription is composed by 9,252, all on the device `copy4proj_above` on cut 34 (`k2c34` 878 + 2,174 + 2,252, `k4c34` 3 × 1,316; 7,410 merged, 1,738 by words); with a local scribe error none, every hit needs a slipped turn, which the scribe must not make. Not even the 104 hits without empty items (8 configurations × 13 seam variants) have a key with zero errors. Deciphering five pages with the keys of those eight configurations gives mush: read 0.646 against null tables 0.606 and random keys 0.609; a language model of +6.9 against nulls +3.1 is the trace of a fitted key. The read-back check failed: the planted Latin enciphered by the first configuration is not read with the key from the inscription (z −1.33) and even the full key does not read it better than a random one (z +0.61), so the family `copy4proj_above` c34 is blind to the read-back in principle."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta of f66r in the canon with one scribe's error, whole (I164)"
facts = []
files = ["kostra_p4c_readback_run.txt"]
data_in_git = true
filled = "auto"
```

Rosetta of f66r in the canon with one scribe's error, whole (I164)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p4c_readback_run.txt](kostra_p4c_readback_run.txt).
