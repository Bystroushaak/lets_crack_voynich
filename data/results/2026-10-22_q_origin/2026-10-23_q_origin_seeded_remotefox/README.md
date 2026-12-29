# 2026-10-23 q_origin_seeded_remotefox

```toml
name = "q_origin_seeded_remotefox"
date = 2026-10-23
datum_zdroj = "git: commit 1cf09888, which added the oldest file"
family = "q_origin"
what = "Where does the scribe get q at the start of a word?"
question = "Where does the scribe get q at the start of a word? On the wheel q stands only in the item qokar (ring 1); in the manuscript q stands first in its word (q o ... in nearly all), and the sieve of machines needs a mechanism that writes it (sieve_grammar.py, scribe axis q: none / prefix_o / y_to_qo; theory odkud_q). Five hypotheses side by side, none chosen (RemoteFox 22 Oct 2026: test them all):"
measure = "on the population, mutual information of the q flag with prev_end the last unit of the word before in the line (^ at the line start) -> d, e place first word / second / last / inside of the line -> d page the page (pooled scope only; = hand) -> d next_unit the unit after o in the core ($ when the core is o alone) -> b, c next_word the first unit of the next word in the line ($ at the line end) -> b core the core itself (q bound to a word type rather than chosen per token) -> against a okar = mean longest common prefix of the core with o k ar, q words minus plain o words -> c a_drop = share of q o X tokens whose o X exists as a word of the scope, against the same share for u o X tokens with…"
null = "for the MI and okar: the q flag permuted inside each page (keeps page and hand; for page itself over the scope), PERMS permutations, p one-sided; significant at p <= ALPHA. a_drop and a_y: two-proportion z."
control = "planted texts of the size of each scope: the scope's text with every leading q removed, then q put back on the population by one hypothesis at the scope's own rate of q (odds ODDS for the favoured words), then the scribe's local errors (ERRORS of the words: one unit replaced or dropped, or q added or dropped). free a: q on any population word with one probability lexical q bound to word types (every token of the chosen o types gets q; the null of a) marker b: favoured when the unit after o is one of the commonest units other than k (about 1/3) qokar c: favoured when the core starts o k rule d: favoured on the first two words of a line, and on f66r and f85r1 in the pooled scope seam e: favou…"
script = "scripts/analysis/q/q_origin.py"
scripts = ["scripts/analysis/q/q_origin.py"]
commit = "1cf09888"
verdict = ""
result = "not written"
zdroj_vysledku = ""
facts = []
files = ["q_origin_seeded_remotefox_run.txt"]
data_in_git = true
filled = "auto, výsledek nezapsán"
```

Where does the scribe get q at the start of a word?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [q_origin_seeded_remotefox_run.txt](q_origin_seeded_remotefox_run.txt).
