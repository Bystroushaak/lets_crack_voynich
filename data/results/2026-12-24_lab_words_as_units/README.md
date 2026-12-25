# Words as units (task 10): a paragraph has favourite pieces, not favourite words

```toml
datum = "2026-12-24"
jmeno = "lab_words_as_units"
rodina = "astrolab_lab"
co = "A test whether whole words are units of a paragraph: pairs of occurrences of the same whole word in one paragraph on different lines, against a null that keeps the pieces (prefix, core, ending) of the paragraph and a null that keeps the page."
otazka = "Does a paragraph with its own words (a topic, or words copied from lines above) repeat whole words more often than a paragraph that only sets which prefixes, cores and endings it likes?"
mira = "Pairs of occurrences of the same whole word in one paragraph on different lines (first lines of paragraphs left out), for rare words (outside the 30 most frequent) and for all, lines 1+ and 2+ apart, as a ratio to the null."
nula = "Null page: words of a page dealt over its places; null pieces: inside the paragraph prefixes are dealt and endings are dealt among words with the same core (M59 cut), compared with the same ratio in texts with words dealt by page."
kontrola = "Text with copied words (each word replaced with strength s by another word of its paragraph), Latin poured into the paragraphs of B, M66 with no input: all show the signal, so the control passed."
skript = "data/results/2026-12-24_lab_words_as_units/machine.py"
verdikt = "no"
vysledek = "Whole words cluster in a Currier B paragraph only by 8 % over the page (5 % from every other line on; rare words z +2.6 / +2.4), but against the null pieces the ratio is 1.044 / 1.033 (ZL) against 1.059 / 1.057 for texts dealt by page (z −2.1 / −2.8), so the word is not a unit of the paragraph."
fakta = []
skripty = ["data/results/2026-12-24_lab_words_as_units/machine.py"]
soubory = ["data/results/2026-12-24_lab_words_as_units/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_words_as_units), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Question:** word bodies cluster in a paragraph (M37) and the closures M59/M66 therefore draw a "topic" for every paragraph. A paragraph that only sets which prefixes, cores and endings it likes repeats a whole word as often as its pieces happen to meet. A paragraph with its own words (a topic, or words copied from lines above) repeats them more often.
- **Measure (no word order):** pairs of occurrences of the same whole word in one paragraph on **different lines** (first lines of paragraphs left out), for rare words (outside the 30 most frequent) and for all; lines every other and further apart separately.
- **Null `page`:** the words of a page dealt over its places (the word keeps its page, loses its paragraph). **Null `pieces`:** in a paragraph, among words with the same core, prefixes are dealt and endings are dealt (M59 cut); the paragraph keeps every piece, only which prefix went with which ending is lost. The ratio to this null is compared with the same ratio for texts with words dealt by page, which have no paragraphs of their own and keep the links valid in the whole book.
- **Control:** a text with copied words (every word is, with strength `s`, replaced by another word of its paragraph), Latin poured into the paragraphs of B, `M66` with no input.

## Do whole words cluster in a paragraph more than on a page? (ratio to null `page`, 60 deals; lines 1+ / 2+)
| text | rare words | z | all words | z |
|---|---|---|---|---|
| Latin in the geometry of B | `1.272 / 1.149` | `+7.7 / +3.8` | `1.172 / 1.103` | `+8.8 / +4.1` |
| `M66` with no input | `1.215 / 1.235` | `+7.5 / +6.9` | `1.147 / 1.133` | `+9.0 / +7.0` |
| B, 5 % of words copied | `1.318 / 1.206` | `+11.5 / +5.7` | `1.168 / 1.103` | `+10.6 / +5.2` |
| B, 2 % of words copied | `1.153 / 1.101` | `+5.4 / +2.8` | `1.106 / 1.072` | `+6.5 / +3.6` |
| **Currier B, ZL** | `1.083 / 1.058` | `+2.6 / +1.5` | **`1.082 / 1.051`** | `+5.0 / +2.6` |
| **Currier B, IT** | `1.077 / 1.040` | `+2.4 / +0.9` | **`1.093 / 1.063`** | `+4.9 / +3.0` |

## Does a whole word return as a unit? (ratio to null `pieces`; lines 1+ / 2+)
`M66`: text `0.998 / 0.995`, texts dealt by page `0.999 ± 0.008` (`z −0.1 / −0.6`). **Currier B ZL:** text `1.044 / 1.033`, dealt by page `1.059 ± 0.007 / 1.057 ± 0.009` (`z −2.1 / −2.8`). **IT:** `1.041 / 1.031` against `1.045 ± 0.008 / 1.047 ± 0.008` (`z −0.5 / −1.8`).

## Verdict
1. **Whole words cluster in a Currier B paragraph only by 8 %** over the page (every other line and further by 5 %), for rare words on the edge (`z +2.6 / +2.4`, further `+1.5 / +0.9`). That is less than a text gives where 2 % of words are copied from the same paragraph, and half of what the "topic" does in `M66` (15 %).
2. **The word is not a unit of the paragraph.** A whole word returns 4 % more often than its pieces happen to meet, but a text with words dealt by page gives the same (ZL even more): it is a link of prefix to ending valid in the whole book, not a property of the paragraph. In the paragraph there are rather slightly fewer literal returns (`z −2.1 / −2.8` in ZL).
3. **A side imprint that `M66` does not have:** the prefix and ending of a word with the same core go together in Currier B (`+4` to `+6 %` literal returns against dealt pieces); `M66` has exactly `1.00`.

## Forced condition onward
The "topic of a paragraph" in Currier B is **favourite pieces (endings, benches, cores), not words**: there is no vocabulary of a paragraph's own. With `company_dose` (the identity of a whole word carries nothing even between paragraphs) this gives: the whole word is not a carrier of content either inside a paragraph or across the book. For the closure: draw the topic more weakly and by pieces.

## Limits
Null `pieces` does not recognize copying (it lifts the text and its base equally), it measures only the unit. The cut of a word is M59; Latin cannot be cut, so only null `page` is used for it. 60 deals, 12 base texts.
