# 2026-12-07 section_setting_reader

```toml
name = "section_setting_reader"
date = 2026-12-07
what = "Anchor and shift reader with a SECTION SETTING: a word carries one letter at the place (pos(stem) + delta(edit)) mod 17, pos is given by the row of ring 2 of the f57v wheel, and the meaning of the edit is governed by the setting of the section (paragraph, line, page, block of f66r): a shift of the row, or one of several tables delta; the setting searched, given by the inserted `o` of the section, or read from the first word of the section (on f66r from the margin word)"
question = "Can a continuous section of one hand be read as a language when the additive key is reset between sections?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out sections; alongside: how many settings the sections got and whether neighbouring sections share them more often than drawn ones"
null = "same code, 20 draws each, every draw with its own search of the key and settings and its own solver run: `line`, `adjust`, `r2_order` (as I422), the new `sections` (the words of a page rotated along its sections: the sizes and places of the sections and the order of the words are kept, only which words stand in which section is gone) and for a setting read from a sign `signs` (signs of sections dealt among sections)"
control = "strength probe and gate with planted text before the manuscript: Latin written by the same rule including the switching of settings by sections, to the shape of the manuscript. The reader finds the plant in 48 of 75 cells, the gate recognises 40 of 43 of them (without crossed and error ones); shift by lines, shift off the main axis and on 3 pages, the regime M = 4 and almost the whole f57r + f66r + f88v do not find the plant"
script = "workbench/b0/2026-12-07_usek/section_run.py (shared section_common.py; demo section_show.py, pieces for the pool section_pool.py); components scripts/box/battery/section_key.py and scripts/box/control/section_nulls.py"
commit = "see git log"
verdict = "no (hand 2 from f75r and hand 3 from f103r, 12, 6 and 3 pages; a shift by paragraphs and by pages, regime M = 2 and 3 by paragraphs and M = 2 by lines, regime given by an inserted `o` on hand 3, shift and regime read from the first word of a paragraph; f57r + f66r + f88v only a shift given by the marginal / first word): none of the 20 views that the gate recognised reads. 18 views undecided (the plant was not found by the reader, or was not read by the gate: for regime M = 2 by pages and on 6 pages the plant was found and the gate failed), among them the shift by lines and everything else on f57r + f66r + f88v"
result = "manuscript: C and E above all 20 draws of all nulls in 0 of 36 cells, C alone in 0 of 36. Manuscript C −4.28 to −5.13 and E 0.35 to 0.47 in the middle of its nulls (z −3.2 to +3.4), plants C −3.15 to −3.99 and E 0.55 to 0.82. The reader holds no setting on the manuscript: by pages it gives all the same one, by paragraphs it gives hand 2 one shift in 90% of the paragraphs and neighbouring paragraphs do not share it more often than drawn ones"
facts = ["I423"]
files = ["registration.json", "plant.jsonl", "manuscript.jsonl", "gate_run.txt", "manuscript_run.txt", "verdict_run.txt", "profiles_run.txt", "show_special_sign_place_run.txt", "show_hand2_shift_run.txt"]
data_in_git = true
filled = "builder (branch usek_1207), 7 Dec 2026"
```

**Where the assignment came from.** The line of the outer reader of 4 Dec 2026 (`remotefox/remotefox_otoceni_a_uprava.md`); RemoteFox to it on the evening of 7 Dec: "yeah, try everything she wanted to try". The hypothesis is hers, not his: the meaning of the edit is not constant, it is governed by the setting of the section. Support: I417, I418 (the first paragraph of f57r has `-eody` 15 of 15, the second `-edy`), I290, I371. It follows `2026-12-07_anchor_shift_reader` (I422), where there was one key per 12 pages.

**Result:** no. None of the 20 views whose plant the gate recognised reads on the manuscript: C and E do not stand above the nulls in any of the 36 cells (the median of draws below the text is 9 and 10 of 20), while plants of the same shape with switching are returned by the reader from 0.54 to 1.00 letters and the setting of held-out sections is hit from 0.93 to 1.00 on 12 pages and from 0.67 to 0.89 for the shift from a sign on 6 and 3 pages. The settings that the reader finds on the manuscript are not settings: it hands out the same ones to rotated sections too.

