# 2026-10-24 sieve_readback_audit_sample

```toml
name = "sieve_readback_audit_sample"
date = 2026-10-24
datum_zdroj = "git: commit 9f1e2b8c, which added the oldest file"
family = "sieve_readback_audit"
what = "Readback audit of the sieve (I186)"
question = "where does the ambiguity amb2 come from, letter by letter, on real cut cores; and does a reader who also knows the language (as the owner of the book did) read the cut cores back? Decompose at the true cut of every letter, the candidates (cell, end) that survive the look ahead (exactly sieve_axes.Reader.ambiguous) fall in one class: clear (one candidate, one letter); key (one cell, one end, but the key put several letters of the text on that cell); seg (one cell, several ends: the letter is known, only where its piece ends is not); cell (several cells: pieces of different cells look alike within the look ahead). amb2 counts key + seg + cell."
measure = "amb2 sieve_axes as it is (L = 2 units at the true cut, letters per cell counted). amb2let the same survivors, ambiguous only when they hold more than one LETTER (seg is not). wordamb whole word: every cut of the cipher word into codebook pieces (contexts as amb2: the true context of the n-th piece, generous as amb2); the share of letters in words whose cuts give more than one letter string. lmcer a reader with the language: per line, a beam (BEAM) over the letter strings of every word's cuts, scored by a letter trigram of the text's language (trained on the language's words, the letters run on without spaces, as the plain stream does); the share of letters of the best reading that differ fr…"
null = "not written"
control = "the plants of sieve_pool.plants() must pass the new measure (all 29, the lossy ones are printed), the garbled machine of sieve_pool (every cell a fixed random string over o, l, d) and a blind machine (every cell writes the same piece at every turn) must fail."
script = "scripts/archive/analysis/sieve_readback_audit.py"
scripts = ["scripts/archive/analysis/sieve_readback_audit.py"]
commit = "9f1e2b8c"
verdict = "partly"
result = "partly artefact. On a sample of 480 cores that the cut of measure 2 cut out (40 per input), the ambiguity of reading back comes almost entirely from the wheel (pieces of different cells look alike; amb2 ≤ 0.1 0 of 480). But the cut measured a reader without the language and three random keys: a reader with a letter trigram (≤ 10 % wrong letters) reads 147 of 480 = 30.6 %, with the proposed key 34.6 %. Inputs from the row of seventeen it reads 12 to 19 of 40, from the signs of rings 1 and 3 1 to 4 of 40."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Readback audit of the sieve (I186)"
facts = []
files = ["sieve_readback_audit_sample.json", "sieve_readback_audit_sample_run.txt"]
data_in_git = true
filled = "auto"
```

Readback audit of the sieve (I186)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [sieve_readback_audit_sample.json](sieve_readback_audit_sample.json), [sieve_readback_audit_sample_run.txt](sieve_readback_audit_sample_run.txt).
