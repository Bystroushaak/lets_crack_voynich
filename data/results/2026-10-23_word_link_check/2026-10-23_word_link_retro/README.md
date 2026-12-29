# 2026-10-23 word_link_retro

```toml
name = "word_link_retro"
date = 2026-10-23
datum_zdroj = "git: commit b93c1d0a, which added the oldest file"
family = "word_link_check"
what = "Word → word link on the manuscript and backwards (I163)"
question = "(check) does the link fall with the decipherment going wrong, and is it ~0 at 0 %? Does the guard call periodic goulash degenerate and real languages language? (manuscript) is the link of the manuscript's words ~0, on the five pages and the whole book? (retro) do the readings of the finished brute force runs have a link, and of what class?"
measure = "word_link.judge: excess of the observed MI over the in-line permutation (DRAWS draws) for whole words, their inner part (edges off: they carry the seam), length, the TOP words + other; diversity; the band of the period languages of the same shape; the class degenerate / garbage / language / none."
null = "not written"
control = "(a) the guard: fresh windows of every language in the shape of the five pages, natural words and their letters recut into the manuscript's word lengths (goulash of half-words), against their own band: expected language; periodic texts (`aiai aiaia`, runs of i, `_ n e n n` from four symbols and an empty word) expected degenerate; a cycle of 400 distinct words read in order (diverse, every word fixes the next) expected garbage. (b) the machines planted in the sieve (sieve_grammar.plants(): 23 programs x rules x unit C, RemoteFox's examples first) encipher a language of data/period in the shape of the five pages, F = 0.3 nulls inside the words, 4 % local errors of the scribe (half a wrong piec…"
script = "scripts/archive/analysis/word_link_check.py"
scripts = ["scripts/archive/analysis/word_link_check.py"]
commit = "b93c1d0a"
verdict = "weak / with reservations"
result = "weak. Five pages (f66r, f49v, f58r, f85r1, f85r2) against the seam null ~0 (word −0.034, inside +0.014, core +0.035 bit). The whole book (32,819 words) is above the seam null (word +0.039, z 6.4; inside +0.069, z 10.1; length +0.011, z 15.0), but only a fraction of period languages (whole words +0.09 to +0.65) and it is carried by the word length and the shallow seam: the core without the two edge units drops to +0.011, so the seam reaches two units into the word. The class `language` for the whole book stands on the null of shuffling in the line, which the seam breaks; Rosetta's +0.087 stood on the same bad null (ciphertext against shuffling on the page). Backwards: 17 readings of the manuscript by crackers (15 old, 2 best programs s3b newly re-annealed) `degenerate`, 6 further readings `lamac_hruba_read` 6 of 6 `degenerate`; 18,140 records of brute force s3c under v54 (1,325 checkpoints) all `degenerate`. The gain of the two re-annealed programs s3b did not repeat. · I163: The manuscript under `word_link` (ZL through the canon): 5 pages ~0, the whole book above the seam null only weakly, carried by the word length and the shallow seam; all readings of the manuscript by crackers so far are `degenerate` (5 pages against the seam null: word −0.034 (z −1.9), inside +0.014, core +0.035; whole book (32,819 words): word +0.039 (z 6.4), inside +0.069 (z 10.1), core +0.011, length +0.011 (z 15.0) against languages whole words +0.09 to +0.65; backwards 17 readings of the manuscript (15 old, 2 newly re-annealed best programs s3b) `degenerate`, 6 further readings 6 of 6 `degenerate`; 18,140 records of brute force s3c under v54 (1,325 checkpoints) all `degenerate`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word → word link on the manuscript and backwards (I163); docs/fakta/fakta.toml I163"
facts = ["I163"]
files = ["word_link_retro_run.txt"]
data_in_git = true
filled = "auto"
```

Word → word link on the manuscript and backwards (I163)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_link_retro_run.txt](word_link_retro_run.txt).
