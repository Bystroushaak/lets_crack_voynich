# 2026-12-07 anchor_shift_reader

```toml
name = "anchor_shift_reader"
date = 2026-12-07
what = "Anchor and shift reader: every word carries one letter, the stem N4 says the place on the row of seventeen, the edit the shift from it, letter = alphabet[(pos(stem) + delta(edit)) mod 17]; no word is discarded. The anchor is free (the place searched for each stem) or given by the row of ring 2 of the f57v wheel"
question = "Can a continuous section of one hand be read as a language when a word carries a letter at the place (pos(stem) + delta(edit)) mod 17 and the order of the alphabet on the row is unknown?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out pages; alongside the reader's own `order` and the share of unread words"
null = "same code, 20 draws each, every draw with its own key search and its own solver run: `line` (words within a line in a new order, the edge ones in place), `adjust` (edits dealt among words of the same stem on a page), for the anchor from the wheel in addition `r2_order` (the 17 places of the row in random order before the sum); `all` (the whole text shuffled) only alongside"
control = "strength probe and gate with planted text before the manuscript: Latin written by the same rule to the shape of the manuscript. Anchor from the wheel: the plant read on 12, 6 and 3 pages (59 of 60 cells), on f57r + f66r not. Free anchor: C above all draws in 16 of 16 cells on 12 pages, E only in some; both hands pass only on the axis `sum near`"
script = "workbench/b0/2026-12-07_kotva/anchor_run.py (shared anchor_common.py; demo anchor_show.py, ceiling anchor_ceiling.py, pieces for the pool anchor_pool.py); component scripts/box/battery/additive_key.py"
commit = "see git log"
verdict = "no (12, 6 and 3 pages of hand 2 and hand 3; anchor from the wheel in three rules and a free anchor on the axis `sum near`; Latin, on a narrower selection Italian, Occitan, Middle High German): none of the 31 views that the gate recognised reads. f57r + f66r undecided (the gate failed there), a side rule does not stand there"
result = "manuscript: C above all 20 draws of all nulls in 0 of 80 cells, C and E in 0 of 80; not even the weaker reading (C only) stands in any of 41 views. Plants of the anchor from the wheel have C −3.15 to −3.92 and E 0.52 to 0.82, the manuscript C −4.14 to −5.05 and E 0.21 to 0.57, in the middle of its nulls"
facts = ["I422"]
files = ["registration.json", "plant.jsonl", "manuscript.jsonl", "gate_run.txt", "manuscript_run.txt", "verdict_run.txt", "profiles_run.txt", "ceiling_run.txt", "show_hand2_sum_near_tall_run.txt", "show_f66r_sum_near_tall_run.txt", "plant_sum_doubled_e.jsonl"]
data_in_git = true
filled = "builder (branch kotva_1207), 7 Dec 2026"
```

**Where the assignment came from.** A hypothesis of the outer reader; RemoteFox gave the go-ahead to try it on 7 Dec, it is not his sentence. It follows `2026-12-05_homofon_reader` (I419): there every pair (stem, edit) had a free letter and 41 to 59% of the words were discarded. The additive key is its special case with few parameters, so it reads every word whose stem and edit occurred in training. Before the registration, at the suggestion of the outer reader, there were added a fixed anchor from the wheel, the null `r2_order`, clean components of the sum and a side rule for f57r + f66r.

**Result:** no. The manuscript does not stand above the nulls in any of the 80 cells (C above all 20 draws of all nulls: 0; the number of draws below the text has a median of 8 to 17 of 20), while plants of the same shape are returned by the reader with the anchor from the wheel from 0.79 to 1.00 letters and the gate recognises them. The share of unread words is small, as it should be: 0 to 2.5% with the anchor from the wheel (7.5% for hand 3 when a stem without a row sign is not read), 13 to 20% with the free anchor.

**Limits:** one key per 12 pages (a key that changes per page this reader does not see); stem N4 and edit according to `stem_common`; first reading of the word from `box.sources`; the free anchor has a weak search (ceiling below) and in both hands passes the gate only on one axis; f57r + f66r undecided; one seed per cell.

## How it is read

