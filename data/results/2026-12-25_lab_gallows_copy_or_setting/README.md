# Does `k` against `t` hold because the hand copies the last gallows, or because a setting holds under the text? The setting fell: the slow tail is the same word nearby again

```toml
datum = "2026-12-25"
jmeno = "lab_gallows_copy_or_setting"
rodina = "astrolab_lab"
co = "Two reversible machines: CopyLast (the hand writes the gallows it wrote last, with some share; carries nothing beyond the page) and SlowSetting (a `k` / `t` setting held under the text, changed by a schedule, which the gallows obeys with some share)."
otazka = "Is the run of the same gallows over lines (`f85r1.14-16`, five `k` in a row over three lines) a shift of one setting or a slowly changing vocabulary (the open point of I394)?"
mira = "Words with a bare `k` or `t` in the body of a paragraph in reading order; for distances 1 to 12 of such words the number of pairs with the same gallows; `far` = sum over distances 2 to 12; also only over pairs of different words."
nula = "`rank` (dealing in the body among gallows of the same rank in the line, keeps the clock I680 and the paragraph share) and `chain` (the same rewritten with CopyLast at a share that gives the text its distance 1)."
kontrola = "write(*read(signs)) == signs, B 465/465 and 461/461 bodies, A 234/234 and 239/239; plants on the `rank` dealing, strength matched to distance 1 of the text; every plant goes through the same estimate and chain as the manuscript."
skript = "data/results/2026-12-25_lab_gallows_copy_or_setting/machine.py"
verdikt = "partly"
vysledek = "Between different words the text at distances 2 to 12 has nothing above a copy of the last gallows (111 and 85 of 300 in B; 137 and 82 of 300 in A) while a planted SlowSetting is seen 8/8 and 8/8; over all pairs the text is above the chain (1 and 0 of 300), carried by the same word standing nearby again (z +3.5 right beside, +2.4 / +2.3 every other word): the setting held four lines or 48 words FELL in B, CopyLast at about 0.07 HOLDS."
fakta = []
skripty = ["data/results/2026-12-25_lab_gallows_copy_or_setting/machine.py"]
soubory = ["data/results/2026-12-25_lab_gallows_copy_or_setting/run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_gallows_copy_or_setting), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor:** `f85r1.14-16` (clean reading): `darar sheedy keody` / `qokeeodain chey okaiin` / `shoiin qokar okar`, five `k` in a row over three lines. `I394` left open whether it is a shift of one setting or a slowly changing vocabulary.
- **Two machines, both reversible** (`write(*read(signs)) == signs`, B 465/465 and 461/461 bodies, A 234/234 and 239/239): `CopyLast`: the hand writes with some share the gallows it wrote last; it carries nothing beyond the page. `SlowSetting`: a setting `k` / `t` is held under the text, changes by a schedule (every second line, every fourth, every 48 words) and the gallows obeys it with some share.
- **Count:** words with a bare `k` or `t` in the body of a paragraph in reading order; for distances 1 to 12 of such words the number of pairs with the same gallows. Nulls: `rank` (dealing in the body among gallows of the same rank in the line, keeps the clock `I680` and the share of the paragraph) and `chain` (the same rewritten with `CopyLast` at a share that gives the text distance 1). `far` = sum over distances 2 to 12. The same also only over pairs of **different words** (words are dealt together with the gallows).
- **Plants** on the `rank` dealing, strength matched to distance 1 of the text; every plant goes through the same estimate and chain as the manuscript.

## Result (z; ZL / IT; in A a plant after 48 words seen 8/8 and 7/8, after 4 lines 3/8; with bench gallows in B 136 and 106 of 300)
| text | lag 1 | lag 2 | lag 3 | lag 4 | lag 6 | `far` against `chain` |
|---|---|---|---|---|---|---|
| **B**, all pairs, against `rank` | **`+5.8 / +5.9`** | `+2.0 / +2.2` | `+1.7 / +1.4` | `+1.5 / +1.5` | `+0.3 / +0.4` | |
| **B**, all pairs, against `chain` | `+0.1 / +0.1` | `+2.4 / +2.2` | `+2.1 / +1.9` | `+2.1 / +2.0` | `+0.9 / +0.9` | **1 and 0 of 300** |
| **B**, the same word again, against `rank` | `+3.5 / +3.5` | `+2.4 / +2.3` | `+0.9 / +0.2` | `+1.3 / +0.9` | `+0.3 / +0.1` | |
| **B**, different words, against `chain` | `-1.8 / -1.9` | `+0.7 / +0.5` | `+1.0 / +1.0` | `+0.9 / +1.0` | `+0.2 / +0.3` | **111 and 85 of 300** |
| **A**, different words, against `chain` | `-1.3 / -1.1` | `+0.9 / +0.6` | `-0.2 / +0.3` | `+0.4 / +0.3` | `+0.6 / +1.1` | 137 and 82 of 300 |
| plant `CopyLast` (0.07), B, different words | `-0.7 / -0.7` | `-0.3 / -0.3` | `-0.3 / -0.2` | `-0.6 / 0.0` | `-0.2 / -0.5` | seen 0/8 and 0/8 |
| plant `SlowSetting` after 4 lines (0.34), B | `-0.8 / -0.7` | `+3.9 / +4.6` | `+3.0 / +3.9` | `+2.7 / +2.7` | `+1.3 / +1.6` | **seen 8/8 and 8/8** |
| plant `SlowSetting` after 48 words (0.36), B | `-0.8 / -0.6` | `+4.4 / +4.8` | `+3.7 / +4.1` | `+3.4 / +3.9` | `+2.2 / +3.5` | **seen 8/8 and 8/8** |

## Verdict
1. **FELL in B (calibrated): a `k` / `t` setting held four lines or 48 words,** which would carry a memory of the gallows. Between different words the text at distances 2 to 12 has nothing above a copy of the last gallows (111 and 85 of 300). In A the setting after 48 words falls (137 and 82 of 300; plant 8/8 and 7/8).
2. **The slow tail exists, but it is a word, not a setting:** over all pairs the text is above the chain (1 and 0 of 300), and all of it is carried by the same word standing nearby again (`z +3.5` right beside, `+2.4 / +2.3` every other word). This decides the open point `I394`: a slowly changing vocabulary, not a shift of a setting.
3. **HOLDS: `CopyLast`** with a share of about `0.07` (B) and `0.06` (A): the hand knows of the gallows only the last one written.
4. **Not evaluable:** a setting held for only two lines (plant between different words 1-2/8), in A even four lines (3/8).

## Forced condition further
Not even with gallows is anything carried under the text. Together with the margin (`step_or_turning_disc`) and the lengths (`M95`): every tie in the text is one visible step back, plus the repetition of a whole word. A machine whose state cannot be read from the last written word has no support in the text. The clock in the line (`I680`) and the share of the paragraph are in the null and are not decided here.

## Limits
The strength of the setting is matched so that it would carry the whole distance 1; a setting of half the strength beside the copy need not be seen. A setting constant over the whole paragraph is in the null. Only bare `k` / `t`, word = exact transcription. ZL and IT are not independent.
