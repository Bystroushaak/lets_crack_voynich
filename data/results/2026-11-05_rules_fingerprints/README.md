# 2026-11-05 rules_fingerprints

```toml
name = "rules_fingerprints"
date = 2026-11-05
what = "Two sharp traces of the wheel rules (wheel_rules.py, I278) instead of the total V: (1) doubled words when turning by a quadrant per word (RemoteFox's anti-letters), (2) a smaller variety of the tails of q-words at the jump under qokar (q_aim). Forward: plants in the shape of f58r written by the same machine with the rule and without, against f58r."
question = "Does the share of doubled words, or the variety of the tails of q-words, differ between a plant with the rule and without it enough that the manuscript would choose one side?"
measure = "(1) the share of neighbouring words of a line that are the same (exactly, and with merged e/i runs); (2) the entropy of the first and second unit of the tail of q-words (after the prefix qok) divided by the entropy of the same unit of the other words."
null = "a plant without the rule (1: rules off; 2: only the cut-off prefix qok, a check of the jump by wheel_rules)"
control = "plants: (1) turn word by 17, 34, 51 places and turn line by 17 against off; (2) q_prefix qok with q_aim against without; 3 to 4 draws, 3 to 4 programs (with the cut unit and without), without scribe errors, loss of letters as a probe of the rules"
script = "scripts/analysis/kolo/rules_doublets.py, scripts/analysis/kolo/rules_qtail.py, scripts/analysis/kolo/rules_qtail_pages.py"
commit = ""
verdict = "indistinguishable (check failed: plants with the rule and without overlap)"
result = "(1) f58r 0.6 % doubled neighbouring words (2 of ~330); plants 0 to 5.7 % by draw with the rule and without, no distinction. (2) f58r 28 q-words, entropy ratio 0.91 / 0.83; a plant with the jump 0.75 to 0.99, only the prefix 0.79 to 1.12, overlap. Both traces are below the resolution on one page; in (2) moreover the entropy from 28 occurrences comes out shifted down, hence a ratio below 1 even without the jump."
facts = []
files = ["rules_doublets_run.txt", "rules_qtail_run.txt", "rules_qtail_pages_run.txt"]
data_in_git = true
filled = "by hand (wheel agent, 5 Nov 2026)"
```

**What was done.** The probe of the rules (I278, `try` `708b77` and `dafadb`) gave for the turning, the jump `q` and the autokey nothing above the null with the same freedom: the total V does not see the rule, because the rule adds freedom. Here two narrow predictions, each with a plant written by the same machine (`wheel_rules.write`) with the rule and without.

**Result:** Neither trace on one page tells the rule from its switching off; the spread between draws is larger than the difference between the rules. Indistinguishable, not "no".

**Limits:** one page (f58r) and few events (2 doublings, 28 q-words); the forward run for only one number; without scribe errors. More data will come only from more pages, and those have by the theory each its own setting, so the measure would have to be computed per page and summed.

**Files:** `rules_doublets_run.txt`, `rules_qtail_run.txt`.

**By pages of hand 2** (`rules_qtail_pages.py`, `rules_qtail_pages_run.txt`; 44 of 46 pages with at least 5 q-words):
- **Measure:** d = the entropy of the first (second) unit of the tail of q-words minus the mean entropy of equally large random samples of the other words of the page; S = the sum over pages.
- **The check failed, and not because of the number of pages.** A plant with the jump (`q_aim`) came out at the first unit in 3 of 4 draws *more varied* than a plant with only the prefix (−0.35 against −2.26; −0.53 against −3.29; −2.49 against −0.18; −0.74 against −2.00). A fixed position of the disc is a fixed substitution, so the variety of the tail copies the variety of letters, not the position. The prediction "the jump will narrow the tails" was wrong and no number of pages saves it.
- **Manuscript:** S −12.4 / −37.3, but that is done by the position in the word (after a gallows there almost always comes `e`, `a` or `ch`). Comparing the same position (the tail after `qok` against the tail after `ok` in words without `q`; 12 pages, 97 and 151 words) S is only −1.0 / −2.3, roughly −0.1 / −0.2 bits per page. The tails of q-words are almost the same as the tails of ok-words: `q` behaves as a prefix on an ordinary ok-word, not as a separate regime of the tail.
