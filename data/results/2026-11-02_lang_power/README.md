# 2026-11-02 lang_power

```toml
name = "lang_power"
date = 2026-11-02
what = "Power curve of the language measure of the blind reading of f58r on plaintext alone: how many letters at what share of correctly returned letters q suffice for the true language to be first of 75 in 17 row classes and above the noise floor"
question = "At how many letters N and what q is the true language first and above the floor of the search (K = 34 candidates like the cracker, K = 10⁴ like the full wave), with the models of the cracker f58r_blind? Do his pages suffice, f58r, or only the book?"
measure = "On windows of text left out of the model (N letters, words with probability 1 − q replaced by uniform letters): gain of the true language over the shared model (search.letters_ratio), lift = gain of the window minus gain of its null (search.lift), z = lift per language normalised by the median and MAD of the lift on pairs of nulls (like z per language in f58r_blind_floor); rank of the true one of 75; noise floor = 95% quantile of the maximum over K candidates of the best value over languages on the nulls (Gumbel moments, 300 pairs of nulls per cell). Bigram (the measure of the cracker) and trigram of 17 classes from the same loop."
null = "Letters of the window dealt among the words, word lengths held (analogue of paragraph.null_page; the chain runs across word boundaries, so it is a permutation of the letters of the window)."
control = "The held-out text itself (q = 1). Broken would be: the true language leads also on a dealt text; the held-out text is in the model; small corpora win the floor because they are looser. All three listed below."
script = "scripts/analysis/lang_power.py"
commit = "21e29986"
verdict = "holds"
result = "The measure the cracker ranks by (bare lift, search.lift) does not find the true language at any N or q: Latin is not first even on 20,000 clean letters, sharp models win (Zulu, Tibetan, Swahili). Per-language z finds it: Latin at q 1.0 / 0.8 / 0.6 / 0.4 from 500 / 2,000 / 5,000 / 20,000 letters with the bigram and from 200 / 1,000 / 1,000 / 2,000 with the trigram (K = 34 and 10⁴). At q around 0.4 to 0.6 (the true setting of the plants returned 0.38 and 0.59) neither f58r (~450 to 530 letters) nor his pages (~1,350 to 1,620) suffice with the bigram; with the trigram his pages are on the edge, with the bigram only the book (~42,000 to 50,000)."
facts = []
files = ["lang_power_run.txt", "lang_power_cells.tsv"]
data_in_git = true
filled = "by hand (agent lang_power, 2 Nov 2026)"
```

**What was done.** The models of the cracker `f58r_blind` (75 languages, `languages.py`, package `scripts/f58r_blind_languages.json`) built again by the same loop; the bigram agrees with the package to 5·10⁻⁷ (rounding), the trigram is computed in the same loop. Text left out of the model: Latin Bacon (`latin17.PLANT_TEXT`), the ENHG text of the second plant, elsewhere whole texts behind the cut of 300,000 letters, then the rest of the cut text; up to 40,000 letters. 16 languages have the corpus entirely in the model (cornish, cuman, friulian, gaelic, gothic, ligurianapoc, lombardapoc, malay, manchu, mnd, mongolian, oldenglish, piedmontese, sardinian, sicilian, turkish): these are retrained without the last letters only when they are the true language; the other 74 and the shared model remain the models of the cracker. Windows: ≤ 20 disjoint per N (for N 20,000 two, for 10,000 four), N axis 200 to 20,000, q 1.0 / 0.8 / 0.6 / 0.4. The cracker does not have a distribution of slip letters (a slip does not return the letter, `core.decode` hides it behind the word lengths), hence it is replaced **uniformly**.

## How many letters (≥ 90 % of windows first and above the floor)

Latin / median over languages; K = 34 and K = 10⁴ give almost the same for z (floor z ≈ 4.7 and 7.0).

| criterion | model | q 1.0 | q 0.8 | q 0.6 | q 0.4 |
|---|---|---|---|---|---|
| z per language (verdict of the cracker) | bigram (cracker) | 500 / 1,000 | 2,000 / 2,000 | 5,000 / 5,000 | 20,000 / 5,000 |
| z per language | trigram | 200 / 500 | 1,000 / 500 | 1,000 / 1,000 | 2,000 / 2,000 |
| bare lift (`search.lift`) | bigram (cracker) | never / never | never / never | never / never | never / never |
| bare lift | trigram | 500 / 500 | 1,000 / 500 | 1,000 / 1,000 | 5,000 / 2,000 |
| gain over the shared model | bigram | 1,000 / 500 | 10,000 / 5,000 | never / never | never / never |
| gain | trigram | 500 / 200 | 1,000 / 500 | never / 5,000 | never / never |

(K = 10⁴; "never" = not up to 20,000. How many languages of the target reach it up to 20,000: bigram 53 to 61 of 74, trigram 64 to 69.)

- **The bare lift of the bigram does not determine the language at all**: the true language is first in 29 to 43 % of windows at every N, Latin in 0 to 5 %; first tends to be Zulu, Tibetan, Swahili, Chinese. The lift rewards a model that loses the most on a dealt text, that is a sharp model, not the true language. So the cracker ranks programs in `search.lift`; the verdict `f58r_blind_floor` fixes it with z per language.
- **Gain** falls with uniform letters: from q 0.6 it comes out negative for almost every language (the shared model is the loosest towards foreign letters), Latin at q 0.6 is first in 0 % of windows.
- **The language closest to the mixture** (KL rate from the shared bigram): lombardapoc 0.169, lombard 0.170, friulian 0.177, occitan 0.179, italianmed 0.182 bits per letter; Latin 0.216 (9th of 75). That cluster cannot be told apart among themselves in 17 classes: lombard bigram z never, trigram z 5,000 at q 1 and then it jumps; occitan trigram z 1,000 / 500 / 2,000 / 20,000; italianmed 10,000 to never. Lombardapoc loses to lombard, venetian, northitalian. A family is distinguished, not a dialect.

