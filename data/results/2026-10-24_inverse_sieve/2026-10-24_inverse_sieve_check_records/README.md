# 2026-10-24 inverse_sieve_check_records

```toml
name = "inverse_sieve_check_records"
date = 2026-10-24
datum_zdroj = "mtime of the oldest file (not versioned)"
family = "inverse_sieve"
what = "The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 202…"
question = "The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 2026: \"computers do billions of instructions a second, we cannot test one hypothesis for tens of minutes\"; \"just pour the voynich into it and see what comes out\"). The forward sieve (sieve_pool.py) enciphers period texts and compares statistics, ~4 min a machine; this is one pass over the text a machine."
measure = "word_link on the reading (a word = the tuple of its cells): the excess of the plug-in MI of neighbouring words in a line over the in-line permutation (DRAWS), variants word, inner (cells off both edges), top; the raw excess, never the z (word_link.py 372-375: the null's sd has no floor). Beside it the excess over the seam null of word_link (a word swapped for one with the same first and last cell). Coverage (the share of the text's units the reader cuts into pieces, nulls and errors are skipped) and cover_x = coverage of the text minus coverage of the same text with the units shuffled inside every word (a machine that covers anything covers both; the true one covers its own text)."
null = "(1) machines: the same text read by many machines of the space; a decipherment stands out of their distribution. (2) for the link, the seam-kept shuffle of the text itself (order_beyond_seam: every word swapped for a word of the same page-free pool with the same first and last coarse symbol), read by the same machine: what a machine finds in a text whose words carry nothing but the seam. (3) for cover_x, the text with the units shuffled inside the words. (4) the level of a decipherment: the true machines of the check."
control = "(check) planted machines of sieve_pool.plants() (readable, every axis value) encipher Latin and Old Czech in the shape of hand 2's even pages with the scribe of the model (nulls inside F = 0.3, local errors 4 %); the true machine is read among RANDOM machines of l2x and its CLOSE ones (same program, cell rule and automaton, another rule); the rank of the true machine among them by the excess. Manuscript (manuscript) every hand 1, 2, 3 (ZL through the canon, RemoteFox's readings of f49v and f66r in place of ZL: corpus.use_reading(\"remotefox\")) read by the survivors of l2x cut and a random sample of l2x."
script = "scripts/archive/analysis/inverse_sieve.py"
scripts = ["scripts/archive/analysis/inverse_sieve.py"]
commit = "not written"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["inverse_sieve_check_records.jsonl"]
data_in_git = false
filled = "auto, výsledek nezapsán"
```

The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 202…

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: `inverse_sieve_check_records.jsonl`.
