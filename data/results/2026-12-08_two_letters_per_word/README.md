# 2026-12-08 two_letters_per_word

```toml
name = "two_letters_per_word"
date = 2026-12-08
what = "Reader \"a word carries two letters of the same alphabet of seventeen: the first is in the choice of the stem, the second in the choice of the edit, the plaintext is an interleaved stream L1(w1) L2(w1) L1(w2) L2(w2) …\". Axis A: two free many-to-one maps (class of the first half → letter, class of the second half → letter) searched together, four divisions of the word, both orders. Axis B: L1 = alphabet[place of the anchor of the stem on the row of ring 2], L2 = alphabet[(place + shift of the edit) mod 17]"
question = "Can a continuous section of one hand be read as a language when every word carries two letters, one by the stem and one by the edit? And does the blind spot exist that the hypothesis claims: readers of one letter per word do not see such a text?"
measure = "C (bits of Latin per letter after the battery solver) and E (share of letters in Latin forms of 3 or more letters) on held-out pages; alongside the share of unread letters and of undivided words"
null = "same code, 20 draws each, every draw with its own search and its own solver run: `line` (inner words of a line in a new order), `adjust` (second halves dealt among words of the same first half on a page), `halves` (second halves shifted by one word: L2 of word i is read with L1 of word i + 1), for B in addition `r2_order` (the 17 places of the row in random order)"
control = "strength probe and gate with planted Latin before the manuscript, the plant written by the same rule with the words of the manuscript to its shape, two search seeds: A read in both hands under both seeds in 23 of 32 views on 12 pages, on 6 and 3 pages and on sections with f66r in none; B in no view in both hands. Cross check: a plant of two letters is not read by readers of one letter (only stem, only edit, anchor + shift), a plant of one letter is not read by the reader of two letters"
script = "workbench/b0/2026-12-08_dvojice/pair_run.py (shared pair_common.py; pieces for the pool pair_pool.py, demo pair_show.py, pairs without a word pair_describe.py, check of the search pair_search_check.py); component scripts/box/battery/many_to_one_groups.py"
commit = "see git log"
verdict = "no (A: 23 views, 12 pages of hand 2 and hand 3, Latin, two seeds): no view reads. 47 views undecided (plant not read), among them the whole axis B, shorter sections and sections with f66r. A blind spot on the plants exists and the reader closes it; the manuscript is not in it"
result = "manuscript: C and E above all 20 draws of all nulls in 2 of 92 cells, each only under one seed and in one hand; C alone above all nulls in 3 of 92, E alone in 6 of 92. C −3.46 to −4.04, E 0.18 to 0.52 (nulls C −3.48 to −4.48, E 0.21 to 0.49; plants C −3.32 to −3.65, E 0.28 to 0.66, back 0.73 to 1.00 letters). Against `halves` C stands above all 20 draws in 31 of 92 cells, against `adjust` in 6 of 92"
facts = ["I430", "I431"]
files = ["registration.json", "plant.jsonl", "manuscript.jsonl", "entropy_run.txt", "search_check_run.txt", "gate_run.txt", "profiles_run.txt", "unwritten_pairs_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_stem_21_merge_run.txt", "show_stem_12_run.txt", "show_head_p2_21_cut_run.txt", "show_f66r_f57r_stem_12_run.txt"]
data_in_git = true
filled = "builder (branch dvojice_1208), 8 Dec 2026"
```

**Where the assignment came from.** A hypothesis of the outer reader of 8 Dec 2026 and a supplemented assignment; it is not RemoteFox's thesis. His is only the sentence about the number of signs per word (`remotefox/remotefox_loupani_obalky_skrtani.md`, 10 Nov 2026, ~19:45): "to me one sign seems terribly little, that would be realistically a few pages of text for the whole Voynich. I'd rather expect 2-4". The hypothesis adds to it where the two letters are (stem, edit), and claims a blind spot: a reader from stems alone reads every second letter, a reader from edits alone the second half, readers (stem, edit) → one letter squash the pair into one, and in all three cases the language disappears.

**Result:** no. The manuscript does not stand above the nulls in any of the 23 views that the gate recognised (0 of 23; 2 of 92 cells pass with one seed and not with the other). Plants of the same shape are returned by the reader from 0.73 to 1.00 letters and it reads them as Latin. The blind spot is real on plants: a text written with two letters per word is not read by three readers of one letter (C −4.67 to −5.00 against −3.38 and −3.43 for the reader of two letters).

