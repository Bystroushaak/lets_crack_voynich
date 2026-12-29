# 2026-10-14 information_budget

```toml
name = "information_budget"
date = 2026-10-14
datum_zdroj = "git: commit e7b4cc58, which added the oldest file"
family = ""
what = "Information budget of a word: how many bits it carries and where"
question = "The information budget of a word (RemoteFox, 14 Oct 2026: \"something that tells what is actually in there\"): how many bits a word of hands 2 and 3 carries, where in the word they sit, how much of them the context already gives, and what is left for content; beside it the same bits for the units of languages (letter, crude syllable, word)."
measure = "conditional entropies in bits per word, estimated on held-out words (every fifth) from the other words with Witten-Bell backoff down the context (the last element of the context dropped first) to an add-one unigram; an unseen test type counts as the unknown type. So every number is \"bits a reader needs\", not a plug-in entropy that rewards rare types, and a sparse context cannot cost more than no context."
null = "not written"
control = "not written"
script = "scripts/archive/analysis/information_budget.py"
scripts = ["scripts/archive/analysis/information_budget.py"]
commit = "e7b4cc58"
verdict = "holds"
result = "holds. A word of hands 2 and 3 carries 10.0 bits (frame 5.85 + core | frame 5.07); the seam takes 0.17 bit off the frame, nothing off the core; the word before nothing. That is the size of a word of a language (9.5 to 12 bits alone), not of a syllable (7.8 to 9.3) or a letter (4.0); but a word of a language in running text loses 1 to 2 bits from the previous word, a word of the manuscript 0.2. · I119: Information budget of a word: a word carries 10 bits, the size of a word of a language, and its neighbours take almost nothing off that (hands 2 and 3, 22,064 words, estimate on every fifth word (Witten-Bell): H(word) 9.99; frame 5.85, core | frame 5.07; the seam gives the frame 0.17 bit, the place in the line 0.11, the frame of the word before 0.07; the context gives the core nothing (core | core before 6.51 against 6.30); free content 10.75 bits per word. Languages (held-out text): a letter alone 4.0, in text 3.0 to 3.3; a syllable alone 7.8 to 9.3, in text 6.1 to 7.7; a word alone 9.5 to 12.0, in text 8.2 to 11.2)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Information budget of a word: how many bits it carries and where; docs/fakta/fakta.toml I119"
facts = ["I119"]
files = ["information_budget_run.txt"]
data_in_git = true
filled = "auto"
```

Information budget of a word: how many bits it carries and where

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [information_budget_run.txt](information_budget_run.txt).