**Limits:** anchor from the wheel and reach `near` (there is no free anchor here); stem N4 and edit according to `stem_common`; first reading of the word from `box.sources`; one seed per cell, one plant per cell; shift by lines, shift with `whole near`, with anchor `first` / `last`, on 6 and 3 pages, the regime M = 4 and f57r + f66r + f88v (except for one view) are undecided because the reader does not find even the plant, and the regime M = 2 by pages and on 6 pages because the found plant was not read by the gate; a plant with 5% errors is found only by the regime M = 2 on hand 2; the battery is Latin.

## How it is read

- **The base** is the reader of I422 on its strongest axis: anchor `tall` (the first gallows of the stem, otherwise the first sign of the stem on the row), `delta` as a sum of three components with reach −1 to 1 (`sum near`). Alongside `whole near` and anchor `first`, `last` on a narrower choice.
- **Section**: paragraph from `box.sources` (main), line, page. Hand 2 f75r to f80v (4,481 words, 62 paragraphs), hand 3 f103r to f108v (5,589 words, 157 paragraphs), shorter sections of the first 6 and 3 pages. The special unit f66r + f57r + f88v (507 words; hands and languages as `box.sources` has them): 15 blocks of f66r (lines at a margin word, `box.sources.f66r.blocks`), 2 paragraphs of f57r, 3 paragraphs of f88v.
- **Setting of a section** (`section_common.py`, Setting):
  - `shift`: letter = alphabet[(pos + delta + s(section)) mod 17]. The `s` of a training section is searched together with the key; the `s` of a held-out section is looked up from the section itself with the rest of the key frozen (17 possibilities, the one under which the section reads best is taken), likewise for the plant and for every draw of every null.
  - `regime`: M = 2, 3, 4 tables `delta`, a section belongs to one; searched, on a held-out section looked up with frozen tables.
  - `o_regime`: two tables, the table of a section is GIVEN by the inserted `o`. The rule written in advance: a word has the sign when it ends in `e d y` or `e o d y` (the sign of the probe `2026-12-04_vlozene_o`); `half` = the section has a word with `o` and at least half of its words with the sign have it; `any` = at least one. Hand 2 f75r to f80v has not a single word with `o`, the rule gives there one table, hence only hand 3 (17 and 60 paragraphs of 157) and the special unit.
  - `sign_shift`: `s` is given by the SIGN of the section, one searched `s` per sign; the sign is the first unit of the first word (`char`), or the place of the anchor of the first word on the row (`anchor`); on f66r the margin word of the block. A held-out section with a sign that training did not see is unread.
  - `sign_place`: `s` is GIVEN, the place of the anchor of the first (margin) word on the row, by the same rule as for stems.
  - `sign_regime`: four tables given by the first unit of the first word (`p` or `f`, `t`, `k`, other).