## Latin in detail (z per language, K = 10⁴; share of windows first and above the floor)

| N | bigram q 1.0 | 0.8 | 0.6 | 0.4 | trigram q 1.0 | 0.8 | 0.6 | 0.4 |
|---|---|---|---|---|---|---|---|---|
| 200 | 0.05 | 0.00 | 0.00 | 0.00 | 0.90 | 0.15 | 0.05 | 0.00 |
| 500 | 1.00 | 0.15 | 0.00 | 0.00 | 1.00 | 0.80 | 0.40 | 0.00 |
| 1,000 | 0.60 | 0.55 | 0.00 | 0.00 | 1.00 | 1.00 | 0.90 | 0.20 |
| 2,000 | 1.00 | 1.00 | 0.45 | 0.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| 5,000 | 1.00 | 1.00 | 1.00 | 0.62 | 1.00 | 1.00 | 1.00 | 1.00 |
| 10,000 | 1.00 | 1.00 | 1.00 | 0.25 | 1.00 | 1.00 | 1.00 | 1.00 |
| 20,000 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

Bigram z at N 1,000 and q 1: in 8 of 20 windows the first is italian (a related language, both above the floor).

**The window of plant I257.** 193 letters of the Latin plant (Bacon from letter 2,000) give Latin +3.0 bits, rank 1; 100 windows of 193 letters further on from the same text: median +31.9, 10th to 90th percentile +14.2 to +49.8, rank 1 in 99 %. +3.0 is a lower tail, not a typical value. The floor of the gain for K = 10⁴ at N 200 is, however, +62 bits, so even a typical window of a paragraph lies below it.

## How much text we have (paragraph text)

Letters estimated at 1.19 to 1.43 per word (two plants of f58r.1: 161 and 193 letters on 135 words).

| what | paragraphs | words | letters estimated |
|---|---|---|---|
| f49v (his reading) | 3 (49, 20, 63) | 132 | 157 to 189 |
| f66r (his reading) | 5 (56, 56, 36, 28, 111) | 287 | 342 to 410 |
| f58r (his reading) | 3 (135, 94, 144) | 373 | 445 to 533 |
| f85r1 (his reading) | 9 (61, 35, 64, 25, 28, 26, 22, 34, 48) | 343 | 409 to 490 |
| his pages read, together | 20 | 1,135 | 1,354 to 1,623 |
| f85r2 (ZL; not in `READ_BY_REMOTEFOX`, only a template) | 4 (19, 27, 26, 36) | 108 | 129 to 154 |
| the whole book (his reading where there is one, elsewhere ZL through the canon) | 750 on 207 pages, median 39 words | 35,048 | 41,798 to 50,106 |
| the whole book (ZL through the canon) | 750 | 35,075 | 41,830 to 50,144 |

## Check

- **The held-out is not in the model:** the loop builds all 75 models of the package again (difference 5·10⁻⁷), the held-out are letters that loop does not read. Gain per letter of the true language on 5,000 trained minus 5,000 left-out letters: median −0.003 bits (73 languages, range −0.30 to +0.31); Latin +0.209 against +0.178.
- **The true language on a dealt text:** leads by gain in 13 to 18 % of windows (bigram) and 3 to 6 % (trigram); that is the composition of the letters. The bare gain therefore has it in it, lift and z subtract it.
- **Small corpora on the floor:** the floor of the trigram gain is won by piedmontese 0.455 and cuman 0.426 (models of 20,000 letters; Spearman of the share of wins against the letters of the model −0.27), the floor of the bigram gain by oldenglish 0.351 (−0.10). The floor of the lift is won, on the contrary, by large sharp models (+0.35 / +0.39). The floor of z is flat (romansh 0.027 at most against a uniform 0.013; Spearman +0.02 / 0.00): z as the only criterion passes all three.

**Limits:** A window = continuous plaintext, not a reading of the VM: a real cracker returns fewer letters than plaintext (plant 145 of 193) and slips break the chain. The replacement is uniform; real wrong letters are the best path under the shared model (I257: Latin −45 bits at 0.378 returned), so the gain on a real reading will rather be worse. The floor is from pairs of nulls of the same window, not from readings of wrong programs; z is normalised over pairs of nulls, not over a family of programs. The true candidate is compared with the floor alone, not as a maximum over 34 candidates. Large N have few windows (20,000: 2, 10,000: 4), shares jump there by 0.25 to 0.5. For the 16 retrained languages the model of the true language is smaller than the cracker's (cuman and piedmontese have a held-out of 1,252 and 0 letters, missing at large N). In the printout, at the wins of the floor, for retrained languages stand the letters of the retrained model, but the floor is computed with the models of the package. Letters per word are an estimate from two plants of one paragraph.

**Files:** `lang_power_run.txt` (printout: held-out per language, checks, tables per criterion, how much text), `lang_power_cells.tsv` (language × N × q: median, rank, share of first, floors K 34 and 10⁴, share found, for bigram and trigram × gain, lift, z). Script `scripts/analysis/lang_power.py`, test `tests/test_lang_power.py`. Run 6 min 38 s on one core (aarch64), peak 307 MB.
