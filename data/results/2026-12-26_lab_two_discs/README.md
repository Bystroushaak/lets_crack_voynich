# Two discs, prefix and core, one turned per word: a turned prefix leaves the core standing, and B's cores barely repeat

```toml
datum = "2026-12-26"
jmeno = "lab_two_discs"
rodina = "astrolab_lab"
co = "Prefix disc of NP places (B's prefixes of core words dealt to them) and core disc of 17 places (free_homo's pools); Latin `s` = step 0, NP - 1 letters turn the prefix disc by 1..NP-1, the rest turn the core disc by distinct steps; B's ends kept; reader: places of prefix and core, difference to the previous word -> the move -> the letter."
otazka = "If the hand turns either the prefix disc or the core disc per word, does a changed prefix mean a standing core, as B's core repeat (more when the prefix changes) would need?"
mira = "Core repeat = observed / in-line shuffle of whole core words for adjacent words with a core, split by same and different prefix, and the share of prefix changes."
nula = "In-line shuffle of whole core words (as prefix_key/diag.py)."
kontrola = "Round trip on every line, line start = 0, 0; TWO_DISCS with NP = 3, 5, 6."
skript = "data/results/2026-12-26_lab_two_discs/machine.py"
verdikt = "no"
vysledek = "B ZL / IT repeats the core x0.99 / x1.02 with the same prefix and x1.13 / x1.16 with a different one (59 % prefix changes), TWO_DISCS gives x3.14-4.79 with a different prefix (NP = 3), x3.60-3.63 (NP = 5), x4.24-4.41 (NP = 6) and changes the prefix only in 15-38 % of words: it falls."
fakta = []
skripty = ["data/results/2026-12-26_lab_two_discs/machine.py"]
soubory = ["data/results/2026-12-26_lab_two_discs/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_two_discs), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. It loads code of `2026-12-26_lab_prefix_key`.

Anchor: `f85r1.33` `... otar ytar ...` (core `ta` and end `r` stay, the prefix turns `o` -> `y`); `f85r1.15` `okaiin
okal` (prefix and core stay, the end changes); `f66r.54` `qokeody qokeody`, `f85r1.30` `chdy chdy`. prefix_key left
a detail: in B a core repeats next to itself more when the prefix changes (x1.14) than when it stays (x0.98).
Forced: if the hand turns either the prefix disc or the core disc per word, a changed prefix means a standing core.
Machine (`machine.py`, round trip on every line, line start = 0, 0): prefix disc of NP places (B's prefixes of core
words dealt to them), core disc of 17 places (free_homo's pools). Latin `s` = step 0; NP - 1 letters turn the
prefix disc by 1..NP-1, the rest turn the core disc by distinct steps. Reader: places of prefix and core, difference
to the previous word -> the move -> the letter. B's ends kept.

| text | core repeat, same prefix (pairs) | core repeat, different prefix (pairs) | prefix changes |
|---|---|---|---|
| **B ZL / IT** | x0.99 (5040) / x1.02 (5080) | **x1.13 (7195) / x1.16 (7299)** | **59 %** |
| TWO_DISCS NP = 3, s1 / s2 | x0.89 / x1.23 | x3.14 / x4.79 | 36 / 15 % |
| TWO_DISCS NP = 5 | x1.35 / x1.16 | x3.63 / x3.60 | 38 / 36 % |
| TWO_DISCS NP = 6 | x0.99 / x1.05 | x4.24 / x4.41 | 22 / 23 % |

Repeat = observed / in-line shuffle of whole core words (as prefix_key/diag.py), adjacent words with a core.
**Verdict:** **falls.** A turned prefix leaves the core place standing, so neighbours with different prefixes repeat
the core 3-5x chance; B 1.13 / 1.16. The machine also changes the prefix too rarely (15-38 % against 59 %).
**Condition:** with B's 1.13-1.16, the core place stands still in at most ~4-7 % of prefix changes
((1.14 - 1) / (3.1..4.8 - 1)). The core disc turns on almost every word. With free_homo (a letter chain through
the core is 5x too loud; a known advance plus a letter is a fixed key's bigram, 511) the core turns on almost
every word and carries no letter, or not one letter per word.
**Next:** where the letter sits if not in the core: the same repeat and rank tests on the prefix sequence and on
the end sequence (does either behave like a letter chain on a 6- or 10-place disc?).
Limits: Latin only; NP <= 6 (B has 7 prefixes of core words with >= 50 words); prefix and core only, ends kept.
