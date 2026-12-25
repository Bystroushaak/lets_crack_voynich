# Copies in rotation (task 03): does the gallows change when the same rest of a word returns in a line?

```toml
datum = "2026-12-24"
jmeno = "lab_copies_in_rotation"
rodina = "astrolab_lab"
co = "Machines in which every letter has four copies on the row and the writer takes them in turns (rotation of 2 or 4), takes the nearest one, or a random one; the word is the copy (gallows) plus the letter (rest), and the reader takes the letter from the rest."
otazka = "When the same rest of a word returns in a line, is the gallows changed, as a rotation of copies would require?"
mira = "Share of pairs of gallows words up to 6 words apart in a line (first and last word left out) with the same gallows, above the same share with the gallows dealt among the gallows words of the line, separately for pairs with the same rest and with different rests; difference = same minus different."
nula = "The gallows of the gallows words dealt among their places in the line (500 deals)."
kontrola = "Latin letters written by the machines, 10 texts and 200 deals per row, seen = under 1 % of the deals: strong rules are seen (rotation of 2 at strength 1.0 in 10 of 10, nearest in 10 of 10), weak ones are not (strength 0.15: 0 to 1 of 10), so only a strong rule can be judged."
skript = "data/results/2026-12-24_lab_copies_in_rotation/machine.py"
verdikt = "no"
vysledek = "Difference (same minus different rest) +0.024 / +0.031 (ZL / IT, z +2.12 / +2.56) against -0.2 to -0.4 expected for a rotation; outside first lines of paragraphs +0.003 / +0.010; nearest copy +0.22 expected, +0.02 found."
fakta = []
skripty = ["data/results/2026-12-24_lab_copies_in_rotation/machine.py"]
soubory = ["data/results/2026-12-24_lab_copies_in_rotation/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_copies_in_rotation), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f85r1.5` `t|chedy k|chedy qodaiin olk|eedy oraiin olshedy ok|chy k|edy t|edy t|dam`: the same rest stands twice in a row twice (`chedy`, `edy`) and each time the gallows is swapped. The row stands on the wheel four times, a letter has four copies; the gallows would say which copy was taken (RemoteFox, 15 Dec 2026 (translated): "I would go in turns, first, second, third, fourth").
- **Machines (round-trip `8 233 / 8 233` letters of `folded17` for all):** `rotation of 2` and `rotation of 4`: every letter has a pointer to its next copy, the writer takes the copy under the pointer and moves it on (with strength `h`, otherwise a random copy); word = copy (gallows) + letter (rest), the reader takes the letter from the rest. `nearest`: the nearest copy from where the disc stands (the same letter twice = the same copy). `no memory`: a random copy.
- **Measure:** pairs of words with a gallows up to 6 words apart in a line (first and last word left out); share of pairs with the same gallows above the same share with the gallows dealt within the line, separately for pairs with the **same rest** and with **different rests**; `difference` = same minus different (rotation: below zero, nearest copy: above zero).

## Calibration (10 texts, 200 deals, seen = under 1 %)
Difference (same minus different rest) at strength `1.0 / 0.3 / 0.15`: `rotation of 2` `-0.428 / -0.037 / -0.010` (`z -21.3 / -2.2 / -0.6`, seen `10 / 4 / 0` of 10); `rotation of 4` `-0.222 / -0.020 / -0.009` (`10 / 1 / 1`); `nearest` `+0.220 / +0.010 / +0.019` (`10 / 0 / 1`); `no memory` `-0.006` (`0`). The test sees only a strong rule (at least about half of the uses); a weak rotation is **not evaluable**.

## Result on Currier B (500 deals; ZL / IT)
| rest | lines | pairs same / different | same rest | different rest | difference | z |
|---|---|---|---|---|---|---|
| all after the gallows | all | 1 296 / 11 787 | +0.026 / +0.031 | +0.002 / -0.000 | **+0.024 / +0.031** | +2.12 / +2.56 |
| all after the gallows | without first lines of paragraphs | 1 037 / 8 029 | +0.006 / +0.012 | +0.003 / +0.002 | +0.003 / +0.010 | +0.20 / +0.77 |
| without the run of `e` | all | 1 898 / 11 185 | +0.016 / +0.021 | +0.002 / -0.000 | +0.014 / +0.021 | +1.48 / +2.11 |
| without the run of `e` | without first lines of paragraphs | 1 512 / 7 554 | -0.007 / +0.001 | +0.005 / +0.004 | -0.012 / -0.003 | -1.09 / -0.24 |

Neighbours with the same rest (the case `kedy tedy`, 417 / 403 pairs): `+0.027 / +0.043` above the deals, so the same gallows rather more often.

## Verdict
**FAILED** as a rule: when the same rest of a word returns in a line, the gallows is not alternated (the difference would be `-0.2` to `-0.4`, it is `+0.02`, outside first lines of paragraphs zero). **FAILED** also the strong "same letter = nearest, so the same copy" (`+0.22` against `+0.02`). Both swaps on `f85r1.5` are single cases, not a procedure.

## Forced condition onward
The choice of the gallows is not a function of the rest of the word and the memory of the hand, neither as an alternation of copies nor as the nearest copy: the rest of the word says nothing about the gallows, neither singly (`0.047 b`) nor in a pair. The gallows is a choice next to the letter, not a pointer to its copy. It follows M44/M45 (neon2): a change of the neighbour exists, but it is not a controlled alternation by the rest.

## Limits
Only a strong rule (see calibration); there are 1 300 to 1 900 pairs with the same rest; the null deals the gallows in the line regardless of the rest; eight views. Seen and not judged: the second next use of the same rest has a different gallows rather more often (`-0.01` to `-0.05`, 150 to 340 pairs).
