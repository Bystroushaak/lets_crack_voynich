# 2026-11-04 envelope_ring_offsets

```toml
name = "envelope_ring_offsets"
date = 2026-11-04
what = "Which rings of the wheel behave in the text as rigidly joined and which as rotatable against each other, measured from the envelope: angular differences between the pieces of one word by pairs of rings (one shift for the whole book = fixed, own shift per page or paragraph = rotatable disc) and the shift of the profile of used places by pages; what follows for the division of discs 1|2|34, 1|23|4, 12|3|4, 12|34, 123|4."
question = "Can the division of the wheel into discs (RemoteFox 4 Nov: ring 1 fixed on a block, two rotatable under it) be derived or measured from the envelopes, and can the space of two turns be narrowed by it before it is run?"
measure = "M1: for every pair of pieces of one decomposition and every pair of their places the difference of angles in the drawn position by pairs of rings (bins of 5°); book = the largest share of weight in a window of 35° anywhere (one shift for the book), gain = the same with a window separately for each page / paragraph minus book, drawn = share in a window around 0. M2: profile of the used places of a ring by pages, gain from aligning pages by a shift and agreement of the shifts of two rings. Weighting: all decompositions (weight e^(fewest pieces − pieces)), cheapest by the cost of the envelope, only words with a single decomposition."
null = "N1 the second piece of every pair dealt among pairs of the same page (word broken, pieces of the page remain); N2 wheel turned (every ring by a random angle, only for drawn, computed exactly); N3 items of every ring dealt among its places (geometry broken, vocabulary remains); 20 draws, borderline pair 100."
control = "Rule in advance: a pair is rotatable when gain z ≥ 3 over N1 and N3; otherwise fixed when book z ≥ 3 over N1 and N3. Plants in the shape of the same text, by the same code: (1) per thread: every word one letter of Latin, 1 to 3 pieces from different rings on the thread across its sign of the row (any quadrant), a whole item or 1 to 3 letters around the thread, discs other than the disc of ring 1 turned per page / paragraph; cuts 1234, 12|34, 123|4, 1|2|34, 1|23|4, 12|3|4; share of words on the thread 1.0 / 0.3 / 0.15 / 0.1, the rest the same pieces on independent threads; 4 % of letters rewritten. (2) plant of the cracker (short_programs/plant.py, setting of the cut 12|34 or 123|4 per page, scribe errors and foreign units as practical.py; q1+next2+thread4+item, q1+thread3+item). The cracker does not have two turns yet."
script = "scripts/analysis/kolo/envelope_ring_offsets.py"
commit = "9d1c3339"
verdict = "no for pieces of a word along one thread across rings (from ~30 % of words); for cracker programs (a piece per letter) without power; the split of the discs not narrowed"
result = "In the manuscript no pair of rings behaves either as fixed or as rotatable: book, cheapest decomposition, all pairs of different rings |z N3| ≤ 2.4 (book) and ≤ 2.0 (gain), read pages ≤ 1.4, the only borderline pair (1–3 in all decompositions, gain z N3 3.1 of 20 draws) drops to 2.5 of 100. A plant per thread with 30 % of words gives by the same code a rotatable pair 12.5 to 14.0 and a fixed one 4.8 to 11.8 and with the full share returns the true division as the single best for 5 of 6 cuts; below 15 % of words it sees nothing. A plant of the cracker (a piece per letter, every letter by its own thread) M1 does not see in any of 12 runs and M2 failed the check, so for the space of two turns the measurement neither excludes nor supports anything."
facts = ["I273"]
files = ["envelope_ring_offsets_run.txt", "envelope_ring_offsets_book_draws100_run.txt", "envelope_ring_offsets_low_share_run.txt"]
data_in_git = true
filled = "by hand (agent, division of discs from the envelope, 4 Nov 2026)"
```

**What was done.** RemoteFox 4 Nov: "on that stump is wheel 1 and then two wheels are pinned onto it … one is static on the block, two rotate under it. so far we have tried only the rotation of two"; "I do not know whether it could not somehow be derived, or measured from the envelopes". The envelope (`box.wheel.envelope`, wheel mode, reading of the wheel from 2 Nov) gives every word all decompositions into pieces of the wheel and every piece all places (ring, angle). When a scribe takes the pieces of one word along one thread across several rings, the difference of angles of two pieces in the drawn position is the shift between their discs: for rings on one disc always the same (fixed), for rings on different discs the same only within one setting (page / paragraph) and different elsewhere (rotatable). Text: the book by pages (207 pages, 35,048 words, his reading on f49v, f58r, f66r, f85r1, elsewhere ZL) and his read pages by paragraphs (20 paragraphs, 1,135 words).

**What is new against before.** I197 looked for a shared rule of composition over the atlas of the wheel (also "the same ray") without cuts, with the `a` family as one sign, only in the drawn position and only the cheapest decompositions: no. I198 measured one shift of the row per page over the atlas: no. Here for the first time are shifts by pairs of rings separately (three discs), with cuts and all decompositions of the envelope, and with a plant that says from what share of words the measurement has power. I211 (HMM over rings) measured the composition of a word from one ring, not shifts.

**Power on a plant** (printout `envelope_ring_offsets_run.txt`, section POWER; `envelope_ring_offsets_low_share_run.txt`). Pairs correct / wrong / undetermined of 6, cheapest decomposition, book:

