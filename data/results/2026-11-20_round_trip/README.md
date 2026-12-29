# 2026-11-20 round_trip

```toml
name = "round_trip"
date = 2026-11-20
what = "Every short program with a state (1 to 3 steps × operation × family of the beak × rule of the state × section) as a cipher: it enciphers Latin, reads it back, then reads the manuscript and what passes goes through the battery of tests (a family for the pool)"
question = "Which procedures with a wheel does a reader with the same wheel read back unambiguously, how many words of the manuscript can each of them write, and does any read the manuscript as a language?"
measure = "Sieve 1: the share of letters of Latin that after enciphering and reading by the same program come back to their place (`back`, threshold 0.95). Sieve 2: the share of words of his four pages (and of samples of language A and B, ZL) that the program reads (`parsed`, Viterbi over 68 start positions). Sieve 3 over 0.5 of his pages: the battery `untwist.judged_by_battery` (`decrypt.measure`, null `words`, the order of the alphabet is not assumed)."
null = "In the battery the words of a line in another order (`words`); for the planted text the same text with the words of each page shuffled."
control = "The planted member `q4+thread4+thread2+item|none|f0|aim:plain.q1|page` (an autokey on the plaintext letter): back 1.000, parses 1,000 words, the battery C z +560, E coverage 0.759 z +73.9, Latin readable; the same text with the words shuffled C z +0.8. The planted text goes the whole way in every part: it holds in 50 of 50 and 300 of 300 parts. `control_run.txt`"
script = "scripts/bruteforcers/short_programs/round_trip.py"
commit = "see git log"
verdict = "no: of 1,045,580 members of the battery 3 passed and none stands (C from 0.5 to 2.7, E from −0.8 to 1.0, Latin unreadable); a ceiling around half of the words of its pages (best 0.514), words `qo-` + anything other than `k` and the bench gallows are read by almost none"
result = "Batch 1 and 2 steps: 202,032 members, 41,218 return Latin, at least 0.3 of his pages is parsed by 132, at least 0.5 by three, through the battery 3, none stands. Batch of 3 steps: 843,548 members, 248,436 return Latin, at least 0.3 is parsed by 653, at least 0.5 by nobody (the best 0.491). The best everywhere an autokey on the plaintext letter, it loses 0.30 to 0.55 of Latin."
facts = ["I361"]
files = ["control_run.txt", "probe_run.txt", "probe.json", "summary_s12_run.txt", "summary_s3_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** RemoteFox 20 Nov 2026 (the wheel agent's chat, ~13:40): "hey, such an idea - what about trying to take all imaginable ways of use iteratively, encipher Latin with them, immediately try to decipher it and if it comes out, try it on Voynichese with a battery of tests?"; to the wheel agent's plan of three sieves: "ok".

**Verdict: ne.** Two batches, 50 parts (1 and 2 steps) and 300 parts (3 steps); the estimate when building the batches ~23 and ~160 core-hours.

| | 1 and 2 steps (`summary_s12_run.txt`) | 3 steps (`summary_s3_run.txt`) |
|---|---|---|
| members | 202,032 | 843,548 |
| return Latin (back ≥ 0.95) | 41,218 | 248,436 |
| parse at least 0.1 / 0.3 / 0.5 of his pages | 30,555 / 132 / 3 | 81,379 / 653 / 0 |
| through the battery | 3 | 0 |
| the best (pages / A / B) | 0.514 / 0.495 / 0.480 | 0.491 / 0.472 / 0.453 |

- **The battery.** Three members (`q2+find4+above+sign|sign_bench|f3|turn:word:67,aim:plain.same|page`, `q3+find4+thread1+sign|none|f0|turn:word:67,aim:plain.same|page`, `q2+find4+above+sign|none|f3|…`): C z +0.5 / +2.7 / +1.3, E coverage 0.322 / 0.326 / 0.291 (z +1.0 / +0.4 / −0.8); they read a mixture of short pieces ("a e ci me e r sen o t iu eo c e cere…").
- **Who is at the top.** All the best are an autokey on the plaintext letter (`find` + `thread`/`above` + `sign`, `aim:plain.*`) and lose 0.30 to 0.55 of their Latin (`lost`): they pass the round trip only because the threshold `back` is counted from the written letters.
- **What nobody reads.** After batch 1 no member that returns Latin parses 226 of 3,269 words (170 shapes): almost all `qo-` (`qokaiin` 15, `qodaiin` 6, `qockhy` 5, `qotchy` 5, `qotaiin` 4) and benches with a gallows (`chckhey`, `checkhy`); `qokedy` (32 words) is read by 2 members of 41,218, `qokeedy` by 1. With three steps 64 words (53 shapes) remain: `qodaiin` 6, `qotaiin` 4, then uncertain readings with `?`; `qokaiin` is read by 5 members of 248,436. On the wheel `q` is only in `qokar`; hence the axis `q` as a mark outside the wheel in `round_trip_prefix`.

**Limits.**
- Only short programs from `steps.py` (1 to 3 steps, one fixed quarter), operations and state rules of `bench_sieve`; sections `page` and `line`. The thresholds 0.95 (back) and 0.5 (parsed words) are the wheel agent's choice.
- The round trip is Latin in the shape of three pages of language A; the battery only over 0.5 of his pages, i.e. for three members.
- A member that does not pass the round trip is not judged: letters that the same piece writes with the same turn the reader does not distinguish.
- `lost` is not filtered; an autokey on the plaintext letter with an unknown order of the alphabet is not searched here (the alphabet on the row is the key of the planted text, the manuscript is read by Viterbi over positions, the order is solved only by the battery).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py control > results/2026-11-20_round_trip/control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py run --steps 1,2 --part 0 --parts 5000 --limit 5 --checkpoint results/2026-11-20_round_trip/probe.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py summary pool/round_trip_*.json
```

The summaries of both batches are `summary` over the checkpoints of the parts of each batch separately (`summary_s12_run.txt`, `summary_s3_run.txt`).
