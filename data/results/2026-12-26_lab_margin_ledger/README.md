# margin_ledger: where the writing ends, half of the words with a run of `e` are missing and they stand there in no other form; only `am` belongs to the right margin

```toml
datum = "2026-12-26"
jmeno = "lab_margin_ledger"
rodina = "astrolab_lab"
co = "Machine MarginRule(inside -> margin), in which the last word of a line may be written with another ending (edy -> dy, l -> ly, l -> ldy, aiin -> am and others), one flag per line, read both ways for 32 rules on 2413/2413 (ZL) and 2405/2405 (IT) lines."
otazka = "Do the missing words with a run of e stand at the margin in another form, is it only the shortness of the last word, or does it belong to the line break, and which forms belong to the right margin?"
mira = "The share of endings at the penultimate and the last place; a mixture (EM) of the last words of one form against the words that each rule would write from the words inside the lines; the count of words with a run of e against the same lengths dealt from the penultimate place; three places where the writing ends (before a drawing in a line, the last word of a line, the last word of a paragraph)."
nula = "The last words dealt again from words of the same length of the penultimate place, and the words of the same length from the inside of the lines for the three places where the writing ends."
kontrola = "The same code on the penultimate place as a check and plants on the words of the penultimate place (for example holes dy 0.52 of 0.46, ly and ry 0.69 and with the mixtures 0.35-0.38 of 0.50, am family 0.90, plant half left out z -14.6 / -12.7)."
skript = "data/results/2026-12-26_lab_margin_ledger/machine.py"
verdikt = "partly"
vysledek = "In Currier B (ZL / IT) the words with a run of e are 11.0 / 10.8 % of the last places against 23.7 +- 0.8 / 22.3 +- 0.9 % with the same lengths dealt (z -15.8 / -13.1), of the missing 19.1 / 18.5 points at most 2.9 / 2.8 are found in a shorter form at the margin, while -ly, -ry are words in -l, -r with y added (0.81 / 0.79) and am stands for the family a (0.69)."
fakta = ["I685"]
skripty = ["data/results/2026-12-26_lab_margin_ledger/machine.py"]
soubory = ["data/results/2026-12-26_lab_margin_ledger/run.txt"]
data_v_gitu = true
vyplneno = "26 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-26_margin_ledger), author fable_astrolab, 26 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor (clean reading):** f85r1, the lines inside paragraphs end `chckhdy otam` (.2), `otchdy ols` (.4), `shody` (.13), `olky` (.15), `qokchdy dy` (.20), `otchy okam` (.29); the last lines of paragraphs `shedy` (.6), `okedy` (.22), `ykchedy` (.25), `otchedy` (.35): in `-edy` 4 of 9 against 4 of 26. **What was done before:** the loss of `-edy`, `-ey` on the last word lies in the tables (`line_end_hand1`, D16), nobody tried it; M35 ends with the third place from the end; `margin_form` tried `am` only against the cut at `y` and `dy`.
- **Machine `MarginRule(inside -> margin)`:** the last word of a line may be written with another ending (`edy -> dy`, `l -> ly`, `l -> ldy`, `aiin -> am`, ...), one flag per line; both ways for 32 rules on `2413/2413` (ZL) and `2405/2405` (IT) lines. `timeout -s KILL 90 python3 -B data/results/2026-12-26_lab_margin_ledger/machine.py --reading zl|it` (`run.txt`).
- **Counts:** (1) the share of endings at the penultimate and the last place; (2) a mixture (EM): the last words of one form against the words that each rule would write from the words inside the lines, the same at the penultimate place as a check of the same code, plants on the words of the penultimate place; (3) the last words dealt again from words of the same length of the penultimate place; (4) three places where the writing ends (the word before a drawing in a line, the last word of a line, the last word of a paragraph; from `box.sources`), against words of the same length from the inside, plant "half left out".

## Result, Currier B (ZL / IT; lines inside paragraphs, in % of lines)
| ending of the word | penultimate place | last place | end of paragraph |
|---|---|---|---|
| with a run of `e` (`edy`, `eedy`, `ey`, `eey`) | `30.1 / 29.3` | **`11.0 / 10.8`** | `24.4 / 23.9` (the place before it `24.8 / 26.1`) |
| `aiin`, `ain`, `air`, `ar` | `30.2 / 31.2` | `13.3 / 13.3` | – |
| `al`; `ol`; `or` | `6.5 / 6.4`; `4.6 / 5.0`; `2.7 / 3.1` | `6.3 / 6.3`; `4.9 / 5.0`; `2.5 / 2.3` | – |
| `am`; `ly` + `ry`; bare `dy`; bare `y`; other | `1.5`; `0.9 / 1.1`; `6.1`; `8.6 / 8.8`; `8.9 / 7.4` | `17.3 / 17.4`; `8.4 / 8.9`; `9.8 / 9.7`; `11.1 / 11.0`; `13.5 / 13.0` | – |

| form at the margin: rule | weight at the margin | at the penultimate place | plant (found of the inserted) |
|---|---|---|---|
| bare `-dy`: the run of `e` left out | `0.017 +- 0.017 / 0.012 +- 0.014` | `0.016 / 0.000` | `0.52 of 0.46`, `0.65 of 0.63` |
| bare `-dy`: `dy` added after `-l`, `-r` (`oldy`, `ldy`, `daldy`) | **`0.245 +- 0.035 / 0.194 +- 0.028`** | `0.036 / 0.007` | `0.46 of 0.54`, `0.61 of 0.69` |
| bare `-y`: left out `e`, `ee`, `d`, `ed` (the sum only) | `0.299 +- 0.038 / 0.323 +- 0.052` | `0.115 / 0.159` | `0.47 of 0.45`, `0.59 of 0.62` |
| `-ly`, `-ry`: `y` added after `-l`, `-r`; `d` as `l`, `r`; run of `e` as `al`, `ar` | **`0.810 +- 0.047 / 0.785 +- 0.045`**; `0.000`; `0.000` | – | `0.69` (in the mixtures `0.35-0.38` of `0.50`); `0.72`; `0.92` |
| `-am`: the family `a`; `ol`, `or`; the cut at `y`; the cut before a run of `e` | `0.69`; `0.08 / 0.10`; `0.012`; `0.014 +- 0.016 / 0.020 +- 0.015` | – | `0.90`; `0.75`; `0.61`; `0.88` (with the family `0.39` of `0.50`) |
| other endings: without the final `y`; `m` in place of `y` | `0.000`; `0.000` (own `0.82 / 0.80`: `lo`, `dl`, `ols`, `ro`) | `0.000`; own `0.45 / 0.62` | `0.48 of 0.56`; `0.43 of 0.54` |

- **Length:** the last word has `4.57 / 4.50` signs, the penultimate `5.06 / 5.11`, the last word of a paragraph `5.48 / 5.42`. With the same lengths dealt from the penultimate place there would be `23.7 +- 0.8 / 22.3 +- 0.9` % words with a run of `e`, there are `11.0 / 10.8` (z `-15.8 / -13.1`; the plant "half left out" z `-14.6 / -12.7`); at 5 signs `18.5` against `39.8` %, at 6 `21.3` against `39.9`. **Behind the break (no plant, description):** the first word of the next line has a run of `e` in `28.3 / 29.4` %, the second in `36.0 / 36.7` %; the lines before such a word are not shorter (z `+1.7 / +1.5`). **Three ends of writing** (words; signs; with a run of `e` / same length from the inside; z; plant of the half; `am`; bare `dy`; `ly` + `ry`), ZL: before a drawing `200`; `4.36`; `12.0 / 22.1 +- 2.7`; `-3.8`; `-3.9`; `2.5`; **`22.0`**; `9.0` · end of a line `1807`; `4.59`; `10.9 / 25.0 +- 0.9`; `-15.6`; `-13.4`; **`17.0`**; `9.8`; `8.5` · end of a paragraph `425`; `5.51`; `25.4 / 34.6 +- 2.2`; `-4.2`; `-7.9`; `6.6`; `8.2`; `6.8`. IT the same (z `-3.7`, `-15.6`, `-4.1`). Before a drawing bare `dy` stands 11 times of 200 (inside lines `0.5` %).

## Verdict
1. **FELL (calibrated):** the missing words with a run of `e` stand at the margin in a shorter form: of `19.1 / 18.5` points at most `2.9 / 2.8` are found (bare `-y` above the level of the penultimate place `2.3 / 2.1`, the cut into `am` `0.5`, bare `-dy` `0.2`). **FELL (calibrated):** it is only the shortness of the last word: the length explains `30 -> 24` %, the rest down to `11` % it does not. **FELL (calibrated, my hypothesis from the course of the run):** the loss belongs to the break of the line. The same half is missing before a drawing in the middle of a line and about a quarter at the last word of a paragraph, which is long (`5.5` signs), so the raw share `24 %` hid the loss.
2. **HOLDS:** `-ly`, `-ry` are words in `-l`, `-r` with `y` added (`0.81 / 0.79`); a fifth to a quarter of the bare `-dy` at the margin is the same thing with `dy`; `am` stands for the family `a` (`0.69`) and is not a cut of a word with a run of `e`.
3. **CORRECTIONS:** the growth of the family `a` along the line is not new (`I95`, M35); in `form_or_filler` I did not find it in the facts by an error of searching. `-ol`, `-or` have no step at the last place in B (`+0.3 / 0.0` and `-0.2 / -0.8`), they diminish smoothly along the line; `A30` and `A33` measure the end against the mean of the inside.
- **Forced condition:** where the writing ends (a drawing in a line, the right margin, the end of a paragraph), the hand writes another word than elsewhere: shorter, and with a run of `e` more rarely than its length gives (at a drawing and at the margin a half, at the end of a paragraph about three quarters). In another form those words are not there and they do not move behind the break; "the same words, another form" is thus enough only for the families in `-l`, `-r`, `-n` (`+y`, `+dy` at all three ends, `am` only at the right margin). **New hypothesis:** bare `-dy` before a drawing (`22 %`) and `am` at the margin (`17 %`) are the same step in two forms; `am` is the one after which nothing follows in the line. Test: the stems of bare `-dy` before a drawing against the stems of the family `a` by the same mixture (200 words, the strength first by a plant).
- **Limits:** endings and stems by EVA signs; for bare `-y` the plant separates only the sum of the rules; the "other" endings are from `0.8` of the word outside the vocabulary of the inside; ZL and IT are not independent; Currier A not measured.
