# 2026-10-23 canon_recount

```toml
name = "canon_recount"
date = 2026-10-23
datum_zdroj = "git: commit 833f9570, which added the oldest file"
family = ""
what = "Recount of DIVNE, SCRIBES and SIFRA in the wheel alphabet (I169 to I171)"
question = "which of the numbers measured on 5 and 6 Oct 2026 in EVA, with the free variants merged (t > k, f > p, sh > ch, cth > ckh, runs of i > i), change when the text is read in the canon (remotefox/remotefox_abeceda.md), and does any conclusion change with them."
measure = "the functions of the scripts that gave the numbers, imported, not rewritten: forward.fingerprint (bits per glyph, positional rigidity, hapax, boundary information; A2, A3, A6, C2), facts (word entropy, Zipf, ending agreement, couplings, last glyph against word, word-bigram gain, bursts; C1, C5, G1, E1, D5, F1, H3), machines_grille.seam_bits (D1, A19), the hand measures of hands.py (seam_rule.guess and start, ending_typology.features; H11), the depth of the seam of seam_languages (C16), the order above the seam of order_beyond_seam and the runs of repeats.covered (F18, the gain above the seam), the places of drawing_restart (A35: words beginning with d, y, s first in a line, behind a drawing…"
null = "each measure's own (the shuffles of the original functions); EVA through the same code beside it."
control = "the EVA column reproduces the stored numbers (data/metrics/tables/written.tsv, FAKTA rows); a measure whose EVA column does not, is reported as such."
script = "scripts/archive/analysis/canon_recount.py"
scripts = ["scripts/archive/analysis/canon_recount.py"]
commit = "833f9570"
verdict = "the conclusions hold except three / holds / with reservations"
result = "the conclusions hold except three. The functions of the original scripts run on EVA with merged free forms (they reproduce the stored numbers) and on the canon in four fixed readings of benches and benches with `s`/`r`/`d`. Hand 2 without merging `k`/`t`, `ee`/bench and `aiin`/`ain` does not have repeated rows of words in the range of real texts (4 to 5 per thousand, in EVA 29; I169); herbal A and B do not differ in word length (4.17 / 4.24, in EVA 3.76 / 4.21) and the words are not almost equally long (I170); \"hands 2 and 3 have few endings\" held only in EVA (I171). · I169: Repeated rows of words and the order above the seam in the wheel alphabet (changes F18): hand 2 does not get into the range of real texts even after the gaps are evened out; the order above the seam is smaller still (hands 1 / 2 / 3, gaps evened out, first 10,000 words, quadruples per 1000: 0–0.8 / 4.3–5.1 / 0 (null with the seam preserved 0.1–0.5 / 2.2–2.5 / 0–0.2); in EVA with merged free forms 1.3 / 29.3 / 0.8; texts 5 % 13.8, minimum 1.0. Quintuples and sextuples of hand 2 1.2 (EVA 3.7 and 1.2). Gain above the seam (without the first and last word of a line) 0.012–0.014 / 0.020–0.024 / 0.009–0.011 bit (EVA 0.021 / 0.042 / 0.023; texts at least 0.031)) · I170: Word length in the wheel alphabet (changes A6 and A48): the words are not almost equally long and herbal A and B do not differ in length; the seam differs further (B 4.52 ± 2.02 units (variance / mean 0.45; EVA 4.50 ± 1.58, 0.35; spellings of natural words 0.5–0.6), A 4.33 ± 1.91; herbal A / B (cleaned text, first 3,358 words) length 4.17 / 4.24 (EVA 3.76 / 4.21), seam 0.110–0.135 / 0.184–0.208 bit (EVA 0.148 / 0.217)) · I171: Mea…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Recount of DIVNE, SCRIBES and SIFRA in the wheel alphabet (I169 to I171); docs/fakta/fakta.toml I169; docs/fakta/fakta.toml I170; docs/fakta/fakta.toml I171"
facts = ["I169", "I170", "I171"]
files = ["canon_recount_run.txt"]
data_in_git = true
filled = "auto"
```

Recount of DIVNE, SCRIBES and SIFRA in the wheel alphabet (I169 to I171)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [canon_recount_run.txt](canon_recount_run.txt).
