# Check of the clocks and memories along a line: make-up of the lines and the word chain (corrects `drift_clock`, `e_ladder`, `discs_in_turn`, M60, M61)

```toml
datum = "2026-12-24"
jmeno = "lab_clock_null_check"
rodina = "astrolab_lab"
co = "A check of the claim that something changes along a line with the number of gallows words before a word (k to t, long run of e, ending -edy) and that the hand's memory has two clocks: the same fit on a text with the gallows words dealt inside their lines, and on chain texts that have the seam and no state."
otazka = "How much of the slopes found along a line is the make-up of the lines and a one-step word-to-word link (the seam), not a clock or a memory of the hand?"
mira = "Slopes of the share of k/t, of long runs of e and of the ending -edy, in points of share per gallows word before / per other word before, at places w2 to w-3 of lines of seven and more words (5 580 ZL / 5 549 IT words); memories of discs_in_turn counted by its own code."
nula = "The same fit on 40 texts with the gallows words dealt inside their lines (should give zero), and on 30 chain texts per row in which every next word is drawn from the words that follow a word with the same last sign, or the same word, or from all words."
kontrola = "The dealt text gives zero when the mean of the line is taken off (for example t +2.84 against -0.05 +- 0.79) but not with the (folio, line length) means of M60 (t +1.21 +- 0.31 / -0.67 +- 0.35); the chain texts give the -edy slope in full and the long run and the memories largely."
skript = "data/results/2026-12-24_lab_clock_null_check/machine.py"
verdikt = "no"
vysledek = "-edy on a gallows -2.67 against chain by last sign -2.30 +- 0.50 (z -0.7); long run on a gallows -3.79 against chain by whole word -2.21 +- 0.65 (z -2.4, IT -1.3); t on a gallows +2.84 against chain by whole word +1.17 +- 0.80 (z +2.1)."
fakta = []
skripty = ["data/results/2026-12-24_lab_clock_null_check/machine.py"]
soubory = ["data/results/2026-12-24_lab_clock_null_check/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_clock_null_check), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

## What is checked

- **What is checked:** the claim that something changes along a line with the number of words with a gallows before a word ("gallows clock": `k` to `t`, a long run of `e`, the ending `-edy`) and that the memory of the hand has two clocks. Counted words: `k`/`t` at places `w2..w-3` of lines of seven and more words (5 580 ZL / 5 549 IT), slopes in points of share per gallows word before / per other word before.
- **Check 1, make-up of the lines:** the same estimate on the text with the gallows words dealt inside the line (should give zero). The estimate with the means of `(folio, line length)` from M60 gives for `t` `+1.21 ± 0.31 / −0.67 ± 0.35`, for `-edy` `+0.76 / −0.75`; the estimate with the mean of the line gives zero. In agreement with M61.
- **Check 2, word chain:** a text without state and without position in the line. The first word of a line from the first words, every next one from the words that follow, in the book, a word with the same **last sign**, or the **same word**. A word ending in `-y` has a gallows after it more often (52 to 58 % against 35 to 40 %) and words in `-y` are the ones with a long run of `e`, so a word after which more gallows words come in the line is a chosen kind of word. What the chain shows is that choice, not a clock.
- **Check 3:** the memories of `discs_in_turn` by its own code on the same chains.

## Estimate inside the line: manuscript against chains (30 texts; ZL, IT in brackets)

| property | manuscript | chain by last sign | z | chain by whole word | z |
|---|---|---|---|---|---|
| `-edy`, on a gallows | `−2.67` (`−2.44`) | `−2.30 ± 0.50` (`−2.35 ± 0.72`) | `−0.7` (`−0.1`) | `−2.29 ± 0.69` (`−2.47 ± 0.69`) | `−0.6` (`0.0`) |
| `-edy`, on another word | `+2.86` (`+3.04`) | `+2.66 ± 0.83` (`+2.78 ± 0.79`) | `+0.2` (`+0.3`) | `+2.55 ± 0.96` (`+2.83 ± 0.90`) | `+0.3` (`+0.2`) |
| long run, on a gallows | `−3.79` (`−3.68`) | `−1.40 ± 0.65` (`−1.46 ± 0.85`) | `−3.7` (`−2.6`) | `−2.21 ± 0.65` (`−2.45 ± 0.98`) | `−2.4` (`−1.3`) |
| long run, on another word | `+2.39` (`+2.52`) | `+1.55 ± 0.63` (`+1.57 ± 0.76`) | `+1.3` (`+1.2`) | `+2.34 ± 0.80` (`+2.70 ± 0.94`) | `+0.1` (`−0.2`) |
| `t`, on a gallows | `+2.84` (`+2.43`) | `+0.19 ± 0.83` (`+0.23 ± 0.70`) | `+3.2` (`+3.1`) | `+1.17 ± 0.80` (`+1.33 ± 0.60`) | `+2.1` (`+1.8`) |

Memories (`discs_in_turn`, slope of agreement per use / per word; ZL): run of `e` manuscript `−0.0015 / −0.0133`, chain by whole word `−0.0103 ± 0.0051 / −0.0140 ± 0.0039`; choice of gallows manuscript `−0.0137 / −0.0032`, chain by whole word `−0.0076 ± 0.0042 / −0.0111 ± 0.0036` (IT `−0.0065 ± 0.0029 / −0.0099 ± 0.0017`).

## Verdict

1. **`-edy` "ticks with the gallows" (M61): all seam.** The chain by last sign gives the same.
2. **Long run of `e` "is used up by gallows and returned by other words" (`drift_clock`): mostly seam.** The chain by whole word gives the returning by other words in full, the loss by 60 %; above the chain `z −2.4` remains (IT `−1.3`), so not shown. The imbalance of neighbours from `e_ladder` is the same selection (the first member of the pair has an above-average run, the second an ordinary one).
3. **`k` to `t` on a gallows:** the last sign does not give it, the chain by whole word gives half; above the chain `z` about `+2`. Weak, not shown.
4. **Memory of the run of `e` "per word":** the chain by whole word gives the same. **Memory of the gallows "per use":** the chain has it rather per word; the manuscript differs in the right direction by `1.5 to 2` deviations per use and `2 to 4` per word, but the chain lines do not have their own make-up, so I do not judge it.

## Forced condition for what follows

Every slope or memory along a line must be measured with the mean of the line taken off **and against the word chain**. What the chain by whole word gives alone is not a state of the machine: it is a one-step link of word to word, that is, the seam.
