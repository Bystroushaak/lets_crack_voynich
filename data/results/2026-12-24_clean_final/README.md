# The f57v wheel as a writing aid of the Voynich manuscript

```toml
datum = "2026-12-24"
jmeno = "clean_final"
rodina = "clean_extract"
co = "Final state of the small clean extract after its thread ended on 24 Dec 2026: documents, models, counts, tests and the extract's own copy of the wheel; see TAKEOVER.md."
otazka = "Archive of the clean extract; the results themselves are in I647 to I672."
mira = "see the documents in docs/."
nula = "see the documents in docs/."
kontrola = "See the text below; checked by the wheel agent as noted in the facts."
skript = "data/results/2026-12-24_clean_final/counts_after_l.py"
verdikt = "archive"
vysledek = "kept as it was when the folder was removed; results recorded in I647 to I672."
fakta = []
skripty = ["data/results/2026-12-24_clean_final/counts_after_l.py", "data/results/2026-12-24_clean_final/counts_after_m.py", "data/results/2026-12-24_clean_final/counts_core_as_move.py", "data/results/2026-12-24_clean_final/counts_frames.py", "data/results/2026-12-24_clean_final/counts_item_order.py", "data/results/2026-12-24_clean_final/counts_jumping_finger.py", "data/results/2026-12-24_clean_final/counts_line_below.py", "data/results/2026-12-24_clean_final/counts_line_mark.py", "data/results/2026-12-24_clean_final/counts_margin.py", "data/results/2026-12-24_clean_final/counts_over_the_line.py", "data/results/2026-12-24_clean_final/counts_page_position.py", "data/results/2026-12-24_clean_final/counts_page_settings.py", "data/results/2026-12-24_clean_final/counts_position_words.py", "data/results/2026-12-24_clean_final/counts_q_choice.py", "data/results/2026-12-24_clean_final/counts_q_home.py", "data/results/2026-12-24_clean_final/counts_q_joint.py", "data/results/2026-12-24_clean_final/counts_q_memory.py", "data/results/2026-12-24_clean_final/counts_q_pages.py", "data/results/2026-12-24_clean_final/counts_q_same_word.py", "data/results/2026-12-24_clean_final/counts_ring_position.py", "data/results/2026-12-24_clean_final/counts_rings_from_text.py", "data/results/2026-12-24_clean_final/counts_same_letters.py", "data/results/2026-12-24_clean_final/counts_three_touches.py", "data/results/2026-12-24_clean_final/counts_tied_rings.py", "data/results/2026-12-24_clean_final/counts_turning.py", "data/results/2026-12-24_clean_final/export_data.py", "data/results/2026-12-24_clean_final/wheel.py", "data/results/2026-12-24_clean_final/writing.py"]
soubory = []
data_v_gitu = true
vyplneno = "24 Dec 2026"
```


This is a study in historical cryptology. We try to decipher the text of the Voynich manuscript (Beinecke MS 408, 15th century).
The working hypothesis is that the text is a hand cipher and that the wheel drawn on folio f57v was the scribe's tool for writing it.
The aim is to reconstruct the procedure of the hand on the wheel and, if the hypothesis holds, to read the plaintext.

The material is a manuscript about 600 years old, public scans of it and public transcriptions. No modern cipher, system or third-party data is involved.

