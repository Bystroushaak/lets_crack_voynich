# Words as indices into a tree dictionary

A hypothesis by kralyk (2 Oct 2026) and what the measurements say about it. Script: `scripts/archive/analysis/tree_index.py`.

## Hypothesis

A word is not a word but an address in a dictionary. The dictionary is a tree: first a prefix is selected, then a core, then an ending, and the path through the tree gives both the shape of the word and its index.

![tree: prefix, core, ending, word, index](../../images/strom_slovnik.png)

So `qokal` is the path `qo` → `k` → `al`, index 0.0.3. Plus two additions:

1. The tree is to some degree **redundant**: more than one path leads to one entry of the dictionary.
2. A rule of the type **"a path that you have already used on the line you must not use again, take the next free one"** applies. That would produce phenomena that change along the line. The rest of the peculiarities of lines (marks at the start and end of a line, decorated first lines of paragraphs) are scribal flourishes.

What it would explain: at the level of words the text behaves like words, because in the end they are words; at the level of signs it behaves like writing by syllables (a similarity to Chinese in pinyin), because every sign is a step in the tree.

## What follows from it and can be measured

Four predictions. For each there is next to the manuscript a check: the text of the manuscript in which I redealt the prefixes exactly by kralyk's rule (the first occurrence of an entry on a line gets `qo-`, the second `o-`, the third nothing). That shows what the measure would show if the rule held. Measured separately for the [three main scribes](../../SCRIBES.md) (about 10 to 12 thousand words each).

### 1. The same form should not repeat on a line

When an already used path may not be used again, the same word appears on one line at most once, or at least less often than chance gives.

| the same form a second time on a line, per 1000 words | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| manuscript | 35.9 | 46.2 | 30.5 |
| words shuffled inside a page (chance) | 29.2 ± 1.3 | 36.5 ± 1.6 | 22.8 ± 1.2 |
| check: paths dealt by the rule | 31.1 | 31.9 | 18.8 |

The manuscript has repetition **more** than chance, for all three scribes, by five to six standard deviations. The rule would give less. Lines like `qokal qokal cheety qokaiin qokar qokain chedy qokam` (f80r.13) are common in the text.

### 2. The same entry twice on a line should go by two different paths

I take the entry as core + ending (by the picture the prefix and the choice of `k`/`t` are the redundant part). When the same entry stands twice on a line, do both words have the same prefix?

| the same entry twice | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| on one line: the same prefix | 66 % (112 pairs) | 62 % (430) | 51 % (470) |
| on different lines of a page: the same prefix | 55 % | 62 % | 52 % |
| check by the rule, on one line | 0 % | 3 % | 4 % |
| on one line: the same gallows (`k` or `t`) | 68 % | 63 % | 64 % |
| on different lines: the same gallows | 68 % | 63 % | 60 % |

On a line the paths **do not avoid each other**. The same prefix and the same gallows come out on one line as often as on different lines; for hand 1 even more often. The rule would give almost zero.

### 3. The choice of a path should depend on what has already been on the line

I tried to guess the prefix of a word (`qo-`, `o-`, nothing) on half of the pages according to what I had learned on the other half.

| success of guessing the prefix | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| always the most frequent prefix | 59.7 % | 57.6 % | 51.0 % |
| by the last sign of the previous word | 58.7 % | 69.7 % | 69.0 % |
| by that and in addition by prefixes used earlier on the line | 63.0 % | 69.3 % | 68.9 % |

For hands 2 and 3 it is decided by **the last sign of the word right before** (after `-y` comes `qo-`, after `-n` comes `o-`). What was earlier on the line adds nothing. For hand 1, which has this link hardly at all, the history of the line helps by three points, and toward repetition (whoever wrote `qo-` goes on writing it), not toward avoiding.

