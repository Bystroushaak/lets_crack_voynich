# 2026-10-23 kostra_p4c_readback_seeded_remotefox

```toml
name = "kostra_p4c_readback_seeded_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "kostra_p4c"
what = "Read other text with the configurations that compose the inscription of f66r (kostra_p4c, device k2c34copy4proj_above reach next, mode merged, turn char, empty no): RemoteFox's idea (23 Oct 2026) \"na…"
question = "does a configuration of kostra_p4c that composes the inscription with the manuscript's table of pairs (rings 1 and 3) read the other lines of f66r and the pages f58r, f49v, f85r1, f85r2 better than the configurations that compose it with a relabelled (null) table, and better than random keys?"
measure = "read share (letters of keyed items / all decrypted letters), Latin bits per letter (language_model Language('latin'), trigram, over runs of >= RUN_MIN read letters) against the same cut with the key's letters permuted (min over the pattern's readings on both sides), longest read runs, and the word -> word link (RemoteFox 23 Oct 2026): mutual information between consecutive decrypted words of a line (whole words, and their inside: letters of pieces not touching the first or last unit of the cipher word), minus the mean over shuffles of the next word within the page; the same on the cipher words (baseline ~0)."
null = "(a) the configurations that compose the inscription with a null table (same device, same number, drawn at random from all such), their keys searched and decrypted with that table; (b) random keys of the same size on the true configurations; (c) the key's letters permuted (LM only; the cut stays)."
control = "a Latin text of period/ (held-out part of the Latin model) enciphered by the first true configuration in the shape of the five pages (one cipher word per Latin word), the key extended to every letter by random items, units replaced by partners with p 1/2, local errors of the scribe at ERROR_RATE (wrong piece, left out, a unit copied wrong); decrypted with the full key, the inscription's 8-letter key and a key with half of the letters on wrong items; must read above the nulls on the same planted text."
script = "scripts/archive/analysis/kostra_p4c_readback.py"
scripts = ["scripts/archive/analysis/kostra_p4c_readback.py"]
commit = "1cf09888"
verdict = "no"
result = "I164: Rosetta f66r in the canon with one error of the scribe (`kostra_p4c`), complete: the inscription without a slipped state composes on no device; not even the 104 hits without empty items have a key with zero errors (all need a slipped turn) and on readback they read mush (4,005 of 4,005 parts, 5,900,544 configurations; composes 9,252, all `k2c34`/`k4c34copy4proj_above*` (7,410 merged, 1,738 by words); 104 without empty items = 8 configurations × 13 variants of the seam, keys at 0 errors 0; decryption of f66r, f58r, f49v, f85r1, f85r2: read 0.646 against null tables 0.606 and random keys 0.611 (RemoteFox's readings 0.646 / 0.607 / 0.611; planted Latin with the full key from −0.37 / −0.40); checks 73,293 found, 1 missed, 30,836 without a plant)"
zdroj_vysledku = "docs/fakta/fakta.toml I164"
facts = ["I164"]
files = ["kostra_p4c_readback_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto"
```

Read other text with the configurations that compose the inscription of f66r (kostra_p4c, device k2c34copy4proj_above reach next, mode merged, turn char, empty no): RemoteFox's idea (23 Oct 2026) "na…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p4c_readback_seeded_remotefox_run.txt](kostra_p4c_readback_seeded_remotefox_run.txt).
