# Where the order of line starts comes from: is the margin, read from the bottom up, written like the inside of a word? It is not

```toml
datum = "2026-12-25"
jmeno = "lab_margin_as_word"
rodina = "astrolab_lab"
co = "A word written down the margin from its last sign to its first, one sign per line, and read back from the bottom up (read(write(word)) == word), tested as the source of the shared order of line starts."
otazka = "Is the column of line starts read from the bottom up written like a word, so that the shared order down the margin is simply the order of signs in the script?"
mira = "Correlation of the table 'before minus after' of neighbouring signs inside words (inner words of lines) with the table 'over minus under' of line starts, over all pairs of the frequent line starts (a mirror gives a negative one), and for comparison the same against the first signs of neighbouring words along the line."
nula = "10,000 relabelings of the signs of the vertical table, and line starts dealt among lines with the same place from the top and from the bottom of the paragraph (300 deals)."
kontrola = "Plants of strength 0.25 and 0.5 (the margin read from below is a word) are seen in 10/10 texts in B and in A, with the median share of relabelings as low equal to 0 and under 1 % in 10/10, so the null in A is real."
skript = "data/results/2026-12-25_lab_margin_as_word/machine.py"
verdikt = "no"
vysledek = "In Currier A there is no coupling (r −0.06 / −0.08, as low in 3748 / 3463 of 10,000 relabelings), in B a weak one (r −0.27 / −0.30, 528 / 400 of 10,000) carried only by `dy` and `qo`."
fakta = []
skripty = ["data/results/2026-12-25_lab_margin_as_word/machine.py"]
soubory = ["data/results/2026-12-25_lab_margin_as_word/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_margin_as_word), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** the order of line starts down the page is shared by all hands (`margin_by_hand`): `y` over `d`, `d` over `q`, `o` over `q`, `q` over a bench. Inside a word the same signs go the other way round: `d` before `y` (`dy` 3384:10), `q` before `o` (`qo` 2664:6).
- **Forced question:** if this holds for the whole table, the column of line starts read from the bottom up is written like a word, and the shared order is simply the order of signs in the script.
- **Machine:** a word is written down the margin from the last sign to the first, one sign per line, and read from the bottom up; `read(write(word)) == word`.
- **Count:** the table "before minus after" of neighbouring signs inside words (inner words of lines) against the table "over minus under" of line starts, over all pairs of the frequent line starts; correlation (a mirror gives a negative one). Nulls: 10,000 relabelings of the signs of the vertical table, and line starts dealt with the place kept from the top and from the bottom of the paragraph. For comparison the same against the first signs of neighbouring words along the line (`two_way_track`).
- **Plant:** line starts dealt, with a strength `s` a line starts with a sign that stands before the sign above it inside words.

## Result (ZL / IT)
| margin against | language | r | as low in 10,000 relabelings | z against deals with places (reach of 300) |
|---|---|---|---|---|
| **inside of words** | B | `−0.27 / −0.30` | `528 / 400` | `−1.7 / −2.0` (15, 5) |
| **inside of words** | A | **`−0.06 / −0.08`** | **`3748 / 3463`** | `−0.1 / −0.4` (141, 104) |
| first signs of words along the line | B | `−0.43 / −0.48` | `49 / 14` | `−2.0 / −2.4` (7, 1) |
| first signs of words along the line | A | `−0.14 / −0.20` | `2352 / 1509` | `+0.3 / +0.3` |
| plant "the margin from below is a word", strength 0.25 and 0.5 | B and A | – | median `0`, under 1 % in **10/10** | – |

Strongest pairs inside words and the same down the margin (B, ZL): `dy` 3384:10 / `−2.2`; `qo` 2664:6 / `−2.4`; `ol` 1714:165 / `+0.3`; `ot` 1434:109 / `+1.7`; `chd` 366:29 / `−0.4`; `cho` 360:28 / `+1.1`; `od` 530:106 / `+0.4`. In A: `cho` 1061:27 / `−1.6`; `qo` 657:4 / `+3.0`; `dy` 430:27 / `−1.8`.

## Verdict
1. **FELL (calibrated): the margin read from the bottom up is not written like a word.** In Currier A there is no coupling (`r −0.06 / −0.08`, a third of the relabelings as low), in B a weak one (`4–5 %`), and it is carried only by `dy` and `qo`; the other strong pairs inside words do not go the other way round on the margin. A plant of a quarter strength is always seen by the test, so the null in A is real.
2. The order of line starts is therefore neither the order of signs in a word, nor (apart from a weak trace in B) the order of words along the line, nor the order of items of the drawn wheel (`line_start_ring_walk`).

## Forced condition onward
The shared order `y → d → q → bench` on the margin is **its own** order: it cannot be derived from how signs go in a word or words in a line. A machine for the margin has to get it as a separate piece (a short order of four to five classes), not inherit it from the alphabet. What the classes have in common otherwise than by shape stays open.

## Limits
Only first signs and nine frequent starts; the table inside words from the inner words of the bodies of paragraphs. ZL and IT are not independent. In B the trace of `dy` / `qo` cannot be told from chance of two pairs.
