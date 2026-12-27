# Does the end of a paragraph come back inside paragraphs too? No: `q` does not thin out before words that look like the start of a paragraph

```toml
datum = "2026-12-27"
jmeno = "lab_ends_inside_paragraphs"
rodina = "astrolab_lab"
co = "Whether the thinning of q three words before the end of a paragraph (run q_needs_a_follower) comes back inside paragraphs before words that look like the start of a paragraph, i.e. words with a bare gallows in front."
otazka = "Is a word with a bare gallows inside a line the start of a unit that closes like a paragraph, so that q thins out before it?"
mira = "Share of words with q in front at one, two and three words before a marker inside a line (bare t/k, p/f, q, o + gallows, bench in front), against the null."
nula = "Words from inside lines after the same end and bench of the previous word, of the same length, with the same last two signs and the same bench (what the seam passes to the next word)."
kontrola = "10 texts with the seam alone (next word drawn from followers of the same end and bench), before a word with a bare gallows: z -0.2 / -0.4, -0.3 / -0.2, -0.5 / -0.2 (spread 0.7 to 1.5). The same text with unit ends written by the machine: -6.0 / -5.4, -2.8 / -2.8, -2.4 / -2.2. Passed."
skript = "data/results/2026-12-27_lab_ends_inside_paragraphs/machine.py"
verdikt = "no"
vysledek = "The end of a paragraph does not come back before words with a bare t/k inside a line (planted -6.0 / -5.4, seen -0.2 / -0.9); a trace before p/f inside a paragraph (31 / 29 words, z -2.7 / -2.2, one of fifteen cells); the apparent stretches of q are a share of the page (corrected during front_stretches)."
fakta = []
skripty = ["data/results/2026-12-27_lab_ends_inside_paragraphs/machine.py"]
soubory = ["data/results/2026-12-27_lab_ends_inside_paragraphs/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_ends_inside_paragraphs), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Anchor:** f85r1.6 and f85r1.7: a paragraph ends `... qokeey chor ol shedy`, the next begins `pchedy`; inside lines the same page writes `tchedy kchedy` (f85r1.5) and `kedy tedy`. The first words of paragraphs of B begin with a bare gallows in 86 % (`p`/`f` 56 %, `t`/`k` 29 %; 480 / 478 paragraphs). Follows `q_needs_a_follower` (`q` thins out three words before the end of a paragraph).

**Machine:** `WindDown`: the message is words without `q`; the writer marks the wanted words, but three words before the end of a unit it leaves the mark out with the frequencies from paragraph ends (keeps `0.36 / 0.71 / 0.76`); the reader drops `q`. `read(write(x)) == x` on 1,343 / 1,336 lines.

**Control (ZL / IT):** null = words from inside lines after the same end and bench of the previous word, of the same length, with the same last two signs and the same bench (what the seam passes to the next word). 10 texts with the seam alone (next word drawn from followers of the same end and bench), before a word with a bare gallows: `z -0.2 / -0.4`, `-0.3 / -0.2`, `-0.5 / -0.2` (spread 0.7 to 1.5). The same text with unit ends written by the machine: `-6.0 / -5.4`, `-2.8 / -2.8`, `-2.4 / -2.2`. Passed.

| marker inside a line (count ZL / IT) | `q` on the word right before, % (z) | two before, z | three before, z |
|---|---|---|---|
| `t`/`k` in front (555 / 498) | 10.5 against 10.6 (-0.2) / 11.6 against 12.6 (-0.9) | -0.8 / -1.0 | -2.9 / -1.9 |
| `p`/`f` in front (31 / 29) | 3.2 against 15.2 (-2.7) / 6.9 against 17.4 (-2.2) | -1.6 / -1.3 | -0.0 / -0.3 |
| `q` in front (2,163 / 2,146) | 22.6 against 21.4 (+2.2 / +1.9) | +3.0 / +3.0 | +2.7 / +2.6 |
| `o` + gallows (1,603 / 1,610) | 20.4 against 22.0 (-2.6 / -2.4) | -1.6 / -2.5 | -1.7 / -1.4 |
| bench in front (2,708 / 2,672) | 25.0 against 24.0 (+2.2 / +1.3) | +0.2 / +0.7 | +0.3 / -0.7 |

1. **FALLS (calibrated):** the end of a paragraph does not come back before words on `t`/`k` inside a line (planted `-6.0 / -5.4`, seen `-0.2 / -0.9`). A word with a bare `t`/`k` inside a line is not the start of a unit that would end like a paragraph.
2. **TRACE:** before 31 / 29 words on `p`/`f` inside a paragraph (outside the first line) `q` has one / two words (`z -2.7 / -2.2`). A small sample and one of fifteen cells.
3. **It is not a stretch, it is the page (corrected during `front_stretches`):** two and three words before a word with `q`, `q` is more frequent (`27.6` against `25.6`, `z +3.0 / +3.0`; `+2.7 / +2.6`), before a word on `o` + gallows rarer (`-2.6 / -2.4`). The null here draws from the whole language B; with a null from the same page that agreement disappears.
4. **Currier A:** the test has no power there (planted `-2.5`), there are 13 words on `p`/`f` inside a paragraph.

**What follows:** the thinning of `q` three words before the end belongs to the end of a paragraph (and perhaps to the places before `p`/`f`), not to the places before ordinary words with a bare gallows. A paragraph closes as a whole; other units inside it do not carry this sign, or the word with a bare gallows does not mark them.

**New hypothesis:** the front `qo` against `o` has a slow state that is set to `o` before the end of a paragraph. Test: does the front `qo` / `o` hold over two and three words even with the same body of the word? It fell in the run `front_stretches`.

**Limits:** the start marker is only the form of the first word of a paragraph; unit ends not followed by a bare gallows are not seen by the test. 15 cells, `z` not corrected for their number. ZL and IT are not independent.
