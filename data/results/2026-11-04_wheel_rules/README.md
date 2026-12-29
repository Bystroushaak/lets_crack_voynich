# 2026-11-04 wheel_rules

```toml
name = "wheel_rules"
date = 2026-11-04
what = "Rules of the state of the wheel as VM2 operations over the book of a short program (assignment of 4 Nov, RemoteFox with the f66r agent): the f66r column as the aiming of the beak (and the step H3), a turn by word / line, an autokey (piece, letter, disc 3 / 4), q = the prefix is not a letter + aiming under qokar, numbered signs as operations; one VM2 program reads and also writes the plant; a check and a first look at f58r and f66r by flat reading"
question = "Does a short program with a rule of the state of the wheel read more of the page than the same program with the turn fixed per paragraph, and more than on a shuffled text? Does the search find the planted rule?"
measure = "Gain = the flat value of the best reading (bits, each letter −log2 17, a skipped word −30) under the best parameters of the rule minus the same value with the rules off; parameters: turn and q fully, tables search_table (iterated local search, 300 to 1,000 tables)."
null = "By the same search, the same code: atoms = units dealt among the words of the paragraph (reading.dealt_words), words = whole words shuffled in the paragraph (the chain of the state interrupted, the writability of the word the same); for the column also the column dealt among the lines."
control = "A plant written by the SAME VM2 program in the mode write (core.forward), the shape of f58r (f66r for the column), Latin outside the models, scribe errors 0.04, without foreign pieces; program q1+below+bench2+item, family 12|34 beak in r3:30 (65 different tables of 68); it must win by 50 bits over atoms, words and a plant without the rule."
script = "scripts/bruteforcers/short_programs/wheel_rules_probe.py"
commit = "see git log (the rules branch)"
verdict = "check passed (16 of 16 plants, words null 3 of 3); the manuscript f58r and f66r on two programs nothing above the null (weak)"
result = "The check recognizes all eight kinds of rules: a planted rule gain 330 to 6,600 bits, null atoms −52 to 222, a plant without the rule −5,460 to 60; turn, q, col:aim and the autokey by piece are found exactly by the search (the gain of the truth), the others 0.68 to 0.96 of the gain of the truth. On f58r the autokey by letter reads from a program that reads 50 % of the words, 66 %, gain 1,549 bits, but shuffled whole words give 1,480 and 1,478: the state across words is not to be seen. The other rules on the manuscript under the null or in it."
facts = ["I278"]
files = ["control_rows.jsonl", "control_final.jsonl", "control_words_null.jsonl", "page_rows.jsonl", "page_nulls.jsonl", "page_words_null.jsonl", "sensitive_programs.json"]
data_in_git = true
filled = "by hand (wheel rules agent, 5 Nov 2026)"
```

**What was done.** Assignment `voynich-provoz/predavky/zadani_pravidla_kola_2026-11-04.md`: the rules from the conversation of RemoteFox with the f66r agent as optional VM operations, one implementation, no second copy of the wheel model. The rules are registers and instructions of one VM2 program over the codebook of a short program (`steps.Composer.codebook`); the same program reads the page back (Viterbi) and in the mode `write` writes the plant (`core.forward`), so the plant and the reading cannot each have a different rule. `steps.py`, `reading.py`, `short_programs_tworot.py` and `score_program` do not change.

**Family and register.** Settings from `steps.settings()` that aim with one beak (`geometry_vm.aim`) at the 68 places of the row: 4 families of 68 each (`12|34` beak `v` r4:1, `v` r3:30, `vo` r3:20; `123|4` `v` r4:1). Register T = the place the beak aims at; a turn by k = T + k mod 68, by a quadrant = T + 17 (the beak onto the same sign a quadrant further). The paragraph chooses the family and the start freely as today. Everything off is exactly the program `reading.compiled()` over the family: it reads bit by bit the same (values and letters, 3 programs × 4 families, test).

