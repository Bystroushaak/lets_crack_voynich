# 2026-11-04 short_programs_tolerance

```toml
name = "short_programs_tolerance"
date = 2026-11-04
what = "Scribe error tolerance as the second tier of the short-program cracker: key and setting from the exact reading, then a reading with tolerance only for the words that the exact reading did not read, at most one edit per word; a separate step over the finished checkpoints of any wave (retolerant.py), a practical test on plants with scribe errors and clean ones, the second tier on waves 1 and 2 over f58r."
question = "Does the cracker with the second tier read a planted text with scribe errors readably on the screen without worsening the clean plants? Does the tolerance change any of the best programs of waves 1 and 2 into readable ones?"
measure = "Practical test: the threshold of practical.py unchanged (up to duplicates >= 0.85, exactly >= 0.70 of the written letters), the place of the first readable program on the screen by the exact V; margin of the truth V(true key) - V(found), exactly and with tolerance. Waves: words read exactly and by the second tier, rescued words and their edits, from the share of rescue over the programs read of the wave (median / MAD), C (Latin bits per letter) before and after, the Latin of paragraph 1."
null = "Practical test none (it is a check); waves: rescue among the programs of the same wave (a false program gets rescued words too), the Latin by eye."
control = "Plants of practical.py (q1+next2+thread4+item, the same draws and seeds): favourable and valid, with scribe errors (a trial, our model: 4 % of words one local error, F 0.1) and clean; tests tests/bruteforcers/test_short_programs_tolerance.py (exact words stay, with the true key letters are added, a clean plant loses nothing)."
script = "scripts/bruteforcers/short_programs/retolerant.py"
commit = "277b4893"
verdict = "holds for favourable plants with errors (a trial); on waves 1 and 2 nothing readable (weak)"
result = "With the second tier a plant with scribe errors on a favourable draw is readable on the screen in 5 of 5 (places 1, 1, 1, 1, 2; exactly 0 of 5), the program given 0.70 to 0.77 → 0.87 to 0.94 up to duplicates; a valid draw with errors 0 of 5 even under the true key (exactly 0.55 to 0.67). Clean plants unchanged (favourable 5/5, valid 2/5, the same letters). On waves 1 and 2 (262 programs) the tolerance raises the words read from a median of 0.46 to 0.75, but C gets worse in 256 of 262 and the Latin stays nonsense; no program without `any` stands out (z of the rescue at most 1.74)."
facts = ["I272"]
files = ["practical_run.txt", "practical_rows.jsonl", "retolerant_w1w2_run.txt"]
data_in_git = true
filled = "by hand (agent blind_v2, tolerance as the second tier, 4 Nov 2026)"
```

**What was done.** RemoteFox 4 Nov: "I'd do it backwards, but all of it", the third of three: scribe error tolerance as the second tier. Before (`2026-11-03_ei_wheel`, I261): tolerance in the search for the key does harm (false settings read 36 to 62 % of the words, the search fails), with the true key a plant with errors reads. Now: the key and the setting come from the exact reading, then the page is read again under them with `reading.SCRIBE_TOLERANCE` (a piece by one unit aside, an extra unit or missing, 8 bits; `e` and `i` never, their count is the cipher). Text: his reading of f58r, `sh` and `ch` signs of the wheel.

**Why a separate step, not an option in the wave.** The registration of a wave is the sha of the entry-point file and of the source of `scoring.score_program`; a new option in either would make the floors reject the checkpoints of waves 1, 2 and of the running wave 3 of the cuts. The second tier needs only the key and the setting, which the record holds, and costs ~0.3 s per program against the minutes of the straightener. Hence `retolerant.py` with its own registration reads the checkpoints of any wave by registration (waves 1, 2, 3 cuts, 3 e/i clocks), repeats the exact reading (V is verified against the record) and adds the second tier; every floor shows it under the Latin with the option `--tolerant`. The order of the programs stays by the exact V. Registrations of the waves after the change: `d38092bb`, `795b9410`, `47ca1975`, `a0e6853b` (unchanged).