- **Text** from `box.sources`, first reading of the word. Hand 2 f75r to f80v (4,481 words), hand 3 f103r to f108v (5,589 words), the same 12 + 12 pages as I419; the short sections are the first 6 and 3 pages and f57r + f66r (376 words; the key is learned on f66r, f57r is read).
- **Split** by pages alternately: 1st, 3rd, … training, 2nd, 4th, … held-out part. A held-out word is read when all its parameters occurred in training; otherwise it is unread (for the battery a slip that interrupts the run of letters).
- **Axes.** `delta`: `whole` (one shift for the whole edit) / `sum` (shift = prefix + number of `e` + ending). `reach`: `free` (shift any of 17) / `near` (whole shift −3 to 3, each of the three components −1 to 1). `merge`: with unification `e o d y` → `e d y` / without. `anchor`: `free` (pos searched for each stem, envelope "any anchor") / `tall`, `first`, `last` (pos given by the place of the stem sign on the row of ring 2 from `box.sources.wheel.row`: `o l d r v x k m f/p 169v t s 170 171 y e 172`; the first gallows of the stem, otherwise the first sign of the stem that is on the row / the first such / the last such). `bare`: a stem without a row sign (`ain`, `ar`, `al`, `chal` …; 2.8% of the words of hand 2, 7.3% of hand 3) has one common searched place / is unread.
- **The components of the sum are clean.** The first form of the axis `sum` took the runs of `e` and the ending with its `e` (`qokeedy` = `qo/e2/eedy`), so `e` was counted twice. Before the registration it was replaced by the components of `box.battery.edit_digits` (prefix, number of `e` at most 3, ending without `e`); the lines of the old form are set aside in `plant_sum_doubled_e.jsonl` and nothing rests on them.
- **Search** (`box.battery.additive_key`): the same score as `many_to_one` (trigram of the language + homophone channel). The order of the alphabet on the row is searched with the values (move = swap of two places): the score is a language model over letters, so the search has to hold some order, and with a limited reach the order is part of the hypothesis that relabelling of a finished reading does not return. The battery solver then relabels the 17 letters freely anyway. Three stages: a free many-to-1 key over all classes, interleaving of the additive key onto its letters (C, 10,000 starts, three times), climbing on the full score with kicks. Annealing of the additive key from a random start does not find the planted key.
- **The end is the battery:** held-out letters as `decrypt.Reading` (section = page, a read word one place, an unread one a slip), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Plant** (`anchor_common.planted`): Latin written by the same rule to the shape of the manuscript, one letter per word. The classes are the pairs (stem, edit) of the section with frequencies; a key of the same kind (values within reach, anchor from the wheel given) is interleaved so that the sums of class frequencies per letter fit the language. Three knobs (a repeated letter is written by the same class, the finger stays on the stem, the word twice) are set to the shares of the same neighbours of the manuscript. Without scribe errors; alongside a form with 5% local errors.

How much the plant differs from the manuscript (`profiles_run.txt`; manuscript / plant, 12 pages):

| | classes | entropy of classes | entropy of stems | entropy of edits | same class beside | same stem beside | unread | deviation of sums per letter |
|---|---|---|---|---|---|---|---|---|
| hand 2, free anchor `whole free` | 1,120 / 803 | 8.39 / 8.11 | 7.00 / 6.80 | 4.46 / 4.43 | 0.012 / 0.013 | 0.036 / 0.037 | 0.138 / 0.092 | 0.001 |
| hand 3, free anchor `whole free` | 1,907 / 1,380 | 9.44 / 9.15 | 8.06 / 7.81 | 4.87 / 4.84 | 0.010 / 0.008 | 0.031 / 0.026 | 0.202 / 0.141 | 0.001 |
| hand 2, `sum near` anchor `tall` | 1,120 / 811 | 8.39 / 8.16 | 7.00 / 6.84 | 4.46 / 4.39 | 0.012 / 0.014 | 0.036 / 0.036 | 0.000 / 0.000 | 0.066 |
| hand 3, `sum near` anchor `tall` | 1,907 / 1,381 | 9.44 / 9.18 | 8.06 / 7.87 | 4.87 / 4.84 | 0.010 / 0.011 | 0.031 / 0.033 | 0.000 / 0.000 | 0.072 |