| rule | VM operation | whose |
|---|---|---|
| `col:aim` | at a line T = the place of the column sign + 17 z, the quadrant z is chosen by the scribe (`f` only 1, 2; `p` only 3, 4); `sh`, `air` and a line without a sign keep the turn | RemoteFox: "I just want to copy where which beak points" |
| `col:step` | `o` = back to `o` (quadrant free), another sign a fixed step, a table of steps per sign | agent (H3) |
| `turn` | T + k by word or on a new line (k = 17 a quadrant) | RemoteFox: turning by quadrants |
| `key:piece` | after each letter T + step[the written piece] | RemoteFox: "turn the wheel after each sign you write … the sign would tell me by how much" |
| `key:letter` | the same by the letter of the plaintext | agent (README of the short programs, 4¹⁷) |
| `key:disc3`, `key:disc4` | a step by what stands on ring 3 / 4 under the thread of the letter in this turn | agent, to his "the third disc is not a disc of the alphabet but of operations" |
| `q` | the prefix `q` / `qo` / `qok` of a word is not a letter (`q_prefix`); with `q_aim` at such a word T = one of the places of the row under `qokar` (52, 53, 54 = `l d r` of quadrant 4) | a jump to `qokar` and 2–4 letters per word his (I242); the aiming and the length of the prefix the agent |
| `ops` | where the intervention of the program is a numbered sign (`v`, 169v, 170, 171, 172; `program0.OP_SIGNS`), the sign is an operation on T (the next / previous / opposite quadrant, ±1 place), the letter is taken again, at most 2× | RemoteFox: "you get … to 171 at 4, so it maybe tells you turn the wheel … or choose another quadrant" |

**Check** (`control_rows.jsonl`, `control_final.jsonl`, `control_words_null.jsonl`; printouts `control_run_*.txt`, `control_final_*.txt` with the registration before the measurement). A plant written by the same program in the mode `write`, loss of letters up to 0.3; found = what the search found, truth = the gain of the planted parameters.

| kind | draw | planted → found | gain | gain of the truth | null atoms | plant without the rule | words off → on |
|---|---|---|---|---|---|---|---|
| `turn` | 4115 / 4116 | `word:51` → `word:51`, `word:17` → `word:17` | 6,570 / 6,462 | 6,570 / 6,462 | 0 / −30 | −3,870 / −2,940 | 0.38 → 0.96 |
| `q` | 4115 / 4116 | `q@` → `q@` (both) | 1,620 / 2,160 | | 0 / 0 | −1,740 / −5,460 | 0.70–0.76 → 0.97 |
| `col:aim` (f66r) | 4115 / 4116 | exactly | 3,810 / 3,528 | 3,810 / 3,528 | −30 / −52 | −2,730 / −2,370 | 0.52–0.55 → 0.97 |
| `ops` | 4115 / 4116 | another table, the same gain (only 172 decides) | 330 / 870 | 330 / 870 | 0 / 0 | 0 / 0 | 0.88–0.93 → 0.96 |
| `key:letter` | 4115 / 4116 | | 6,038 / 5,126 | 6,270 / 6,626 | 134 / 202 | 60 / 30 | 0.37–0.39 → 0.82–0.93 |
| `key:piece` | 4115 / 4116 | | 5,816 / 6,596 | 5,816 / 6,596 | 172 / 120 | 0 / 0 | 0.37–0.45 → 0.96 |
| `key:disc4` | 4115 / 4116 | | 5,610 / 6,052 | 5,820 / 6,052 | 154 / 222 | 0 / 0 | 0.42–0.44 → 0.94–0.96 |
| `col:step` (f66r, 1,000 tables) | 4115 / 4116 | | 3,150 / 2,250 | 4,110 / 3,330 | 0 / 30 | −120 / −180 | 0.49–0.57 → 0.83–0.85 |

The null `words` (whole words shuffled in the paragraph) on one draw: `turn` 8 bits (gain 6,570), `key:letter` 3,686 (gain 6,038), `key:piece` 2,371 (gain 4,373, 300 tables). With the autokey the shuffled words keep half of the gain: a skipped word carries hidden letters through the table of letters, it sets the state anew, and the autokey then fits each word separately. The plant leads by 1,700 to 2,400 bits, the check passed; but the null `words` is the only one for the autokey that measures the state across words.

**Prediction** (in the printout before the numbers): the manuscript nothing above the null, programs of up to two steps hardly read f58r.