**Limits:**

- **The reservation from I412, corrected.** I412 says that the edit at a known stem carries 1.8 to 1.9 bits per word. Before the measurement I concluded from it that L2 at a known L1 has few bits per letter. That does not hold: 17 letters are a coarse function of hundreds of stems, so few bits of the edit at a known STEM does not prevent many bits of L2 at a known L1. Measured: bits of the second half at a known first, manuscript / plant of the same division written with the words of the manuscript itself, 12 pages: `stem` 1.39 / 1.37 (hand 2) and 1.38 / 1.37 (hand 3); `head_p2` 1.82 / 1.80 and 1.76 / 1.88; `mask` 2.77 / 2.85 and 3.26 / 3.19 (`profiles_run.txt`). A plant that the reader reads as Latin has the same conditional entropy as the manuscript; the binding of the edit to the stem therefore does not exclude the hypothesis in advance and only the null `adjust` decides.
- Latin only; one key per section (a key that changes per page or with the state of the wheel the reader does not see); first reading of the word from `box.sources`.
- The divisions of a word are four and none has both halves around 3.5 to 4 bits except the mask, which does not divide half of the words (table below).
- Axis B, shorter sections (6 and 3 pages) and sections with f66r are undecided, not refuted.
- On texts of tens to hundreds of letters the battery solver decides on ties and another machine breaks them differently (section Agreement of the pool); the verdict stands only on 12 pages.
- The finding about the search (section below) holds for this shape of the task; it may concern older results, it is not verified.

## How it differs from what was measured

A reader that gives from one word two letters, L1 from the stem and L2 from the edit, into the same alphabet and interleaved, with a plant and the gate C + E, was not measured. Closest:

| what | what read | how it differs |
|---|---|---|
| I419, `2026-12-05_homofon_reader` | class of a word (stem N4 + edit) → 1 letter, 48 or 64 most frequent classes | one letter per word; the pair is squashed into one |
| I421, `2026-12-07_grouped_edit_reader` | only the edit as a digit, k = 2 to 4 words → 1 letter | the stem discarded; a letter over more words, not two in a word |
| I422 and I423, `2026-12-07_anchor_shift_reader` | alphabet[(pos(stem) + delta(edit)) mod 17] → 1 letter | stem and edit are summed into one letter |
| `2026-12-07_anchor_over_words` | k words → 1 letter (anchor + shift), or word = sign on a ray and ring | one letter per word or per more words |
| I398, `2026-11-24_wordwise_units` | every unit of the canon = a letter, one common map, nulls `inside` and `chain` | more letters per word, but one map over units, not stem against edit |
| `per_page_unit_decoder.py`, `positional_slot_decoder.py` (`remotefox/remotefox_otoceni_a_uprava.md`) | 2 to 4 letters per word by units with a key per page; three positional alphabets | code outside `main`, without a folder of results and without the gate C + E; units of a word, not stem N4 against edit |
| I336, I337, I420, I424 to I427 | quadruples on a dial, selection of words, two discs, descriptions | does not concern |

A refinement of 8 Dec 2026 to the row `per_page_unit_decoder.py`: "without the gate C + E" is not exact. The probe computes C and E through `box.battery.decrypt` and compares them against the nulls; what it lacks is the rule "above all draws" (it reports z and the number of draws), 20 draws per null (the default is 12) and a registration before the run on the manuscript.

## Entropy of the halves of a word

`entropy_run.txt` (`pair_run.py entropy`). The target from the assignment: both halves around 3.5 to 4 bits; a half below 2.5 bits = a weak division, marked in advance.

| division | first \| second half | hand 2: classes, bits first / second / second after first | hand 3 | f66r + f57r | undivided |
|---|---|---|---|---|---|
| `stem` | stem N4 \| whole edit (prefix, number of `e`, ending) | 762 and 55; 7.00 / 4.29 / 1.39 | 1,346 and 70; 8.06 / 4.63 / 1.38 | 7.19 / 4.28 / 0.71 | 0 |
| `head_p1` | prefix + head \| run of `e` + ending | 771 and 11; 7.05 / 2.77 / 1.35 | 1,435 and 12; 8.30 / 2.71 / 1.17 | 7.39 / 2.54 / 0.52 | 0 |
| `head_p2` | head \| prefix, run of `e` + ending | 689 and 42; 6.58 / 3.96 / 1.82 | 1,244 and 43; 7.71 / 4.07 / 1.76 | 7.08 / 3.67 / 0.83 | 0 |
| `mask` | the longest of 24 beginnings (`qok`, `ok`, `ch`, …) \| the ending that the mask over `e e o d y` writes, or one sign of family `a` (rule of I427) | 20 and 21; 3.17 / 3.29 / 2.77 | 22 and 29; 3.49 / 3.77 / 3.26 | 3.22 / 3.83 / 2.52 | 0.53 / 0.58 / 0.65 |