- **Split**: pages alternately (1st, 3rd, … training). Special unit: SECTIONS alternately across all three pages (1st, 3rd, … training), because a page there has one hundred to three hundred words; I took this split, not pages.
- **Key** is the additive key `box.battery.additive_key` without a change of the C core: the shift of a section is folded into the given place of the anchor, the regime into the name of the edit component.
- **Search of the setting** (`section_common.read`): for the shift three starts and the best by training score: all zeros (one key), seed (a key from the largest section, the others are looked up against it), profile (tables and alignment of sections without a key: sorted frequencies of places against sorted frequencies of letters of the language). For the regime the key of one table and a split of the worst read sections, alongside three clusterings of sections by word classes. Then "the section takes the best setting" and the tuning of the key alternate.
- **The end is the battery**: held-out letters as `decrypt.Reading`, `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Plant** (`section_common.planted`): Latin written by the same rule INCLUDING the switching, to the lines, sections and pages of the manuscript, with classes and three knobs as in I422. The shift of a section drawn from 0 to 16; regimes drawn by sections, further tables balanced to the frequencies of letters so that they differ from the first; the given settings take the signs of the sections of the manuscript. Without scribe errors, alongside with 5%. Profile against the manuscript (`profiles_run.txt`): entropy of classes manuscript / plant 8.39 / 7.98 to 8.42 (hand 2) and 9.44 / 9.02 to 9.26 (hand 3), same class beside 0.012 / 0.011 to 0.015 and 0.010 / 0.009 to 0.014, same stem beside 0.036 / 0.028 to 0.046 and 0.031 / 0.027 to 0.039.

## Strength probe and gate

`plant.jsonl`, `gate_run.txt`. Probe = only the text of each plant (75 cells); gate = all nulls where at least half of the letters came back (48 cells, 210 pieces of nulls: 48 × 4 and 18 pieces `signs`; the note in the registration has 205). Letters back = share of read held-out words read as the letter of the plant (hand 2 / hand 3).

| setting | axis, length | letters back | setting of held-out sections | gate (C and E above all draws) |
|---|---|---|---|---|
| shift by paragraphs | `sum near` `tall`, 12 pages | 1.00 / 1.00 | 1.00 / 1.00 | yes / yes |
| shift by pages | the same | 1.00 / 1.00 | 1.00 / 1.00 | yes / yes |
| shift by lines | the same | 0.07 / 0.08 | 0.08 / 0.09 | not found |
| regime M = 2, 3 by paragraphs | the same | 0.99 to 1.00 | 1.00 | yes / yes |
| regime M = 4 by paragraphs | the same | 0.97 / 0.16 | 1.00 / 0.22 | yes / not found |
| regime M = 2 by lines | the same | 1.00 / 0.82 | 1.00 / 0.93 | yes / yes |
| regime M = 2 by pages | the same | 1.00 / 1.00 | 1.00 / 1.00 | no / no (E above 18 and 19 draws of `sections`) |
| regime given by `o` (`half`, `any`) | the same, only hand 3 | 1.00 | given | yes |
| shift from a sign (`char`, `anchor`) | the same | 0.99 to 1.00 | 0.96 to 0.98 | yes / yes |
| shift given by the place of the sign, regime from a sign | the same | 0.98 to 1.00 | given | yes / yes |
| shift by paragraphs | `whole near`; anchor `first`, `last` | 0.07 to 0.09, only `first` hand 2 1.00 | | not found |
| regime M = 2 by paragraphs | `whole near`; `first`; `last` | 0.89 to 1.00 | 1.00 | yes / yes |
| shift from sign `char`, regime `o` `any` | `whole near` | 0.99 | 0.97 to 1.00 | yes |
| shift by paragraphs | 6 pages; 3 pages | 0.99 / 0.09; 0.05 / 0.07 | | not found (both hands at once) |
| regime M = 2 by paragraphs | 6 pages; 3 pages | 1.00 / 0.73; 1.00 / 1.00 | 1.00 / 0.93; 1.00 | yes / no; yes / yes |
| shift from sign `char` | 6 pages; 3 pages | 0.99 to 1.00 | 0.67 to 0.89 (unread 11 to 33%) | yes / yes |
| f66r + f57r + f88v | 10 settings by sections | 0.04 to 0.22; `sign_place` 0.54 | | only `sign_place` yes |

- **The reader with a section does not see switching where there is none, and the extra freedom costs nothing in letters:** a plant written with ONE key is read by the reader `shift` and `regime2` from 1.00 in both hands; `shift` gives it one setting on all paragraphs.
- **The reader with one key does not see switching:** a plant with a shift by paragraphs it reads from 0.07 and 0.08, a plant with two regimes from 0.46 and 0.26. That is the hole that I419 to I422 had.
- **The null `sections` does not decide by order alone.** For a plant written with one key its draws come out 0.005 to 0.015 bits below the text (the rotation leaves a seam on the page), and the rule "above all 20 draws" thus passed in 1 of 4 such cells. Plants with switching that the gate recognised stand above the median of `sections` by 0.17 bits and more. That is why a side reading **"the split carries"** is written before the manuscript: C of the text at least 0.10 bits above the median of the draws of `sections`. A view that read without it reads as a text of one key and says nothing about the setting of a section.
- **5% errors:** a shift by paragraphs the reader does not find (0.08), the regime M = 2 only on hand 2 (1.00; hand 3 0.18). The base is a plant without errors.
- **A shift by lines** cannot be found even on the plant: a line has about eight words and there are 17 possibilities of shift.

> ?? Side finding about the measure: aligning sections by rotating the frequencies of anchors (`section_key.aligned`, the "unrotator") does not find the planted shifts, it hits 0.24 and 0.11 of the words (those two numbers are not in the output of the folder). Anchors `tall` stand only on nine places of the row and the rotation catches on that pattern of places, not on the shift; on the frequencies of actual places (anchor + edit) it holds. The sentence "the distribution of stems does not shift between paragraphs" (`remotefox_otoceni_a_uprava.md`, section 6) rests on the same rotation of the frequencies of stems; whether it would see a shift is not measured here.

## Registration

`registration.json` (sha256 `3115bd89…`), written after the gate and before the first run on the manuscript, with fingerprints of 16 files and of the reading layer; `section_run.py manuscript` and `verdict` verify it. 20 views (length × axis × setting) with a plant read in every unit, the 18 undecided do not run on the manuscript. The side rule "the split carries" is in it.

## Manuscript

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 36 cells, once.

**Verdict according to the registration: no, 0 of 20 views.** C and E above all draws of all nulls in 0 of 36 cells; a single null is jumped by the manuscript with all 20 draws in 7 (C) and 5 (E) of 162 comparisons, never all nulls of a cell.

| setting (12 pages, `sum near`, `tall`) | hand 2: C, fewest draws below the text | hand 3 | how many settings, neighbours same / by chance (median `sections`) |
|---|---|---|---|
| shift by paragraphs | −4.76, 2 | −5.00, 1 | 7 (90% of paragraphs one), 0.82 / 0.82 (0.84); 10, 0.40 / 0.35 (0.47) |
| shift by pages | −4.67, 13 | −4.67, 19 | 1 and 1: the same for all pages |
| regime M = 2 by paragraphs | −4.63, 11 | −4.78, 12 | 2, 0.90 / 0.91 (0.82); 2, 0.75 / 0.71 (0.67) |
| regime M = 3 by paragraphs | −4.85, 0 | −4.99, 0 | 2, 0.52 / 0.52 (0.74); 3, 0.38 / 0.41 (0.51) |
| regime M = 2 by lines | −4.55, 11 | −4.71, 5 | 2, 0.55 / 0.52 (0.55); 2, 0.51 / 0.52 (0.56) |
| regime given by `o` `half`, `any` | | −5.02, 0; −4.96, 8 | given |
| shift from sign `char`, `anchor` | −4.81, 2; −4.80, 3 | −4.85, 12; −4.94, 1 | 2 and 1; 1 and 1: the same for all signs |
| shift given by the place of the sign | −5.13, 1 | −4.94, 13 | given |
| regime from a sign | −5.00, 2 | −5.11, 0 | given |
| f66r + f57r + f88v, shift given by the place of the sign | −4.47, 8 (E 0.41, 6) | | given |

- **How many settings the reader distinguished and whether they hold.** By pages none: it gives one shift to all 12 pages of both hands. From the sign of the first word none: one shift to all signs (on hand 2 two). By paragraphs on hand 2 seven shifts, but 56 of 62 paragraphs have the same one and of the remaining six four are short (9 to 12 words, f75r and f75v); on hand 3 ten shifts, 57% of paragraphs one. Neighbouring paragraphs of a page have the same setting in 0.82 and 0.40 of cases, drawn according to frequencies they would have 0.82 and 0.35 and rotated sections (null `sections`) get 0.84 and 0.47. For two regimes the same: 0.90 and 0.75 against 0.91 and 0.71. The settings do not hold among neighbours more than chance gives and more than a text with shifted boundaries gets.
- **"The split carries" nowhere with a reading:** the gap of C from the median of `sections` is −0.20 to +0.26 bits, in both directions; in three cells above 0.10 (hand 2 regime M = 2 +0.10, hand 3 shift by pages +0.26, hand 3 on 3 pages shift from a sign +0.15), none of them reads and the other hand of the same view has +0.03, +0.09 and −0.10.
- Hand 3 with a shift by pages stands highest (C above 19 to 20 draws of each null, E above 17 to 20); but the reader gives all pages one shift there, so it is the reading of I422 and the same upper edge of the nulls as there.

## Demo on words

`show_special_sign_place_run.txt` (the only view that the gate recognised on f66r + f57r + f88v: shift given by the place of the margin / first word), `show_hand2_shift_run.txt` (hand 2, shift by paragraphs). `key` is the letter of the reader, `solver` after relabelling by the battery solver, `null` one draw of `sections`. The letters are classes, not a claim that `a` is a. `*` held-out section, `|` section boundary.

```
f66r.50–.55, bloky rary | sals | qor (posuny 3 | 11 | 0)
            key          solver       null
