# Phonemic joining of words in the Voynich manuscript and its Italian counterpart

*Write-up, 30 Sep 2026. Transcription: ZL3b (Zandbergen), EVA, free variants merged (t→k, f→p, sh→ch, cth→ckh, i-rows). Scripts in `scripts/`, numbers in `log.md`.*

## Summary

Within a line of the Voynich manuscript, **the beginning of a word changes according to the last sign of the previous word**. Only words whose core starts with a certain class of signs alternate (mainly the gallows `k`); these have three forms — `k…`, `ok…`, `qok…` — and the form is determined by the end of the previous word. Across the end of a line the rule does not hold. [Words standing alone (labels)](../archiv/EXPERIMENTY_do_2026-10-29.md#jaky-tvar-ma-slovo-o-samote-popisky) have a stable default shape `ok…`. The behaviour corresponds to the insertion of an auxiliary vowel at a word boundary in connected speech. Of 14 compared period languages, such insertion **depending on the neighbour** is written down only by Italian (Tuscan *prostesi*: *in iscuola*, but *la scuola*).

The phenomenon itself (the preference for `y|qo` at a word boundary) has been known since Currier (1976) and was described in detail by Smith & Ponzi (2019), who proposed an analogy with Welsh mutation. What is new here: the measurement **within the same core**, the calibration of direction, the label test, the classes of cores and the comparison with period languages.

## 1. The table within the same core

Take the cores (the word without the prefix `qo-/o-`) that occur in the text in several forms, and watch how the word starts depending on the last sign of the previous word (only pairs within a line). Cores on `k`, [language B](../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b), words split only at certain spaces:

| previous word ends | `k…` | `ok…` | `qok…` | n |
|---|---|---|---|---|
| `-y` | 10% | 30% | **60%** | 4005 |
| `-n` | 3% | **74%** | 22% | 938 |
| `-r` | 9% | **71%** | 21% | 568 |
| `-s` | 8% | **64%** | 28% | 50 |
| `-l` | 31% | 40% | 29% | 721 |
| `-o` | 36% | 23% | 41% | 66 |

Language A: after `-s` `ok` 86%, after `-r` 67%, after `-o` bare `k` 56%, after `-y` no marked preference.

Cores on `ch` [do not alternate at all](../archiv/EXPERIMENTY_do_2026-10-29.md#tri-podoby-jader-na-k-jadra-na-ch-bez-predpony) (99-100% bare `ch…` after any ending). Prefixes are taken by cores on `k` (B 83%), `e`, `l`, `p`, `r`; cores on `ch`, `d`, `s`, `a`, `y` almost never (1-12%).

**What it is not:** 97% of occurrences with `qo-` have a core that also occurs without it (B) — so `qo-` is not a fixed part of the word. And it is the beginning of the word that changes, not the choice of word: the same core carries different prefixes depending on the neighbour (an answer to the question from voynich.ninja, thread 6034).

## 2. Direction and trigger

- **[The direction is forward](../archiv/EXPERIMENTY_do_2026-10-29.md#ktery-smer-meni-se-zacatek-dalsiho-slova-nebo-konec-predchoziho):** for the same word, `qo-` appears 3.15× more often after `-y` than otherwise; the other way round (the end of the word according to the beginning of the next) only 1.5×. Calibration: Greek (movable ν, elision) comes out correctly backwards.
- **[The shape of the last sign triggers it, not a specific word](../archiv/EXPERIMENTY_do_2026-10-29.md#rozhoduje-posledni-znak-nebo-to-jake-slovo-predchazi):** the last sign of the previous word predicts the beginning of the next 1.3-1.5× better than the identity of the whole word. In European languages it is the other way round (0.28-0.58); only Greek with orthographic rules at the word boundary has 1.37. The doubling of a consonant in Old Roman Italian (*a llui*) is triggered by specific words (ratio 0.36) — that is not Voynich.

## 3. Only within a line

Across the end of a line the whole table is flat and the linkage between words disappears (sign→sign 247 → 5 mbit for B). Italian prose wrapped into lines keeps the linkage (44-67 mbit); Italian with a whole sentence section per line loses it like Voynich. The line behaves like a section of speech, at whose boundary the joining is interrupted.

## 4. Labels: the default shape

Single-word [labels](../archiv/SIFRA_2026-10-13.md#popisky) at pictures have no neighbour. Cores on `k` have the shape `ok-` in labels in 92% (zodiac 99%, pharmacy 88%, baths 92%). And `o-` in labels is again received only by cores of the class `k/l/r/p/e` (69-100%), not by cores on `ch/d/s/a/y` (3-20%). So it is a phonemic rule of the class of beginnings, not a general mark of a name.

## 5. Robustness

- **Uncertain spaces** of the transcription (`,`) behave like joins within a word (linkage 489-559 mbit), as shown by Rozanova & Temerev (2026). [After splitting words only at certain spaces](../archiv/EXPERIMENTY_do_2026-10-29.md#drzi-sev-i-na-jistych-mezerach-a-v-syrovem-prepisu) the rule holds the same (`qo` after `-y` 3.88×).
- **Short bits** (`s ain` / `sain`, `r ain` / `rain`) [have an optional space](../archiv/EXPERIMENTY_do_2026-10-29.md#nepovinne-mezery-u-kratkych-kousku) and make up about half of the linkage across a space. Between words of 5+ glyphs the linkage stays at 0.12 bit, in languages 0.006-0.059.
- **Scribes:** [scribes 2 and 3 (different hands, baths and recipes) have an almost identical table](../archiv/EXPERIMENTY_do_2026-10-29.md#je-sev-stejny-u-vsech-pisaru). A and B differ in the line after `-n`: in B after `-ain` come `o-`/`ch-` and `qo-` is suppressed, in A `-n` is neutral (this difference is also mentioned by Smith & Ponzi).
- **Generators:** [no known generator of nonsense text](../archiv/EXPERIMENTY_do_2026-10-29.md#vyrobi-sev-nektery-publikovany-generator) (Naibbe, Timm–Schinner, slot generators) produces the linkage across a space (0.006-0.009 bit vs. 0.197; Rozanova & Temerev, Parisel).

## 6. The Italian counterpart

Old Tuscan writes the auxiliary *i-* before words starting with *s* + consonant only after a consonant. In period Tuscan texts (1.28 million words, 749 occurrences): after a vowel 5%, after *-n* 50%, after *-r* 51%, after *-d* 91%. [The same test in other languages](../archiv/EXPERIMENTY_do_2026-10-29.md#italska-obdoba-pomocna-samohlaska-podle-souseda):

| language | after a consonant | after a vowel |
|---|---|---|
| **Italian** | 55% | 10% |
| Occitan | 91% | 78% |
| Aragonese | 73% | 72% |
| Catalan | 30% | 28% |
| Portuguese | 94% | 92% |
| Castilian | 97% | 97% |
| Latin | 93% | 85% |

In the Iberian languages *e-* is a permanent part of the word (*escuela*); only Italian inserts it depending on the neighbour. Voynich `o-` before cores on `k`: after a consonant 62-74%, after `-o` 16-23%.

**Differences:** Voynich applies the rule to a much larger class of words (~40% of occurrences, Italian *s*+consonant is marginal); in Italian a third of it is triggered by four prepositions (*per, in, con, non*), in Voynich by any word with the right ending; and Voynich also has `qo-` after `-y`, which Italian does not have.

## 7. Final sounds

[Among consonant endings Voynich has 94-95%](../archiv/EXPERIMENTY_do_2026-10-29.md#profil-koncu-slov-chybi-s-a-t) `n/l/r/s/m` and almost no `-s` (2-5%) or `-t`. Languages with a plural in *-s* (Iberian, Occitan, Catalan, French, Latin) have *-s* in 14-23% of words; Germanic *-t* in 12-17%. Consonant endings only *n/l/r* are had by Italo-Romance. The share of consonant endings (50-60%) is, however, much higher than in Tuscan orthography (17%) — it would fit [North Italian dialects, which drop final vowels](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-konce-n-l-r-odpadle-samohlasky-severoitalskeho-nareci) after *n/l/r* (*can, mal, mar*). (It holds only if the final glyphs reflect final sounds.)

## Conclusion

Voynich writes down connected speech in sections (lines) including the phonemic joining of words, and does so generally, as a phonetic transcription. The rule of vowel insertion depending on the neighbour has a written counterpart only in Italian; the profile of final sounds points to Italo-Romance without *-s* in the plural, with many endings on *n/l/r*. The most probable area according to these features: **a North Italian dialect written phonetically in its own script.** That is a hypothesis, not a decipherment — the words themselves are written so economically that they cannot be read unambiguously.

## Literature (verified by an agent, see `anchors.md`)

- Currier, P. (1976): Papers on the Voynich Manuscript — y/qo at the word boundary, languages A/B.
- Smith, E. M. & Ponzi, M. (2019): Glyph combinations across word breaks in the Voynich manuscript. *Cryptologia*.
- Rozanova, L. & Temerev, A. (2026): A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space. arXiv 2608.17096.
- Parisel (2026): arXiv 2604.19762.
- Bowern, C. & Lindemann, L.: The linguistics of the Voynich Manuscript. *Annual Review of Linguistics* 7 (2021), pp. 285-308.
- Zandbergen, R.: voynich.nu.
