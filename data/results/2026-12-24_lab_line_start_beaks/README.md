# Line start: beaks taken in turns, or only "do not start like the line above"? The latter

```toml
datum = "2026-12-24"
jmeno = "lab_line_start_beaks"
rodina = "astrolab_lab"
co = "Machine Beaks(p), both ways: a line start is a RETURN (the sign its beak showed last in the paragraph) or a NEW sign, with p = 2, 3, 4 as an axis."
otazka = "Do line starts come from beaks taken in turns (a line starts like the line p above), or does the plain rule 'two neighbouring lines do not start alike' already write the table?"
mira = "Share of pairs of lines of one paragraph d lines apart with the same first sign, minus the exact expectation when the starts are dealt inside the paragraph (first lines of paragraphs left out)."
nula = "Chains over lines that keep the composition of every paragraph: starts in a new order drawn only by which pairs like to stand one under the other, strength fitted so that the chain avoids the line above as much as the text (-4.99 / -5.08 against -4.98 / -5.09)."
kontrola = "Beaks(p) planted into the chains at 10 % of lines shows z +5 to +5.7 at its own period, so the test sees it; the chain from the table of the whole book fails as a null (avoids the line above three times less than the text), so the fitted chain was used."
skript = "data/results/2026-12-24_lab_line_start_beaks/machine.py"
verdikt = "no"
vysledek = "Beaks with period 3 or 4 fell (agreement 3 and 4 lines down at chain level: z +0.2 / -0.1 and +0.3 / +0.5); period 2 undecided, more likely no: excess +5.0 / +4.8 points against chain +3.4 / +3.5, z +1.6 / +1.3."
fakta = []
skripty = ["data/results/2026-12-24_lab_line_start_beaks/machine.py"]
soubory = ["data/results/2026-12-24_lab_line_start_beaks/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_line_start_beaks), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** line starts down the page up to `f85r1`: `p y t o t r | p d q d | p t r d q | …`, after `f66r`: `p s y sh q y d | t d q sh q o | …`. Neighbouring lines almost never start alike, every other line sometimes does (`t o t`, `q sh q`, `d q d`).
- **Forced question:** the first sign of a line avoids the sign above it (`I46`, `I670`) and two lines lower there is a weak excess (`I46`). Direction 6 (a slow ring that goes on from line to line) and a hand taking the beaks in turns would write that: beak `line number mod p` keeps the sign it showed last time. But the plain rule "two neighbouring lines do not start alike" writes the same (an alternative left open in `I670`): avoiding the line above by itself makes a match every other line.
- **Machine `Beaks(p)`, both ways:** the start of a line is a RETURN (the sign its beak showed last in the paragraph) or a NEW sign; `write(read(x)) == x` on `418/418` (ZL) and `413/413` (IT) paragraphs; `p = 2, 3, 4` as an axis.
- **Count:** pairs of lines of one paragraph `d` lines apart (first lines of paragraphs left out), the share with the same first sign minus the exact expectation when the starts are dealt inside the paragraph.
- **Control:** a chain over lines that keeps the composition of the paragraph: the starts of the paragraph in a new order, drawn only by which pairs like to stand one above the other; the strength is fitted so that the chain avoids the line above as much as the text (`-4.99 / -5.08` against `-4.98 / -5.09`). Plants: `Beaks(p)` planted into the chains, 10 % of lines.

## Result (points above the deal in a paragraph; 200 chains; ZL / IT)
| lines apart | pairs | manuscript | chain over lines | z | reach | plant of the same period, z |
|---|---|---|---|---|---|---|
| 1 | 1509 / 1490 | `-4.98 / -5.09` | `-4.99 ± 0.59 / -5.08 ± 0.59` | `0.0 / 0.0` | fitted | - |
| **2** | 1091 / 1077 | **`+5.01 / +4.79`** | `+3.39 ± 1.03 / +3.47 ± 1.03` | **`+1.6 / +1.3`** | 11/200, 23/200 | `+6.1 / +6.0` |
| 3 | 805 / 792 | `+0.92 / +0.87` | `+0.65 ± 1.27 / +1.00 ± 1.24` | `+0.2 / -0.1` | 82, 118 | `+5.6 / +5.7` |
| 4 | 608 / 595 | `+2.00 / +2.06` | `+1.55 ± 1.30 / +1.30 ± 1.45` | `+0.3 / +0.5` | 69, 70 | `+5.7 / +5.0` |
| 5-6 | 473, 384 | `+1.7 / +1.5` | `+0.9 / +1.2` | `+0.5 / +0.2` | - | - |

## Verdict
1. **FELL: beaks taken in turns line by line with period 3 or 4** (a beak keeps its sign). The match 3 and 4 lines lower is at chain level; planted at 10 % of lines it lights up at `z +5` to `+5.7`.
2. **Period 2 undecided, more likely no:** the excess every other line (`+5.0` points) is two thirds a side effect of avoidance (the chain gives `+3.4`); the rest is `z +1.6 / +1.3`.
3. **TRAP:** a chain drawn from the table of the whole book avoids the line above three times less (`-1.7`) than the text (`-5.0`), because paragraphs have favourite starts and the table mixes them in. Against it the match every other line came out falsely at `z +4.0 / +3.4`.

## Forced condition further
The start of a line remembers **only the nearest** line above, and negatively. A slow ring carrying state over two or more lines is not visible in the first sign of a line: for direction 6 this means that at the start of a line there is neither a reset to a common start (that would give a match, not avoidance), nor a carried state with a period; what is left is a step "somewhere other than last time".

## Limits
Only the first sign of a line (column 0) and only language B; plant strength 10 %, a weaker alternation (below about 4 % of lines) the test does not see. Sign = first sign with benches as one sign. Paragraphs of two body lines do not contribute.
