# Slot machine with content (wheel assembly forward)

## The idea

Reverse the order: instead of deciphering the manuscript with a device from the wheel first, find *any* small machine that carries a plaintext and writes a text of the manuscript's shape, and only then assign it to the parts of the wheel. Every family from the wheel so far ends at 10 to 20 of 36 measures and always misses the same things: word construction (positions of signs, "off-pattern"), the seam, locality (clusters, paragraph colour, sheet preference) and the `k`-stems after `-y`/`-n` ([forward gate of the skeleton, I135](../../archiv/EXPERIMENTY_do_2026-10-29.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135), withdrawn). The machine is therefore slotted: word = prefix + core + ending from sets, the letters of the plaintext choose the core (and with a group also the ending or prefix), the seam, the place in the line and the page set the rest. The "wheel assembly" proposal is RemoteFox's (16 Oct), this is its forward half.

## How

- **Machine** (`scripts/archive/wheel_assembly.py`): 16 parameters, each a hypothesis readable in words: letters per word 1 to 3 or the whole word as a unit; table of cores 10 / 25 / 50 / 100 of the commonest cores of the training half; ending by letter, line counter, seam or page; prefix by the seam from the wheel (rings 1 and 3), a seam learnt from the book, a letter, only at the start of a line, or none; probability of the seam 1.0 / 0.8 / 0.6; an extra letter at the start of a line 0 / 25 / 50%; turn of the table after a word by 0 to 3; new start per line; setting per page; homophones; silent letter 0 / 10 / 20%; shift of the ending by quarters of the line; word echo; scribe's wobble (`e`, `i` ± 1); joint choice `qo`/`o` before a `k`-core after `-y`/`-n`.
- **Sets** from the training half of the book (even pages B, form `careful`, merged free forms); key by frequency (commonest letter → commonest core), the setting turns the index.
- **Plaintext** Old French (held-out words), 3,000 words into the lines and paragraphs of the book; paragraph = page.
- **Measure** the 36 measures `metrics.measured` against the ranges of the training half (`even`, `q0`, `q2`); 24 measures drive the search (OPT), 12 are held out (VAL), to show whether the machine learned the shape or the answer board. Ceiling: odd pages against the same ranges **34/36**. Coverage = the share of words of the odd pages that the machine can write.
- **Search** annealing, 600 moves per seed, 24 seeds; a move = encipher 3,000 words and measure (about 2 s).
- **Null** the same search against the ranges from the book with shuffled glyphs inside words (the dictionary and lengths stay, the word construction disappears), 8 seeds of 400 moves each.
- **Check** a planted random machine writes three windows, the ranges are from them, the search starts elsewhere and must reach ≥ 30/36; 8 seeds.

## Check

| round | check passed | all measures | parameters matching the planted one |
|---|---|---|---|
| 1 (13 parameters) | 4 of 8 | 19 to 35, median 28.5 | median 8 of 13 |
| 2 (16 parameters) | 5 of 8 | 14 to 34, median 32 | median 10 of 16 |

So the search finds a machine of its class when there is one; 400 moves sometimes are not enough (the annealing gets stuck at 14 to 22).

## What came out

| target | round 1: all measures (24 seeds) | round 2: all measures (24 seeds) | coverage |
|---|---|---|---|
| manuscript (ceiling 34) | 10 to 16, median 14 | **12 to 20, median 15.5** | 0.80 to 0.96 |
| shuffled glyphs (null) | 12 to 17, median 13.5 | 10 to 17, median 14 | 0.17 to 0.31 |

- **Verdict: withdrawn** (19 Oct, [FAKTA N23](../../FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them)): the test read the manuscript by a single reading for the book and composed a word from fixed sets; the wheel, however, writes a word in steps (`e` twice = `ee`, `e`+`d`+`e` = a bench with `d`), so the "no" is a property of the test, not of the wheel. The numbers as data: a slot machine with content reaches at most 20/36 against the manuscript (seed 103: unit word, 100 cores, prefix from the wheel seam 0.8, ending by letter, joint `qo`/`o`, wobble 0.1, setting per page), median 15.5; against a text without word construction 14. The manuscript lies at the level of the null, the ceiling is 34. Held-out measures: at most 6 of 12.
- **What blocks in all 24 seeds of round 2:** the four commonest cores under 0.65 (24/24), the prefix × ending link 0.3 bits against 0.62 to 0.77 (24/24), return every other one 0 against 1.8 to 2.2 (22), the last sign predicts the word too much (20), clusters of common words 1.0 against 1.55 to 1.89 (20), "off-pattern" above 0.10 (20), the ten commonest words cover less than 29% (19), hapaxes under 57% (17). In round 1 additionally `qok` after `-y` and `ok` after `-n` (24/24, the joint choice fixed it), the climate of endings and sheet preference (24/24), a prefix before a `ch`-core that the book does not write (22).
- **What follows for the machine:** content from a language gives the machine either too little repetition (hapaxes 29%, clusters 1.0, return every other one 0) or too much word order (0.13 bits against ≤ 0.034); the manuscript has both at once: a steep head of the dictionary with local clusters and no order. Inside a word the slots are not independent: the prefix goes with the type of core (`k`-cores take `qo`/`o`, `ch`-cores nothing) and with the ending.

## Limits

- The sets of cores, endings and prefixes are from the book (training half), not from the wheel; from the wheel there is only the seam of rings 1 and 3. Coverage and ceiling are measured on odd pages, which the machine has not seen.
- 36 measures is 36 measures: a machine tuned on 24 of them reached at most 6 on the held-out 12; verification by another set of measures (fingerprints of the mechanism I128) did not take place.
- Search of 600 moves, 24 seeds, one language; the check passed in 4 and 5 of 8.
- The threshold "≥ 30/36" for the check is a choice (ceiling of the manuscript 34).

## Files

- Scripts: `scripts/archive/wheel_assembly.py`, `scripts/archive/wheel_assembly_summary.py`, `tests/archive/test_wheel_assembly.py`.
- Printouts: `data/results/2026-10-19_wheel_assembly/wheel_assembly_run.txt` (both rounds, run by run with the table of measures of the best program), `data/results/2026-10-19_wheel_assembly_summary/wheel_assembly_summary_run.txt`.
- FAKTA: I136. Write-up: [EXPERIMENTY](../../archiv/EXPERIMENTY_do_2026-10-29.md#slotovy-stroj-s-obsahem-nedosahne-tvaru-rukopisu-i136).

Status: **withdrawn** (19 Oct 2026, [FAKTA N23](../../FACTS.md#n-withdrawn-and-corrected-conclusions-do-not-return-to-them)): the test read the manuscript by a single reading for the book and composed a word from fixed sets; the wheel, however, writes a word in steps (`e` twice = `ee`, `e`+`d`+`e` = a bench with `d`), so the "no" is a property of the test, not of the wheel.
