# At the right margin a third of the cores is missing and does not return; weaker before a drawing and at the paragraph end, where `q` is missing too

```toml
datum = "2026-12-26"
jmeno = "lab_core_at_stop"
rodina = "astrolab_lab"
co = "I685 broken down by parts of the word: the core (first cluster of gallows and benches), the run of e, and q in front, at the places where writing stops."
otazka = "Is the loss of words with a run of e at the stops of writing a missing core, a missing run, or a word with a part left out?"
mira = "Share of words with a core, share with a run of e among words with a core, share with q in front among words with a core, at each place of the line."
nula = "The same number of words dealt from inside lines, and dealt with the same lengths; plant: dealt words with a step applied to half of the words it takes."
kontrola = "Plants calibrated for the line end (core left out: e in coreless words z +31; core and run left out: q in front z +7); before a drawing the q trace has a plant of only +2, not judgeable."
skript = "data/results/2026-12-26_lab_core_at_stop/machine.py"
verdikt = "partly"
vysledek = "Before the right margin and a drawing in a line 45 % of words have no core against 23 % inside (z -22.4 / -25.0 at the line end); the coreless words there are not cored words with the core left out; the paragraph end has the core in 75 % of words against 85 / 84 % for words of the same length (z -6.7 / -5.6) and lacks q in front (7.5 / 6.2 % against 23.5)."
fakta = ["I686"]
skripty = ["data/results/2026-12-26_lab_core_at_stop/machine.py"]
soubory = ["data/results/2026-12-26_lab_core_at_stop/run.txt"]
data_v_gitu = true
vyplneno = "26 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_core_at_stop), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

- **Anchor:** `f85r1.5` `tchedy kchedy qodaiin olkeedy oraiin olshedy okchy kedy tedy tdam` ends with a word with a gallows and no `e`; `f85r1.19` `okchy okchdy otchedy dam lam` with two words without a core. `margin_ledger` (`I685`): words with a run of `e` are halved at the stops of writing and do not stand there in another form. Nobody had broken it down by parts of the word.
- **Not looked up in the facts:** the lookup was stopped, the author did not do it herself. It may overlap an older fact.
- **Machine `StopStep`, both ways:** at a stop of writing the hand writes a word with one part left out: `run` (`e+`), `core` (first cluster of gallows and benches; the run stays), `core and run`. `read(write(x)) == x` on `7822/7822`, `12991/12991`, `12991/12991` words when the reader is given the part left out; without it the word is not restored.
- **Count:** words at the place against the same number of words dealt from inside lines (`z`) and dealt with the same lengths (`z` in brackets). Plant = dealt words with the step on half of the words it takes.

## Result, Currier B (ZL / IT); inside lines `77.4 / 78.7 %` of words have a core

| place | words | with a core, % | run of `e` in words with a core, % | `q` in front in words with a core, % |
|---|---|---|---|---|
| inside (dealt) | – | 77.4 / 78.7 | 58.8 / 58.7 | 23.4 / 23.4 |
| last but one in the line | 1807 / 1799 | 75.9 / 76.9, `z -1.4 / -1.9` | 53.1 / 51.5, `-4.4 / -5.2` | 23.9 / 23.9 |
| **before a drawing** | 200 / 194 | **55.5 / 55.2, `z -7.1 / -7.7`** (`-2.7 / -2.4`) | 32.4 / 31.8, `-7.1` (`-4.6 / -4.4`) | 19.8 / 19.6 |
| **last in the line** | 1807 / 1799 | **54.5 / 53.5, `z -22.4 / -25.0`** (`-16.4 / -15.8`) | 35.2 / 34.5, `-17.3 / -17.7` (`-13.8 / -14.2`) | 19.7 / 19.9, `-3.3` (`-0.4`) |
| last in the paragraph | 425 / 433 | 75.3 / 74.8, `z -1.1 / -2.0` | 53.4 / 52.8, `-2.0` | **7.5 / 6.2, `z -7.3 / -7.1`** |
| after a drawing | 198 / 191 | 76.8 / 77.0, `z -0.3 / -0.6` | 58.6 / 60.5 | 10.5 / 12.2, `-3.8 / -3.0` |
| first in the line | 1786 / 1776 | 65.7 / 67.9, `z -11.2 / -11.5` | 68.9 / 70.1, `+7.5 / +8.2` | 19.0 / 19.1, `-3.9` |

- **Traces of the steps, last in the line** (seen / dealt, `z`; plant `z`): run of `e` in words without a core `1.3 / 4.6`, `-3.2` (`core` `+31`); `q` in front in words without a core `3.0 / 8.9`, `-4.1` (`core and run` `+7`; the last-but-one place has the same `-4.1`); run in words with a core (`run` `-21`). Before a drawing the `q` trace has a plant of only `+2`.
- **Most frequent last words without a core:** `am` 36, `ol` 33, `oly` 31, `dy` 26, `al` 22, `dal` 20, `daiin` 20, `dam` 19, `y` 19, `ldy` 16; before a drawing `dy` 11, `oly` 5. Inside: `aiin`, `ol`, `ar`, `daiin`, `dal`, `al`.
- **Sections and pages (ZL, inside to last in the line):** Balneo `77.6 -> 49.6`, Herbal B `73.3 -> 53.0`, Stars `78.5 -> 59.4`, `f66r` `80.8 -> 61.5` (26 lines); **`f85r1` `69.9 -> 65.4` (26), 25 of 32 in the clean reading: the anchor page does not carry the loss.**
- **Currier A (ZL, description only):** inside `74.1`; last in the line `54.9` (`z -12.3`), before a drawing `59.1` (`-7.8`), last in the paragraph `58.7` (`-4.3`, 138 words), after a drawing `71.7`, first in the line `70.6`. Run in words with a core `37.4 -> 19.5 / 20.1`.

## Verdict

1. **HOLDS (description, B and A, three sections):** the last word of a line has no core in 45 % against 23 % inside, even against words of the same length (`z -16`). It is not a fall along the line (last-but-one `76 %`), it is one word. Before a drawing in B it is mostly the shortness of the word (same lengths `z -2.7 / -2.4`). The cores do not return: after a drawing `77 %`, first word of a line `66 %`.
2. **`I685` has two halves:** the loss of words with `e` (`46 -> 20 %`) is half the missing core and half the missing run in words that have a core (`59 -> 35 %`).
3. **FALLS (calibrated, line end):** words without a core at the margin are not cored words from which the hand left out the core and kept the front. Neither a run of `e` nor `qo` is left of them. They are the same coreless words as inside (`ol`, `al`, `dal`, `daiin`) in their margin form, and bare ends (`am`, `dy`, `y`). Before a drawing not judgeable.
4. **CORRECTION (assessment by the wheel agent; it stood in the table and I overlooked it):** the paragraph end does not keep the core. Its words are long (5.5 signs) and against words of the same length they have a core in `75 %` against `85 / 84` (`z -6.7 / -5.6`). Special there is only `q` in front: `7.5 / 6.2 %` against `23.5`.
5. **TRACE (about 60 words):** before a drawing `t` among `k` and `t` is `17 / 15 %` against `34` (`z -3.3 / -3.8`).

**Forced condition:** whether a word gets a core is not decided by the open text, because that knows nothing of the margin and the drawing. A machine with the letter in the core reads, before an obstacle, another distribution of letters than elsewhere. Either a word with a core and one without are interchangeable for the reader, or the last word before an obstacle carries no message. The first word of a line shows the same from the other side (`66 %`).

**New hypothesis:** words with a core and without one are two sources on the wheel, and before an obstacle the hand reaches for the shorter. Test: stems of last words without a core against stems of coreless words inside (the mixture from `margin_ledger`), and the regularity of when the hand switches source inside a line.

**Limits:** core by a plain pattern, run = `e` anywhere in the word; the steps leave the front in place; the condition assumes that the word is given before the place (plain line wrapping does not explain it: first words of lines have fewer cores, not more); lines of 4 or more words; ZL and IT are not independent.

Review note (26 Dec 2026, wheel agent, own recount): the paragraph end does lose the core when compared with words of the same length (z -6.3); points 1 and 4 above hold for q only. Before a drawing the loss in B is mostly word shortness (same length z -2.0 to -3.6), stronger in A. See I686.
