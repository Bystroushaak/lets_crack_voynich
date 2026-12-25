# Labels in the text (task 10): the text of a page does not name its labels more than the settings of the page give

```toml
datum = "2026-12-24"
jmeno = "lab_labels_in_text"
rodina = "astrolab_lab"
co = "Count of the word of a label standing in the prose of its own page, per 1000 prose words and label, against two nulls and a control with planted naming, over the whole manuscript and languages A and B."
otazka = "Does the word of a label stand in the prose of its own page more often than a word that only looks alike, as it would if the label named something the text beside it speaks of?"
mira = "Occurrences of the label word in the prose of its page per 1000 prose words and label (no word order; opening q taken off, labels of 3 signs and more, pages with at least 3 labels and 50 prose words)."
nula = "Null page: the same label in the prose of another labelled page of the same language; null features: labels of the same language with the same features (first sign, gallows, bench, run of e, ending) change places among themselves (400 deals each)."
kontrola = "Manuscript with planted naming (one prose word of the page replaced by the label with strength s): strength 0.5 seen with certainty (z +6, 0/400), 0.2 on the edge (3/400 and 8/400), 0.1 not seen; passed down to about a fifth of the labels."
skript = "data/results/2026-12-24_lab_labels_in_text/machine.py"
verdikt = "no"
vysledek = "Own page 2.048 against other page 1.631 +- 0.202 (z +2.1) in ZL, but against same features 1.895 against 1.963 +- 0.199 (z -0.3; IT -0.4): the surplus is the settings of the page, not naming."
fakta = []
skripty = ["data/results/2026-12-24_lab_labels_in_text/machine.py"]
soubory = ["data/results/2026-12-24_lab_labels_in_text/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_labels_in_text), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** in a book with content a label by a drawing names something the text beside it speaks of. The word of a label would then stand in the prose of its own page more often than a word that only looks alike. The main repo has `P18` (the text does not speak of labels more than the fashion of the page gives), lab M60 a weak agreement of a label with its page. Here the same with a control that says how strong a naming the test would see.
- **Measure (no word order):** how many times the label word stands in the prose of its page, per 1000 prose words and label. Opening `q` taken off, labels of three signs and more, pages with at least 3 labels and 50 prose words (the whole manuscript, languages A and B separately).
- **Null `page`:** the same label in the prose of another page with labels of the same language. It holds the frequency of the word, knows nothing of the settings of the page.
- **Null `features`:** labels of the same language with the same features (first sign, gallows, bench, run of `e`, ending) change places among themselves. The page keeps the number of labels of every kind, the word its frequency; only which word stands by which page is dealt. Labels with nobody to change with are left out.
- **Control:** the manuscript with planted naming: with strength `s` one prose word of the page is replaced by a label.

## Result (400 deals; occurrences per 1000 prose words and label)
| text | labels | own page | other page | z | with a match | own | same features | z | reach |
|---|---|---|---|---|---|---|---|---|---|
| **manuscript, ZL** | 429 | `2.048` | `1.631 ± 0.202` | `+2.1` | 207 | `1.895` | `1.963 ± 0.199` | **`−0.3`** | 257/400 |
| **manuscript, IT** | 428 | `2.182` | `1.736 ± 0.208` | `+2.2` | 212 | `2.104` | `2.192 ± 0.229` | **`−0.4`** | 257/400 |
| language A, ZL / IT | 236 / 239 | `1.106 / 1.314` | `1.051 / 1.118` | `+0.2 / +0.8` | 137 / 142 | `0.698 / 1.146` | `1.062 / 1.438` | `−1.9 / −1.2` | 388, 343 |
| language B, ZL / IT | 136 / 136 | `4.133 / 4.249` | `3.285 / 3.454` | `+2.1 / +1.7` | 70 / 70 | `4.238 / 4.048` | `3.715 / 3.737` | `+1.2 / +0.7` | 44, 111 |
| planted `0.5`, ZL / IT | 429 / 428 | `4.887 / 4.933` | `1.616 / 1.721` | `+16.4 / +15.7` | 207 / 212 | `4.643 / 4.820` | `3.094 / 3.258` | `+6.1 / +5.9` | 0, 0 |
| planted `0.2`, ZL / IT | 429 / 428 | `2.985 / 3.173` | `1.623 / 1.733` | `+6.8 / +6.9` | 207 / 212 | `2.928 / 2.984` | `2.396 / 2.511` | `+2.5 / +2.0` | 3, 8 |
| planted `0.1`, ZL / IT | 429 / 428 | `2.644 / 2.776` | `1.629 / 1.739` | `+5.0 / +5.0` | 207 / 212 | `2.561 / 2.656` | `2.224 / 2.448` | `+1.6 / +0.9` | 22, 84 |

## Verdict
1. **The surplus in the own page is the settings of the page, not naming.** Against another page a label stands in its own prose a quarter more often (`z +2.1 / +2.2`). Once labels with the same features change places, the surplus vanishes (`z −0.3 / −0.4`). Language B alone `+1.2 / +0.7` on 70 labels, language A rather below zero.
2. **Sensitivity:** naming of every second label the test sees with certainty (`z +6`, 0/400), of every fifth on the edge (`3/400` and `8/400`), of every tenth not. The statement therefore is: **the text does not name by the same word more than roughly a fifth of its labels**; weaker naming I do not exclude with this.
3. The null `page` alone is not enough: planted naming `0.1` lights up `z +5` against it, but so does the shared settings of the page. Without the null `features` a false finding would come out.

## Forced condition onward
Agrees with `P18`. A label and the prose of the same page share the settings (features of the word), not the words. For the third way of task 10: after `company_dose` and `words_as_units` a third place where the identity of the whole word carries nothing that the settings of a page or paragraph would not give.

## Limits
Only half of the labels have a match (207 of 429); exchange of places within the same page changes nothing, so the test measures only exchange between pages. The features are coarse (5 axes). Opening `q` is taken off, other alterations of the form (another ending of the same core) the test does not see.
