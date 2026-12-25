# Discs in turn (task 03), CORRECTED: "two clocks" of the hand's memory did not survive against a word chain

```toml
datum = "2026-12-24"
jmeno = "lab_discs_in_turn"
rodina = "astrolab_lab"
co = "A disc of 68 places (the row of 17 four times); the hand goes to the nearest of four copies of the letter from where the disc stands and writes the kind of the word, the quarter and the letter; two discs (every kind of word has its own) against one disc for all words."
otazka = "If words with a gallows stem and words with a ch/sh stem come from two discs, does each disc stand still until it is used again, so that the agreement of near words falls with every further word of the same kind between them?"
mira = "Pairs of words of the same kind up to 6 words apart inside a line (first and last word left out), agreement of the mark (which gallows, or kind of bench) and of the length of the run of e; two slopes: per use (with each further word of the same kind between them, at the same distance) and per word (with each word of distance more, at the same number of words of the kind between)."
nula = "The marks and runs of the words of one kind dealt among their places in the line (500 deals)."
kontrola = "Latin letters written by both machines, 10 texts and 200 deals, seen = under 1 %; two discs seen 10 / 10 / 8 of 10 per use and one disc 10 / 10 / 7 per word at strengths 1.0 / 0.3 / 0.15; a text with no memory, only the slope along a line from M35, gives z -0.1 to -0.4, seen 0 to 1 of 10 (passed); the null inside a line does not hold the seam, and the word chain of the correcting run 2026-12-24_clock_null_check reproduces the run-of-e slope."
skript = "data/results/2026-12-24_lab_discs_in_turn/machine.py"
verdikt = "no"
vysledek = "Per word, run of e of gallows words z -4.45 / -4.27 (0/500) and per use, which gallows z -3.28 / -2.99 (0/500, 2/500) in ZL / IT, but a stateless word chain gives the run-of-e memory (-0.0140 +- 0.0039 per word, manuscript -0.0133) and the gallows memory is not proven; two discs as a condition does not hold."
fakta = []
skripty = ["data/results/2026-12-24_lab_discs_in_turn/machine.py"]
soubory = ["data/results/2026-12-24_lab_discs_in_turn/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_discs_in_turn), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f66r.53` `shdy qotedy chdy chedy qotedal chcpheor ykady dar qotey kolar`, `f85r1.5` `... okchy kedy tedy tdam`. Words with a gallows stem and words with a `ch`/`sh` stem take turns (`I429`, `I444`), and near words share the gallows and the length of the run of `e` (`B3`, `I394`). If the classes were two discs, each would stand until used again.
- **Machine:** a disc = 68 places (the row of 17 four times); the hand goes to the nearest of the four copies of the letter from where the disc stands (with strength `h`, otherwise a random copy) and writes the class, the quarter and the letter. `two discs`: every class of words has its own disc. `one disc`: one disc for all words. Round-trip `18 247 / 18 247` letters of `folded17` for both.
- **Measure:** pairs of words of the same class up to 6 words apart inside a line (first and last word left out), agreement of the mark (which gallows / kind of bench) and of the length of the run of `e`. Two slopes: **per use** = by how much the agreement falls with each further word of the same class between them at the same distance (two discs); **per word** = with each word of distance more at the same number of words of the class between (one state). Null: marks and runs dealt among the words of the class in the line.
- **Calibration (10 texts, 200 deals, seen = under 1 %):** `two discs` per use `z -11.6 / -6.6 / -3.7` (seen `10 / 10 / 8` of 10 at strength `1.0 / 0.3 / 0.15`), per word `-0.9 to -2.0`; `one disc` per word `z -11.0 / -6.1 / -3.1` (`10 / 10 / 7`), per use at strength `0.3` and `0.15` only `-1.4 / -0.4`. A text without memory, only with the gradient along a line from M35 (`t` +1.9 points/word, long run -0.9): `z -0.1 to -0.4`, seen `0-1/10`. Strength `0.15` gives neighbours `+0.034` above the deals, the manuscript has `+0.023`.

## Result on Currier B (ZL / IT, 500 deals; "low" = deals that fall as low)
| pairs | property | per use | per word |
|---|---|---|---|
| words with a gallows | which gallows | **`z -3.28` (0/500) / `-2.99` (2/500)** | `-0.99` / `-1.20` |
| words with a gallows | length of the run of `e` | `-0.33` / `-0.49` | **`z -4.45` (0/500) / `-4.27` (0/500)** |
| same, only gallows or bench between | which gallows | `-1.78` (24/500) / `-1.90` (12/500) | `-2.11` / `-1.60` |
| same | length of the run of `e` | `-0.10` / `-0.05` | `-2.53` (4/500) / `-3.04` (0/500) |
| without first lines of paragraphs | which gallows | `-1.83` (15/500) / `-1.95` (15/500) | `-0.64` / `-0.72` |
| without first lines of paragraphs | length of the run of `e` | `-0.30` / `-0.20` | `-4.68` (0/500) / `-4.37` (0/500) |
| words with a bench | `ch`/`sh`/`cXh` | `-0.06` / `+0.19` | `-0.99` / `-0.96` |
| words with a bench | length of the run of `e` | `+0.48` / `+0.37` | `-1.98` (12/500) / `-2.21` (7/500) |

## Verdict (corrected by the check `2026-12-24_clock_null_check`)
1. **A memory of the length of the run of `e` that fades with every word: a word chain without state gives it as well** (word chain `-0.0140 ± 0.0039` per word, manuscript `-0.0133`). It is a one-step link from word to word, not a part of a machine. The pure machine "every class has its own disc" for the run of `e` still **FAILS**.
2. **A memory of the choice of the gallows that fades with the next word with a gallows: not proven.** The word chain has it rather per word (`-0.0076` per use, `-0.0111` per word), the manuscript the other way round (`-0.0137`, `-0.0032`); the difference is `1.5-2` deviations per use and `2-4` per word, but the lines of the chain have no composition of their own. Outside first lines of paragraphs the effect was below the gate of 1 % anyway.
3. Valid unchanged: the run of `e` of words with a gallows and of words with a bench is not a common memory (`+0.007 / +0.003` against `+0.023`).

## Forced condition onward
"Two clocks" as a condition on the machine **does not hold**. What remains: one common disc for both classes of words does not fit (point 3), and memories along a line have to be measured against a word chain.

## Limits
The effects are small (agreement `+0.02`); the null inside a line does not hold the seam, so it is not enough on its own; the classes of words are an axis of the builder.
