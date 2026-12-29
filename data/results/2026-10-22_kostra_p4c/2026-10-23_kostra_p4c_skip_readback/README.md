# 2026-10-23 kostra_p4c_skip_readback

```toml
name = "kostra_p4c_skip_readback"
date = 2026-10-23
datum_zdroj = "git: commit 6007a688, which added the oldest file"
family = "kostra_p4c"
what = "Periodic skip: Rosetta f66r and a sieve pilot (I172)"
question = "(1) does a periodic skip (or a skip at a word boundary) compose the inscription with 0 errors of the scribe, i.e. does the rule explain the slip? (2) with that rule, do the true configurations (manuscript's table, their inscription keys) read f66r, f58r, f49v, f85r1, f85r2 better than configurations composing with a null table, than random keys, and than the same keys without the skip? Schedules period N (2..12 letters): before every letter j >= 1 with (c0 + j) % N == 0 the setting moves by the shift (+-1 place, or +-step = a turn made twice / left out; kostra_inscription_subst.slips); the phase c0 is free per line in the decryption (state of the dynamic program; a counter running through t…"
measure = "read share, Latin LM bits over runs >= 3 against the key's letters permuted (z), and word_link (the decrypted words: read letters of a cipher word, empty -> a break of the line) with null=\"seam\": the raw excess of word / inner / core and the predictability; class against the band of period languages of the shape of the first true arm (computed once). The z of word_link divides by the null's sd with no floor (word_link.Link.z): the class uses it, so read the raw excess and compare the arms."
null = "not written"
control = "Latin of the held-out part enciphered by the first true configuration with a periodic skip (known N, shift, phase per line) and a word skip, scribe's errors as kostra_p4c_readback.plant; decrypted with the full key and the right schedule, the full key without skip, a wrong N, the inscription's key and random keys. Must read above random keys (LM z, word_link excess) or the device is blind for this too. Also the ambiguity of the true cut: how many keyed items write the planted piece at its setting."
script = "scripts/archive/analysis/kostra_p4c_skip_readback.py"
scripts = ["scripts/archive/analysis/kostra_p4c_skip_readback.py"]
commit = "6007a688"
verdict = "undecided / with reservations"
result = "undecided (not refuted, only indistinguishable). A turn skipped by a rule (period N of 2 to 12 letters or every k-th word boundary, shift ±1 or ±step, phase free per line) is an axis of the algorithm, not an error of the scribe. The inscription of f66r with 0 errors of the scribe composes 64 skip schedules (period 56, Latin 8), all exactly with the keys of the slipped solution from I164; null tables compose 269 (period 202, Latin 41, cipher 26), none with such a key. The check (planted Latin with a periodic and with a word skip) failed: the full key with the right schedule LM from +0.68 / −0.41 against random keys up to +2.66 (under fixed chance per page +1.22 / +0.35 in ZL, +1.13 / +0.43 with RemoteFox's readings, random up to +2.37). Decryption of five pages with a skip does not raise the true keys above the run without a skip (without skip mean LM from +7.35, with skip +5.82, max +12.66; nulls and random keys with a skip mean +1.22, max +5.57). Sieve pilot (240 pairs `l2`: a machine with a skip against a twin without it): the readback differs in 0.5 % of pairs, the same as a twin with a different seed; the set of surviving hands in floors 2+3 is 11.8 % more than noise, but from only 17 pairs and the noise itself is 17.6 %; a reader without a skip does not read the text with a skip in 92.2 % of pairs. · I172: Periodic skip (a turn skipped by a rule, an axis of the algorithm): not refuted, only indistinguishable; the inscription of f66r composes with the keys of the slipped solution, but null tables compose too (Rosetta with 0 errors: 64 schedules (all with a slip key) against null tables 269 (none); check: full key LM from +0.68 / −0.41 against n…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Periodic skip: Rosetta f66r and a sieve pilot (I172); docs/fakta/fakta.toml I172"
facts = ["I172"]
files = ["kostra_p4c_skip_readback_run.txt"]
data_in_git = true
filled = "auto"
```

Periodic skip: Rosetta f66r and a sieve pilot (I172)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_p4c_skip_readback_run.txt](kostra_p4c_skip_readback_run.txt).
