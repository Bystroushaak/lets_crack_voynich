# 2026-11-24 last_orders

```toml
name = "last_orders"
date = 2026-11-24
what = "Rules with a turn from a property of the word immediately before (`*.last`) read with a GIVEN alphabet order on the row from a list of 191 orders (a family in the pool, finished on 24 Nov)"
question = "Rules where the wheel has after a word only a few positions according to how the word before ended (gallows, last sign, ending in y) were not judged by untwist: planted Latin came back for a fifth of the pieces. Can they be judged when the alphabet order is not searched for but taken from a list, and only the table symbol → row is learned?"
measure = "Model: a letter lies at a place of the row 0..16 according to the order; row of the table = place of the letter + turn (mod 17), the turn is given by a rule from the written word before, the first word of a line without a turn. The table symbol → row is learned by EM (state_sweep.fitted without autokey) from 4 random starts, the language is a bigram of the order language over its classes. Found = best start at least 0.15 bit per symbol above the null AND at least 0.15 above the median of the other orders of the same rule and cut. Found ones go through the battery (box.battery, decrypt.measure with the null words, the first 4,000 places) and the read text is stored."
null = "Words of each line in a different order, the turn recomputed from that order, by the same code, 4 starts. Second reference: the other orders of the list under the same rule and cut."
control = "Planted text in the shape of the manuscript (lines, words, kinds of symbols and turns of eight pages), without filler and without scribe errors: (i) order from the list found 18 of 18; (ii) Latin in a random order outside the list 0 of 90 members; (iii) shuffled words of planted texts 0 of 18. See below. tests/analysis/test_last_orders.py"
script = "scripts/analysis/slovo/last_orders.py nad state_sweep.py, state_more.py, autokey_orders.py, autokey_reader.py, untwist.py"
commit = "see git log"
verdict = "no: none of the 42,784 members reads the manuscript; the best member stands +0.089 above the null and +0.049 above the other orders, the planted text read in every property and cut at least three times higher; judged in all seven properties (planted text read in 671 parts of 672)"
result = "check (i) 18 of 18 (0.974 to 0.997 letters back, +0.40 to +0.83 above the null, +0.16 to +0.52 above foreign orders), (ii) 0 of 90 (above the null +0.11 to +0.29, above the others at most +0.049), (iii) 0 of 18 (up to +0.010); manuscript sample 32 members: above the null +0.021 to +0.089, above the others at most +0.034; family 42,784 members, 672 parts, ~185 core-hours; in the pool on 24 Nov: 42,784 members, 672 parts, found 0, to repeat (from +0.10 above the other orders) 0; at most above the null +0.089 (`last_place` `front`), above the other orders +0.049 (`c053 gallows.last.line.5 front`); planted texts of the parts: read back 671 of 672 (0.96 to 0.99 letters), above the null at least +0.348, above the other orders at least +0.094 (`q`) to +0.283 (`last_place`); the threshold 0.15 above the others was exceeded by 556 parts (for `q` 6 of 96)"
facts = ["I369"]
files = ["rates_core_a000_run.txt", "check_i_core_run.txt", "check_i_front_run.txt", "check_i_battery_run.txt", "check_ii_core_run.txt", "check_ii_front_run.txt", "check_iii_core_run.txt", "check_iii_front_run.txt", "sample_manuscript_run.txt", "size_run.txt", "probe_run.txt", "probe_summary_run.txt", "try_last_orders_probe.json", "last_orders_run.txt", "planted_by_feature_run.txt"]
data_in_git = true
filled = "wheel agent (subagent), 24 Nov 2026"
```

