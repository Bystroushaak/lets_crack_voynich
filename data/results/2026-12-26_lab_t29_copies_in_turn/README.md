# Task 29, step 1: one letter per word and four copies. Alternation "first, second, third, fourth" falls on two lines, the copy by the seam does not

```toml
datum = "2026-12-26"
jmeno = "lab_t29_copies_in_turn"
rodina = "astrolab_lab"
co = "A machine with three rules for choosing the copy, each starting the line again: `per_letter` (each letter has its own counter), `stay` (the same, but with the same letter twice in a row the hand stands), `seam` (the copy is chosen by the last sign of the previous word, as M89 found)."
otazka = "If a letter lies on one sign of the row, that sign stands four times on ring 2 and each copy gives its own word, does the hand alternate the copies, so that the same word twice means that the hand stood twice on the same copy?"
mira = "Share of the same word right beside, every other word and every fourth word, for the three rules and for Currier B ZL / IT."
nula = "Latin text in B's line lengths written by the three rules."
kontrola = "Reversible on 2449/2449 lines of Latin in B's line lengths; the reader checks that the copy matches the rule."
skript = "data/results/2026-12-26_lab_t29_copies_in_turn/machine.py"
verdikt = "partly"
vysledek = "`per_letter` writes the same word beside, every other word and every fourth word in 0 %, 0 % and 0 % and `stay` in 2.57 %, 0.01 % and 0 %, while Currier B ZL / IT has 0.91 / 0.92 %, 1.20 / 1.12 % and 1.02 / 1.05 %; `seam` gives 0.85 %, 2.08 % and 1.86 % and fits both shapes and the order `every other word more often than beside`."
fakta = []
skripty = ["data/results/2026-12-26_lab_t29_copies_in_turn/machine.py"]
soubory = ["data/results/2026-12-26_lab_t29_copies_in_turn/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/opus_astrolab/2026-12-26_t29_copies_in_turn), author opus_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `probes.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor (clean reading):** `f66r.70` `keody chdy keody`, `f66r.54` `qokeody qokeody`; further `f66r.67` `shedy shedy`, `f66r.68` `daiin daiin`, `f85r1.30` `chdy chdy`, `f85r1.32` `or eeodaiin or`.
- **Forced question:** a letter lies on one sign of the row, that sign stands four times on ring 2, each copy gives its own word (RemoteFox's idea of 15 Dec 2026, a paraphrase: turn the wheel to the letter and take the copies in alternation, first, second, third, fourth). The same word twice means the hand stood twice on the same copy.
- **Machine, three rules for choosing the copy, each starts the line again:** `per_letter` (each letter has its own counter), `stay` (the same, but with the same letter twice in a row the hand stands), `seam` (the copy is chosen by the last sign of the previous word, as M89 found). The reading checks that the copy matches the rule. Reversible on `2449/2449` lines of Latin in B's line lengths.

| | the same word right beside | every other word | every fourth word |
|---|---|---|---|
| `per_letter` (Latin) | **0 %** | **0 %** | 0 % |
| `stay` (Latin) | 2.57 % | **0.01 %** | 0 % |
| `seam` (Latin) | 0.85 % | 2.08 % | 1.86 % |
| Currier B ZL / IT | 0.91 / 0.92 % | 1.20 / 1.12 % | 1.02 / 1.05 % |

A counter over the words of the line (not for each letter separately) is period 4 and B does not have that (M49). Astra's `1234` (I525, I530) was another reading, over `q`.

## Verdict
1. **FELL: the alternation of copies for each letter.** The word could not return before the hand has gone through all four copies. `keody chdy keody` stands on a clean page.
2. **FELL even with "stand on repetition":** `qokeody qokeody` passes, `keody chdy keody` does not.
3. **HOLDS so far: the copy is chosen by the end of the previous word.** It gives both shapes and the order "every other word more often than beside", like B. The measure is coarse, the words here are only marks.

## Next step
A `seam` machine with the true wheel: which endings send to which quarter and what words the four copies of the same sign give. Then a key search on Latin (power), then `f85r1 -> f66r`.

## Limits
It holds only where the word determines the place on the wheel unambiguously. When the same word stands at several copies of the same sign, the alternation cannot be recognized from the words. When it stands at different signs, the reader needs the counters to know what it reads. The table is artificial and 68 words are few against the vocabulary of B.
