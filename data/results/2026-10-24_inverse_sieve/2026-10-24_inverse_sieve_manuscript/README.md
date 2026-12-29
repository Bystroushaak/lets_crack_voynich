# 2026-10-24 inverse_sieve_manuscript

```toml
name = "inverse_sieve_manuscript"
date = 2026-10-24
datum_zdroj = "git: commit d86192ae, which added the oldest file"
family = "inverse_sieve"
what = "Inverse sieve without a key (I178)"
question = "The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 2026: \"computers do billions of instructions a second, we cannot test one hypothesis for tens of minutes\"; \"just pour the voynich into it and see what comes out\"). The forward sieve (sieve_pool.py) enciphers period texts and compares statistics, ~4 min a machine; this is one pass over the text a machine."
measure = "word_link on the reading (a word = the tuple of its cells): the excess of the plug-in MI of neighbouring words in a line over the in-line permutation (DRAWS), variants word, inner (cells off both edges), top; the raw excess, never the z (word_link.py 372-375: the null's sd has no floor). Beside it the excess over the seam null of word_link (a word swapped for one with the same first and last cell). Coverage (the share of the text's units the reader cuts into pieces, nulls and errors are skipped) and cover_x = coverage of the text minus coverage of the same text with the units shuffled inside every word (a machine that covers anything covers both; the true one covers its own text)."
null = "(1) machines: the same text read by many machines of the space; a decipherment stands out of their distribution. (2) for the link, the seam-kept shuffle of the text itself (order_beyond_seam: every word swapped for a word of the same page-free pool with the same first and last coarse symbol), read by the same machine: what a machine finds in a text whose words carry nothing but the seam. (3) for cover_x, the text with the units shuffled inside the words. (4) the level of a decipherment: the true machines of the check."
control = "(check) planted machines of sieve_pool.plants() (readable, every axis value) encipher Latin and Old Czech in the shape of hand 2's even pages with the scribe of the model (nulls inside F = 0.3, local errors 4 %); the true machine is read among RANDOM machines of l2x and its CLOSE ones (same program, cell rule and automaton, another rule); the rank of the true machine among them by the excess. Manuscript (manuscript) every hand 1, 2, 3 (ZL through the canon, RemoteFox's readings of f49v and f66r in place of ZL: corpus.use_reading(\"remotefox\")) read by the survivors of l2x cut and a random sample of l2x."
script = "scripts/archive/analysis/inverse_sieve.py"
scripts = ["scripts/archive/analysis/inverse_sieve.py"]
commit = "d86192ae"
verdict = "check failed / no"
result = "check failed. The text is read back by a machine without a key (cell = sign, hidden turn of the line or page by the best reading, Viterbi cut, fillers skipped); score = word link of the reading and coverage above the null with units shuffled within words. On 16 planted texts (8 machines, Latin and Old Czech, shape of hand 2) the word link puts the true machine first in 0 of 16 (first or tied in 10); coverage puts it first among the random ones in 10 of 16, `cover_x` first in 6 of 16 (for machines with multi-sign pieces +0.37 to +0.47). On the manuscript (914 survivors of the sieve measure 1 and 300 random cores, hands 1 to 3) the survivors do not stand out above the random ones: `cover_x` of the survivors at most +0.063 / +0.087 / +0.071, of random +0.058 / +0.079 / +0.074. · I178: Inverse sieve without a key (text backwards by a machine without a key, score word link of the reading): check failed (16 planted texts: the word link puts the true machine first in 0 of 16 (tied in 10); coverage first among the random ones 10 of 16, `cover_x` 6 of 16; manuscript: the survivors of the sieve do not stand out above random cores (`cover_x` max +0.063–0.087 against +0.058–0.079))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Inverse sieve without a key (I178); docs/fakta/fakta.toml I178"
facts = ["I178"]
files = ["inverse_sieve_manuscript_run.txt"]
data_in_git = true
filled = "auto"
```

Inverse sieve without a key (I178)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [inverse_sieve_manuscript_run.txt](inverse_sieve_manuscript_run.txt).