This is probably the most important point: a prefix is not a floor of a dictionary. It is a shape that a word gets [according to its neighbour](../../PROPERTIES.md#seam-between-words), as in Czech one writes "v" or "ve" according to the next word.

### 4. The index preserves the order of what it indexes

When every word is an index of an entry in a dictionary and the entries go one after another like speech, what is in every language stays in the row of indices: [knowing the previous word helps to guess the next](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova). In all 503 comparison texts that gain is at least 0.02 bits, typically 0.25.

| gain from the previous word (bits) | hand 1 | hand 2 | hand 3 |
|---|---|---|---|
| whole words | 0.003 | 0.001 | 0.002 |
| entries (core + ending, `k` and `t` merged) | 0.003 | 0.000 | 0.003 |

Even after removing the redundant parts of the path the entries do not follow each other.

A note on the check: dealing prefixes "by the rule" is only one of the possible forms of the rule and changes 15 to 28 % of words, so for hand 1 in the first table it does not come out below chance. The [review](../archiv/EXPERIMENTY_do_2026-10-29.md#pata-recenze-hesla-ve-zkratce-strom-zodiak-nazvy) therefore added a more direct comparison: the same form at a distance of two words inside a line against across a line break. Inside a line there is more repetition, not less (hand 1: 11.3 against 6.4 per thousand pairs, hand 2: 14.7 against 8.2, hand 3: 9.1 against 1.7). Even a milder form of the rule ("the next free path = another ending of the same core") does not fit: the same ending at the same core is more frequent inside a line than across a break.

## What falls from the hypothesis and what stays

**The rule about the line falls.** Forms do not repeat less on a line, but more; paths do not avoid each other; and the choice of a prefix is governed by the neighbouring word, not by the history of the line.

**The index into a dictionary of a language written in the order of speech falls.** Entries do not follow each other at all. That is the same trouble on which every write-up "word of a language → word of the manuscript" falls.

**The construction stays.** That a word is a path through three compartments is an exact description of how words look: 7 starts, a few tens of cores, 16 endings, and the table is almost full. A similarity to writing by syllables really follows from it. Only the first floor (the prefix) and the choice of `k`/`t` carry nothing from the dictionary, so the "index" has in reality two floors: core and ending.

**The possibility stays that something is indexed that does not have the order of speech.** When the scribe writes only entries and omits common words, the linkage disappears by itself (we tried this with an abbreviation instead of an index: `EXPERIMENTY.md`, ["Entries in abbreviation without shuffling"](../archiv/EXPERIMENTY_do_2026-10-29.md#hesla-ve-zkratce-bez-michani-staci-vynechavat-bezna-slova)). A later review however showed that for the abbreviation the linkage does not disappear, the measure on whole words just stops seeing it; on the cores themselves it is visible and the manuscript does not have it there (0.003 bits). An index into a dictionary over entries in the order in which they go would end the same.

**Labels do not support the tree.** It looked as if the [labels](../../PROPERTIES.md#labels-and-pictures) at one drawing are variations of one core (`okaly okary okar okan okolo` at five figures in one tub), i.e. siblings in one branch. [Counted over all drawings](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedne-kresby-sourozenci-vic-nez-da-mala-zasoba-t7) it does not hold: labels of one group share a core as often as randomly selected labels of a section (7.0 % against 7.1 % in the baths). Only neighbours in the ring of the zodiac have the same core twice as often as by chance (`scripts/archive/analysis/todo_labels.py`).

**And one thing does not fit the tree.** On [one sheet of parchment](../../PROPERTIES.md#page-sheet-forms-a-and-b) certain endings are favoured across all cores (on one sheet everything in `-edy`, on another in `-ol`). If the ending were the last floor of the index, it would mean that on a given sheet items with the same ordinal number are taken from all branches of the dictionary. That makes sense only if the ending is not an item but something like a second coordinate (a table instead of a tree, row × column) and the sheet has its favourite column.

## Where it is in the project

- A similar idea ("a code from coordinates", "a codebook with tables by sheets") is discussed by `HYPOTHESES.md`, the section "Many tables that alternate by sheets".
- Why writing in the order of speech does not work: `PROPERTIES.md`, the section ["Word order"](../../PROPERTIES.md#word-order), and `docs/pozorovani/poradi_slov.md`.
- How the start of a word is governed by its neighbour: `docs/pozorovani/hranice_slov.md`.
- The numbers are in `docs/FACTS.md`, section L.
