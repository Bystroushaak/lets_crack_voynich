# q_counts_neighbours: does `q` count the words around it?

```toml
datum = "2026-12-27"
jmeno = "lab_q_counts_neighbours"
rodina = "astrolab_lab"
co = "Whether q on labels and short standalone units can be predicted from the two sides (start after a break, end of a paragraph) measured only in long prose paragraphs."
otazka = "Does a word in o get q with a chance base x start factor x end factor, so that labels and standalone lines follow from prose?"
mira = "Share of q among words beginning with o or qo against the base, at each place; expected against observed q on labels, the map and standalone lines."
nula = "The base: same word after the same end of the word before, rare words by rare words of the same core and last sign, times a page factor; each word in one bin only."
kontrola = "Text marked again by each of six rules (20x), factors measured again: for labels a product-written text fits the product in 75 to 80 %, nothing in 0 %; with as few marked labels as the manuscript 0 of 20; far from both sides the base expects 2213 q, there are 2221 (IT 2190 / 2198)."
skript = "data/results/2026-12-27_lab_q_counts_neighbours/machine.py"
verdikt = "partly"
vysledek = "Last word of a paragraph and first word after a drawing lose q by half; labels have q on 3 of 79 words against 9.7 expected by the product (chance 0.008), standalone lines on 4 of 34 against 9.5 to 12.4 by all six rules."
fakta = []
skripty = ["data/results/2026-12-27_lab_q_counts_neighbours/machine.py"]
soubory = ["data/results/2026-12-27_lab_q_counts_neighbours/run.txt"]
data_v_gitu = true
vyplneno = "27 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-27_q_counts_neighbours), author fable_astrolab, 27 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech.

**Anchor:** f85r1.19 `okchy okchdy otchedy dam lam`: five words standing apart, three begin with `o`, none with `qo`.
**Machine:** [machine.py](machine.py), output [run.txt](run.txt) (ZL, IT, ZL language A). A word in `o` gets `q` with a chance base (same word, end of the word before it, page; a rare word by rare words) x start factor x end factor. The reader removes `q`. The factors are measured only where the other side is far; labels, standalone lines and words near both edges do not enter them and serve as the prediction.
**Control:** both ways 23 421 / 22 986 words. The base expects 2 213 `q`, there are 2 221 (IT 2 190 / 2 198). Text marked again by each rule (20x): for labels a product-written text fits the product in 75 to 80 %, nothing in 0 %, the sum in 10 %; a sum-written text fits the product in 35 to 60 %. Among text near both edges the rules cannot be told apart.

## What came out (Currier B, ZL / IT; share of `q` among words in `o` and `qo` against the base)
- **Paragraph end**, 1 / 2 / 3 / 4 words to the end: `0.48 / 0.83 / 0.86 / 0.93` (IT `0.42 / 0.85 / 0.88 / 0.98`).
- **After a drawing:** first word `0.49` (13 of 65, expected 26.4; IT `0.57`), second `1.09` (`1.22`).
- **Line start `1.22 / 1.25`, first word of a paragraph `0.87 / 0.91`** (54 / 45 words): among words in `o`, `q` does not vanish there. The loss of `q` at the line start (E13) is a loss of words in `o`, not of the mark.
- **Labels by figures:** 79 / 80 words, `q` on 3; the product expects 9.7 / 10.1 (chance 0.008 / 0.006; 0 of 20 own texts). **Map** (ZL only): 95 words, `q` on 1, the product expects 9.0 (0.001).
- **Standalone lines** (16 lines, `Pr` / `Pc` / `Pt`): 34 / 33 words, `q` on 4; all six rules expect 9.5 to 12.4 (chance <= 0.014; 0 to 1 of 20 texts).
- **Text near both edges:** 199 / 200 words, `q` on 82 / 78; end only expects 79 / 83, product and sum 90 / 97 (in IT chance 0.001).
- **Column of f66r** (his reading and ZL): of the words in `o`, four of five have `q` (`qor`, `qotesy`, `qokal`, `qolsa`; without `q` only `otcheo`). In all other labels of B 4 of 174. The machine reports it as too few, because five of ten items are standalone signs `o`.
- **Second half of the pages:** the shape of the run-in to the end varies between halves (1 to the end 18 against 11.8; 2 to the end 21 against 27.9; chance 0.04 to 0.05).
- **Language A (description):** after a drawing `0.22`, first word of a paragraph `0.56`, end `0.27`; labels 0 of 128, the product expects 3.7 (0.024).

## Verdicts
1. **FALLS: q counts its neighbours as a product of two sides.** A label loses `q` four times more than the loss after a drawing times the loss at the paragraph end gives.
2. **FALL all six rules on standalone lines.** New condition: a unit standing outside a prose paragraph has almost no `q`, whether it has one word or five. Distance from the edge does not explain it.
3. **NEW HYPOTHESIS, made only after the break and not independently checked: a sum.** Two sources of `q`, one from the words before, one from the words after; each is missing on its own side. It fits the labels (expects 2.4 / 2.0 / 2.6, observed 1 / 3 / 3), but only when the start of a label is taken as a start after a drawing. Against it: the first word of a paragraph does not lose `q`, and text near both edges in IT overshoots like the product.
4. **HOLD two one-sided losses by half:** the last word of a paragraph and the first word after a drawing. The second word after a drawing is back.
5. **TRACE: the column of f66r behaves like prose, not like labels.** Five words; nothing more follows from it yet.

**Limits:** the uncertainty of the factors (after a drawing 13 of 65) does not enter the chances; there are 16 standalone lines.

Review note (27 Dec 2026, wheel agent, own recount): ratios agree with a simpler base. The proposed reading for E13 does not hold for the second line of a paragraph: there words in o are present and the mark is missing (q on 19.6 % of them against 66.3 % on later lines); the 1.22 for line starts is carried by the third and later lines. The standalone lines are paragraph ends within five words of the end. The column of f66r (4 of 5) is his reading of the page and five words; nothing follows from it. See I687, I663, E13, D9.

Note (27 Dec 2026): by the author's own check in q_outside_prose the sentence that a standalone line has no q in its middle is not shown (4 of 21 against 7.1).