The plant has fewer classes (rare pairs are drawn with replacement) and 0.2 to 0.3 bits lower entropy; with the anchor from the wheel and a narrow reach the sums per letter do not fit for 7% of the words (the key writes some letters rarely).

> ?? Finding about the manuscript, side: the knob "finger stays on the stem" came out on 12 pages at 0.004 to 0.254 (`profiles_run.txt`). Neighbouring words have the same stem N4 only in 3.6% (hand 2) and 3.1% (hand 3); a planted text with the stem frequencies of the manuscript has 2.9 to 4.4% and 2.6 to 4.1%, that is the same. A comparison with the stem frequencies alone (shuffled text) is not computed here. The notion that the scribe holds a finger on the stem and changes only the edit has at the level of stem N4 in these two sections no support.

## Strength probe and gate

`plant.jsonl`, `gate_run.txt`. Letters back = share of read held-out words read as the letter of the plant.

| anchor | length | letters back | unread (plant) | C above all draws | read (C and E) |
|---|---|---|---|---|---|
| free | 12 pages | hand 2 0.55 to 0.76; hand 3 0.38 to 0.63 | 8 to 15% | 16 of 16 | hand 2 5 of 8, hand 3 3 of 8; both hands only `sum near` and `sum near merge` |
| free | 6 and 3 pages | 0.24 to 0.59 | 8 to 21% | 4 of 8 | 0 of 8 |
| from the wheel | 12 pages | 0.79 to 1.00 | 0 to 1% (`bare unread` 2.5 and 7.5%) | 29 of 30 | 29 of 30 (no: `whole free` anchor `last`, hand 2, C above 19 draws of `r2_order`) |
| from the wheel | 6 and 3 pages | 0.78 to 1.00 | 0 to 2.5% | 24 of 24 | 24 of 24 |
| from the wheel | f57r + f66r | `sum near` `tall` and `last` 1.00; others 0.21 to 0.48 | 0 to 8% | 0 of 6 | 0 of 6 |

- **The free anchor has little strength.** C stands above the nulls always (z 2.6 to 11 in σ of the nulls), E passes or does not pass by one or two draws. Ceiling (`ceiling_run.txt`): with the true shifts and alphabet the stems anneal to 0.81 to 0.90 letters; the search of the reader ends at 0.47 to 0.73 and with a score below the basin of the truth (−7.37 against −7.13 bits per word). What is hard is the small outer space (shifts + order of the alphabet); more starts, warm re-annealing, weighted kicks, alternating blocks and an outer greedy search did not overcome it.
- **The anchor from the wheel has strength**, even on 3 pages (1,303 and 1,434 words), where I419 and the free anchor see nothing. The null `r2_order` distinguishes the plant from a shuffled row (C of the plant −3.15, of the nulls −3.7 to −4.5).
- **f57r + f66r:** the reader on the axis `sum near` returns all 87 letters, but the battery solver on 87 letters smears out the strength (C above 14 to 18 draws). Under the main rule the section is undecided.
- **5% errors:** the anchor `tall` `sum near` read in both hands (0.98 letters); the free `sum near` not (hand 3 0.33 letters).
- **Other languages** (`sum near`): anchor `tall` Italian and Occitan read in both hands, Middle High German not; free anchor Middle High German in both, Italian and Occitan only in one hand.

> !! **Two side rules, registered before the manuscript; the verdict does not rest on them.** (1) "Only C above all draws of all nulls": a weaker reading for the axes where the gate did not recognise the plant on E, so that the manuscript says something there too. (2) Only for f57r + f66r: the reader's own `order` above all 20 draws of each of the three nulls. It does not go through the battery, so a pass would mean "worth a second run", not "reads". The plant recognises it on the axes `sum near` with anchor `tall` and `last`; the estimate of a false pass from the draws (each draw as a text against the others) is 6 of 360, that is one of 60 per cell, the measure does not resolve more.

`z` is `decrypt.z_against` in σ of the nulls (from `ef029ab7`), about 1.41× larger than z in FAKTA up to I420; it is not compared with the numbers of I419 without recomputation and decides nothing.

## Registration

