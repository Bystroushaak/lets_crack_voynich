# 2026-11-20 untwist_sweep

```toml
name = "untwist_sweep"
date = 2026-11-20
what = "Every rule of the rotating wheel with a visible turn and every cut of a word without a rule, untwisted to places of the row without an assumption about the order of the alphabet and judged by a battery of tests (a family for the pool)"
question = "The families reader_sweep, state_sweep and state_more judged a rule by the likelihood of a learned table with the alphabet on the row in order: a shuffled alphabet they did not see and they put out no text. Does Latin come out of the manuscript under some rule when the order of the alphabet is not assumed and the reading is judged by a battery?"
measure = "Under a rule whose turn is visible in what is written (state_sweep, state_more, hidden 0) a symbol stands on one row of the table and the place of the row = the row of the symbol − the turn. The row of each symbol is searched (climbing from 20 starts, the measure a Latin bigram over the letters of the places + a channel of homophones; untwist.py). What stands at least 0.15 bit per symbol over the better of two nulls, and the first piece of each part always, goes through box.battery.decrypt.measure (tests A, C, d1, d2, E) and the read Latin text is saved."
null = "The words of each line in another order (the turn recomputed from the shuffled words), twice; in the battery the words of a line in another order (`words`, three nulls, six in the check of the candidates)."
control = "Every piece has its own Latin laid on the row in a secret random order and written by the same rule; only pieces where at least 0.9 of letters came back are judged. In every part the first piece goes with its planted Latin the whole way through the battery; a verification run on four machines gave the same numbers and text. tests/analysis/test_untwist.py, test_untwist_sweep.py"
script = "scripts/analysis/slovo/untwist_sweep.py"
commit = "see git log"
verdict = "no: no rule with a visible turn gives Latin from the manuscript, not even when the order of the alphabet on the row is not assumed; for pieces that passed the battery at most 0.49 letters lie in words of the Latin dictionary (median 0.33), for planted Latin 0.56 to 0.74"
result = "33,652 pieces, planted Latin back for 21,466; 799 passed the battery, of them 313 judged: letters in words of the dictionary median 0.334, the most 0.487; the text over the better of the nulls the most +0.263 bit per symbol, median +0.003."
facts = ["I359"]
files = ["untwist_sweep_run.txt", "candidates_run.txt", "probe_run.txt", "probe.json"]
data_in_git = true
filled = "by hand (write-up, 20 Nov 2026)"
```

**Question.** RemoteFox 20 Nov 2026 (the wheel agent's chat): "well but that's what we have those gradient descent batteries of tests and other things that can shuffle the outputs back, no?"; "how the fuck do you tell that you have found something or not?"; "like what is the whole run of what the pool is solving now even for?"; "write this into the skill, like that it should be used every time we try to brute force something of yours. write to the controller to throw everything out of the pool and then coordinate with the controller and the other agent so that the things from yesterday and today go into the pool again with this".

**Verdict: ne.** Eight pages (four his reading, four ZL), Latin, 601 parts, 297 core-hours.

| cut of a word | pieces | planted Latin back (≥ 0.9) |
|---|---|---|
| `core` | 9,761 | 8,453 |
| `front` | 9,761 | 8,433 |
| `start,end` | 3,457 | 1,021 |
| `high,end` | 3,457 | 1,013 |
| `front,ending` | 2,305 | 739 |
| `core,ending` | 2,305 | 765 |
| `start` | 833 | 376 |
| `high` | 833 | 355 |
| `piece` | 833 | 310 |
| 106 schemes of `reader_sweep` without a rule (`cut:`) | 106 | 0 |
| `unit` without a rule | 1 | 1 |

- **Rules.** The text stands over the better of its two nulls the most by +0.263 bit per symbol (`start,end one.sum.line.8@a+one.sum.line.8@b`), 81 pieces by 0.15 and more; planted Latin stands by 0.3 to 0.4. The battery reads from those pieces a mixture of letters: letters in words of the dictionary (test E) at most 0.487, median 0.334, the same as for the nulls.
- **A check of a candidate** (`candidates_run.txt`, six nulls, the values of the nulls printed): `front,ending one.sum.page.6@a+one.sum.page.6@b`: test C (bits of Latin per letter) text −4.469, nulls −4.74 to −4.77, so the order of words under the rule carries something; but test E text 0.418, nulls 0.39 to 0.45, the words are not from it ("ter ii uocem as un c a te lu a ui caue do n i de…"). Planted Latin in the same cut and rule: letters back 1.000, E 0.737 against nulls 0.45, it reads "in hoc libro contenta cui liber dici tur secretum secretorum…".
- **The trap of two symbols.** For 106 schemes `cut:` without a rule the battery gives 0.55 to 0.61 of letters in words of the dictionary and reads rows of short Latin words ("p et usi com ope mel o di rum…"). It is not a reading: words of a line in another order give the same (`cut:Pbt|Baicy none`: text 0.560, nulls 0.528 to 0.576), the planted Latin does not come back at all in those cuts (0.006 to 0.19 of letters) and its "reading" looks the same (0.546). Two symbols per word are assigned to a consonant and a vowel and the dictionary finds short words in that row always. The test E is useless for cuts of two symbols without nulls.

**Limits.**
- A third of the pieces are not judged: the planted Latin did not come back (mainly cuts of two symbols and rules with few positions of the turn; all 106 schemes `cut:`). About those the result says nothing.
- Only rules with a turn visible in what is written. An autokey on the plaintext letter (hidden ≠ 0) is not covered: five searches of the second relation of the thread did not find planted Latin, even though the measure recognises the truth.
- The search needs a text of around 4,000 symbols; Latin; the solver and the dictionary of the battery are Latin.
- The deviations in the checkpoints are from three nulls and for test E they jump (some nulls come out the same); judge a candidate by the `candidates` form with the values of the nulls.
- Four of eight pages are ZL.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme core --rule one.sum.line.5 --battery
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py summary checkpoints/untwist_sweep_*.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py battery checkpoints/untwist_sweep_*.json --piece "front,ending one.sum.page.6@a+one.sum.page.6@b"
```
