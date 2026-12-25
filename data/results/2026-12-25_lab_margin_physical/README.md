# The step of a line start and the physical line (task 18, point 3): the line above is not counted, neither the page nor a drawing weakens the rule

```toml
datum = "2026-12-25"
jmeno = "lab_margin_physical"
rodina = "astrolab_lab"
co = "The machine of mark_or_word (a line start = a mark + a base, cut E14, checked on every row; data starts.tsv, ZL) used to test four questions: the length of the line above, the first line of a paragraph, the half of the page and a drawing."
otazka = "Does the start of a line continue the steps counted over the words of the line above it, and does the rule of avoiding and of direction weaken down the page, near a drawing or between the first and the second line of a paragraph?"
mira = "Conditional information that the length of the line above (short / middle / long against the median of the page; odd / even) gives about the start below at a given start above, and the matches of the same start under each other against starts dealt with the place in the paragraph kept, with the sum 'over minus under' from the table of the paragraph bodies."
nula = "Lengths dealt among pairs with the same start above (300 deals); starts dealt with the place in the paragraph kept."
kontrola = "A plant of the dependence on length of strength 0.2 (the start below is the next on the wheel after an even line and the previous after an odd line) is seen in 20 of 20 texts, in B and in A."
skript = "data/results/2026-12-25_lab_margin_physical/machine.py"
verdikt = "partly"
vysledek = "The length of the line above says nothing about the start below (z +0.4 / +0.7 in B / A, odd / even +1.1 / 0.0), and the avoiding and the direction do not weaken in the lower half of the page (B 0.76, z +5.4) or near a drawing (B 0.69, z +3.3; A 0.23 of the expected against 0.51 without a drawing), while the first-to-second line pair stays inconclusive on 160 and 76 pairs."
fakta = ["I682"]
skripty = ["data/results/2026-12-25_lab_margin_physical/machine.py"]
soubory = ["data/results/2026-12-25_lab_margin_physical/run.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_margin_physical), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code.

- **Four questions, each against a machine.** `length`: a hand that steps word after word along the line and starts the next line from the place where it stands would give a start that depends on the number of words of the line above it. `first line`: does the rule hold also between the first and the second line of a paragraph? `half of the page` and `drawing`: a habit of the eye might weaken, a machine would not.
- **Machine:** as in `mark_or_word` (a line start = a mark + a base, cut `E14`, checked on every row). Data: `starts.tsv` (ZL).
- **Counts:** `length` = how much the number of words of the line above (short / middle / long **against the median of the page**; odd / even) says about the start below at a given start above (conditional information); null: lengths dealt among pairs with the same start above; plant: with a strength 0.2 the start below is "the next on the wheel" after an even line and "the previous" after an odd line. The others: matches of the same start under each other against starts dealt with the place in the paragraph kept, and the sum "over minus under" from the table of the paragraph bodies.

## Result (ZL)
| what | B | A |
|---|---|---|
| length of the line above (short / middle / long against the page) | `107.3` mbit, dealt `104.0`, **`z +0.4`** (97/300) | `130.8` / `121.8`, **`z +0.7`** (71/300) |
| odd / even number of words | `74.0` / `66.4`, `z +1.1` (49/300) | `73.6` / `73.4`, `z 0.0` |
| plant of dependence on length | seen 20/20 | 20/20 |
| first line → second | 160 pairs, matches 10 against 14.2 (`0.70`, `z −1.4`); direction `z +2.2` (4/300) | 76 pairs, 2 against 3.9 (`0.51`); direction `z −0.4` |
| body, upper half of the page | matches `0.73` of the expected; direction `z +5.9` | `0.36`; `+4.4` |
| body, lower half | `0.76`; `+5.4` | `0.46`; `+5.9` |
| body, a drawing in one of the lines | 139 pairs, `0.69`; direction `+3.3` | **289 pairs, 9 against 39.8 (`0.23`)**; `+3.7` |
| body, no drawing | 1290 pairs, `0.75`; `+7.3` | 601 pairs, 43 against 83.9 (`0.51`); `+6.2` |

## Verdict
1. **FELL: the start of a line as a continuation of the steps over the words of the line above it.** The number of words of the line above says nothing about the start below, neither as a length against the page (`z +0.4 / +0.7`) nor as odd / even (`+1.1 / 0.0`); the planted dependence is seen in 20 of 20 texts. It agrees with M79 from the other side: the margin is not driven by the line and does not drive it.
2. **Trap:** a length with no relation to the page gives falsely `z +3.6 / +2.8`. Sections differ in the length of lines and in favourite starts.
3. **The rule does not weaken down the page** (the upper and the lower half have the same avoiding and direction) **nor near a drawing.** In A the avoiding in lines interrupted by a drawing is, on the contrary, twice as strong (`0.23` against `0.51`).
4. **First line of a paragraph → second:** avoiding similar to the body (`0.70`, `0.51`), but inconclusive on 160 and 76 pairs (in B the direction holds weakly too, `4/300`).

## Forced condition onward
The step on the margin knows nothing from the line above itself except its first sign: not its length, not its parity, not a drawing in it. It is the rule "look at the sign above yourself", the same at the top and at the bottom of the page. Together with `margin_by_hand` (the order is shared by hands, the strength is not) and `mark_when_needed` (hand 1 sticks a mark at a collision), the margin of the prose is **a visible rule of the scribe over a shared order of signs**, not a carried state of the wheel.

## Limits
Only ZL. The stronger avoiding near a drawing in A may be a kind of page (herbal), not the drawing itself; I did not separate them. Length in the number of words, not in signs or millimetres.
