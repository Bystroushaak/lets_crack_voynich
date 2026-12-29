# Normalised corpus

One table of all words of the manuscript with position and with layers of edits. The transcription does not change; each edit is a layer that can be switched on and off, and a script asks for the text with the layers it wants. Built on 4 Oct 2026 (`scripts/corpus.py`, table `data/corpus/tokens.tsv`, 39,026 words).

The corpus is the first box of the [measurement system](../distributed/system.md). The four corpora composed from the layers (as written, cleaned, carefully split, freely split) are described by the [page on corpora](../distributed/korpusy/korpusy.md).

## In brief

- **The extra sign before the first word of a line is real.** The rule strips it from 24.1% of first words of a line, from second words of a line (the check) 2.1%. They are `y`, `d`, `t`, `s`, `p`.
- **A gallows before the first word of a paragraph too.** The rule strips it from 45.5% of first words of a paragraph: `p` 182 times, `t` 94 times, `k` 34 times, `f` 14 times.
- **The vocabulary shrinks with the layers to a half or a third, the share of words written once hardly.** The first 20,000 words of B with merged variants: 3,342 different words and 65% once, after all layers with the careful cut 1,708 and 63%, with the free cut 1,317 and 53%.
- **The estimate that after subtracting fusion and noise 38 to 40% of words written once remain did not come out.** The cut dissolves also words written several times and the pieces after the cut give new words written once, so the share holds. The share of all words of the text falls: from 10.9% to 5.4% and 3.5%.

## Layers