- No half is below the threshold of 2.5 bits; `head_p1` is just above it (2.54 to 2.77) and its second half has 10 to 12 classes, that is fewer than 17 letters.
- The first half has everywhere except the mask 6.6 to 8.3 bits, because there are hundreds of stems; under the hypothesis they are homophones. The only division with both halves on target is the mask, and it does not divide 49 to 65% of the words (the reader reports those as unread, it does not discard them).
- Axis `merge` (`-eody` and `-edy` one class) changes nothing in hand 2, in hand 3 it removes 13 classes of the stem; axis `cut` (the initial gallows of a paragraph as a setting) removes up to 44 classes of the first half (for the mask none).

## How it is read

- **Text** from `box.sources`, first reading of the word. Hand 2 f75r to f80v, hand 3 f103r to f108v (12, 6 and 3 pages), f66r + f57r (learned on f66r, f57r is read) and f66r + f57r + f88v (learned on f66r and f88v). Pages alternately: odd training, even held out.
- **Axis A.** Every class of the first half and every class of the second half gets one of the 17 letters (two many-to-one maps into the same alphabet), both are searched together on the interleaved stream of the training pages. The score is the Latin trigram over letters + a homophone channel **separately for each half** (`box.battery.many_to_one_groups`): with a common channel a letter written half by stems and half by edits costs one bit more per occurrence and the search pulls toward a key where every letter belongs to one half of the word. Order `12` = L1 then L2, `21` = L2 then L1. The order of the alphabet is not searched, the battery solver unscrambles it.
- **Axis B.** Anchor = the place of the sign of stem N4 on the row of ring 2 (`box.battery.stem_runs`, rules `tall` / `first` / `last`), taken from the stem without the `y` that stands in N4 for the ending: `chedy` has the stem `ch y`, the anchor is searched in `ch` and does not fall into `y`. A stem without a row sign (`ch`, `sh`, family `a`, bench) has its own searched place. L1 = alphabet[place], L2 = alphabet[(place + shift of the edit) mod 17]; the shifts, those places and the order of the alphabet are searched (`box.battery.additive_key`, places of the row given; the first stage, free letters of classes, by the two-stage search of axis A).
- **Unread:** a half whose class the training pages did not have, and a word that the division does not divide; both are for the battery a slip and break the chain. The share is in every row of the outputs.
- **The end is the battery:** held-out letters as `decrypt.Reading` (section = page, letter one place), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Read** = C and E above all 20 draws of each null of the axis. z is alongside and does not decide.
- **A second search seed** for every cell that passes the gate: a view goes to the manuscript only when the plant passes in both hands under both seeds, and on the manuscript it must read under both.

## Finding about the search: the old budget does not find the true key even though it has a better score

`search_check_run.txt` (`pair_search_check.py`): plant of axis A (`stem`, order 12, 12 pages), score in bits per letter of the training pages, three seeds.

| | hand 2 (488 classes, 4,818 letters) | share of letters as planted | hand 3 (700 classes, 5,544 letters) | share |
|---|---|---|---|---|
| planted key | −5.406 | 1 | −5.577 | 1 |
| all classes at once, annealing start 6 bits (budget of the readers of 5 and 7 Dec) | −5.578 / −5.643 / −5.607 | 0.14 / 0.10 / 0.15 | −5.844 / −5.812 / −5.782 | 0.10 / 0.03 / 0.05 |
| all classes at once, start 300 bits, 16 restarts | −5.260 / −5.260 / −5.463 | 0.90 / 0.89 / 0.47 | −5.847 / −5.844 / −5.827 | 0.13 / 0.08 / 0.05 |
| two stages: first the 80 most frequent classes, then the whole stream (this probe) | −5.260 / −5.260 / −5.261 | 0.89 / 0.89 / 0.89 | −5.499 / −5.438 / −5.501 | 0.76 / 0.88 / 0.76 |