`registration.json` (sha256 `5f9e455c…`), written after the gate and before the first run on the manuscript, with fingerprints of 13 files and of the reading layer (`box.sources.fingerprint`); `anchor_run.py manuscript` and `verdict` verify it and after a change of a file refuse. A separate file with fingerprints as for I419, not `box.control.rule.Registration`: there are 80 cells and each has its own nulls. 41 views (axis × language × length): 31 with a passed gate in every unit (19 on 12 pages, 6 on 6, 6 on 3), 8 only for the side reading C (free anchor), 2 for the side rule f57r + f66r.

## Manuscript

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 80 cells, once.

**Verdict according to the registration: no.** Reads 0 of 31 views; alongside: C stands in 0 of 41 views; the side rule on f57r + f66r does not stand (`order` above 0 to 6 of 20 draws).

How many of the 20 draws of each null lie below the manuscript (least / median / most over axes and nulls) and z:

| anchor, section | C | E | unread |
|---|---|---|---|
| from the wheel, hand 2, 12 pages | 0 / 14 / 20, z −2.4 to +3.8 | 0 / 13 / 20, z −2.0 to +2.6 | 0 to 2.5% |
| from the wheel, hand 3, 12 pages | 0 / 8 / 20, z −2.4 to +3.0 | 0 / 10 / 18, z −1.6 to +1.2 | 0 to 7.5% |
| from the wheel, hand 2, 6 and 3 pages | 0 / 10 and 11 / 20 | 0 / 8 and 11 / 20 | 0 to 2.2% |
| from the wheel, hand 3, 6 and 3 pages | 0 / 10 and 15 / 20 | 0 / 7 and 13 / 19 | 0 to 2.4% |
| from the wheel, f57r + f66r | 3 / 4 / 9 | 0 / 1 / 2 | 1.1 and 2.3% |
| free, hand 2, 12 pages | 1 / 17 / 20, z −2.0 to +2.7 | 1 / 12 / 20 | 13 to 14% |
| free, hand 3, 12 pages | 3 / 9 / 17, z −0.9 to +1.1 | 1 / 9 / 20 | 20% |

The weakest Latin plant on 12 pages that the gate recognised has the lowest z 2.5 (C) and 2.1 (E) for the anchor from the wheel and 4.0 and 2.2 for the free one; individual nulls are occasionally jumped by the manuscript with all 20 draws (C for the anchor from the wheel in 7 of 174 comparisons), never all nulls of one cell at once.

- **The cheaper explanation first:** the null `all` (the whole text shuffled, free anchor): hand 2 `whole free` C −4.62 against `all` −4.66 and `line` −4.70; hand 3 −4.72 against −4.63 and −4.68. What the battery sees is given by the frequencies of the classes; the order of the words adds nothing.
- **Hand 2 lies at the upper edge of the nulls, hand 3 in the middle**, just like in I419: the own `order` of hand 2 stands above all draws of one null in 16 of 68 comparisons, for hand 3 in 4 of 68. It is the order of words within a line of hand 2, not a language according to the battery.
- **The geometry of the row does not help:** against the null `r2_order` (row shuffled) the manuscript does not stand; with the true row of the wheel it is not read better than with a random one.

## Demo on words

`show_hand2_sum_near_tall_run.txt` (key of hand 2, `sum near`, anchor `tall`), `show_f66r_sum_near_tall_run.txt` (key learned on f66r). The column `place` is the place on the row (1 to 17), `key` the letter of the reader, `solver` the letter after relabelling by the battery solver, `null` the key of one draw of the null `line`. The letters are classes, not a claim that `a` is a.

```
f66r.54   word      stem   adjustment  place  key  solver  null     (klíč ruky 2)
          qokeeody  keoy   qo/e2/dy        5  u    u       r
          qokeody   keoy   qo/e1/dy        7  r    i       o
          qokeody   keoy   qo/e1/dy        7  r    i       o
          qokar     kar    qo/e-/-         8  e    e       e
          sheky     sheky  -/e1/y          9  i    t       o
          qokeeody  keoy   qo/e2/dy        5  u    u       r
          okedy     ky     o/e1/edy        7  r    i       o
          kodary    kodary -/e-/y          9  i    t       r
          key: urreiuri   solver: uiietuit   null: rooeoror
```