| plant per thread, share of words | 1234 | 12\|34 | 123\|4 | 1\|2\|34 | 1\|23\|4 | 12\|3\|4 |
|---|---|---|---|---|---|---|
| 1.0 | 3/0/3, only 1234 | 4/0/2, only 12\|34 | 4/0/2, only 123\|4 | 3/0/3, 12\|34 = 1\|2\|34 | 4/0/2, only 1\|23\|4 | 4/0/2, only 12\|3\|4 |
| 0.3 | 3/0/3, only 1234 | 2/0/4, 4 cuts | 3/0/3, only 123\|4 | 2/0/4, 4 cuts | 3/0/3, 1\|23\|4 = 12\|3\|4 | 3/0/3, 1\|23\|4 = 12\|3\|4 |
| 0.15 | 1/0/5 | 0/0/6 | | | 1/0/5 | |
| 0.1 | 0/0/6 | 0/0/6 | | | 0/0/6 | |

After the comma the cuts without contradiction with the most support. A wrongly determined pair once in the whole run (read pages, `1|23|4`, full share). Pairs with ring 2 are almost never determined: the row stands on the wheel four times and a piece of it has four places ~90° apart, so this measurement does not tell `1|2|34` from `12|34`. Weighting over all decompositions has less power (at 30 % 1 to 2 pairs), a single decomposition none (the book has only 1,769 such words). Size of the effect at 30 %: rotatable pair 1–3 gain z over N3 14.0 (`12|34`) and 12.5 (`1|2|34`), fixed pairs `1234` book z over N3 11.8 / 4.8 / 4.8 (1–3, 1–4, 3–4).

**A plant of the cracker: M1 is blind** (0 pairs in 12 runs, 2 programs × 2 cuts × 3 weightings). A program of the cracker writes every letter by its own thread across its sign of the row, and one program writes from one ring; the pieces of one word therefore lie on one ring and their difference is the difference of places of letters on the row, the shift of the disc cancels out in it. For programs of the cracker the differences within a word therefore say nothing about the turn in principle, not because of low power.

**M2 failed the check** (added because M1 is blind for the cracker): on plants per thread it did not find a rotatable ring in any run on the book (0 of 1 to 3), on a plant of the cracker at most 2 of 2 and in 7 of 12 runs a false alarm (1 to 2 rings). Its numbers on the manuscript are not taken.

**Manuscript** (book, cheapest decomposition, z over N1 / N3; in brackets 100 draws, `envelope_ring_offsets_book_draws100_run.txt`):

| pair | book z N1 | book z N3 | gain z N1 | gain z N3 |
|---|---|---|---|---|
| 1–2 | −5.0 | −2.0 (−1.6) | 9.2 | 0.2 (0.1) |
| 1–3 | 4.4 | −0.4 (−0.3) | −4.3 | −0.4 (−0.5) |
| 1–4 | −4.1 | 0.3 (0.3) | 6.7 | 0.1 (−0.1) |
| 2–3 | 7.1 | −2.4 (−2.3) | 5.6 | 0.8 (0.8) |
| 2–4 | −0.5 | −1.1 (−1.4) | −2.9 | −1.3 (−1.3) |
| 3–4 | −1.8 | −1.6 (−1.5) | −2.2 | 2.0 (1.7) |

Nothing over N3. The high z over N1 (also for the same ring, 1–1 gain 11.3) is made by words that repeat on a page: a repeated word gives a repeated difference on the page, N1 breaks the word, N3 leaves it; that is why the rule wants both nulls. Weighting over all decompositions: 1–3 gain z 6.4 over N1, 3.1 over N3 from 20 draws, from 100 draws 2.5, below the rule; the cheapest decomposition, which had about three times the power on the plant, does not see that pair (−0.4). A single decomposition nothing. The thread in the drawn position (drawn against N2) between rings z ≤ 1.7. Read pages by paragraphs: no pair above the rule in any weighting (between different rings z over N3 at most 1.4).

> !! The division of discs from the envelope is not narrowed. None of `1|2|34`, `1|23|4`, `12|3|4`, `12|34`, `123|4` is supported or excluded by the data: for the model "pieces of a word along one thread across rings" the signal is missing for all divisions equally, and for programs of the cracker (a piece per letter) the measurement has no power.

**Result:** ne for composing a word from pieces along one thread across several rings for ~30 % of words and more, in any division (the check passed: a plant with 30 % has a rotatable pair at z 12.5 to 14.0 over N3, the manuscript everywhere ≤ 2.4). For the division of discs in the space of the cracker nerozhodnuto, the measurement is blind for a piece per letter.

**Limits:** below ~15 % of words on a thread blind; pairs with ring 2 are not determined (the row four times), so `1|2|34` and `12|34` are not told apart even on a plant; the setting changes per page (book) and per paragraph (read pages), another clock of the turn (line, word) not measured; the plant per thread is our model (one letter per word, 1 to 3 pieces, the thread across the sign of the row), RemoteFox did not say it; M2 without a check; reading of the wheel from 2 Nov (trial).

**Files:** `scripts/analysis/kolo/envelope_ring_offsets.py`, test `tests/analysis/test_envelope_ring_offsets.py`, printouts `envelope_ring_offsets_run.txt` (plants, manuscript, power), `envelope_ring_offsets_book_draws100_run.txt` (manuscript of the book, 100 draws), `envelope_ring_offsets_low_share_run.txt` (plants 15 % and 10 %), FAKTA I273.