- With a start of 6 bits the search returns a key that has a **worse** score than the planted one and reads 3 to 15% of the letters: the reader is blind for a reason that is not in the text. A move of a class seen three hundred times costs hundreds of bits, so the frequent classes freeze where a random start put them.
- A hot start suffices for 488 classes, not for 700; two stages (frequent classes alone, rare ones break the chain; then the whole stream with re-annealing from 10 bits) find the key in both hands.
- **What it may concern:** only undecided cells of older readers that search `many_to_one` or `additive_key` over hundreds of classes with a start of 6 bits (I419, I421 to I423, `anchor_over_words`): a cell where the plant was not read could have been unread because of the search. Where the gate read the plant it does not concern: there the search found the key and the verdict about the manuscript stands. It is not verified; it is a decision about the next run, not a finding about the manuscript.

## Plant and gate

Plant: Latin written by the same rule to the shape of the section with its own words. A key of the same kind is interleaved so that the words of each PAIR of letters give the share of that pair in the language; the plaintext is taken by two letters and each pair is written by a word of the section whose halves carry it, drawn by frequency. A pair that no word carries is left out (`skipped`). The scribe's knobs (the same class for a repeated pair, stay on the same first half, the word twice) are set to the shares of the same neighbours in the manuscript. Without filler, without scribe errors.

Profile, manuscript / plant, 12 pages, order 12 (`profiles_run.txt`):

| | word classes | bits of the first half | bits of the second | second after first | same word beside | same first half beside | pairs left out |
|---|---|---|---|---|---|---|---|
| hand 2, A `stem` | 1,116 / 786 | 7.00 / 7.13 | 4.29 / 4.85 | 1.39 / 1.37 | 0.013 / 0.015 | 0.038 / 0.040 | 0.04 |
| hand 3, A `stem` | 1,904 / 1,268 | 8.06 / 7.82 | 4.63 / 4.95 | 1.38 / 1.37 | 0.011 / 0.012 | 0.033 / 0.035 | 0.00 |
| hand 2, A `head_p2` | 1,129 / 791 | 6.58 / 6.75 | 3.96 / 4.48 | 1.82 / 1.80 | 0.013 / 0.013 | 0.049 / 0.043 | 0.10 |
| hand 2, A `head_p1` | 1,129 / 718 | 7.05 / 6.80 | 2.77 / 3.19 | 1.35 / 1.47 | 0.013 / 0.011 | 0.030 / 0.027 | 0.25 |
| hand 2, A `mask` | 155 / 145 | 3.18 / 3.75 | 3.29 / 3.69 | 2.77 / 2.85 | 0.038 / 0.036 | 0.138 / 0.119 | 0.22 |
| hand 2, B `tall` | 1,116 / 703 | 7.00 / 6.78 | 4.29 / 4.72 | 1.39 / 1.46 | 0.013 / 0.013 | 0.038 / 0.036 | 0.27 |

The plant has a quarter to a third fewer word classes than the manuscript (a pair of letters picks frequent words) and the second half richer by half a bit; neighbours and conditional entropy it keeps.

Gate (`gate_run.txt`):

| | strength probe (C and E above 20 draws of `line`) | read, seed 1 | read, seed 2 | views in both hands under both seeds |
|---|---|---|---|---|
| A, 12 pages | 59 of 64 cells | 54 | 52 of 54 | 23 of 32 (`stem` 6, `head_p1` 3, `head_p2` 7, `mask` 7) |
| A, 6 pages | 8 of 10 | 7 | 3 of 7 | 0 of 5 |
| A, 3 pages of the hands | 4 of 10 | 3 | 1 of 3 | 0 of 5 |
| A, f66r + f57r and + f88v | 0 of 10 | 0 | | 0 of 10 |
| B, 12 pages | 4 of 28 | 3 | 0 of 3 | 0 of 14 |
| B, shorter and f66r | 0 of 6 | 0 | | 0 of 4 |

- Read plants of A on 12 pages: C −3.32 to −3.65, E 0.28 to 0.66, back 0.73 to 1.00 letters; medians of nulls C −3.74 to −4.60, E 0.20 to 0.50.
- Nine views of A on 12 pages are undecided: in one hand or under one seed the plant did not pass the probe (the search did not find the key or only partly, back from 0.01) or the gate (E above 15 to 19 of 20 draws of `adjust` or `halves`).
- The second seed makes sense: for 11 cells that passed with the first the second did not pass (2 on 12 pages of A, 4 on 6 pages, 2 on 3 pages, 3 for B).
- With 5% local errors (half a wrong word, half swapped neighbouring words of a line), for information only: A read in 8 of 10 cells, back 0.70 to 0.92; B in none of 2.

