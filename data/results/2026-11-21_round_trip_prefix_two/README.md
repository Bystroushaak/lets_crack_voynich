# 2026-11-21 round_trip_prefix_two

```toml
name = "round_trip_prefix_two"
date = 2026-11-21
what = "The branch `two` of the family round_trip_prefix: the rest of a word from two pieces (`one`, `next`, `pair`), a prefix from ring 1, 3 or both, sieve 0 = the envelope (the book of a base with the turn free at every letter); batches `two3one` and four cheap batches with `pair` and `next` (a family for the pool)"
question = "Does the rest of a word from two pieces and a prefix `ch`/`sh` from ring 3 write the words on which `marknear2` broke (`-edy`, the start `ch`/`sh`), and does such a procedure return its Latin?"
measure = "Sieve 0: the share of words of his four pages that a base composes with the turn free at every letter (the envelope; under 0.5 a base is not run). Then as round_trip: `back` ≥ 0.95, the share of parsed words, the battery over 0.5. The rest `one` (one piece), `next` (the second piece carries the next letter), `pair` (every further letter two pieces); cuts only by marks of the disc of the letter and the disc of the state."
null = "In the battery the words of a line in another order (`words`, 10 draws). The envelope has no null here (added in `2026-11-21_envelope_turns/`)."
control = "Planted `two.pair`: back 1.000, C z +16.4, E z +7.4; `two.next`: back 0.953, C z +19.6, E z +7.3; shuffled do not stand (`control_pair_run.txt`, `control_next_run.txt`). `two3one` has no planted text of its own (none of 500 random bases returned Latin, the best 0.923), the parts carry the planted text of the branch `mark`: it holds in 100 parts of 100 and in 36 of 36."
script = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "see git log"
verdict = "no: of 598,044 members of `two3one` 18 return Latin, best 0.322 words of its pages, the battery none; of 34,228 members of cheap batches 1,946 return Latin, at least 0.3 none (best 0.23); the envelopes compose up to 0.77 words, but the bases that compose the manuscript cannot be read uniquely"
result = "two3one (100 parts): 1,056 of 1,728 bases pass the envelope, the best envelopes 0.770; 598,044 members, 18 return Latin, at least 0.3 two, the best 0.322. The cheap batches two1next, two1pair, two3pair, two13pair (36 parts): 106 of 147,960 bases pass the envelope; 34,228 members, 1,946 return Latin, at least 0.3 nobody. `pair` does not read the short words `ol` 38, `or` 35, `chy` 18, `al` 15."
facts = ["I362", "I363"]
files = ["control_pair_run.txt", "control_next_run.txt", "envelope_run.txt", "list_run.txt", "part_two3one_0000_run.txt", "probe_two3one_run.txt", "probe_two3next_run.txt", "summary_probe_run.txt", "summary_two3one_run.txt", "summary_pair_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** RemoteFox 21 Nov 2026 (the wheel agent's chat, 17:36), to the wheel agent's proposal (the rest from two pieces + a prefix `ch`/`sh` from ring 3): "well, try it, yeah". The axes (`one` / `next` / `pair`, the source of the prefix 1 / 3 / both) were added by the agent; none is his choice.

**Verdict: ne.**

| batch | bases | passes the envelope | members | return Latin | at least 0.3 of pages | the best |
|---|---|---|---|---|---|---|
| `two3one` (`summary_two3one_run.txt`) | 1,728 | 1,056 | 598,044 | 18 | 2 | 0.322 |
| `two1next`, `two1pair`, `two3pair`, `two13pair` (`summary_pair_run.txt`) | 147,960 | 106 | 34,228 | 1,946 | 0 | 0.23 |

- **`two3one`.** The best envelopes compose 0.770 of the words of his pages (without `q` 0.686). The best member `two.near|one|q1|dr3.18|hr4.1|pr4.1.head.3|ar4.1.head.3|b-|turn:word:67,aim:plain.q4,q:qok|page` 0.322 (q-words 0.457), `…dr4.1|hr3.25…|turn:word:1,aim:plain.q3,q:qok|page` 0.314 (q-words 0.480). Nobody reads 1,548 of 3,269 words (in `marknear2` 2,131): `shol` 34 (although all 1,728 envelopes compose it), `qokeedy` 15, `sheol` 14, `saiin` 14, `dain` 13, bench gallows (`chckhy`, `cthy`, `cthol`).
- **Cheap batches.** 106 of 147,960 bases pass the envelope (a sample of 60 bases in `envelope_run.txt` said zero for `two1pair`, it was below the resolution of the sample). The best member 0.23 of words. `shedy` is read by 88 members, `qokedy` by 46, `chol` by 654, `shol` by 1,100; the short words `ol` 38, `or` 35, `chy` 18, `al` 15 are not read (for `pair` every letter is two pieces), `saiin`, `dain`, `ain`, bench gallows, `qokain`.
- **The gap envelope–member.** The envelope (a turn free at every letter) composes 0.77, the best member with a rule of the turn 0.32. The wheel agent's reading "pieces are enough, the rule of the turn is missing" did not hold: the envelope 0.77 composes even a wheel with items dealt within a ring (I363, `2026-11-21_envelope_turns/`).

**Limits.**
- Batches not run: `two3next` (estimate ~450 core-hours), `two13one` (~160), `two13next` (~1,900) and `mark_rest`; the same rules of the turn.
- Not built: `next` over three letters, marks of standing rings, variants without `near`.
- Members are judged only where the envelope passes 0.5 of his pages.
- An autokey on the plaintext letter with an unknown order of the alphabet is not covered.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch two.pair > results/2026-11-21_round_trip_prefix_two/control_pair_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py envelope --batch two3one --batch two1pair --bases 60 > results/2026-11-21_round_trip_prefix_two/envelope_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py summary pool/round_trip_prefix_*.json
```