| layer | what it does | how many words | how it is verified |
|---|---|---|---|
| `unreadable` | omits only the word with an unreadable sign; that is how old scripts read the transcription and how the corpus "as written" is composed | 308 words | `tests/test_corpus.py`: word for word the text of the old reader |
| `noise` | omits a word with an unreadable sign (308) or with a rare sign and a broken ligature (588) | 2.3% | flag only |
| `letters` | strips the sign before the first word of a line or paragraph when the rest stands inside lines at least five times and ten times more often than the whole word | 1,125 words | the same rule on the second word of a line: 2.1% |
| `careful` | splits a fused word, only pieces that the manuscript also writes separately | 6,929 words | `docs/pozorovani/odlity_korpus.md`: 85 to 90% of boundaries correct |
| `loose` | splits every word that can be split into two words of the pattern | 9,297 words | ibid.: 82 to 95%, also cuts beside |
| `standing` | from 5 Oct: splits a word outside the pattern only when it is wholly a chain of words that the manuscript writes standalone at least ten times; does not stop at two pieces. The form "into standalone words" in the measurement system | 4,522 words | [corpora](../distributed/korpusy/korpusy.md#split-into-standalone-words): glued pairs of words of the pattern it returns correctly in 74.0%, otherwise splits 9.3%, leaves whole 12.0% |
| `pieces` | from 5 Oct: splits every word outside the pattern into words of the pattern to the end. Study only, does not belong to the measurement: after it the vocabulary of the manuscript comes out the same as the vocabulary of its shuffled signs | 10,668 words | [corpora](../distributed/korpusy/korpusy.md#split-to-the-end-study-only): glued pairs it returns correctly in 93.7%; it failed the check with text without words (`docs/FACTS.md` A45) |
| `merged` | merges free variants (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`) | on reading | section 2 in `EXPERIMENTY.md` |

The signs of a line are taken by how many times more often they begin the first word of a line than a word inside: `s` 4.9 times, `y` 4.8 times, `t` 3.6 times, `p` 2.7 times, `d` 2.2 times. For a paragraph `p` 93 times, `f` 18 times, `t` 13 times, `k` 3 times. Examples: `yshey` → `shey`, `dchar` → `char`, `schey` → `chey`; `pcheol` → `cheol`, `tchor` → `chor`.

## What the layers do to the vocabulary

The first 20,000 words of paragraphs of language B, free variants merged (the sample against which machines are measured):

| text | different words | of them once | once of all words |
|---|---|---|---|
| as written | 3,342 | 65% | 10.9% |
| without noise | 3,176 | 64% | 10.1% |
| and without extra signs | 3,058 | 65% | 9.9% |
| and carefully split | 1,708 | 63% | 5.4% |
| and freely split | 1,317 | 53% | 3.5% |

The whole manuscript, as transcribed (without merging): 8,291 different words and 70% once; after all layers with the careful cut 4,648 and 67%, with the free cut 3,603 and 55%. Words outside the pattern are 28.4%, then 8.9% and 1.9%.

## Columns of the table

| column | meaning |
|---|---|
| `page`, `locus` | page and line number of the transcription |
| `kind` | kind of text: `P` paragraph, `L` label, `C` circle, `R` ray |
| `mark` | the mark of the locus from the transcription, mainly `@`, `+`, `*`, `=`; `@` and `*` begin a new paragraph. The column was added afterwards |
| `language`, `hand`, `picture`, `quire` | language A or B, hand, kind of page, quire (from the page header) |
| `place`, `length` | order of the word in the line and the number of words of the line |
| `opens`, `closes` | the line begins or ends a paragraph |
| `before`, `after` | what is before the word and after it: `.` certain space, `,` uncertain, `/` interruption by a drawing, `\|` line margin |
| `written` | the word as transcribed |
| `noise` | `unreadable`, `rare`, or `-` |
| `letter`, `stem` | the stripped sign (`L:y` line, `P:p` paragraph) and the word without it |
| `careful`, `loose` | the word after the cut, pieces separated by a space |
| `careful_stem`, `loose_stem` | the same on the word without the extra sign |
| `end`, `restored`, `careful_restored`, `loose_restored` | the auxiliary layer `ends` for the last word of a line in `-m` (see [What is not in the corpus](#what-is-not-in-the-corpus)) |
| `broken` | from 5 Oct: the line is interrupted by a drawing (marks `<->` and `<~>` of the transcription) |
| `part` | which piece of writing in the line it is; a piece of writing is a line or part of a line on one side of a drawing |
| `part_place`, `part_length` | place of the word in the piece of writing and the number of words of the piece |
| `pieces`, `standing` | the word after the cut to the end and after the cut into standalone words, pieces separated by a space |
| `pieces_stem`, `standing_stem` | the same on the word without the extra sign |

The old 26 columns are byte for byte the same after adding the new ones. Description of the new columns and of the samples of continuous and interrupted text: [corpora, lines interrupted by a drawing](../distributed/korpusy/korpusy.md#lines-interrupted-by-a-drawing).

## How to read

```python
import corpus

text = corpus.lines(("noise", "letters", "careful", "merged"), kind="P", hands="23")
for token in corpus.tokens():
    words = corpus.words_of(token, ("letters", "loose"))

paragraphs = corpus.paragraphs(("unreadable", "merged"), language="B")
cleaned = corpus.letters_off(machine_text)
```

- `corpus.lines(layers, kind, hands, language)` returns the text by lines.
- `corpus.paragraphs(layers, language, hands)` returns the text of paragraphs as paragraphs of lines of words, cut the same as `lines.voynich_paragraphs`. This shape is taken by the measures in `scripts/metrics.py`.
- `corpus.letters_off(text)` applies the extra-sign rule to a text that is not in the table, that is, to the output of a machine. It takes paragraphs of lines of words and the rule is learned from that text itself.

Run from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build` builds the table, `table` measures the vocabulary.

## What is not in the corpus

Four edits that are hypotheses themselves and each needs its own check:

- **The line end.** The last word of a line is written once twice as often as a word inside. From 5 Oct the corpus has for the line end an auxiliary layer `ends` (columns `end`, `restored`, `careful_restored`, `loose_restored` in `data/corpus/tokens.tsv`): the last word of a line in `-m` whose shape in `-r` or `-l` is common inside lines it marks, and only in 15 cases of 381 does it decide which sign would be there. It does not belong to the measurement corpora, because it is not certain that anything changes at the line end ([document](konec_radku_m.md), `docs/FACTS.md` A30, A31).
- **The number of strokes.** `aiin` against `aiiin`, `ee` against `eee`.
- **Spelling of a hand.** Hand 1 writes `ain`, `or`, `cho`, where hands 2 and 3 write `aiin`, `ol`, `cheo` (H17).
- **The beginning of a word by the preceding ending.** `k`, `ok` and `qok` alternate by what the word before them ends in (D2).

The rule for the extra sign strips only a sign after which an ordinary word remains; a sign before a rare word it leaves. The cut uses pieces learned on text with extra signs.
