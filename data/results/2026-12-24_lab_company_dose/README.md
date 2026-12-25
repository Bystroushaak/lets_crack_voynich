# Company of rare words, dose (task 10): a word-for-word code book does not work even with homophones the manuscript has no room for

```toml
datum = "2026-12-24"
jmeno = "lab_company_dose"
rodina = "astrolab_lab"
co = "A code book written word for word over a plaintext with content, with 1 to 10 code words per word, poured into the paragraphs of Currier B, measured on whole words by the company of rare words."
otazka = "How many code words per word may a word-for-word code book have before the content is lost, and does Currier B fit under that ceiling?"
mira = "Pairs of rare whole words (outside the 30 most frequent, in two paragraphs at least) that meet again in paragraphs on different bifolios, in the bodies of paragraphs without the first line; ratio to the graph rewired inside pages."
nula = "The same graph rewired inside every page, 50 rewirings (120 for the manuscript)."
kontrola = "Latin and Italian through the code book stand far above the null (ratio 1.12 to 1.29, z +4.7 to +11.6); three texts of M66 without input stand near the null (1.015 to 1.021, z +1.4 to +1.9), so the null is not fully tight."
skript = "data/results/2026-12-24_lab_company_dose/machine.py"
verdikt = "no"
vysledek = "Currier B has 3 476 different words and ratio 1.031 (ZL, z +2.1) / 1.034 (IT, z +2.3), the same as M66 without input (1.015 to 1.021); Latin with 1 code word per word gives 1.287 (z +11.1), Italian 1.159 (z +9.0)."
fakta = ["I683"]
skripty = ["data/results/2026-12-24_lab_company_dose/machine.py"]
soubory = ["data/results/2026-12-24_lab_company_dose/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_company_dose), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Why:** `company_of_rare_words` gave zero for the cores of words. But the cores are only a handful of building classes (15 cores cover 70 % of the bodies of paragraphs, 1 223 of 1 776 kinds occur once and are mostly glued words), not a vocabulary. A vocabulary, if there is one, can only be in **whole words**; hence whole words and a dose of homophones here.
- **Machine `code book`:** every word of the plaintext has `k` code words, one is taken at random; the reader looks it up in the code book (`assert` on the whole text). The more code words, the more different words in the text, and that gives a ceiling: a code book cannot have more code words per word than the manuscript has different words for every different word of a plaintext of the same length.
- **Measure and null:** as in `company_of_rare_words` (bodies of paragraphs without the first line; rare whole words in at least two paragraphs; pairs of rare words that meet again in paragraphs on different bifolios; rewiring inside the page).

## Result (18 237 words in the bodies of paragraphs; 50 rewirings, 120 for the manuscript)

| text | different words | meet again / after rewiring | ratio | z |
|---|---|---|---|---|
| Latin, 1 code word per word | 4 358 | 36 715 / 28 522 | **1.287** | `+11.1` |
| Latin, 2 | 5 731 | 30 853 / 24 997 | 1.234 | `+11.6` |
| Latin, 3 | 6 601 | 25 424 / 21 550 | 1.180 | `+8.7` |
| Latin, 5 | 7 808 | 21 272 / 17 927 | 1.187 | `+8.8` |
| Latin, 10 | 9 392 | 12 779 / 11 410 | 1.120 | `+4.7` |
| Italian, 1 | 3 480 | 65 052 / 56 147 | **1.159** | `+9.0` |
| Italian, 3 | 5 213 | 59 067 / 52 997 | 1.115 | `+7.2` |
| `M66` without input, three runs | 2 343 to 2 366 | – | 1.015 to 1.021 | `+1.4` to `+1.9` |
| **Currier B, ZL** | **3 476** | 126 866 / 123 078 | **1.031** | `+2.1` (2/120) |
| **Currier B, IT** | 3 515 (17 891 words) | 106 402 / 102 948 | **1.034** | `+2.3` (2/120) |

## Verdict

1. **FELL: a word-for-word code book (nomenclator) over a text with content.** The manuscript has 3 476 different words in the bodies of paragraphs, that is as many as an Italian text of the same length (3 480) and fewer than a Latin one (4 358): there is no room for homophones, the ceiling is about one code word per word. At that, content gives a ratio of `1.16` to `1.29` (`z +9` to `+11`), the manuscript `1.03`. Even ten code words per word, which would not fit into the manuscript, would give `1.12`.
2. **The manuscript does not differ from a mechanism without input:** `1.031 / 1.034` against `1.015` to `1.021` for three runs of `M66`.

## Forced condition for what follows

The whole word of Currier B is not a unit that would carry a word of the plaintext: the same rare words do not meet in paragraphs on different bifolios more than in a mechanism without input, and this holds regardless of word order. Content, if there is any, sits in units smaller than a word or in a state across words; those need another measure (order already plays a role).

## Limits

Latin and Italian are poured in continuously, the paragraphs are not real sections (real sections would give rather more). `M66` has a weak steady excess (`+1.4` to `+1.9`), so the null is not entirely tight. The ceiling of homophones holds for the average; a few very frequent words may have more homophones.