**Question.** RemoteFox on 19 Nov 2026 ~16:00 (wheel agent's chat): "I don't know why we simply don't brute force over all states. like one step, two steps, n steps. then brute force over autokeys on X different variants, last letter, only some signs jump and so on. also I expect work from you in this". The choice of precisely this hole and the list of orders are axes of the wheel agent, not his. `untwist_sweep` and `untwist_tongues` searched for the row of a symbol and the alphabet order at once and for rules whose turn takes few positions they ended below the truth (`core` 210 of 1,040 pieces with planted Latin back). The turn is here visible in the written text, so with a given order only the table remains.

**Why the null from shuffled words is not enough.** A text written by a rule stands above its null under ANY order: the table absorbs every order where the wheel stands in the most frequent position, and shuffled words break that agreement. In check (ii) all 90 members with a foreign order stood above the null (+0.11 to +0.29; the threshold 0.15 above the null alone would "find" 80 of them). The true order is recognised only by the fact that it stands also above the other orders of the same rule and cut. Both conditions were recorded in the listing before the numbers.

**Check** (eight pages of `state_sweep` through `box.sources`: f66r, f58r, f49v, f85r1 his reading, f111r, f76r, f80r, f85r2 ZL; 3,815 symbols, 46 kinds of symbols on `core`, 49 on `front`; 4 starts for the text and for the null).

Share of starts at the level of the true table (`rates_core_a000_run.txt`, step 5, `a000`): `ends_y` 21 of 24, `gallows_place` 24 of 24, `last_place` 24 of 24. Hence 4 starts.

(i) Latin (once Italian) in an order from the list, read with it; steps 1, 5, 12, cuts `core` and `front`, eight different orders from axes a to e (`check_i_core_run.txt`, `check_i_front_run.txt`): found 18 of 18.

| rule | turn positions | letters back | above the null | above the median of 4 foreign orders | starts at the level of the truth |
|---|---|---|---|---|---|
| `gallows_place` | 4 | 0.974 to 0.997 | +0.41 to +0.61 | +0.25 to +0.36 | 4 of 4 |
| `last_place` | 12 | 0.985 to 0.996 | +0.46 to +0.83 | +0.28 to +0.52 | 4 of 4 |
| `ends_y` | 2 | 0.976 to 0.986 | +0.40 to +0.43 | +0.16 to +0.19 | 3 to 4 of 4 |

Battery on three planted texts (`check_i_battery_run.txt`, `core`, step 5): the two Latin ones it reads (E 0.65, z +40.7 and +6.3; the solver "in hoc libro con te n t a cui liber dicitur se c re tum secreto r u m…"); the Italian text gives the Latin dictionary E 0.42 and test A says occitan.

(ii) Latin in a random order outside the list, read by 11 Latin orders of the list under the same rule and `a000` under steps 2, 7, 11, 16 (`check_ii_*_run.txt`; three rules, step 5, both cuts): found 0 of 90. Above the null +0.11 to +0.29, above the median of the others at most +0.049.

(iii) The planted texts from (i) with the words of lines in a different order (`check_iii_*_run.txt`): found 0 of 18; above the null −0.013 to +0.010, above foreign orders −0.008 to +0.010. So the noise of the levels is ~0.01.

**Manuscript sample** (`sample_manuscript_run.txt`; orders `a000`, `c001`, `d000`, `e000` × `ends_y` step 5 and 1, `gallows_place` step 5, `last_place` step 5 × `core`, `front`): 0 of 32. Above the null +0.021 to +0.089, above the other orders at most +0.034 (`d000 last_place.last.line.5 front`). The battery did not run on the manuscript, nobody crossed the threshold. In the model the manuscript stands ~0.9 bit per symbol above planted Latin (−4.0 against −4.9), as in `autokey_orders`.

**Family** (`size_run.txt`): 7 properties of the word before whose turn takes few positions (`gallows`, `gallows_place`, `last_place`, `first_place`, `ends_y`, `q`, `a`) × step 1 to 16 × section line = 112 rules; × 2 cuts × 191 orders = 42,784 members on eight pages. An order and its row step (place → a × place) are the same order under a different step of the rule, the list holds one representative, so all steps are read. A part = one rule and cut under every third order of the list (63 to 64 orders spread over the axes), 672 parts, job file `data/last_orders_jobs.txt` (672 lines, names `last_orders_NNNN`).

A part stores raw numbers for each member (each start, the null). After a part is read, the battery goes to members 0.15 above the null and 0.15 above the median of the other members of the part. The first order of a part reads also its planted text (its rule, its order, the shape of the text) by the same path against 4 foreign orders, in every 25th part also through the battery. `summary` computes the margin from the median of ALL the other orders of the same rule and cut over all parts, prints the members +0.10 above the others that are not found (to be repeated with a different seed, because of the properties with two positions), and by property the median and the highest margin from the null (text written by a rule stood in (ii) at least +0.11 above the null under every order).

**Trial of the task path** (the first line of the job file under the name `try_last_orders_probe` with a checkpoint, one thread; `probe_run.txt`, `try_last_orders_probe.json`, `probe_summary_run.txt`): part 0 (`gallows.last.line.1 core`, 64 orders), registration `726c05e4867400d3`. Planted text `a000`: +0.440 above the null, +0.178 above foreign orders, 0.977 letters back, battery E 0.65 (z +12.0), test A latin, reads "is hoc libro con te n t a cui liber dicitur se c re tum secreto r u m…"; 381 s. 64 members: 919 s, above the null median +0.029, at most +0.048, above the other orders at most +0.020 (`c034`), found 0.

**Manuscript in the pool** (`last_orders_run.txt`, 24 Nov 2026, finished 08:27; 672 parts, eight pages).

- **Found 0 of 42,784 members**; none even in the band to repeat (from +0.10 above the other orders). At most above the null +0.089 (`d000 last_place.last.line.16 front`), at most above the other orders +0.049 (`c053 gallows.last.line.5 front`).
- **Where it is judged** (`planted_by_feature_run.txt`). The planted text was read back in 671 parts of 672 (0.96 to 0.99 letters; the only one not read: part 549, `ends_y` `front`, step 8). The double threshold "found" was, however, exceeded by only 556 parts: for the property `q` 6 of 96 and worse for steps 6 and 11 (`a`, `ends_y`). The read text stands there above the null as elsewhere (at least +0.348), only above the other orders less than 0.15: `q` +0.094 to +0.13, `a` and `ends_y` from +0.139. The threshold 0.15 above the other orders was too strict for properties with two positions; that is why it is judged by a direct comparison:

| property | cut | planted above the other orders: at least / median | manuscript at most above the others | ratio |
|---|---|---|---|---|
| `a` | `core` / `front` | +0.140 / +0.176; +0.139 / +0.175 | +0.020; +0.034 | 7.0; 4.1 |
| `ends_y` | `core` / `front` | +0.144 / +0.181; +0.145 / +0.180 | +0.025; +0.029 | 5.8; 5.0 |
| `first_place` | `core` / `front` | +0.242 / +0.260; +0.236 / +0.256 | +0.018; +0.022 | 13.6; 10.9 |
| `gallows` | `core` / `front` | +0.150 / +0.184; +0.150 / +0.185 | +0.024; +0.049 | 6.3; 3.1 |
| `gallows_place` | `core` / `front` | +0.234 / +0.246; +0.231 / +0.245 | +0.023; +0.032 | 10.2; 7.1 |
| `last_place` | `core` / `front` | +0.281 / +0.298; +0.283 / +0.297 | +0.025; +0.038 | 11.1; 7.5 |
| `q` | `core` / `front` | +0.094 / +0.124; +0.098 / +0.123 | +0.023; +0.033 | 4.2; 3.0 |

- **Verdict: ne**, in all seven properties and both cuts: the weakest read planted text stands above the other orders three to fourteen times higher than the best member of the manuscript, above the null four times and more (+0.348 against +0.089). The properties `gallows`, `first_place`, `q`, `a`, which were not in the checks (i) to (iii), are judged by the planted texts of the parts (48 parts per property and cut).
- **What is at the top** (a description, not a candidate): the cut `front` and the properties `gallows` and `last_place`, orders c049 to c053, b048 to b051 (almost identical orders). The manuscript has a margin above the null of +0.05 to +0.09 under every order; it is the seam (I90) and the fact that words close to each other share a gallows (I394).
- **Limits:** only the section `line` (turn from the start of the line) and 7 of 13 properties; eight pages; orders only from the list of 191 (an order outside the list the model does not find, check ii); one table for the whole text; planted text is Latin; 4 starts per member. Words with `l` in the middle are two words without a space (I374), so "the word before" is for about 6 words of 100 elsewhere than the family takes it; a bench read as one unit (I385 says `e`+sign+`e`). Both are untried axes of the text.

**Cost** (one x86 core): member ~14 s, part ~16 min, every 25th part ~22 min (battery on the planted text ~6 min); in total ~185 core-hours, plus ~7 min of battery for each found member.

**Limits.**
- Eight pages, four of them ZL; one table for the whole text; language bigram; turn of the whole table by places of the row 17; only mode `last` and section line (the first word of a line without a turn; section `page` differs only at the first word of a line and is not tried).
- For `ends_y` (two positions) the true order crosses the threshold 0.15 above foreign orders only by 0.01 to 0.04; check (i) had 4 foreign orders, the family has 190. `gallows`, `first_place`, `q`, `a` were not in the check, they are judged by the planted texts of the parts.
- An order close to the true one reads almost the same (planted `a006`, foreign `a000` lower by 0.05 to 0.13; planted `a000`, foreign `a001` lower by 0.0003): a found order is a class of close orders, not one.
- Planted texts of languages other than Latin the battery does not read (the solver and dictionary are Latin); there the margins and the letters back decide.
- An order outside the list the family does not find (check ii). That it would be revealed by the margin of all members from the null (floor +0.11) is an inference from Latin, three properties and step 5, not a measured property of the family.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py check --which i --cuts core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py run --part 0 --job try_last_orders_probe --checkpoint results/2026-11-24_last_orders/try_last_orders_probe.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py summary checkpoints/last_orders_*.json
```
