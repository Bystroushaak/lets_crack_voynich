# Which form of the text which numbers stand on (audit of the tables, 6 Oct 2026)

RemoteFox's assignment from the night to 6 Oct: what is measured and in the tables can be trusted, but verify that it stands on the latest versions of the corpus. Since 4 Oct measurements are made against the layered corpus (`scripts/corpus.py`, five forms of the text). Older scripts read the transcription with their own readers (`lines`, `pages`, `label_pages`, `q_marker`): the text as it is written, without removing noise and the extra sign and without a cut of the merged words.

How the audit came about: three readers (agents) went through `docs/FACTS.md` line by line and for every code traced the script and the reader by which it reads the text. The main session spot-checked ten scripts (list below). The counts of lines are from the readers and have not been recomputed.

## What came out

- **Of 268 lines with a code, 92 stand on the layered corpus or have been remeasured since 4 Oct, 145 only on the text as it is written, and 15 are qualitative or without a traceable script.** The rest of the sum are withdrawn conclusions of section N.
- **Most of the lines "only as written" measure things that the cut of merged words does not change:** word construction, places of signs, free forms, line edges, shapes on scans.
- **There are sixteen risky lines.** The exclusions or "what we know for certain" in `docs/archiv/KARTA_2026-10-29.md` or `SIFRA.md` stand on them and cleaning or the cut could move the number. For none did the audit find a reason to expect the conclusion to reverse; what is missing are numbers by forms of the text.

| code | what it says | by what it is measured | what cleaning or the cut could change |
|---|---|---|---|
| A13, A14, A15 | a word on ten places; three tied parts; seventeen settings of the front piece | `slot_rings.py` over `label_pages` | the numbers are out of date (words outside the pattern 28 → 8 %, front pieces over 1 % 22 / 15 / 14 instead of 24 / 17 / 15 places); the direction of the conclusion holds |
| D14, D15 | the seam is a tendency, not a law; the table "what comes after which ending" | `pages` | after the cut the seam is stronger (0.24 → 0.35 bits), the shares would shift, the direction holds |
| D18 | the seam reaches beyond the first sign | `order_beyond_seam.py` over `lines` | A19 says "it holds and is sharper", numbers by forms are missing |
| F4 | the tie of neighbours is almost entirely on the word boundary | text as it is written | after the cut both the seam and the linkage grow, the ratio may change |
| G5, G6, G8, G12 | endings and final parts outside all language groups; both the end and the beginning belong to the word less than in languages | text as it is written | after the cut the words are shorter and the tie of pieces double (0.33 → 0.72 bits); the numbers could shift toward languages |
| I10 | the text of a page relates to the labels only in the baths and weakly | text as it is written | the shares of words in the text change with the cut |
| P39, P41, P43 | a page has no own repeated word; repeated rows of hand 2; locality of words | `lines`, `lm_gain` (2 and 3 Oct) | the cut changes what an "own" word of a document is; after the cut the numbers are only for a part (own words 0.02 to 0.04; A19) |
| P40 | no text has clusters, sheet preference and zero linkage at once | text as it is written | linkage after the cut 0.031, partly the work of the cut (C13) |

## What to do about it

- Remeasure the sixteen lines through `corpus.lines(...)` in all five forms of the text; it is a debt in `TODO.md`.
- The measurements from the night to 6 Oct (F22 to F26, I35) read the layered corpus in five forms. B9 reads the raw transcription, because it measures free forms, which the layer `merged` merges.

## Spot check

Scripts and what they read the text with: `topic_locality.py` (`lines`), `order_beyond_seam.py` (`lines`, `q_marker`), `word_distance.py` (`pages`), `part_attention.py` (`pages`), `facts.py` (`lines`), `slot_rings.py` (`label_pages`), `todo_rules.py` (`lines`, `label_pages`), `transposition.py` (`q_marker`), `null_readings.py` (`label_pages`), `class_seam.py` (`order_beyond_seam`). None of them reads `corpus`.

Limits: "risky" is a judgement of the readers, not a measurement. The tables line by line, as the readers wrote them (without diacritics and unedited), are in `data/results/2026-10-06_audit_korpusu/`.