This folder is a small, clearly named extract of a larger open project, [Let's crack Voynich](https://voynich.rfox.eu/), whose file names are informal.
[docs/terminology.md](docs/terminology.md) maps the terms used here to the names used there.

## Status

Nothing has been deciphered. No procedure tested so far explains the text better than its controls do.
The current question is one line, f85r1.5: [docs/f85r1_5.md](docs/f85r1_5.md).

## Contents

| path | what it is |
|---|---|
| `data/wheel_items.tsv` | the 186 items of the four rings of f57v, with their arcs |
| `data/wheel_signs.tsv` | the measured arc of every sign on the wheel |
| `data/f85r1.tsv`, `data/f66r.tsv` | two pages of Currier language B read from the scans; the notes are kept in their original Czech |
| `wheel.py` | loads the data |
| `writing.py` | cuts words into signs and hides the tall sign |
| `models/` | models of the scribe's procedure, each a writer and a reader with its control |
| `tests/` | checks of the data and of the loader |
| `export_data.py` | rebuilds `data/` from the source project |
| `counts_after_l.py` | counts what follows `l` in language B; needs the source project |
| `counts_after_m.py` | what the next line begins with under a line in `m`; needs the source project |
| `counts_over_the_line.py` | the ninth model on language B; needs the source project |
| `counts_core_as_move.py` | the fifteenth model on language B, beside planted moves and texts with the seam only; needs the source project |
| `counts_frames.py` | which parts of a word go together; needs the source project |
| `counts_three_touches.py`, `counts_jumping_finger.py` | the twelfth model on further pages of language B: its pieces, and the work of the hand; need the source project |
| `counts_ring_position.py` | one position of rings 3 and 4 found on half of a page and tried on the other half |
| `counts_page_position.py`, `counts_position_words.py` | the same position on the rest of language B, and the words it writes; need the source project |
| `counts_rings_from_text.py` | the thirteenth model on language B: how many rings the text wants; needs the source project |
| `counts_line_below.py` | the fourteenth model on language B, and which words avoid the sign above; needs the source project |
| `counts_margin.py` | the sign above at line beginnings, behind drawings and over paragraph ends; needs the source project |
| `counts_line_mark.py` | do lines with the same extra first sign go on alike; needs the source project |
| `counts_page_settings.py` | does a page bind the parts of a word in its own way; needs the source project |
| `counts_same_letters.py` | what follows each ending, against letters counted from different places; needs the source project |
| `counts_tied_rings.py` | rings 3 and 4 tied to each other, beak over beak; needs the source project |
| `counts_turning.py` | the tenth model on language B, how long each part of a word is held; needs the source project |
| `counts_q_home.py` | tests the rule of the fifth model on language B; needs the source project |
| `counts_q_joint.py`, `counts_q_choice.py` | the eighth model on language B, and what is left to choose about `q`; need the source project |
| `counts_q_pages.py` | what the page changes about `q`, and which pages share it; needs the source project |
| `counts_q_same_word.py` | does the same word before give the same choice of `q` on one leaf; needs the source project |
| `counts_q_memory.py` | measures how far the ending of a word acts on `q`; needs the source project |
| `counts_item_order.py` | tests whether lines follow the order of the items on ring 3; needs the source project |
| `docs/earlier_results.md` | what has been tried and did not hold |
| `docs/f85r1_5_models.md` | the first two models for f85r1.5, both failed |
| `docs/f85r1_19_model.md` | the ninth model, a state that passes over the end of a line, failed |
| `docs/f85r1_22_model.md` | the fourth model, for words in `dy`, failed |
| `docs/f66r_51_model.md` | the fifth model, `q` as the place where the hand starts again; fails as a strict rule |
| `docs/f66r_51_four_beaks.md` | the sixth model, one beak sets a letter and three write a word, and three variants; all failed |
| `docs/f66r_54_joint.md` | does `q` belong to the space; the eighth model, a missing joint on the wheel, failed; the share of `q` is held by the leaf |
| `docs/f66r_54_model.md` | the state behind `q` lasts one word; the seventh model, a finger that passes `q`, failed |
| `docs/f66r_50_item_order.md` | words in the order of the items of ring 3: does not hold |
| `docs/f85r1_19_three_touches.md` | the twelfth model, a word touched three times on the way inwards; not shown; f66r is a lead |
| `docs/f66r_ring_position.md` | one position of the rings holds from half a page to the book, but dealt wheels have one too |
| `docs/f57v_rings_from_text.md` | the thirteenth model, inscriptions found from the text; one letter on every ring fails |
| `docs/line_below.md` | the fourteenth model, a line begins a step along the row from the line above, failed; only the left margin avoids the sign above |
| `docs/margin.md` | the avoidance of the sign above belongs to the beginning of a line, not to the eye |
| `docs/line_mark.md` | the extra sign before the first word of a line as a setting: not shown |
| `docs/page_settings.md` | the rings are not set anew by page or paragraph |
| `docs/core_as_move.md` | the fifteenth model, the letter is the move of the wheel; undecided, the seam leaves the same traces |
| `docs/same_letters.md` | the same letters after every ending: holds for most endings, not for `-y`, `-r`, `-s`; undecided |
| `docs/f57v_beaks.md` | the beaks `v` as pointers: where they stand, what is ruled out, beak over beak not shown |
| `docs/f66r_54_physical_model.md` | the tenth and eleventh model, a disc turning one way and the laziest hand; both failed |
| `docs/f66r_80_frames.md` | the frames of the wheel as one moving piece: does not hold; the run of `e` belongs to the ending |
| `docs/f66r_70_model.md` | the third model, for f66r.70, failed; `l` before `k` |
| `figures/` | the wheel with its reading, the wheel unrolled by quarters, the drawing on f66r |

Run the checks with `python3 -m pytest tests`.

## Reading of the manuscript

- Readings of f57v, f66r and f85r1 were made from the scans by RemoteFox (Bystroushaak). Other pages exist only in the transcriptions ZL and IT.
- On the four pages he has read, about one word in forty has different letters than ZL, and about one in forty a different space. A line outside those pages can therefore carry an error.
- `ch` and `sh` are single signs of the wheel. `aiin`, `ain`, `air`, `ar`, `al`, `am` are one sign each.
- `r` and `s` are two signs that ZL often confuses. `k` and `t` are kept apart.
- Angles are degrees clockwise from the top of the scan, about the centre of the wheel.

## Method

1. Take one odd place in a line that has been read from the scan.
2. State what the hand on the wheel had to do to write it.
3. Write a small model of that procedure, a writer and a reader, with `read(write(x)) == x`.
4. Run the same code, with the same freedom, on controls: wheels with items dealt at random, lines with their words shuffled.
5. Record where the model breaks. The break is the condition for the next one.

A coverage figure without a control is not a result.
