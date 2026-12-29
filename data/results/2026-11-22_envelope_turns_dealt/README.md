# 2026-11-22 envelope_turns_dealt

```toml
name = "envelope_turns_dealt"
date = 2026-11-22
what = "The envelope of all 106 bases `pair`/`next` that passed sieve 0, against a wheel with dealt items; the same members aimed at the plaintext letter on the drawn and dealt wheel; `pairgap` on the manuscript (90 bases) and against a dealt wheel"
question = "Is `pair` the only base where the arrangement of the wheel does something: does it compose more of his words on the drawn wheel than on a dealt one, and do its members read more on the drawn wheel? Does `pairgap` (a short word as one piece) read the manuscript better?"
measure = "(5) The envelope (the share of words of his four pages with the turn free at every letter), drawn minus the mean of 10 draws of the dealt wheel. (6) Sieves 1 and 2 of round_trip_prefix by the same code on both wheels: `back` of Latin, the share of parsed words of his pages, A, B; a draw counts for a member only when the member returns its Latin on the dealt wheel."
null = "A wheel with items dealt within a ring (`box.wheel.dealt_items`, free dealing `dealt`; marks stand), 10 draws. MIND: this null stretches the signs of short items over the arc of a foreign place (`2026-11-22_pair_readable/widths_run.txt`); the fair null is `matched` (there)."
control = "`pairgap` has a passed check (`2026-11-22_round_trip_prefix_short/control_pairgap_run.txt`: back 0.998, C z +21.2, E z +10.1); `pair` and `next` the check from `2026-11-21_round_trip_prefix_two/`. The envelope and the path are the same code on both wheels."
script = "scripts/analysis/kolo/envelope_turns.py"
commit = "see git log"
verdict = "against the null `dealt`: the envelope yes (92 of 106 bases above all 10 draws, all 92 `pair`), the reading no (drawn minus dealt +0.008 words, 54 of 86 members above); against the fair null `matched` the envelope `pair` is only half (50 of 96, +0.042; `2026-11-22_pair_readable/`). `pairgap` on the manuscript no: 90 bases, 18,900 members, Latin is returned by 2,493, best 0.344 words of its pages, against dealt +0.005"
result = "Envelope: 92 of 106 bases above all draws of the dealt wheel, all 92 `pair` (of 96), the mean gap +0.079, the largest +0.125; of 10 bases `next` none. Path `pair`: 86 comparable members, drawn minus dealt +0.008 of the words of the pages (sd 0.027, above for 54 of 86). `pairgap`: the envelope above all draws for 43 of 96; 90 bases, 18,900 members, 2,493 return Latin, the best 0.344, for 19 bases a member of at least 0.3; against the dealt +0.005 (108 members, above for 54)."
facts = ["I362", "I364"]
files = ["rank_run.txt", "rank/ranked.json", "path_run.txt", "rank_pairgap_run.txt", "rank_pairgap/ranked.json", "path_pairgap_run.txt", "path_pairgap_funnel_run.txt"]
data_in_git = true
filled = "by hand (write-up, 23 Nov 2026)"
```

**Question.** RemoteFox 22 Nov 2026 (the wheel agent's chat, ~04:05), to the proposal to go after the shape with two pieces per letter: "okay, go on, probably merge the code, no?". It follows the null of the envelope (`2026-11-21_envelope_turns/`), where the only base with a gap from the dealt wheel was `pair`.

**Verdict: the envelope `pair` above the dealt wheel (half an artefact of the null), the reading ne; `pairgap` ne, ceiling 0.344.**

- **The envelope against the dealt wheel** (`rank_run.txt`): 106 bases, 92 above all 10 draws, all 92 are `pair` (piece b from the end of an item of ring 1 under the mark of the held disc), the mean gap +0.079, the largest +0.125 (`two.near|pair|q3|dr3.18|hr4.1|pr3.18.head.1/r4.1.head.3/0011|ar3.18.head.4|br4.1.tail.1`: 0.503 against 0.378). Of 10 bases `next` none above all draws. The most gap have quarter 3 and a prefix of two pieces.
- **The full path `pair`** (`path_run.txt`): 86 members with a comparable draw; drawn minus dealt +0.0077 of the words of his pages (sd 0.027; above for 54 of 86), A +0.015, B +0.012. Only the drawn wheel reads `shey` (268 against 42), `dair` (207 against 0), `cheol`, `cheal`, `chedy`, `okees`, `cheky`; the dealt reads more `daiin`, `dar`, `daly`, `otal`, `chol`, `saiin`. `ol`, `or`, `al`, `chy` nobody reads. On the dealt wheel most draws drop out (the member does not return its Latin there).
- **`pairgap` on the manuscript** (`path_pairgap_funnel_run.txt`, 90 bases by 210 members): 18,900 members, 2,493 return Latin, the best member 0.344 of the words of his pages (`two.near|pairgap|q1|dr4.33|hr3.18|pr4.33.head.3|ar3.18.head.4|br3.18.tail.1`), for 19 bases some member has at least 0.3, at least 0.5 nobody. The short words `ol`, `or`, `al`, `chy` are read. The envelope against the dealt: 43 of 96 above all draws, +0.021 (`rank_pairgap_run.txt`); the path: +0.0052 of words (sd 0.039; 54 of 108 above), the best twelve 0.24 to 0.31 against the dealt 0.17 to 0.28 (`path_pairgap_run.txt`).

**Limits.**
- The null `dealt` is flawed: it lays a short item on the arc of a foreign place and stretches its signs (the one-sign `l`, `s`, `y` of ring 4 take 6 to 7 signs of the row), neighbouring letters then get the same piece. Against the null `matched` the envelope `pair` is above all draws only for 50 of 96 bases, +0.042, and `pairgap` for 5 of 96, +0.002 (`2026-11-22_pair_readable/`). The share of parsed words of members (+0.008, +0.005) is measured only against `dealt`, against `matched` not; the old null harmed the dealt wheel and the drawn one still did not beat it, a reversal is not expected, but it is not measured.
- Members only with aiming at the plaintext letter (`aim:plain.*`); a draw counts only where the member returns Latin on the dealt wheel, so the comparison is on a selection.
- `path_pairgap_funnel_run.txt`: 6 wheels did not start (time limit), the numbers are from what lies in the store; the summaries of words are empty there.
- The numbers from the agent's report "at least 0.3 of words 41 members" and "nobody reads 258 of 1,137 words" are not contained in the printout; here stands only what can be computed from the printout.

**Commands** (from `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py rank --store results/2026-11-22_envelope_turns_dealt/rank checkpoints/round_trip_prefix_two*pair_*.json checkpoints/round_trip_prefix_two1next_*.json > results/2026-11-22_envelope_turns_dealt/rank_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py path --ranked results/2026-11-22_envelope_turns_dealt/rank/ranked.json --top 5 --store results/2026-11-22_envelope_turns_dealt/path --minutes 25 > results/2026-11-22_envelope_turns_dealt/path_run.txt
```