## Cross check of the blind spot

12 pages, against the null `line` (`gate_run.txt`); C of the text / median C of the null, in parentheses how many of 20 draws are below the text in C and in E.

| plant written | reader | hand 2 | hand 3 | |
|---|---|---|---|---|
| with two letters (A `stem` 12) | two letters (A `stem` 12) | −3.43 / −3.94 (20, 20) | −3.38 / −4.04 (20, 20) | read, back 0.90 and 0.91 |
| with two letters | only stem → letter | −4.80 / −4.76 (3, 20) | −4.69 / −4.72 (14, 17) | unread |
| with two letters | only edit → letter | −4.72 / −4.69 (4, 20) | −4.67 / −4.79 (19, 3) | unread |
| with two letters | anchor + shift → 1 letter (I422) | −5.00 / −4.90 (0, 10) | −4.87 / −4.98 (19, 4) | unread |
| with one letter (anchor + shift) | two letters, A `stem` 12 | −3.91 / −3.86 (2, 11) | −4.02 / −3.92 (1, 4) | unread |
| with one letter | two letters, B `tall` 12 | −3.83 / −3.80 (4, 11) | −3.94 / −3.83 (4, 15) | unread |

The blind spot exists: a text written with two letters per word is not seen by the kinds of readers so far, and vice versa. This reader closes it for axis A on 12 pages.

## Manuscript

`verdict_run.txt`, `manuscript_run.txt`. Registration `519faacb…` (`registration.json`) before the first reading of the manuscript; 23 views × 2 hands × 2 seeds = 92 cells, each with three nulls of 20 draws. Prediction written in the registration: no view reads.

| division | cells | C of the manuscript | E of the manuscript | medians of nulls C | medians of nulls E | unread | C above all 20 draws of `halves` | C above all 20 draws of `adjust` |
|---|---|---|---|---|---|---|---|---|
| `stem` | 24 | −3.70 to −3.92 | 0.31 to 0.52 | −3.78 to −4.48 | 0.34 to 0.45 | 0.07 to 0.10 | 14 | 4 |
| `head_p1` | 12 | −3.46 to −3.90 | 0.35 to 0.52 | −3.48 to −3.86 | 0.39 to 0.49 | 0.07 to 0.11 | 5 | 1 |
| `head_p2` | 28 | −3.77 to −4.00 | 0.35 to 0.49 | −3.81 to −4.43 | 0.35 to 0.46 | 0.06 to 0.09 | 9 | 0 |
| `mask` | 28 | −3.66 to −4.04 | 0.18 to 0.31 | −3.67 to −4.11 | 0.21 to 0.31 | 0.54 to 0.58 | 3 | 1 |

- **Read 0 of 23 views.** Two cells meet the rule under one seed (hand 2 `stem` 21 `cut`, seed 1; hand 3 `head_p1` 12 `merge cut`, seed 1), under the second seed and in the second hand not. Without the second seed they would be read as a finding.
- By nulls, over all 92 cells: C above all 20 draws of `line` in 13, `adjust` in 6, `halves` in 31; E in 20, 14 and 13. Median z: C +0.5 / 0.0 / +1.1, E +1.0 / +0.3 / +0.2.
- The manuscript lies where its nulls lie (C around −3.8), the plant 0.3 to 0.5 bits per letter higher.

## Demo

`show_f66r_f57r_stem_12_run.txt`: axis A, `stem`, order 12, key searched on f66r, read f57r. This view is **undecided** (the reader does not return the plant on such a short section: back 0.11), the lines are a demo of what the key does, not a reading; f66r is moreover a training page.