The key learned on f66r reads the same line as `taaectes` (solver `issrmirn`, null `ssssssis`) and lines f66r.50 to .55 as `amtaebaac / gseseteee / apperasru / pmproutios / taaectes / tseaesno`; the held-out f57r.1 to .6 as `a.eppiapu / iatuunoacgnf / tcauepna / iupfiagpg / eir / tsfaieica` (a dot = unread `odain`: one of its components did not occur on f66r).

Key of hand 2, the first lines of the held-out page f75v and of the training page f76r (reader | solver | null):

```
f75v.1   miriiupns     | ltittuori     | crorenfaa
f75v.3   lieeubunino   | nteeudurtri   | aoeensnscso
f75v.5   uniaeuutitc   | urtaeuustsi   | nsctennipiu
f76r.1   mtimntffilln  | lstlrspptnnr  | fmefsmcfeaat
f76r.2   csimueetaido  | iitlueesatci  | laicneriuisc
f76r.3   goeorimmasatn | mieiitllaiasr | mcgeoreeuiuis
```

The babble `qokeeody qokeody qokeody` reads as `u r r`: three words of the same stem are three places side by side (5, 7, 7), that is a repeated letter, and the key of the null writes the same with other letters (`r o o`). The rule turns the babble into letters, but a language does not arise from them.

## Where it breaks and a hypothesis from the place

- The reader rests on the stem being an anchor and the edit a shift, both constant over 12 pages. On `f66r.54` the sequence `qokeeody qokeody qokeody qokar sheky qokeeody` gives the places 5 7 7 8 9 5: the edit moves the place by one or two, the stem `keoy` / `kar` / `sheky` hardly at all (the anchor `tall` is `k` for all, place 7). The letter would be carried here almost only by the edit, and that has in the section an entropy of 4.4 to 4.9 bits with a very uneven distribution (`-/e-/-` a quarter of the words).
- > ?? Hypothesis (mine, not measured): if the stem carries the place, it is not the place of one sign of the stem on the row, but the ring item from which the stem was copied (the stem as a whole, not its first or gallows sign). A test in place: for `f66r.54` and `f75r.38` take the ring items whose stem N4 matches the stem of the word and look whether neighbouring words of the line stand on neighbouring items of the same ring; if `keoy`, `kar`, `sheky` each lay elsewhere without order, the hypothesis fails. It is the direction of the probe `2026-12-04_kmen` (I codes there), not a new machine.

## What I did not do or narrowed

- Anchor from the wheel without unification `e o d y` (the axis `merge` only for the free anchor); `bare unread` only on the axis `sum near`.
- Short sections only with the anchor from the wheel and reach `near` (6 axes) and for the free anchor on two axes; on the manuscript of these the free anchor only `whole free` on 6 pages (only for reading C).
- Other languages and 5% errors only on the axis `sum near` (free anchor and anchor `tall`); the battery (solver and dictionary) is Latin.
- In the split of f57r + f66r the key is learned on f66r and f57r is read; the opposite split (key from f57r, 87 words) I did not run.
- One search seed per cell, one plant per cell of the gate. The rule "above all 20 draws" has a resolution of 1 / 21.
- Free anchor: the search does not reach the basin of the true key (ceiling above), its "no" is therefore weaker than for the anchor from the wheel.

## How to run it

From `data/`; each command processes the pieces that are not yet in `.jsonl` and ends after `--minutes`:

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py verdict > results/2026-12-07_anchor_shift_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_show.py --unit "hand 2" --delta sum --reach near --anchor tall
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_pool.py bundle --mode gate --shards 30 --out <folder>
```

`anchor_pool.py` packs the missing pieces and the probe modules into one script for a quick run on several machines and `collect` merges its outputs in; a line from such a run is identical to a local one to the digit (verified on one piece).

Tests: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_additive_key.py -q` from the root with `PYTHONPATH=scripts` (11) and from `data/` with the paths above `../workbench/b0/2026-12-07_kotva/` (21). After a change of `additive_key_native.c` rebuild: `python -c "from box.battery import additive_key; additive_key.build()"`.

Computation: probe and gate 13.8 core-hours, manuscript 11.8, the set-aside first form of the axis `sum` 1.7; total 27.3 core-hours (x86) according to the times in the lines; plus tuning of the search before the probe, which is not in the lines (an estimate of up to 2 core-hours).
