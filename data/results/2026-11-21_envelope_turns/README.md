# 2026-11-21 envelope_turns

```toml
name = "envelope_turns"
date = 2026-11-21
what = "The null of the envelope of the branch `two` (a wheel with items dealt within a ring, rings 3 and 4 together, his words with shuffled signs) and an analysis of the turns for the best envelope: by which turn each word of his pages is written and what predicts the turn"
question = "(1) Is the 0.77 of the envelope `two3one` more than a wheel dealt by the same code gives? (2) For how many words is the turn forced? (3) Does the forced turn of a word predict the end of the word before, the seam, the first sign, the turn of the word before, the place in the line, the length of the word before? (4) Which word does the envelope not compose and where does it break?"
measure = "(1) The share of words of his four pages that a base composes with the turn free at every letter, the best over `q` as sieve 0. (3) H(turn of word n | property) in bits over forced words against 40 draws with the words of each line in another order; turn = delta (the place of the sign of the letter minus T, mod 68)."
null = "(1) A wheel with the items of rings 1, 3, 4 dealt among places of the same ring (`box.wheel.dealt_items`; marks stand), items of rings 3 and 4 dealt among places of both, his words with shuffled signs; 10 draws each. (3) The words of each line in another order, 40 draws."
control = "Planted texts by the same code, prediction z ≥ 3: the autokey `two.one` (`aim:plain.q1`) is not seen by the analysis by prediction (at most z +2.2); a planted seam (`aim:lastrow.near`): the turn by the last sign of the word before z −0.6 (forced whole words) and +2.6 (forced first piece); a planted quarter per word (`turn:word:17`): the turn of the word before z +3.9, the step z +2.6. The check by the first sign did NOT pass."
script = "scripts/analysis/kolo/envelope_turns.py"
commit = "see git log"
verdict = "no for the envelope as a measure of the wheel: the drawn wheel 0.7696 words of its pages, dealt on average 0.761 to 0.768 (2 to 5 of 10 draws equal or higher); the envelope `two3one` measures the stock of starts of items of rings 3 and 4, not where they stand. The only base where the arrangement does anything is `pair` (0.541 against 0.468 ± 0.031, 0 of 10; half of it an artefact of the null, see `2026-11-22_pair_readable/`). A turn predicts only the seam"
result = "The drawn 0.7696, dealt mean 0.761 to 0.768, rings 3+4 together 0.675 to 0.718, shuffled signs 0.627 (0 of 10). The best envelope composes 875 of 1,137 words, a single decomposition has 34 (`aiin` 14, `s` 11); 109 words with a forced first piece: the turn by the last sign of the word before z +6.2 (seam), by the first sign of the word nothing. It does not compose 262 words: `ch`/`sh` after the first sign 155, a bench gallows 53."
facts = ["I363"]
files = ["null_run.txt", "turns_run.txt", "turns_words.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** The wheel agent's step after reading the branch `two` (21 Nov 2026): the envelope composes 0.77, the best member with a rule of the turn 0.32; the agent read it as "pieces are enough, the rule of the turn is missing" and wanted to list the turns and look for what predicts them. The envelope had no null until then.

**Verdict: the envelope 0.77 says nothing about the wheel; "pieces are enough" does not hold.**

- **The null of the envelope** (`null_run.txt`, the five best bases `two3one`/`one` and the base `pair`, 10 draws each):

| base | drawn | dealt within a ring | rings 3+4 together | shuffled signs of words |
|---|---|---|---|---|
| `two.near\|one\|q1\|dr4.7\|hr3.20…` | 0.7696 | 0.7609 ± 0.0080 (2 of 10 higher) | 0.6831 (1 of 10) | 0.6274 (0 of 10) |
| `two.near\|one\|q2\|dr3.30\|hr4.1…` | 0.7696 | 0.7619 (4 of 10) | 0.7176 (3 of 10) | 0.6274 (0 of 10) |
| `two.near\|one\|q3\|dr3.25\|hr4.14…` | 0.7696 | 0.7636 (5 of 10) | 0.6747 (1 of 10) | 0.6274 (0 of 10) |
| `two.near\|one\|q4\|dr4.33\|hr3.20…` | 0.7696 | 0.7678 (4 of 10) | 0.7178 (3 of 10) | 0.6274 (0 of 10) |
| `two.near\|one\|q1\|dr4.1\|hr3.25…` | 0.6825 | 0.6822 (6 of 10) | 0.6974 (6 of 10) | 0.5535 (0 of 10) |
| `two.near\|pair\|q1\|dr4.33\|hr3.20\|pr4.33.head.3\|ar3.20.head.4\|br3.20.tail.1` | 0.5409 | 0.4683 ± 0.0311 (0 of 10) | 0.3982 (0 of 10) | 0.2898 (0 of 10) |

  The envelope `two3one` therefore measures what starts of items rings 3 and 4 have, not where they stand; the gap envelope–member says nothing about the wheel. The order of signs inside his words does matter, though (shuffled 0.63).
- **Decompositions** (`turns_run.txt`, the best envelope `two.near|one|q1|dr4.7|hr3.20|pr4.7.head.3|ar3.20.head.4|b-`): of 1,137 words it composes 875, a single decomposition has 34 (`aiin` 14, `s` 11, `saiin` 3); most have 6 to 1,000 decompositions (the wall of a free shape). Each word with all decompositions is in `turns_words.txt`.
- **What predicts the turn.** Words with a forced first piece (109): the turn by the last sign of the word before z +6.2 (after `-y` the mark points at `tchor` in 19 of 36), by the class of the seam z +4.2, by the place in the line z +3.0; by the first sign of the word nothing (z +0.9). It is the seam (I90, I145), not a new rule. The check by the first sign did not pass, so the analysis says nothing about a rule of the turn in the manuscript.
- **What the envelope does not compose** (262 words, 225 shapes): `ch`/`sh` after the first sign 155, a bench gallows 53, a gallows or `g` after the first sign 21, an ending in the family `a` 16 (`dain`, `ain`). The most frequent `otchedy`, `otchdy`, `qokchdy`, `shcthy`, `lchey`, `cphedy`.
- **A hypothesis of the subagent (weak, 22 words, not measured further):** at the start of a line the mark points only at `tchor` (14 of 22: `tosheo`, `todal`, `tal`, `tcheo`) or `s` (8 of 22: `sair`, `saiin`, `skaiin`), two positions a quarter of the row apart.

**Limits.**
- The null of the dealt wheel of the same day (`dealt`) stretches the signs of short items over a foreign arc; for `pair` the gap is therefore half an artefact (a fix by the null `matched` in `2026-11-22_pair_readable/`). For the envelope `two3one` the conclusion "a dealt wheel composes the same" is conservative against that: the dealt wheel, even with the flaw, reached the drawn one.
- The analysis of the turns only for one base and only over words with a forced turn (34 and 109).
- The check by the first sign did not pass (see the header).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py null > results/2026-11-21_envelope_turns/null_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py turns --words results/2026-11-21_envelope_turns/turns_words.txt > results/2026-11-21_envelope_turns/turns_run.txt
```