f66r.50  |  ellcuoncu    aoocenice    otatmrato
f66r.51     ltteuttut    oiiaeiiei    aferisall
f66r.52 *|  attgbpser    piiludrau    ppnoulsue
f66r.53 *   toteocsnds   iniancritr   icebiieelm
f66r.54  |  orrorobo     nuununun     idasecin
f66r.55     iibidosb     ssustnru     supideco

f66r.54     kmen+úprava      key solver
            keoy+qo/e2/dy    o   n
            keoy+qo/e1/dy    r   u
            keoy+qo/e1/dy    r   u
            kar+qo/e-/-      o   n
            sheky+-/e1/y     r   u
            keoy+qo/e2/dy    o   n
            ky+o/e1/edy      b   u
            kodary+-/e-/y    o   n

f57r.1–.6, odstavec 1 (posun 8, okrajové slovo poeeockhey) | odstavec 2 (posun 10, tcheodal)
f57r.1 *|   g.ptbbgtt      l.diuulii      ntntgtglg
f57r.2 *    e.atdrs.mari   a.pitur.mpus   atp.rfgttmia
f57r.3 *    nmmdstim       immtrism       paupbeta
f57r.4 *    ertstmfta      auirimeip      iemdaemda
f57r.5 *    nbi            ius            g.m
f57r.6  |   ostsufcsa      nrireecrp      faesaudgd

