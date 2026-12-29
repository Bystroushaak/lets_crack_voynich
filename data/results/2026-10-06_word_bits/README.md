# 2026-10-06 word_bits

```toml
name = "word_bits"
date = 2026-10-06
datum_zdroj = "git: commit 4b290a30, which added the oldest file"
family = ""
what = "Bucket corpus: how much of the decrease of the core after the cut is made by the cut?"
question = "How many bits does one unit of the text carry, form by form, and how much of the small core is made by the cut? (RemoteFox, 6 Oct 2026)"
measure = "The entropy of the unit in bits and its chain by scripts/word_parts.parts: the beginning; the core when the beginning is known; the ending when the beginning and the core are known. The three add up to the entropy of the unit. For every part 2^H (the number of equally common choices with the same uncertainty) and the number of different values; the three commonest cores; the share of units without a core (\"-\" of word_parts.parts; a beginning that stands alone counts as a core there)."
null = "None: this is a description, not a test. It says nothing about whether a unit is a bucket; the bucket form is built on that model, so the question is circular there (docs/pozorovani/bucket_korpus.md)."
control = "(1) The five rows of the quick count for B must come out (REFERENCE, to TOLERANCE). (2) The size of the sample: the entropy counted from frequencies is too low, more so with more different values. It is counted again with the correction of Miller and Madow (+ (K - 1) / (2 N ln 2); for a part of the chain the difference of two corrected entropies) and with every text cut down to the same number of units, the smallest in its table. The script says whether a difference between forms changes."
script = "scripts/archive/analysis/word_bits.py"
scripts = ["scripts/archive/analysis/word_bits.py"]
commit = "4b290a30"
verdict = "six tenths"
result = "six tenths. After the cut into separate words the core has 13 equally frequent choices instead of 25, in the bucket corpus 19. By hands 37 / 59 / 55 % of the drop of the core disappears. · A49: Bucket corpus (sixth form: a word from two buckets split, pieces without a core glued to the next word): the unit carries 8.57 bits and the core behaves as 19 equally frequent choices; of the drop of the core after the cut (25 → 13 choices) six tenths is made by pieces without a core (B, first 20,000 units, unit / start / core / ending in bits, choices of the core, units without a core: written 8.91 / 2.05 / 4.64 / 2.22, 25, 16.3 %; cleaned 8.72 / 2.01 / 4.48 / 2.23, 22, 16.8 %; careful 7.50 / 1.92 / 3.41 / 2.16, 11, 31.2 %; free 7.38 / 2.00 / 3.15 / 2.24, 9, 29.8 %; into separate words 7.94 / 1.97 / 3.68 / 2.29, 13, 23.0 %; bucket 8.57 / 2.06 / 4.26 / 2.25, 19, 14.8 %. Hands 1 / 2 / 3, choices of the core: written 35 / 17 / 34, into separate words 17 / 10 / 17, bucket 22 / 14 / 25. Text of paragraphs: 34,730 units (written 34,390, into separate words 38,717); 12 pieces (`d o l qo r s ol sol sal al y sor`). Dense text (lines without a drawing): 27 / 13 / 20 choices. Syllables of 40 texts 7.38 to 8.69 bits, words 7.83 to 10.51)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bucket corpus: how much of the decrease of the core after the cut is made by the cut?; docs/fakta/fakta.toml A49"
facts = ["A49"]
files = ["word_bits_run.txt"]
data_in_git = true
filled = "auto"
```

Bucket corpus: how much of the decrease of the core after the cut is made by the cut?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [word_bits_run.txt](word_bits_run.txt).
