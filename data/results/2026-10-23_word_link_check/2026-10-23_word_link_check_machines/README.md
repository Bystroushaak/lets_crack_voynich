# 2026-10-23 word_link_check_machines

```toml
name = "word_link_check_machines"
date = 2026-10-23
datum_zdroj = "git: commit b93c1d0a, which added the oldest file"
family = "word_link_check"
what = "Word → word link (`word_link`) as a measure of read text (I162)"
question = "(check) does the link fall with the decipherment going wrong, and is it ~0 at 0 %? Does the guard call periodic goulash degenerate and real languages language? (manuscript) is the link of the manuscript's words ~0, on the five pages and the whole book? (retro) do the readings of the finished brute force runs have a link, and of what class?"
measure = "word_link.judge: excess of the observed MI over the in-line permutation (DRAWS draws) for whole words, their inner part (edges off: they carry the seam), length, the TOP words + other; diversity; the band of the period languages of the same shape; the class degenerate / garbage / language / none."
null = "not written"
control = "(a) the guard: fresh windows of every language in the shape of the five pages, natural words and their letters recut into the manuscript's word lengths (goulash of half-words), against their own band: expected language; periodic texts (`aiai aiaia`, runs of i, `_ n e n n` from four symbols and an empty word) expected degenerate; a cycle of 400 distinct words read in order (diverse, every word fixes the next) expected garbage. (b) the machines planted in the sieve (sieve_grammar.plants(): 23 programs x rules x unit C, RemoteFox's examples first) encipher a language of data/period in the shape of the five pages, F = 0.3 nulls inside the words, 4 % local errors of the scribe (half a wrong piec…"
script = "scripts/archive/analysis/word_link_check.py"
scripts = ["scripts/archive/analysis/word_link_check.py"]
commit = "b93c1d0a"
verdict = "holds"
result = "holds as a measure of state, not of the key. The mutual information of neighboring words in a line (whole words, inside without the edge units, core without two, length, top 20 words, predictability of the next word) above the null on the same text: shuffling of words in the line, or the seam null (every word replaced by a word with the same edges). A safeguard sorts the readings against the band of 9 period languages of the same shape: `degenerate` (below the band of variety, mush of a few words), `garbage` (above the band, a cycle), `language`, `none`. On 23 planted machines of the sieve the share of `language` falls with the correctness of the reading: full key 21, half 9, quarter 8, nothing 5; key 0 % with the true state gives 21 again (renaming the letters does not change the link), state 0 % with the true key 5. So the measure recognizes that state and turn fit but the key does not. Natural words of languages come out `language` in 23 of 27, a goulash of half-words (letters cut to the lengths of the words of the manuscript) in only 5 of 27: a language chopped otherwise than by words is not betrayed by the measure. Into the sieve: M28 (inside against the seam null) planted machines 23 of 23 in 100 % of draws, cuts 13 of 102 random machines (mainly the unit word) → into the next check of the sieve yes; M28c (core) failed the check (30 to 100 %); M28w (whole words) cuts 2 of 102 like M13, nothing extra. · I162: Word → next word link in a line (`word_link`: whole words, inside without the edge units, core, length, top 20, predictability; null shuffling in the line or the seam null; safeguard `degenerate` / `garbage` / `language` / `none` against the band of period languages) as a measure of read text works, but is…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word → word link (`word_link`) as a measure of read text (I162); docs/fakta/fakta.toml I162"
facts = ["I162"]
files = ["word_link_check_machines_run.txt"]
data_in_git = true
filled = "auto"
```

Word → word link (`word_link`) as a measure of read text (I162)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_link_check_machines_run.txt](word_link_check_machines_run.txt).
