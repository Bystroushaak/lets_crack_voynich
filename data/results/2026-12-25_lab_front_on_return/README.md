# When the body of a word returns: another copy, the same copy, or just the seam? The alternation of copies fails; every other word returns whole

```toml
datum = "2026-12-25"
jmeno = "lab_front_on_return"
rodina = "astrolab_lab"
co = "Machine ByEarlier(cut, reach): reading gives every word a body and either a front or a mark 'as with the same body `reach` words earlier'; counts how many marks."
otazka = "When the same body returns, does the hand take it 'in alternation' from the next copy on the wheel (a different front more often than the seam gives), write the same word again whole (the same front more often), or know nothing of the earlier word?"
mira = "Pairs with the same body: how many have the same front too, in Currier B, ZL / IT, at distances of 1 to 4 words; bodies of paragraphs, both words of a pair inside a line."
nula = "Fronts dealt among words with the same body after the same last sign of the word before, on the same leaf (keeps bodies in place, the seam and the leaf level); chain: 16 texts written word by word by the word before, judged the same way."
kontrola = "write(read(line)) == line on 1964/1964 (ZL) and 1943/1943 (IT) lines for reach 1 to 4; plants (8 texts): a bare dealt text seen 0/16, 0/16; another copy at share 0.5 seen 8/8, the same copy at 2 words share 0.25 seen 7/8 and 8/8."
skript = "data/results/2026-12-25_lab_front_on_return/machine.py"
verdikt = "partly"
vysledek = "At 2 words 293 / 278 pairs of the same body have the same front in 176 / 161 against 155.5 +- 5.3 / 139.8 +- 5.8 dealt (z +3.9 / +3.7; chains this high 0 / 0 of 16); at 1 word 164 / 160 against 163.0 / 160.2 (z +0.2 / 0.0): the alternation of copies FELL in B, the doubled word is a seam, a trace of whole-word return every other word."
fakta = []
skripty = ["data/results/2026-12-25_lab_front_on_return/machine.py"]
soubory = ["data/results/2026-12-25_lab_front_on_return/run.txt", "data/results/2026-12-25_lab_front_on_return/run_a.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_front_on_return), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

- **Anchor (clean reading):** `f85r1.30` `chdy chdy`, `f66r.67` `shedy shedy`, `f66r.54` `qokeody qokeody` (the body right beside, the same front); `f85r1.3` `qotedy qokchdy otedy`, `f66r.51` `okal okedy qokeedy qokal okedy` (the body a bit further, another front).
- **Forced question:** word = front + body, cut before the first gallows or bench (`qo|kar`, `o|tedy`, `|chdy`). The front is governed by the end of the word before it (the seam). When the same body returns, the hand may (a) take it "in alternation" from the **next copy** on the wheel (the axiom of the hand in `BRIEF.md`), and then it has a different front more often than the seam gives; (b) write **the same word again whole**, and then it has the same front more often; (c) know nothing of the earlier word.
- **Machine:** `ByEarlier(cut, reach)`: reading gives every word a body and either a front or the mark "as with the same body `reach` words earlier". `write(read(line)) == line` on `1964/1964` (ZL) and `1943/1943` (IT) lines for reach 1 to 4. The count is the number of marks.
- **Null:** fronts dealt among words with the same body after the same last sign of the word before, on the same leaf (keeps the bodies in place, the seam and the leaf level). **Chain:** 16 texts written word by word by the word before, judged the same way; `A B A` can be written by the chain itself. Bodies of paragraphs, both words of the pair inside a line.

## Result, Currier B (pairs with the same body -> how many have the same front too; ZL / IT)
| by how many words | pairs | same front | dealt | z | chain (z) | chains this high |
|---|---|---|---|---|---|---|
| 1 | `330 / 325` | `164 / 160` | `163.0 +- 6.7 / 160.2 +- 6.3` | **`+0.2 / 0.0`** | `+0.9 +- 1.2 / +1.5 +- 1.1` | `13 / 15` of 16 |
| **2** | `293 / 278` | **`176 / 161`** | `155.5 +- 5.3 / 139.8 +- 5.8` | **`+3.9 / +3.7`** | `+0.8 +- 1.1 / +0.5 +- 0.9` | **`0 / 0`** |
| 3 | `222 / 224` | `126 / 129` | `117.7 +- 4.8 / 119.0 +- 5.1` | `+1.7 / +1.9` | `+0.4 +- 0.9 / 0.0 +- 0.9` | `1 / 0` |
| 4 | `181 / 179` | `110 / 110` | `107.4 +- 4.2 / 108.3 +- 4.3` | `+0.6 / +0.4` | `+0.1 +- 0.8 / -0.3 +- 0.8` | `6 / 3` |

Odd and even leaves separately, by 2 words: `z +2.1 / +2.5` and `+3.0 / +2.5`; by 1 word everywhere around zero. By 2 words by fronts (ZL, dealt in brackets): `o:o` 23 (17.4), `qo:qo` 39 (33.5), no front 106 (98.1), **`o` -> `qo` only 12 (19.6)**; words: `chedy` 16, `shedy` 14, `qokedy` 11, `ol` 10.
**Plants (8 texts):** a bare dealt text seen `0/16`, `0/16`. Another copy: share 0.5 seen `8/8` (by 1 and by 2 words, `z -6`), share 0.25 `8/8` and `4/8` (by 1), `8/8` and `8/8` (by 2). The same copy by 2 words: share 0.15 gives `+15 / +12` pairs (seen `4/8`, `3/8`), share 0.25 `+24 / +25` (`7/8`, `8/8`); the text has `+20.5 / +21.2`.

## Verdict
1. **FELL in B (calibrated): the alternation of copies at the return of the body.** The text is not on its side, neither right beside nor every other word; planted it would be seen from a quarter share.
2. **HOLDS: the doubled word is a seam.** Right beside, the returned body has exactly the front that the end of the word before it and the leaf give it (`164` against `163.0`). `chdy chdy` is neither a copy nor an exception.
3. **TRACE beyond one step (B, ZL and IT, both halves of leaves): every other word the whole word returns with its front**, in about a fifth of the returns of a body (about 20 pairs in all of B). A one-step chain does not write it. By 3 words only a hint, by 4 nothing.
4. The cut on `q` only: weak (`z +1.9 / +1.5`, above the chain `+1.4 / +1.1`). What carries it is `o` / `qo` / nothing together.
5. **Currier A not evaluable** (`run_a.txt`): the returns are `daiin` and `chol` without a front; a planted copy at share 0.25 (as much as B has) seen `2/8`, at 0.5 `4/8` and `7/8`. The text `-1.6 / -1.3` pairs.

## Forced condition further
The front carries the seam, not the order of copies. But the machine must be able to do one more move: **write the word before the previous one again whole**, not compose it again from the body and the seam. It follows on `F6` (`A B A` 2.6x above the chain), M44 and `return_by_disc`; what is new is that the return takes the front too.

## Limits
I read point 3 off the same table on which I judge it (the hypothesis expected the opposite), and A cannot judge it; the halves of leaves are not an independent sample of the hypothesis. The null inside a leaf swallows part of the effect (small cells leave the front standing), so the share is an estimate from the plant. The chain does not hold the vocabulary of the leaf. The cut before the first gallows or bench is one definition of the front.