ruka 2, odložená f75v, posun po odstavcích (odstavce s posuny 9 | 0 | 0 | 5 | 13 | 0)
f75v.1  *|  bapacucgf        oereusurm        ipesesiru
f75v.3  *|  ugeeobosisf      sriisostatm      nton.adosto
f75v.5  *|  osipeoosusa      starisstste      teeetdummso
f75v.7  *|  dd.nsicoppb      nn.dtausrro      muairegueuu
f75v.10 *|  fmcosp.rp.io     mlustr.pr.as     miaeeggiiiem
f75v.12 *|  icadadiugcneob   auenenasrudiso   ecurnuintaseau
```

The babble `qokeeody qokeody qokeody qokar sheky qokeeody` on f66r.54 is read even with the shift of the block as `o r r o r o` (solver `n u u n u n`): the shift of the whole block moves all its words equally, so three almost equal words remain three almost equal letters. The boundary of the block `qor` or the boundary of a paragraph on f57r changes nothing in the letters.

## Where it breaks and a hypothesis from the place

- The shift of a section and the regime of a section are a setting that holds for ALL words of the section equally. A babbling line passes through it unchanged: `keoy+qo/e1/dy` twice in a row is the same letter twice, whatever the shift is. What would break the babble must change within a line, from word to word.
- On f57r the difference between paragraphs is in one thing: `e o d y` against `e d y` on the same stems (I417). The reader with a regime given by `o` does not decide it on f57r + f66r + f88v (plant not found: 507 words are too few for two tables) and on hand 3 it does not read.
- > ?? Hypothesis (mine, not measured): if the inserted `o` switches anything, it does not switch the table of edits of the whole section, but holds for that one word (as another edit component that the reader already has: the ending `ody` against `dy`), and the section only says how often it is taken. A test in place: on f57r.1–5 and f57r.6–11 take pairs of the same stems (`sheody` / `shedy`, `qokeody` / `qokeedy`) and look whether they stand in the same places of the line and between the same neighbours; if yes, `o` does not carry a letter and it is a property of the section, if not, the word carries it. It is a question of the probe `2026-12-04_vlozene_o`, not a new machine.

## What I did not do or narrowed

- A free anchor (pos searched for the stem) is not here; languages other than Latin and more than one seed neither.
- `whole near` and anchors `first`, `last` only on a choice of settings; 6 and 3 pages only the shift, the regime M = 2 and the shift from the sign `char`.
- The subaxes line and page only for the shift and the regime M = 2; on the special unit only sections (blocks and paragraphs).
- A plant with 5% errors and crossed plants only on 12 pages of the main axis.
- The search of the shift rests on three starts; why it fails with 5% errors and on short sections of hand 3 I did not analyse (alignment without a key does not hold there).
- A combination of shift and regime at once not.

## How to run it

From `data/`; each command processes the pieces that are not yet in `.jsonl` and ends after `--minutes`:

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva:../workbench/b0/2026-12-07_usek"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py verdict > results/2026-12-07_section_setting_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_show.py --unit special --pages 3 --kind sign_place --loci f57r.1-f57r.6 f66r.50-f66r.55
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_pool.py bundle --mode gate --shards 32 --out <folder>
```

`section_pool.py` packs the missing pieces, the probe modules and both new components into one script for a quick run on several machines and `collect` merges its outputs in.

Tests: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/test_control_section_nulls.py tests/box/battery/test_section_key.py -q` from the root with `PYTHONPATH=scripts` (10) and from `data/` with the paths above `../workbench/b0/2026-12-07_usek/` (10).

Computation: probe and gate 22.6 core-hours, manuscript 16.2; total 38.8 core-hours according to the times in the lines; plus tuning of the search before the probe (an estimate of up to 1 core-hour).
