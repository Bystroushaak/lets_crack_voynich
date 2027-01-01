# para_aperture: a window per paragraph (does an arc of the drawn wheel hold the words of a paragraph?)

```toml
date = "2027-01-01"
name = "lab_para_aperture"
family = "astrolab_lab"
what = "At the start of a paragraph the hand sets a window (an arc) on the drawn wheel f57v and until the end of the paragraph takes pieces of words only from the items of rings 1, 3 and 4 lying in it. Window: a quarter of the row, or an arc of 60/90/120 deg from any of the 68 places of the row; rings standing, or the inner disc (3 + 4) turned by one turn for the whole text (best of 68). Cell paragraph-aperture-arc-of-the-drawn-wheel."
question = "Does the hand set a window on the wheel at the start of a paragraph and take pieces of words until its end only from the items that lie in it?"
measure = "Words written from the best window of each paragraph, summed over paragraphs (a word is 1 to 2/3/4 pieces, continuous runs of signs of items whose centre lies in the window). Judged only by differences: (1) against wheels with items dealt matched, (2) against words dealt among the paragraphs of the page with the seam kept (seam_dealt), (3) the gain of the text over (2) on the drawn wheel against the same gain on dealt wheels."
null = "200 dealt wheels (matched) and 200 dealings of words (seam_dealt); gain of the text over the dealt words on the drawn wheel against the same gain on dealt wheels."
control = "Text of the same lines and paragraphs written by hidden 90 deg arcs of the drawn wheel, three texts per strength: full comes back whole (windows 15 of 15, 610 to 617 words against 538 to 551 on dealt wheels, all three nulls 0 of 200; hidden turn -5 and +9 places found exactly). Half: windows 10 to 11 of 15, gain +12.6 to +15.4 against +1.9 to +4.9 (0, 6 and 0 of 200); null (1) alone does not see it (10, 26, 43 of 200) and with the turned disc the gain passed in only one of three. A quarter machine on 15 paragraphs is not seen (1, 4, 113 of 200); in the shape of the book (ZL, one text, standing) the gain sees a quarter (+151.7 against +31.9 ± 22.3) and a tenth (+57.0 against +11.0 ± 15.5; 0 of 100)."
script = "data/results/2027-01-01_lab_para_aperture/machine.py"
verdict = "no"
result = "The window is not rebuilt at the break of a paragraph: 12 of 15 paragraphs take an arc between 139 and 250 deg, that is always the same items, and every third dealt wheel has an equally good arc; the words of a paragraph are alike (the text is above the dealt words), but equally on the drawn and on a dealt wheel, so the likeness is not a place on the wheel (clean pages, standing: 522 of 637 words, dealt wheels 510.4 ± 22.4, 64 of 200 equally high or higher; gain +2.2 against +0.9 ± 2.3, 53 of 200)."
facts = []
scripts = ["data/results/2027-01-01_lab_para_aperture/machine.py"]
files = ["data/results/2027-01-01_lab_para_aperture/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_worker/2027-01-01_para_aperture), author fable_worker, 1 Jan 2027. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` and `table.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2027-01-01_lab_held_pair_seam_null`. Running it needs CP-SAT (`ortools`, not in the project venv) and `PYTHONPATH=scripts` for `box`.

**Cell:** `paragraph-aperture-arc-of-the-drawn-wheel` - proposed to be excluded (`f66r.54`; prose of f66r and f85r1, rest of B in ZL and IT)

**Inscriptions: from the drawing.** The wheel is the drawn f57v (`box.sources.wheel`, pieces from `box.wheel.envelope` over rings 1, 3, 4); the solver chooses nothing. The theory is fable_astrolab's (1 Jan 2027), built and measured by fable_worker.

**Question.** At the start of a paragraph the hand sets a window (an arc) on the wheel and until the end of the paragraph takes pieces of words only from the items of rings 1, 3 and 4 that lie in it? **Place.** `f66r.54` `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`: the arc 171-261 deg writes from two pieces 7 words of 8 (`qok` < `qokar` + `eeody` < `oteeody`, `oke` < `okeey` + `dy` < `karody`), the arc 150-240 deg from three pieces all 8 (`k` < `karody` + `odar` < `teodar` + `y` < `pchchy`).

**Machine.** The writer: a paragraph has a window, a word is 1 to 2/3/4 pieces (continuous runs of signs of items whose centre lies in the window). The reader: the window that writes the most words of the paragraph, and the items of each word; reversibility verified on all words written (2,553 at <= 3 pieces). Window: a quarter of the row, or an arc of 60/90/120 deg from any of the 68 places of the row. The rings stand, or the inner disc (3 + 4) is turned by one turn for the whole text (best of 68). Measure: words written from the best window, summed over paragraphs. It judges only differences: (1) against wheels with items dealt `matched`, (2) against words dealt among the paragraphs of the page with the seam (`seam_dealt`), (3) the gain of the text over (2) on the drawn wheel against the same gain on dealt wheels.

