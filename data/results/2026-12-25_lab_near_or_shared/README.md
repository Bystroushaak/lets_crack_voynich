# near_or_shared: does the front return with the body because of the word before the previous one, the paragraph, or the line?

```toml
datum = "2026-12-25"
jmeno = "lab_near_or_shared"
rodina = "astrolab_lab"
co = "Two hands, both codecs reversible: ByEarlier(2) (front from the same body two words back) and AsLastTime (front as the same body had it last in a stretch, by lines and by paragraphs)."
otazka = "Does the front return with the body because of the word before the previous one, because of the paragraph, or because of the line?"
mira = "Pairs of words with the same body (cut before the first gallows or bench) in one paragraph, without the first words of lines and the first lines of paragraphs; the same front against fronts dealt among words of the same body after the same last sign of the word before on the same leaf; pairs above dealing per 100 pairs, ZL / IT."
nula = "Four nulls (ZL and IT), including the paragraph null of M99; chain of words 0/12."
kontrola = "ByEarlier(2) reversible on 1964/1964 and 1943/1943 lines, 176 / 161 marks; AsLastTime by lines 755 / 713 marks, by paragraphs 477/477 and 475/475, 2824 / 2706 marks; plants (8 texts, seen = at most 2 of 200 dealings): a bare dealt text 0/8 everywhere."
skript = "data/results/2026-12-25_lab_near_or_shared/machine.py"
verdikt = "partly"
vysledek = "Inside a line, from every other word onward, 1017 / 978 pairs of the same body have +4.54 / +4.72 per 100 above the dealing (z +4.4 / +4.4, dealings this high 0 / 0), across a line break up to 8 words only +1.22 / +1.41 (z +1.0 / +1.2), another line of the same paragraph +0.68 / +0.76: the paragraph weather as an explanation FELL, the return of the body with its front inside a line HOLDS."
fakta = []
skripty = ["data/results/2026-12-25_lab_near_or_shared/machine.py"]
soubory = ["data/results/2026-12-25_lab_near_or_shared/run.txt", "data/results/2026-12-25_lab_near_or_shared/run_a.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-25_near_or_shared), author fable_astrolab, 25 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`.

**Run:** 2026-12-25 | `machine.py` | `run.txt` (ZL and IT, four nulls) | `fable_astrolab` | follows `front_on_return` and M99
**Anchor (clean readings):** f66r.70 `keody chdy keody` (the body every other word, the same front); f85r1.3 `o|tedy ... qo|tedy qo|kchdy o|tedy` and f85r1.24 `qo|kar chedy o|kar` (every other word, another front).
**Two hands, both codecs reversible:** `ByEarlier(2)` (front from the same body two words back) 1964/1964 and 1943/1943 lines, 176 / 161 marks; `AsLastTime` (front as the same body had it last in a stretch) by lines 755 / 713 marks, by paragraphs 477/477 and 475/475, 2824 / 2706 marks.
**Measure:** pairs of words with the same body (cut before the first gallows or bench) in one paragraph, without the first words of lines and the first lines of paragraphs; the same front against fronts dealt among words of the same body after the same last sign of the word before on the same leaf. The numbers are pairs above the dealing per 100 pairs, ZL / IT.

| class of pairs | pairs | above dealing per 100 | z | dealings this high |
|---|---|---|---|---|
| side by side | 330 / 325 | +0.47 / +0.12 | +0.3 / +0.1 | 86 / 99 of 200 |
| every other word | 293 / 278 | +7.17 / +7.79 | +3.3 / +3.7 | 0 / 0 |
| every third; 4-5; 6 and more | 222; 305; 197 | +4.2; +1.1; +6.3 (IT +4.2; +1.2; +6.5) | +1.9; +0.7; +3.0 | 8; 52; 0 |
| **in a line, every other word and further** | 1017 / 978 | **+4.54 / +4.72** | **+4.4 / +4.4** | 0 / 0 |
| across a line break, up to 8 words | 783 / 799 | +1.22 / +1.41 | +1.0 / +1.2 | 38 / 23 |
| another line of the same paragraph | 9912 / 9533 | +0.68 / +0.76 | +1.7 / +2.0 | 13 / 6 |
| different body, same line | 26520 / 26181 | +0.60 / +0.52 | +4.3 / +3.6 | 0 / 0 |

**Plants (8 texts, seen = at most 2 of 200 dealings):** a bare dealt text 0/8 everywhere. The gap *line - another line* sees a planted line 0.3 in 8/8 and 8/8, a window of 8 words 8/8, a planted paragraph 0.3 only 1/8 and 0/8. The gap *line - across the break* sees the line 8/8, the window 1/8 and 0/8. The gap *every other word - far in the line* sees a copy of the word before the previous one 0.25 in 7/8 and 7/8, together with sharing of the line only 5/8 and 6/8, at 0.15 in 4/8 and 2/8.

## Verdict
1. **FELL (calibrated): the paragraph weather as an explanation (M99).** Line minus another line: z +3.3 / +3.4 (1 and 0 of 200), in all four nulls z +2.6 to +3.4, even under the paragraph null of M99 (+3.2 / +2.7, 0 of 200); chain of words 0/12. In Balneo another line has -0.2 / +0.2 and the line +5.8 / +5.9 (z +3.1 / +3.4).
2. **HOLDS (narrowing of I394): inside a line the body returns with its front**, by 4.5 to 4.7 pairs per 100 above the seam and the leaf. It is a matter of the body: other bodies in the line share the front 7x to 9x more weakly; a planted general level of the line of the same strength (0.15: another body +1.2) gives the same body only about +2. It corresponds to a share of about 0.2 (a planted line 0.3 gives +8).
3. **WEAK (z about 2): the line break stops it** (gap z +2.0 / +2.2, 3 and 2 of 200; with the position in the cell +2.3 / +1.9) **and side by side it is missing** (z +2.0 / +2.0, 6 and 3 of 200; a planted line gives side by side the same as further).
4. **NOT SHOWN: the word before the previous one as a special move** above the sharing of the line (z +1.6 / +1.8, 14 and 7 of 200). A copy under share 0.25 is not evaluable beside the sharing of the line. The trace from `front_on_return` is the line, not a move two words back.
5. **Sections:** Stars +4.5 / +5.4 in the line, but another line too +2.4 / +2.0 (short paragraphs, the line cannot be separated from the paragraph there; that is why hand 3 in M99 came out zero). Herbal B +0.9 / +1.0 on 199 / 186 pairs, without its own calibration. **Currier A** (`run_a.txt`): in the line -0.5 / 0.0 on 317 / 279 pairs; a planted line 0.5 seen 8/8, 0.3 only 5/8 and 4/8, so at the strength from B not evaluable, A does not have a strong form of it.
6. **On M99:** `NON_EMPTY_FRONT` is a selection by the result (a filter on real fronts, the null deals them), the "null" there is an artefact; the paragraph null sees a copy 0.25 in 7/8 and 6/8, at 0.15 only in 2/8 and 3/8.

**Forced condition:** the front is not only the seam. Over the length of a line something ties the body to the front and at the line break it ends; it is not the rigid line (I677 would see a quarter of the lines, this is below that), it is not the paragraph.
**New hypothesis:** is it a setting of the line, or a copy of a word that already stands in the line? A setting must tie different bodies too: in two lines where body A has the same front, body B has the same front too. A copy does not.
**Limits:** the third view of the same question (a post hoc chain); point 3 only from z about 2; halves of leaves asymmetric (z +1.7 and +3.3 to +3.5); one cut of the word; pairs of bodies without a gallows do not move and dilute; ZL and IT are not independent.
