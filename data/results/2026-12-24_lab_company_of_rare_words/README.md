# Company of rare words (task 10): the first measure that depends on the input; Currier B stands at zero on it

```toml
datum = "2026-12-24"
jmeno = "lab_company_of_rare_words"
rodina = "astrolab_lab"
co = "A count of pairs of rare words that meet again in paragraphs on different bifolios, calibrated on Latin through a code book (content let through) and on M66 (mechanism without input), then measured on Currier B as whole words, bodies, cores with the kind of bench, and cores alone."
otazka = "Is there a count that a mechanism without input cannot give and that a text with content gives through every machine that keeps the identity of a word at least in part?"
mira = "Sum of s(s-1)/2 over pairs of paragraphs on different bifolios (and in different quires), s = number of shared rare words (outside the 30 most frequent, in two paragraphs at least), bodies of paragraphs without the first line; z against the null."
nula = "The same graph rewired inside every page, every word keeping its number of paragraphs on the page and every paragraph its number of rare words; 60 rewirings."
kontrola = "Passed: Latin through the code book z +11.1 / +10.3 (three code words per word +8.1 / +8.0), M66 without input at zero on the body (0.0 / +0.1) and the core (+1.0 / +1.1), but +3.0 on core with kind of bench and +1.5 / +1.3 on whole words; planted topics of strength 0.30 seen everywhere, of 0.10 not in the core (+0.9)."
skript = "data/results/2026-12-24_lab_company_of_rare_words/machine.py"
verdikt = "no"
vysledek = "Currier B has no company of rare cores: z +0.3 / +0.1 (ZL / IT, 520 and 530 rare cores) with cores of merged benches, against +2.1 / +2.3 on whole words and +3.3 / +2.5 on bodies."
fakta = ["I683"]
skripty = ["data/results/2026-12-24_lab_company_of_rare_words/machine.py"]
soubory = ["data/results/2026-12-24_lab_company_of_rare_words/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_company_of_rare_words), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** the closures M59/M66 showed that no known fingerprint forces an open text. Is there a count that a mechanism without input cannot give and that a text with content gives through every machine that keeps the identity of a word at least in part? In a text with content the same rare words keep together: what stands together in one paragraph stands together in other paragraphs on the same matter, far away in the book.
- **Machines:** `code book`: every word of the open text has one code word (or three, taken at random), the reader looks them up in the code book (`assert` on the whole text); it lets content through. `M66` (neon_astrolab): a mechanism without input, 21 fingerprints.
- **Measure (without word order):** rare words (outside the 30 most frequent, in at least two paragraphs) × paragraphs, **only the bodies of paragraphs without the first line**. For every pair of paragraphs on different bifolios the number of shared rare words `s`; counted is the sum `s(s−1)/2`, that is, the pairs of rare words that meet again.
- **Null:** the same graph rewired **inside every page**; a word keeps its number of paragraphs on the page, a paragraph its number of rare words. Everything that the page, bifolio, section and hand set stays; the sum of `s` cannot change, only its clumping. 60 rewirings.

## Calibration and manuscript (z against rewiring; different bifolios / different quires)

| text | whole word | body `[COL]` | core + kind of bench | core (benches merged) |
|---|---|---|---|---|
| Latin (herbal, Trotula, baths) in the geometry of B, code book 1 : 1 | **`+11.1 / +10.3`** | – | – | – |
| the same Latin, three code words per word | **`+8.1 / +8.0`** | – | – | – |
| `M66`, without input | `+1.5 / +1.3` | `0.0 / +0.1` | `+3.0` (!) | `+1.0 / +1.1` |
| B with planted topics, strength 0.30 | `+9.6` | `+6.9` | `+10.0` | `+7.9` |
| B with planted topics, strength 0.10 | `+2.2` | `+2.8` | `+3.3` | `+0.9` |
| **Currier B, ZL** | `+2.1 / +1.7` | `+3.3 / +2.4` | `+3.5 / +2.6` | **`+0.3 / −0.3`** |
| **Currier B, IT** | `+2.3 / +2.2` | `+2.5 / +2.1` | `+1.9 / +1.3` | **`+0.1 / −0.6`** |
| B, endings dealt inside the paragraph (words broken) | – | ZL `+1.7 / +1.8`, IT `+2.4 / +2.0` | – | – |

## Verdict

1. **The measure works both ways:** content through a code book is seen (`z +11`, even with three homophones `+8`), a mechanism without input is at zero. Two traps on the way: the first lines of paragraphs have a vocabulary of their own and make a "company" by themselves (hence bodies only), and the kind of bench (`ch`/`sh`) makes it even in `M66` (`+3.0`), so only the view of the core with merged benches is clean.
2. **Currier B: no company of rare cores** (`z +0.3 / +0.1`, 520 and 530 rare cores). The small excess at the level of the body (`+3.3 / +2.5`) survives the breaking of words (`+1.7 / +2.4`): it is made by what the paragraph prefers (endings, benches), not by words that would keep together.

## Forced condition for what follows

If there is content under the text, it **is not kept in the identity of the core of a word, not even in part**: the same rare cores do not meet in paragraphs far from each other more often than a draw gives. This holds regardless of word order and of any mechanics along the line. The paragraph has its own setting of endings and benches that `M66` does not have (another fingerprint for the closure, not for content).

## Limits

Sensitivity: topics planted on 30 % of rare words are seen everywhere, on 10 % no longer in the view of the core (`+0.9`), so a weak or sparse topic is not excluded. Latin is poured into the geometry of B continuously, so its paragraphs are not real sections. Only 60 rewirings; one text of `M66`. A cipher that does not keep the identity of a word at all (state, rearrangement across words) is not seen by this measure.