**Only rescue, only one edit per word** (the agent's choice, an axis): a word that the exact reading read keeps its reading (canon: a cleanly written form is not a scribe error; an unlimited tolerance would read differently at the best program of wave 1 the 77 words read exactly). The lattice tolerates one edit per piece, so a word of three pieces could come out three edits aside: on f58r a false program 0.41 → 0.93 of the words. The scribe of the plant makes one local error per word, so the second tier takes a word at most 1 edit from the written one (at the nearest spelling of the word); the free `loose` stands next to it. Edits: `x>y` the program wrote x, on the page y; `-x` dropped; `+y` added.

**Practical test** (`practical_run.txt`, 20 plants, the space of a fixed quadrant through the cascade, threshold unchanged; a trial: the error model of the plant is ours, not a measurement of the manuscript):

| plant | exactly | second tier | loose | unlimited tolerance | program given: exactly → second tier | true key: exactly → second tier |
|---|---|---|---|---|---|---|
| favourable with errors | 0/5 | **5/5** (1, 1, 1, 1, 2) | 5/5 | 5/5 | 0.70 to 0.77 → 0.87 to 0.94 | 0.72 to 0.78 → 0.89 to 0.94 |
| valid with errors | 0/5 | 0/5 | 0/5 | 0/5 | 0.20 to 0.59 → 0.30 to 0.74 | exactly 0.39 to 0.55 → 0.55 to 0.67 |
| favourable clean | 5/5 (1 ×5) | 5/5, the same letters | 5/5 | 5/5 | unchanged | unchanged |
| valid clean | 2/5 (3, 4) | 2/5, the same letters | 2/5 | 2/5 | unchanged | unchanged |

The numbers are "up to duplicates", for the true key of the valid draw "exactly". Place 2 at seed 42: in 1st place is the twin `q2+thread4+bench2+item` with the same text (0.849 up to duplicates, just under the threshold). A valid draw with errors is not read even by the true key (up to duplicates 0.84 to 0.87, but exactly under 0.70): that is the draw, not the tolerance, even a clean valid draw reads only 2 of 5. The margin of the truth of the favourable ones with errors exactly +28.6 / +8.8 / −2.0 / 0 / −1.1, with tolerance +35.8 / +11.0 / −6.4 / 0 / 0. Clean plants: the second tier below the exact one 0 times, by construction (a word read exactly does not change, an unread one adds only matches).

**Waves 1 and 2 on f58r** (`retolerant_w1w2_run.txt`, the rows `retolerant_w1w2_rows.jsonl` 4.4 MB are not in git): the 100 best by the exact V from each wave, the candidates (3 and 4), the best of each family including `any`; 262 programs.

- Words read (without `any`) median 0.46 → 0.75; the share rescued of the unread median 0.53 (0.22 to 0.89). The tolerance rescues at every program, so the count alone says nothing.
- z of the rescue over the programs of the wave: without `any` at most 1.74 (wave 1, `placeset.driven+below+opposite+bench2+sign`) and 1.55 (wave 2); z ≈ 4 to 5 only the families `any` have (inflated numbers, they do not give a candidate).
- C (Latin bits per letter) gets worse with the second tier in 129 of 133 and 127 of 129 programs (median −0.10): the rescued words are less Latin than those read exactly. A readable text would hold C.
- Edits: almost all `+x` (a unit on the page that the program did not write; 9,472 and 9,211), then substitutions (3,277, 3,259), dropped only 89 and 18. The most frequent `+ch`, `+m`, `+q`, `+t`, `+sh`, `+k`: the tolerance "reads" the words on `q-` by taking the `q` as an inserted unit.
- The Latin stays nonsense: the 1st of wave 1 `place.driven+below+opposite+bench2+sign` "eba ESTI … biti odati cet A ctrbea", the 1st of wave 2 "pat TISI … uisi consi des I cuidon", the candidate `q4+thread4+sign` "dar … AMARETU … latu ametu set U slaset" (rescued words in capitals).

**Cost.** The second tier ~0.3 s per program (waves 1 and 2: 262 programs 3.6 core-minutes, x86, including the Latin). The practical test of 20 plants 2.8 core-hours (cascade, the second tier negligible in that).

**A trap fixed:** when the text of a plant runs out, `plant.write` and `ei_step.write` raise `ValueError` (before, `StopIteration`, which silently ended `pool.imap` from the worker: the run ended with code 0 and missing rows; `practical.py`, `reserve.py ei`). `practical.py` writes it as "no draw" with the reason, `reserve.py ei` too.

**Limits:** plants only over a gate program on a fixed quadrant (paths, cuts, clocks without a trial with errors); the error model is ours (4 % of words, F 0.1), not a measurement of the manuscript; the cut to one edit is after the reading (a word whose best tolerant path is two edits aside is not read again with only one), it can only take away; V of the second tier is the path of the unlimited tolerance (the merged reading has no path of its own); on the waves only ~130 programs per wave, not the whole space (the cost would not prevent it).

**Files:** `practical_run.txt`, `practical_rows.jsonl`, `retolerant_w1w2_run.txt`, script `scripts/bruteforcers/short_programs/retolerant.py`, core `tolerance.py`.

**Result:** the second tier reads a favourable plant with scribe errors readably on the screen in 5 of 5 (exactly 0 of 5) and does not change clean plants (a trial, holds); a valid draw with errors is not read even with the true key. On waves 1 and 2 the tolerance changes nothing to readable: words are added (0.46 → 0.75), the Latin measure falls and the Latin is nonsense (weak).