```
f66r.54 (učicí stránka)
   qokeeody   keoy | qo/2/dy   -> i l
   qokeody    keoy | qo/1/dy   -> i s
   qokeody    keoy | qo/1/dy   -> i s
   qokar      kar | qo/0/-     -> o r
   sheky      sheky | -/1/y    -> u t
   qokeeody   keoy | qo/2/dy   -> i l
   okedy      ky | o/1/dy      -> o u
   kodary     kodary | -/0/y   -> c a
   čte se: ilisisorutilouca

f57r.3 až f57r.6 (odložená stránka; mezi f57r.5 a f57r.6 je hranice odstavce)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   il ?t is su iu se ss i?
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  ?i ?t se al ?t in ?e se ?i
   f57r.5  qokcho daiin cheeodam                                            ?r lo ?o
   f57r.6  tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam     ?o ?n ct ap ?i im ?a ?d ?n
```

On f66r.54 one can see what the hypothesis demands of the text: four words with the stem `keoy` give a plaintext with the same letter every other one (`i?i?i?…i?`), and only the second changes. On f57r 29% of the letters are unread: stems that f66r does not have (`cheooky`, `dchos`, `tcheodal`, …).

The three best views on 12 pages of hand 2 (by the number of nulls above which all 20 draws stand), held-out pages as the solver writes them, next to the plant of the same axis and the first draw of the null `halves` (`show_stem_21_merge_run.txt`, `show_stem_12_run.txt`, `show_head_p2_21_cut_run.txt`; the first ~150 letters):

```
A stem, pořadí 21, merge
  rukopis  esresiref?tae?erorisercuorinutmaaligali?i?attuetcui?i?umdeusaffoorininenesumenreseofpousairiusiderunidutrenisieminesinesaoideiatuioridal??esortaarniumuereuei
  plant    isdee?iraniadisputantetaliganeonfidosifiomn?sde?ignitadefidosofie?reditiutauistotilesauicanng?tolomeunesomnesaliiueraciterfilosofantescettameniiueriiudigotorusdicuntu   (zpět 0,90)
  halves   iurumetum?dus?rpunedicuinmodicaumdelide?i?ireiscuin?i?itaatlateadmedisipuretaoramatdoiscaeeemradipesadicaamecetrulicusicuidnieureeamedide??comeuscuectaaaamaa?ilisuet

A stem, pořadí 12
  rukopis  reametam?cas?egabonicainmedicuamtebite?i?ireiscain?i?ituutruteocmodisigalutuneumutdeodcueeemludipumudicuumeretralicasicaoesieareeumodide??comoascaerpuuuumuu?ilisaet
  plant    dinomeliisdeopapiadiaputte?a?ilinecnon?ilosotiumneediglitate?ilosoliopreditiutaristotidita?inennaptocoreusetomne?abiiuerocitersilosopandessestamenuiueriiudicatoreica   (zpět 0,90)
  halves   mitaestn?ssx?tsarsteniasiotalistuesuui?u?iiiaultas?o?iuiitruituuixtesiriosurntiaisanmacpeteuosmtainrmtliitesectnascisscimsrbeieseuitmeui?uc?imsenteescititis?taimiese

A head_p2, pořadí 21, cut
  rukopis  igmanimabnori?etccitatlisuinusoratipati?i?aloieslii?i?umseubapbecuininamasumilmenesucuusaimiusitaculitusmetinieminesinesiuideiaruicuitanr?escuoramtiumuemeuei?inatnin
  plant    tetalibinecnonpisupiomnesmeri?nitatepisopiepreditiutaristotilesuuicennaptomeusetomnesuliiferaciterpis?ntessettameniuueriiudicutoresdidunturmatematiciumatesimediaprod   (zpět 0,94)
  halves   ifiiceticnfmo?ituusuipeeriscinumarefire?i?ireeonuer?i?inuatiureofiscidiresanuliacatisostueeecsusitamusinuacemettusitudituoidieumeeuisside?mtaismoleemtuauacau?isireet
```

In the plant Latin is visible even with reading errors (`…reditiutauistotilesauicanng?tolomeunesomnesaliiueraciterfilosofantes…`, in the third view `…reditiutaristotilesuuicennaptomeusetomnes…`; read as "…aristotiles auicenna ptolomeus et omnes alii ueraciter filosofantes…"). From the manuscript the solver composes syllables of Latin (`…ininenesumen…`, `…inesinesa…`, further in the same output `cuininininem`, `cuinusinusin`): it is a repetition of the same pairs, babble rewritten into letters, and the null `halves` gives the same.

## Where it breaks

