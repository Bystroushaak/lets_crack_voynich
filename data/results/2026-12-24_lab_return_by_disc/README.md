# Return of the core: another touch on the same disc, or a window of two words? Neither; and "A B A'" is written by the seam itself

```toml
datum = "2026-12-24"
jmeno = "lab_return_by_disc"
rodina = "astrolab_lab"
co = "Three machines (Discs, Window, Skip) that can write the return of the core every other word, differing in what stands between the words, each run both ways with write(read(line)) == line on 1964/1964 (ZL) and 1943/1943 (IT) lines."
otazka = "Is the return of the core every other word another touch on the same disc (one disc per kind of word) or a window of two words, or is it written by the chain of words alone?"
mira = "Share of 'same core, different ending' (M45 cut) among pairs of inner words of the same kind, by distance and by number of words of the same kind between, on paragraph bodies, in points over the deal."
nula = "A deal inside the paragraph among the inner places of the same kind."
kontrola = "16 chains of words with no memory past one word (z against the chains) and plants of every machine at 4 % of words: the plants light up (z +3.2 to +5.5), so the control passed; kinds are an axis (one kind, bench, gallows, four classes)."
skript = "data/results/2026-12-24_lab_return_by_disc/machine.py"
verdikt = "no"
vysledek = "The disc that holds the core for the next word of its kind is not above the chain on any axis of kinds (z +0.1 / 0.0 in the 'next word of its kind' cell); the Skip machine sits in B inside a line (z +3.2 / +3.3, about 2 % of words) but did not show on two unseen sets of pairs (across the line break, Currier A)."
fakta = []
skripty = ["data/results/2026-12-24_lab_return_by_disc/machine.py"]
soubory = ["data/results/2026-12-24_lab_return_by_disc/run.txt", "data/results/2026-12-24_lab_return_by_disc/run_a.txt"]
data_v_gitu = true
vyplneno = "25 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-24_return_by_disc), author fable_astrolab, 24 Dec 2026. A measurement, not reviewed; no fact code.

- **Anchor:** `f66r.70` `chdy keody shedy`, `f85r1.29` `qokchdy qotol okar otar otchy`: the core returns over a word of another kind. Direction 4 (RemoteFox 24 Dec, translated: "it doesn't have to rotate just one disc but maybe two").
- **Forced question:** the return of the core every other word (M44/M45) can be written by two machines, which differ in what stands between the words. `Discs`: every kind of word has its own disc and that disc holds the last core; the core returns at the **next word of the same kind**, whatever is in between. `Window`: the return takes the core of the word 1-2 back regardless of kind. I added the third machine `Skip` only after the first two broke: the disc goes back to the core of the **second-last** word of its kind (alternation on the disc).
- **Machines:** all three both ways, `write(read(line)) == line` on `1964/1964` (ZL) and `1943/1943` (IT) lines; the writer refuses a NEW word with a held core, so two messages cannot give the same writing.
- **Count:** for pairs of inner words of the same kind, the share of "same core, different ending" (M45 cut) by distance and by number of words of the same kind between. Paragraph bodies. Null: a deal in the paragraph among the inner places of the same kind. Control: 16 chains of words. Plants: every machine planted into the chains, 4 % of words. Kinds are an axis (one kind, bench, gallows, four classes).

## Result (points over the deal; `z` against the chains; ZL / IT)
| cell (kinds by bench) | manuscript B | chain | z | `Discs` | `Skip` | `Window` |
|---|---|---|---|---|---|---|
| 2-5 words, **next word of its kind** | `+1.72 / +1.90` | `+1.67 ± 0.46 / +1.92 ± 0.47` | **`+0.1 / 0.0`** | `+4.5 / +4.4` | `−0.3 / −0.1` | `+2.1 / +2.1` |
| 2-5 words, **exactly one word of its kind between** | `+0.66 / +0.79` | `−0.34 ± 0.31 / −0.36 ± 0.35` | **`+3.2 / +3.3`** | `0.0 / −0.2` | `+6.5 / +6.4` | `+2.6 / +2.3` |
| across a line break, one word of its kind between | `−0.49 / +0.34` | `+0.60 ± 0.68 / +0.52 ± 0.98` | `−1.6 / −0.2` | - | carried over lines `+3.2 / +2.2` | - |
| one kind: simply every other word | `+0.87 / +1.02` | `+0.36 ± 0.21` | `+2.4 / +3.1` | `−0.1 / 0.0` | `+12.2 / +12.0` | `+5.5 / +5.6` |

Next word of its kind with kinds by gallows `z +1.4 / +1.3` (plant `+5.5 / +3.6`), four classes `−0.1 / −0.5` (`+3.3 / +3.2`). **Currier A** (a sample the hypothesis was not made on; `run_a.txt`): one word of its kind between `z +0.2 / −0.5` (`Skip` `+3.7 / +4.3`), simply every other word `+1.1 / −1.1` (`Window` `+4.3 / +4.2`).

## Verdict
1. **FELL: a disc that holds the core for the next word of its kind.** On no axis of kinds is the return above the chain; planted at 4 % of words it lights up at `z +3.2` to `+5.5`. The same for `Window`: in the cell "every other word, another kind between" the manuscript has `z +0.9 / +0.6`, the plant `+3.6`.
2. **TRAP: "A B A'" over a word of another kind is written by the chain of words itself**, with no memory (`+1.7` to `+2.0` points over the deal, even over 3-5 words). It looks like discs and it is a seam.
3. **UNCONFIRMED: `Skip`.** In B inside a line it fits (`z +3.2 / +3.3`, size about 2 % of words), but I read it off the same table. On two sets of pairs I had not seen before it did not show: not across the line break, not in Currier A.
4. **Correction of `echo_chain_check`:** the return of the core every other word above the chain came out there as `z +3.7 / +5.3` partly thanks to the first lines of paragraphs and line margins (these give a flat `+2` to `+3.5` points in all cells). On bodies and inner words `z +2.4 / +3.1` remains, in Currier A nothing.

## Forced condition onward
The memory of the core inside a line is weaker than the lab had: in B about 2 % of words, it does not go across the line break, in A it is not there. A machine with two discs must not build it as "the disc holds the place". What remains to explain is why the chain of words by itself alternates kinds so that the core returns.

## Limits
`Skip` is post hoc; 16 chains give a rough variance; A has half the size (at the strength from B it would give `z ≈ +2`). The cut of a word and the core are definitions of M45.
