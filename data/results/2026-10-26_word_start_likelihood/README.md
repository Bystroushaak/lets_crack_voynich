# 2026-10-26 word_start_likelihood

```toml
name = "word_start_likelihood"
date = 2026-10-26
datum_zdroj = "git: commit fcaf80f7, which added the oldest file"
family = ""
what = "Word starts from ring 1 and beaks as teleports (I233)"
question = "RemoteFox (26 Oct 2026): the start of every word comes from ring 1 (`ok` begins 5 of ring 1's items of 3 or more glyphs, 1 of ring 3's, none of ring 4's). word_start_ring took whether a ring offers a start at all and so could not see density; this takes density: a pointer lands on an item of the ring uniformly, and the word's start is what the item begins with."
measure = "for every word of a hand (canon readings with every alternative; words under 2 units out; q as a sign = dropped, or as a piece = kept): start = its first two units. P(start | source) = (the number of the source's items whose first two units read as one of the word's readings + ALPHA) / (the number of items + ALPHA x the number of distinct starts in the hand). bits(source) = mean log2 P over the words. value = mean over words of log2 P(ring 1) - max(log2 P(ring 3), log2 P(ring 4)): bits per word for ring 1 over the better of the other rings. Beside (the controller's addition): the stretches of ring 1 between the beaks as sole sources, U3 (from the beak at 195.5 degrees) and U2 (from 332.4):…"
null = "the items dealt between rings 1, 3, 4 at random, the counts held (DRAWS deals; the stretches stay what they are): z of value; beside, every item's \"start\" taken from inside it at a random offset."
control = "plant: hand 2 with PLANT_SHARE of its words given the start of a random item of ring 1 (q kept as it was); its value above the dealt rings with z >= 3. Prediction (written before the run) the plant as the control says. value near 0 in every hand (|z| < 2): ring 1 offers `ok` five times, but ring 3 offers `daiin`, `ke`, `che` and ring 4 `ot`, `dar`, `she` with five items, so per item ring 4 is as dense in the book's starts as ring 1; the inside-items null will sit at the same place. The stretches: U3 under ring 1 (it has `ok` twice but loses `ot`, `so`, `sa`, `d` starts), U2 near ring 1."
script = "scripts/analysis/kolo/word_start_likelihood.py"
scripts = ["scripts/analysis/kolo/word_start_likelihood.py"]
commit = "fcaf80f7"
verdict = "weak"
result = "weak, rather against. (1) ring 1 against 3+4 −0.06 / −0.05 / −0.10 (z −1.8 / −1.3 / −2.0, `q` as a mark). (2) ring 3 is as good as 1: hand 1 −7.67 against −7.74 bits per word, hand 2 −7.41 / −7.28, hand 3 −7.46 / −7.43. (3) windows after the beaks z −0.24 to +1.51 against random windows. The check failed: plant (30 % of words with the start of an item of ring 1) z 1.21 and 1.37, threshold 3."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Word starts from ring 1 and beaks as teleports (I233)"
facts = []
files = ["word_start_likelihood_run.txt"]
data_in_git = true
filled = "auto"
```

Word starts from ring 1 and beaks as teleports (I233)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_start_likelihood_run.txt](word_start_likelihood_run.txt).