- **Against `adjust` the manuscript does not stand.** When the edits are dealt among words of the same stem on a page, the text reads equally well (C above all 20 draws in 6 of 92 cells, median z 0.0). Which edit stands at which occurrence of a stem, that is under a fixed map edit → letter no language is carried.
- **Against `halves` C often stands** (31 of 92 cells, for the division `stem` 14 of 24), E not (13 of 92). The reader thus sees something, but it is a known thing: which edits go with which stem inside a word. The null `adjust` keeps this binding and the manuscript does not stand above it; of the hypothesis there remains only the binding stem and edit, not two letters.
- **Mask:** in five cells of hand 2 C of the manuscript is below all 20 draws of `halves` (z −2.6 to −5.3): its own pairing of the beginning and end of a word is worse for Latin than pairing with a neighbour. Over all 28 cells of the mask the median z is 0.0, so I do not take it as a rule, only as a place to look.
- **Axis B breaks earlier than at the reader, on words** (`unwritten_pairs_run.txt`, hand 2, 12 pages). L1 = alphabet[place of the anchor] means that every anchor is ONE letter at the start of a pair: the anchor `k` has 28.8% of the words (`tall`; 23.3% `first`, 26.0% `last`), `o` 13.2%, `t` 12.4%, whereas the most frequent letters of Latin in the alphabet of seventeen have `i` 11.6%, `e` 10.9%, `u` 9.3%. Under an interleaved key a word has only 152 of 289 pairs of letters (`tall`; 155 `first`, 178 `last`) and 27.7% of the pairs of the plaintext have no word (22.1% and 15.9%): missing are for example `tu`, `si`, `re`, `li`, `de`, `di`, `ur`, `ac`, `ar`, `ne`, `as`, `ss`, `un`, `pe`, `le` (`tall`), `nt`, `li`, `or`, `de`, `ni` (`first`). For axis A 4.1% are missing (`an`, `ib` and rare ones). The plant B is therefore a holey Latin and a free map of classes finds on it a deeper nonsense (−5.0 bits per letter) than the planted key (−5.23; a one-off diagnostic at the build, hand 2 `tall`, without its own output); the reader does not return it and the axis is undecided. In itself it says: by the rule "anchor from the row = first letter" Latin cannot be written with the words of the manuscript as long as `k` is a quarter of the anchors.
- **Short sections:** on 6 pages 7 of 10 cells pass with one seed and with both in both hands no view; on f66r + f57r ~150 to 170 letters are read and the plant does not return (back 0.00 to 0.53).

> ?? Hypothesis from the break (the builder's, not measured): a fixed map edit → letter is what does not hold. The manuscript does not stand above `adjust`, but the reader sees the binding of stem and edit; the edit is therefore not a second letter of the same alphabet read always the same way, but is read in a state that the word before left (the seam as an imprint of the state of the wheel from the end of the previous word). A test with the same components: class of the second half = (edit, last sign of the previous word), that is L2 = g(edit, seam), the first half unchanged; the null `adjust` deals edits only among words of the same stem with the same seam. If even that does not stand above `adjust`, the edit carries a letter in no fixed table.

## Agreement of the pool with the local run

A trial piece under its own name, the same script locally and on a machine of another architecture: on 6 pages of hand 2 (2,345 words) the line of the text and of all 20 draws of the null match to the digit. On a text of 62 read letters (`mask`, f66r + f57r + f88v) the line of the text and `order` and `unread` of all draws match, but 5 of 20 draws differ in C and E: the letters of the reader are the same, `decrypt.solve` diverges, which for letters that do not occur in a short text chooses among ties. Sections with f66r are therefore computed locally; all 12 of their cells are undecided.

## Decisions that are not mine

- Whether the undecided cells of I419, I421 to I423 and `anchor_over_words` should be rerun with a hot start and two stages because of the finding about the search.
- Whether axis B with a free anchor should be tried (L1 = alphabet[searched place of the stem]); with an anchor from the row Latin cannot be written with the words of the manuscript.
- Whether to follow the hypothesis from the break (the second half read by the seam).

**Files:** `registration.json` (registration before the manuscript with fingerprints), `plant.jsonl` and `manuscript.jsonl` (a line per text and per null of a cell), `entropy_run.txt`, `search_check_run.txt`, `gate_run.txt` (probe and gate, a line per cell), `profiles_run.txt`, `unwritten_pairs_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `show_*_run.txt`. Cost: plants 48.7, manuscript 28.3, together 77 core-hours (x86_64 and aarch64), plus under a core-hour locally. Nothing was removed from the outputs (there is no interpreter warning or local path in them).
