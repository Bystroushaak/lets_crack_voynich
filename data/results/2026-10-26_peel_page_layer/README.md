# 2026-10-26 peel_page_layer

```toml
name = "peel_page_layer"
date = 2026-10-26
datum_zdroj = "git: commit 992168c9, which added the oldest file"
family = ""
what = "Peeling the page layer and word linkage (I226)"
question = "Can a layer of the cipher be peeled off? (RemoteFox 26 Oct: \"do we have some way to somehow peel off a piece of the cipher, or of the skin ... something that has at least links of words between them (in the cleartext, not frames and seams in the ciphertext)\".) The number of e and of i in a word moves with the configuration of the wheel for the page, not with the word (I219, I220, I222), copying the wheel cannot make it (I224), and the shape of the bench / ch / written-out e goes by the page (I216, I218, I221). Hypothesis: that layer carries the setting, not the content; peeled off, a word -> word link that the rest of the cipher did not wipe may show. Layers peeled one after another (Fable, handover 26 Oct, section 9), the link measured…"
measure = "on the lines WITHOUT their first and last word (I208), pairs inside a line, plug-in MI in bits per pair: wl raw whole written words, excess over the in-line null (words of every line permuted), z; wl in the peeled tokens, the same; gain = wl in - wl raw; jump wl in minus the same excess of a RANDOM merge of the written types into blocks of the same sizes inside the same edge class (first and last symbol of the peeled token): the null against the trap of collisions (fewer types and repetitions give a higher estimate by themselves; the random merge has as many types per edge class and keeps the seam); PARTITIONS draws, each merge with its own in-line null (PARTITION_DRAWS); jump sd = sd over…"
null = "in-line permutation (in every excess), the random merges (jump), self pairs out (jump !=), in-page permutation (wl pg), seam swap (seam); and as rows: the words of every line permuted before the peel."
control = "box.control, one registration per layer, all printed before anything is measured. Latin (all texts of box.sources.corpora latin, 17 letters as word_link_bound) enciphered with a fixed state into whole words (I208 \"A never row hv\": the output place = the letter, the words of a place drawn by their counts), the words being the hand-2 tokens peeled to the layer (base); then the MACHINE of the layer dresses every word with layers 1..k by the setting of its page (the pages of hand 2's lines): the length of every i run, of every e run, the form of a marked sign (bench / e before / e after), k or t, p or f, the frames (a pair front / back of hand 2), for D e marks inserted at the gaps at the page'…"
script = "scripts/analysis/stranka/peel_page_layer.py"
scripts = ["scripts/analysis/stranka/peel_page_layer.py"]
commit = "992168c9"
verdict = "partly / with reservations"
result = "partly. Peeling off the runs of `e` brings the linkage back (hands 2, 3), but it is not a linkage of the plaintext. After L2 `jump` z 1.4 / 3.8 / 5.0 (up to L5 2.5 / 5.7 / 8.5), the check passed from L2. The strongest pairs are the seam (`-dy` → `qok-`, I145) and words split by a space before `ain` (`or` → `ain`, `s` → `ain`, `r` → `ain`). Core → core (L6, L7) \"no\" in all hands at power 1.00: what is linked sits in the frames and in the seam, not in the core. The length of the run of `e` and the count of `i` behave toward the neighbour as extra noise (fits \"the layer carries the setting, not the content\"). Hand 1 \"no\". · I226: Peeling off the runs of `e` brings back the linkage between words, but it is the seam and words split before `ain`, not a linkage of the plaintext; core → core is not linked in any hand. (`jump` after L2 z 1.4 / 3.8 / 5.0 (L5 2.5 / 5.7 / 8.5); L6, L7 core \"no\" at power 1.00; strongest pairs `eseedy → qokedy`, `or → ain`, `s → ain`, `edy → qokey`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Peeling the page layer and word linkage (I226); docs/fakta/fakta.toml I226"
facts = ["I226"]
files = ["peel_page_layer_run.txt"]
data_in_git = true
filled = "auto"
```

Peeling the page layer and word linkage (I226)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [peel_page_layer_run.txt](peel_page_layer_run.txt).
