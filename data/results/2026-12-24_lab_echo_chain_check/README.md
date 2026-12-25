# Check of the two-word echo window (M44, M45) with a chain of words: the return of the core every other word is real, the inertia of the ending is the seam

```toml
datum = "2026-12-24"
jmeno = "lab_echo_chain_check"
rodina = "astrolab_lab"
co = "Check of the echoes of M44 and M45 (neon2) above a shuffle inside the paragraph, with the counts of M45 and its own split of a word, on the manuscript and on chain texts that have no memory beyond one word."
otazka = "Do the echoes of M44 and M45 (rare bodies of words returning 1 and 2 words later, the same core with another ending every other word, the same ending with another core next to it) survive a control in which clocks along a line are made by the seam alone?"
mira = "Share of pairs of words of one line, 1, 2 and 3 words apart, that match in the given way, in points above the mean of the same share after the words of every paragraph are shuffled (8 shuffles); chains: mean and spread of 10 texts."
nula = "Chain texts: the same paragraphs and line lengths, the first word of a line drawn from the first words of lines, every next word drawn from the words that follow the same word in the book (whole word) or a word with the same last sign."
kontrola = "The control is the chain text itself, no machine is written; the chain by whole word does not reproduce the core returning every other word (+1.29 against +0.52 +- 0.21, z +3.7) but reproduces the inertia of the ending at distances 2 and 3 completely; the author notes the distance 1 column cannot be compared with the chain."
skript = "data/results/2026-12-24_lab_echo_chain_check/machine.py"
verdikt = "partly"
vysledek = "Same core with another ending 2 words apart +1.29 (IT +1.29) against +0.52 +- 0.21 (+0.55 +- 0.14) in the chain, z +3.7 (+5.3); rare body again at 2 +0.47 against +0.13 +- 0.08, z +4.4 (IT +2.0); same ending with another core at 2 and 3 is given by the chain entirely (z +0.2 and +0.1)."
fakta = []
skripty = ["data/results/2026-12-24_lab_echo_chain_check/machine.py"]
soubory = ["data/results/2026-12-24_lab_echo_chain_check/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_echo_chain_check), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **What is checked:** M44 and M45 (neon2) above the shuffle inside the paragraph: rare bodies of words return 1 and 2 words later and not 3; a word with the same core and another ending returns every other word, next to it hardly; the same ending with another core is most frequent right next to it. `clock_null_check` showed that "clocks" along a line can make the seam by themselves, hence the same check here.
- **Control:** the counts of M45 with its own split of a word (`me_col`, `is_edit_dist_1` from its machine) on the manuscript and on **chain texts**: the same paragraphs and line lengths, the first word of a line from the first words, every next one from the words that follow the same word in the book (`by whole word`) or a word with the same last sign. The chain has no memory beyond one word; whatever it shows 2 and 3 words apart arises from steps of one. No machine is written here.

## Result (points of share above the shuffle inside the paragraph, 8 shuffles; chain: mean ± spread of 10 texts; ZL, IT in brackets)
| match | distance | manuscript | chain by whole word | z |
|---|---|---|---|---|
| **same core, other ending** | 2 | **`+1.29`** (`+1.29`) | `+0.52 ± 0.21` (`+0.55 ± 0.14`) | **`+3.7`** (`+5.3`) |
| same core, other ending | 3 | `+0.64` (`+0.64`) | `+0.27 ± 0.24` (`+0.15 ± 0.13`) | `+1.5` (`+3.8`) |
| same core, other ending | 1 | `+0.23` (`+0.01`) | `+0.01 ± 0.17` (`+0.02 ± 0.13`) | `+1.3` (`−0.1`) |
| **rare body again** | 2 | **`+0.47`** (`+0.29`) | `+0.13 ± 0.08` (`+0.13 ± 0.08`) | **`+4.4`** (`+2.0`) |
| rare body again | 3 | `+0.12` (`+0.09`) | `0.00 ± 0.10` (`−0.01 ± 0.08`) | `+1.2` (`+1.3`) |
| words differing by one sign | 2 | `+0.71` (`+0.70`) | `+0.42 ± 0.11` (`+0.40 ± 0.11`) | `+2.7` (`+2.7`) |
| words differing by one sign | 3 | `+0.46` (`+0.25`) | `+0.03 ± 0.06` (`+0.03 ± 0.10`) | `+6.7` (`+2.2`) |
| same ending, other core | 2 | `+0.54` (`+0.58`) | `+0.50 ± 0.13` (`+0.62 ± 0.17`) | `+0.2` (`−0.2`) |
| same ending, other core | 3 | `+0.11` (`+0.25`) | `+0.08 ± 0.21` (`+0.01 ± 0.17`) | `+0.1` (`+1.4`) |

The chain by the last sign gives around zero everywhere at distances 2 and 3 (see `run.txt`).

## Verdict
1. **HOLDS against the chain (ZL+IT):** the return of the **same core with another ending every other word** (`+1.29` against `+0.5`), the echo of rare bodies every other word, and twins differing by one sign even 3 words apart. That is memory over more than one word; a one-step chain does not make it. The core of the M44/M45 finding survived the control (and with it `F6`, `I429`, `I444`: the alternation of word classes).
2. **It is the seam:** the inertia of the **ending** (same ending, other core) at distances 2 and 3 is given by the chain by whole word entirely. The ending does not "hold" across two words, it just chains twice in a row.

## Forced condition onward
In a line there is a memory of the **core** (the kind of word) one word further, which is not the seam: after a word of another kind, the core of the word before it returns. The ending of a word has no such memory.

## Limits
The distance 1 column cannot be compared with the chain: the chain copies the real neighbouring pairs, but its paragraphs have no vocabulary of their own, so the shuffle inside the paragraph gives it a lower base (its excesses are inflated; for distances 2 and 3 this goes against the conclusion, not for it). Only 8 shuffles and 10 chains; the split of a word and the "rare body" are definitions of M45. **Correction of 24 Dec (`return_by_disc`):** the counts here also take the first lines of paragraphs and the edges of lines. On bodies and inner words the return of the core every other word is above the chain at `z +2.4 / +3.1` (not `+3.7 / +5.3`), in Currier A none.