**Manuscript** (`page_rows.jsonl`, `page_nulls.jsonl`, `page_words_null.jsonl`; his reading of f58r and f66r, `box.sources`). Two programs sensitive to the turn: the check `q1+below+bench2+item` (f58r reads 6.7 % of the words) and `q1+below+bench2+sign` (a candidate of wave 1, reads 50 %).

| program | kind | found | gain | null atoms | null words | words off → on |
|---|---|---|---|---|---|---|
| `…+item` | `turn` | `line:23` | −116 | −150, −120 | | 0.067 → 0.056 |
| `…+item` | `q` | `qok@` | −120 | 30, 0 | | 0.067 → 0.062 |
| `…+item` | `ops` | | 90 | 38, 60 | | 0.067 → 0.075 |
| `…+item` | `key:letter` | | 746 | 520, 502 | | 0.067 → 0.134 |
| `…+item` | `key:piece` | | 690 | 480, 502 | | 0.067 → 0.129 |
| `…+item` | `key:disc4` | | 716 | 326, 326 | | 0.067 → 0.131 |
| `…+item` | `col:aim` (f66r) | | −30 | −154, −116; column −30, −30 | | 0.073 → 0.070 |
| `…+item` | `col:step` (f66r, 300 tables) | | 4 | 124, 120; column 34, 60 | | 0.073 → 0.073 |
| `…+sign` | `turn` | `line:34` | −506 | −202, −461 | | 0.504 → 0.450 |
| `…+sign` | `q` | `qo@` | −599 | −211, 0 | | 0.504 → 0.488 |
| `…+sign` | `ops` | | 67 | 33, 27 | | 0.504 → 0.515 |
| `…+sign` | `key:letter` | | 1,549 | 1,024, 1,200, 1,065, 1,065 | 1,480, 1,478 | 0.504 → 0.662 |

The autokey is above the null `atoms` everywhere, but `atoms` also breaks the inside of the words and a shuffled text has less to gain from; the null `words` (added after this look, registration `control_run_words_null.txt`) gives at `key:letter` 1,480 and 1,478 against 1,549. The excess of the autokey over `atoms` at `key:piece` and `key:disc4` therefore means nothing until it has the null `words`.

**Result:** The rules of the state of the wheel are in the VM as switchable registers and the check recognizes them all (16 of 16 plants, gain 330 to 6,600 bits above the null and above a plant without the rule; `turn`, `q`, `col:aim`, `key:piece` are found exactly by the search). On f58r and f66r on two programs nothing above the null: the autokey by letter +1,549 bits against 1,479 from shuffled words, the `q` jump and the turn by word or line read worse than without them, the column as aiming on f66r −30 (the program reads f66r at 7 %). Weak, not no.

**Limits:** two programs, one page (f58r) and f66r only with a program that hardly reads it; a flat model without language (the straightener only for finalists, not run); the null `words` only at `key:letter` and only 2 deals; the search of tables does not always reach the truth (`key:letter` 0.77 and 0.96, `col:step` 0.68 and 0.77); one register T, the paths of the quadrants of the input (`steps.Walk`) do not yet work with the rules; only families with one turning part (not two turns); the autokey steps only by quadrants (0, 17, 34, 51), the steps 0–67 are not written by the plant (it runs into dead places); a plant without foreign pieces (F = 0); `ops` sees only interventions at a numbered sign (26 cells of 1,105 in the check family), hence the small gain. Axis C (the syllable as a unit) belongs to the straightener and the plant, not the VM: the VM reads the 17 classes of the row, whatever they mean. The solver (CP-SAT, z3) is not built, neither is in the venv. The first look (`first_look/`) ran with an annealing search by one item, which after the descent only rearranges neighbours (the autokey 0.65 to 0.75 of the gain of the truth); hence `search_table` (iterated local search). In `control_rows.jsonl` are the `key:*` rows of that older search, `control_final.jsonl` holds.

**Files:** `scripts/bruteforcers/short_programs/wheel_rules.py` (rules, reading, writing, search), `wheel_rules_probe.py` (check and manuscript), tests `tests/bruteforcers/test_wheel_rules.py`; `sensitive_programs.json` = 925 of the 1,480 programs of wave 1 that have in some family at least 20 different tables (without `find` 283), that is, programs on which a rule of state has something to change.
