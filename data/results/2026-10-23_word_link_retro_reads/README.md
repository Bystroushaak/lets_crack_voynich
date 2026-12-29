# 2026-10-23 word_link_retro_reads

```toml
name = "word_link_retro_reads"
date = 2026-10-23
datum_zdroj = "git: commit 40ffcb16, which added the oldest file"
family = ""
what = "Word → word link on the manuscript and backwards (I163)"
question = "Does one word tell something about the next, as in a language? (RemoteFox, 23 Oct 2026: put it everywhere, even where it should not be, just to verify; a goulash of half-words still gives a language away when one word says something about the next. In the manuscript whole words are not predicted, the seam is only one unit wide, so a true decipherment would show as a jump.)"
measure = "word_link(lines): the mutual information (bits, plug-in) of two neighbouring words inside a line (a first-order Markov chain over the line; = the drop of the conditional entropy of the next word), in VARIANTS: word (whole words), inner (the word without its first and last unit: the edges carry the seam; a word of at most two units is the empty inner), core (two units off each side: on the manuscript the seam reaches the second unit, 2nd-last -> 2nd z 38 in hands 2+3, and inner carries it, +0.058 z 6; core +0.006 z 1.3), length (the word's length in units), top (the TOP commonest words of the text, every other word one class). And predict: the share of neighbouring pairs whose next word is t…"
null = "on the SAME text: the words of every line permuted (each line keeps its length and its words), DRAWS draws; excess = observed - mean null, z = excess / sd of the null. Plug-in MI on sparse words is far above zero by itself; only the excess means anything. null=\"seam\" (for the manuscript; the measuring rules: a null keeps what is known, and the seam is) replaces every word by a random word of the text with the same first and last unit (order_beyond_seam.seam_shuffle without pages): the seam stays bit by bit, the excess is what the words carry beyond it."
control = "not written"
script = "scripts/word_link.py"
scripts = ["scripts/word_link.py"]
commit = "40ffcb16"
verdict = "weak"
result = "weak. Five pages (f66r, f49v, f58r, f85r1, f85r2) against the seam null ~0 (word −0.034, inside +0.014, core +0.035 bit). The whole book (32,819 words) is above the seam null (word +0.039, z 6.4; inside +0.069, z 10.1; length +0.011, z 15.0), but only a fraction of period languages (whole words +0.09 to +0.65) and it is carried by the word length and the shallow seam: the core without the two edge units drops to +0.011, so the seam reaches two units into the word. The class `language` for the whole book stands on the null of shuffling in the line, which the seam breaks; Rosetta's +0.087 stood on the same bad null (ciphertext against shuffling on the page). Backwards: 17 readings of the manuscript by crackers (15 old, 2 best programs s3b newly re-annealed) `degenerate`, 6 further readings `lamac_hruba_read` 6 of 6 `degenerate`; 18,140 records of brute force s3c under v54 (1,325 checkpoints) all `degenerate`. The gain of the two re-annealed programs s3b did not repeat."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word → word link on the manuscript and backwards (I163)"
facts = []
files = ["word_link_retro_reads.txt"]
data_in_git = true
filled = "auto"
```

Word → word link on the manuscript and backwards (I163)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_link_retro_reads.txt](word_link_retro_reads.txt).