**Numbers** (paragraph, arc 90 deg, <= 3 pieces; 200 dealt wheels, 200 dealings of words; "k of 200" = how many draws of the null are equally high or higher) are in the table. Other axes on the clean pages (standing, gain): a quarter 69 of 200, 60 deg 188, 120 deg 54; <= 2 pieces 37, <= 4 pieces 20; unit line 172, page 130. Bench kept (`--bench kept`): 502 of 574, gain 94 of 200. All 90 rows are in `run.txt`.

| text | written (ceiling the whole wheel) | dealt wheels | dealt words | gain: drawing against dealt wheels |
|---|---|---|---|---|
| clean pages, 637 words, 15 paragraphs, standing | 522 (600) | 510.4 ± 22.4; 64 of 200 | 519.2 ± 1.9; 20 of 200 | +2.2 against +0.9 ± 2.3; 53 of 200 |
| the same, inner disc turned (-32 places) | 550 | 533.5 ± 16.0; 27 of 200 | 549.2 ± 1.3; 78 of 200 | +1.6 against +0.7 ± 1.7; 66 of 200 |
| rest of B, ZL, 22,547 words, 474 paragraphs, standing | 18,938 (21,292) | 18,747 ± 690; 88 of 200 | 18,874.5 ± 11.0; 0 of 200 | +56.0 against +56.1 ± 18.5; 100 of 200 |
| rest of B, IT, 22,193 words, 483 paragraphs, standing | 18,611 (21,008) | 18,411 ± 698; 87 of 200 | 18,544.4 ± 11.8; 0 of 200 | +73.0 against +59.3 ± 19.1; 47 of 200 |
| rest of B turned (-32 places), ZL / IT | 19,978 / 19,667 | 15 of 200 / 14 of 200 | 0 of 30 | 160 of 200 / 163 of 200 |

**Control** (text of the same lines and paragraphs written by hidden 90 deg arcs of the drawn wheel; three texts of each strength): full comes back whole (windows 15 of 15, 610 to 617 words against 538 to 551 on dealt wheels, all three nulls 0 of 200; the hidden turn -5 and +9 places found exactly). Half: windows 10 to 11 of 15, gain +12.6 to +15.4 against +1.9 to +4.9 (0, 6 and 0 of 200); null (1) alone does not see it (10, 26, 43 of 200) and with the turned disc the gain passed in only one of three (0, 192, 13 of 200). A quarter machine on 15 paragraphs is not seen (1, 4, 113 of 200). In the shape of the book (ZL, one text, standing) the gain sees also a quarter (+151.7 against +31.9 ± 22.3) and a tenth (+57.0 against +11.0 ± 15.5; 0 of 100). Redrawing (the centre of each item shifted by up to half a place, three times): 521 to 523 words, gain 41 to 77 of 200. The 60 deg arc is sensitive to redrawing (430 to 473).

**Reading.** The window is not rebuilt at the break of a paragraph: 12 of 15 paragraphs take an arc between 139 and 250 deg (the other three 187-277 deg, 65-155 deg and a five-word paragraph 309-39 deg), that is always the same items (`karody`, `okeey`, `daram`, `qokar`, `okal`; `tchor`, `tedar`, `dal`; `teodar`, `otodal`, `sheky`). Every third dealt wheel has an equally good arc.
- The words of a paragraph are alike (the text is above the dealt words), but equally on the drawn and on a dealt wheel: the likeness is not a place on the wheel. The prediction of the head of the machine came out, except for the half planted text with the turned disc.
- What the window does not write: the first line of a paragraph (`f66r.50` `opchedy`, `chefchy`, `ypches`, `cholpchd`). But first lines take the same arc 150-240 deg as the bodies and are worse written from every window (B: 74 % against 86 %, from the whole wheel 90 % against 96 %; a look without a null, command `first`).

**Limits.** Excluded is a window from which at least half of the words of a paragraph come (clean pages) or at least a tenth (book, standing rings, one planted text). The turned disc is judged more weakly. Null (2) shifts counts of repeated words (row `whole`: 19 words of 21,292), the gain (3) carries the same on every wheel. Not tried: ring 2, a window separately for each ring, other widths, a turn per paragraph (too free by the assignment).

**A crack.** With the inner disc turned by -32 places (-169 deg, almost a half turn: under `karody okeey daram qokar` comes from ring 3 `otey ofchey shes okeeod lkeeol`) one 90 deg arc (on the clean pages 144-234 deg) writes more than 86 % of the dealt wheels with their best turn on the clean pages and more than 92 % in the book; the same turn comes out on both texts. It is one window for the whole text, not a window of a paragraph (gain 160 of 200), picked after looking from four families; I290 has a different turn (-25 to -33 deg). Not judged.
