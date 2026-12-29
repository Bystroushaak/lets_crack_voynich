# 2026-11-21 round_trip_prefix

```toml
name = "round_trip_prefix"
date = 2026-11-21
what = "The second generation of round_trip: the first letter of a word is written by a prefix from ring 1, the rest of the word by a second program, `q` as a mark, a jump or a piece of ring 1; a branch `mark` without a thread (a cut by the mark of a rotating disc) and a branch `thread` (a family for the pool, batch `marknear2`)"
question = "Does a procedure with a prefix from ring 1 write the words `qo-` on which the first generation broke (`qodaiin`, `qotaiin`, `qokaiin`; `q` stands on the wheel only in `qokar` of ring 1), return its Latin, parse his four pages and read as a language?"
measure = "As round_trip: sieve 1 `back` ≥ 0.95, sieve 2 the share of parsed words of his four pages (and of samples A, B), separately for words in `q`; the battery over 0.5 of his pages. Branch `mark`: wheel 12|3|4, a letter sets its disc by a mark onto a sign of the letter in the row, the second disc holds the state (place T), the prefix is cut from ring 1 by the mark of the disc of the letter, the rest from the second rotating ring; cuts by signs (`whole`, `head`, `tail`), a line in a gap takes the nearer item (`near`)."
null = "In the battery the words of a line in another order (`words`, 10 draws); for the planted text the same text with the words of each page shuffled."
control = "The branch `mark` holds: the planted member `mark.near|q1|dr4.17|hr3.30|pr4.14.tail|rr4.33.tail|aim:plain.q1,q:qo@|page` back 0.962, lost letters 0.000, parses 0.997 of words, q-words 1.000, the battery C z +12.1, E z +7.8, Latin readable; shuffled C z +0.4. The branch `thread` did NOT pass (E z +3.5, loses 0.132 of letters) and did not go to the pool. The planted text holds in 41 parts of 41. `control_run.txt`"
script = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "see git log"
verdict = "no: of 390,096 members of the batch `marknear2` 61 return Latin, at least 0.3 of its pages is parsed by none, the battery none; best 0.228 words (q-words 0.307); a prefix from ring 1 + one piece writes neither `-edy` nor the start `ch`/`sh`"
result = "marknear2 (41 parts, estimate ~30 core-hours): 390,096 members, 61 return Latin (all with the input `q3`), at least 0.1 of the pages is parsed by 22, at least 0.3 by nobody. Nobody reads 2,131 of 3,269 words (1,233 of 1,548 shapes)."
facts = ["I362"]
files = ["control_run.txt", "list_run.txt", "probe_run.txt", "probe_base_run.txt", "probe_base_summary_run.txt", "summary_marknear2_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** RemoteFox 21 Nov 2026 (the wheel agent's chat, ~02:30), after a description of three members of the first generation that reached the battery: "ok, we still have to somehow work in a hypothesis of what causes the words after q to be taken from the wheel. i think it is somehow given that ring 1 somehow makes prefixes"; ~02:50: "also i thought we are trying programs without a thread now?".

**Verdict: ne.** The batch `marknear2` (648 bases × 602 members), 41 parts.

- **Funnel** (`summary_marknear2_run.txt`): 390,096 members, 61 return Latin, at least 0.1 of his pages is parsed by 22, at least 0.3 by nobody, through the battery nobody (threshold 0.5). All 61 have the input in quarter 3.
- **The best** `mark.near|q3|dr4.1|hr3.18|pr4.1.head|rr4.1.tail|aim:lastrow.near,q:q|page`: 0.228 / 0.166 / 0.246 of words (pages / A / B), q-words 0.307, others 0.218.
- **The axis `q`.** A bare `q` as a mark reads q-words from 0.29 to 0.32; `qo` only 0.09; `qok` 0.28; without `q` (off) 0. `daiin` and `qodaiin` are read, but q-words fail on `-edy` just like the others.
- **What nobody reads** (2,131 of 3,269 words): among the sixty most frequent shapes most begin with `ch`/`sh` (`chol` 38, `shedy` 37, `chedy` 34, `shol` 34, `chor` 26) and many end in `-edy` (`qokedy` 32, `otedy`, `okedy`, `qotedy`). A prefix from ring 1 + one piece does not write `-edy` (it is not on the wheel) nor the start `ch`/`sh` (ring 1 has only `sh`, `sher`, `shkeal`). Hence the branch `two` (`2026-11-21_round_trip_prefix_two/`).
- **A test base** (`probe_base_summary_run.txt`, one base, 602 members): 42 return Latin, at least 0.3 nobody; it breaks on `daiin` (90×), `dal`, `ol`, `chol`, `shedy`.
- **A finding at the build:** ring 1 gives a prefix for all 17 letters only with the rule "a line in a gap takes the nearer item" (`near`); without it at most 14.

**Limits.**
- Only the batch `marknear2` was run (two different marks). `marknear3`, `marknear4` (3,222 parts, ~31 million members, estimate ~2,250 core-hours) and the whole branch `thread` were not run; `thread` has a hole in the check (rings 3 and 4 give in one quarter only 8 to 9 items for 17 letters).
- Only two roles of a word (the first letter, the rest); the last letter (Z) not built.
- The battery against 3 draws of the null is noise (the first generation), hence 10 draws; the verdict does not change by it.
- An autokey on the plaintext letter with an unknown order of the alphabet is not covered (as in `round_trip`).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py list
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch mark
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py summary pool/round_trip_prefix_*.json
```
