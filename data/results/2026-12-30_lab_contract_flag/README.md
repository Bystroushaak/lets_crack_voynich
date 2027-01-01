# contract_flag: one flag for both things the wheel does not hold

```toml
date = "2026-12-30"
name = "lab_contract_flag"
family = "astrolab_lab"
what = "Two cells of the table: contraction-flag-held-for-the-line (excluded) and leaf-setting-couples-single-i-and-gallows-inside (added, open). One flag of the hand says when two neighbouring units are drawn as one (t + ch -> cth, ii -> i), for a word, a line or a leaf."
question = "Is the contraction of a gallows inside a bench and of a single i one act of the hand held by a flag for the whole line (or word, or leaf)?"
measure = "Pairs of the two things in the same form (contracted or not) inside a line, word or leaf, against the null, and the number of the 200 deals that reach the text."
null = "The two forms dealt again among the things of one kind inside the leaf, 200 times (for the leaf scope: over all leaves)."
control = "A text written by the same writer with a hidden flag per word or line, half of the things disobeying it: found 4 of 4 times for the line scope (0 of 200 nulls), in both transcriptions; the per-word flag passes once in two, so it is not evaluable."
script = "data/results/2026-12-30_lab_contract_flag/machine.py"
verdict = "no"
result = "A flag held for the line does not exist: the line writes both forms of i, and the form of the gallows does not depend on the number of i in the line (1099 of 1861 pairs in the same form against a null of 1109.4 ± 19.9 in ZL); both are decided word by word. Over leaves the two things do go together strongly, but as an opposition of i before r against i before n, not as a flag."
facts = []
scripts = ["data/results/2026-12-30_lab_contract_flag/machine.py"]
files = ["data/results/2026-12-30_lab_contract_flag/run.txt"]
data_in_git = true
filled = "1 Jan 2027"
```

Imported from the astrolab lab (run runs/fable_astrolab/2026-12-30_contract_flag), author fable_astrolab, 30 Dec 2026. A measurement, not reviewed; no fact code. Translated from Czech. It imports `harness.py` of `data/results/2026-12-24_astrolab_lab/`. It loads code of `2026-12-28_lab_bench_state`.

**Cells:** `contraction-flag-held-for-the-line` - excluded (`f85r1.12`); `leaf-setting-couples-single-i-and-gallows-inside` - added, open (`f85r1.12`)

**Where it comes from.** Astra's bound I539 (a linear program over pieces of the wheel) names two things that cannot be written from pieces of the wheel: a high sign (gallows) inside a bench and a single `i`. On the wheel `i` stands only in a pair (8 inscriptions) and a gallows only beside a bench (4 inscriptions).

**Place.** `f85r1.12` `tdain okeody lchdy lkor oeeseary dar shedaiin oto daiin`: one line writes the same piece once with a single `i` and twice with two.

**Machine.** The writer takes neutral words (wheel forms: a gallows beside the bench, a double `i`) and a flag for a word, line or leaf; what the flag covers it contracts (`t` + `ch` -> `cth`, `ii` -> `i`). The reader gives back the neutral words and the flag, and breaks where two things under one flag disagree. Pairs right after a bench it leaves alone, they are written by the forced cell `gallows-into-bench-after-bench`. Both directions: 22,463 of 22,504 words (ZL); on the remaining 41 the per-word flag breaks.

**Result** (prose of B without the clean pages, ZL / IT; null: forms dealt inside the leaf, 200 times):

| the flag holds | pairs in the same form | null | deals that reach the text |
|---|---|---|---|
| line, `k`/`t` + bench x `i` before `n` | 1099 of 1861 / 1112 of 1900 | 1109.4 ± 19.9 / 1116.8 ± 21.1 | 146 / 120 of 200 |
| line, `i` before `n` x `i` before `n` | 1945 of 3106 / 1942 of 3121 | 1931.0 / 1936.4 | 59 / 83 of 200 |
| word, `k`/`t` + bench x `i` before `n` | 21 of 29 / 23 of 31 | 18.7 / 19.7 | 40 / 30 of 200 |
| leaf, `k`/`t` + bench x `i` before `n` | 49,725 of 82,282 / 49,637 of 83,356 | 44,707 ± 235 / 45,096 ± 247 | 0 / 0 of 200 |
| leaf, `i` before `n` x `i` before `r` | 11,989 of 33,436 / 11,231 of 32,304 | 14,024 ± 222 / 13,526 ± 212 | 200 / 200 of 200 |

**Planted text** (hidden flag, half of the things disobey it): for the line 0 of 200, four times out of four, in both transcriptions. For the word it passes once in two, so the flag per word is **not evaluable** (both things occur in only 29 to 35 words).

**Conclusion.** A flag held for the whole line does not exist: the line writes both forms of `i`, and the form of the high sign does not depend on the number of `i` in the line. Both are decided word by word. Over leaves the two things go together strongly, but it is not a contraction: `i` before `r` goes against `i` before `n` (where there are more `ain`, there are fewer `air`). The number of `i` by page is I220; what is new is that the high sign in a bench goes with it and that `r` goes against `n`.

**Limits.** The hand and the section are not separated from the leaf, so the cell by leaves is only open. `i` before `r` is single in 359 of 436 cases, so `air` is the ordinary form and `aiir` the exception. Free pairs of one line agree slightly more than the leaf gives (`k`/`t` 333 of 458 against 311.3 ± 9.5), without removing repeated words; not judged.
