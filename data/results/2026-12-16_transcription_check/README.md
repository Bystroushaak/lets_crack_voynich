# 2026-12-16 transcription_check

```toml
name = "transcription_check"
date = 2026-12-16
what = "The load-bearing results on a second transcription (Takahashi's IT), the pair -y then qo- against the spaces and the lines kept, and the same properties in a known cipher (Naibbe) and in a Markov chain over the manuscript's words; prompted by alxbouchard/voynich-research (studies 108 and 159, every measure on ZL and IT)"
question = "Do I394, I395, I396 / I534, I412, I441 and I448 hold on IT? Is -y then qo- made by uncertain spaces, glued words or the choice of lines? Which of these properties does a cipher without a wheel (Naibbe) or a text without a message (word Markov chain) also have?"
measure = "the original probes' own functions imported, not written again (meze_line_centre.describe_held, meze_paragraph_unit.border_difference, misto_space_above, edit_capacity.measure); pairs inside lines above the product of shares; the same word next to itself"
null = "those of the original probes, by their code and seeds; for the properties themselves Naibbe and the Markov chain poured into the lines of ZL"
control = "ZL gives the registered numbers again: I394 gallows z +17.5 (registered +18.7, another draw order), erun +15.1 (+15.7); I395 +0.0385 z +15.1 and +0.0004; I534 0.378 / 0.187; I412 hand 2 1.911 / 1.846 / 1.812 z -3.45, hand 3 2.001 / 1.931 / 1.886 z -1.96 (exactly); I441 1.59 / 1.68 / 1.78; I448 0.0103 / 0.0078"
script = "workbench/b0/2026-12-16_prepis/transcription_check.py, it_edit_capacity.py, q_seam_spaces.py, naibbe_facts.py; reading \"it\" in box.sources (corpus.py build it)"
commit = "see git log"
verdict = "all six hold on IT; -y then qo- lives on certain spaces and on lines read alike; Naibbe has none of I394, I395, I441, I448; a word Markov chain over ZL has the pair statistics by construction and about half of I394, not I395"
result = "IT: I394 gallows z +18.8, erun +14.9; I395 +0.0395 z +15.8, without the first line +0.0078 z +1.9; I534 free 0.374 under 0.187 z +6.0, B z +6.3, words of the page 0.126 / 0.158; I412 0.41 / 0.43 letters (hand 2 1.934 / 1.867, hand 3 2.049 / 1.967); I441 1.56 / 1.67 / 1.76; I448 0.0105 / 0.0080. -y qo- after a certain space 1.56 / 1.62 / 1.69, after an uncertain space 2 to 16 pairs, lines read alike 1.64 / 1.62 / 1.73, without ? 1.62 / 1.70 / 1.77, glued yqo 0 to 7. Naibbe: I394 gallows z -1.5, erun -2.7; I395 -0.0056; -y qo- 0.95x; same neighbour 0.0015. Markov: I394 gallows z +10.6 held +0.039 (ZL +0.071), erun +11.6 held +0.058 (+0.081); I395 -0.0011; -y qo- 1.76x; same neighbour 0.0089"
facts = ["I535", "I536", "I537"]
files = ["transcription_check_run.txt", "edit_capacity_run.txt", "q_seam_spaces_run.txt", "naibbe_facts_run.txt"]
data_in_git = true
filled = "agent, 16 Dec 2026"
```

**Why.** [alxbouchard/voynich-research](https://github.com/alxbouchard/voynich-research) measures every result on two transcriptions (ZL and Takahashi's IT) and finds results that hold on one only; its study 108 withdrew an effect at `q` that the choice of readable lines had made; its study 159 showed a test of direction that a generator without a message passes too. Every fact here stood on ZL alone.

**What was added.** `data/IT2a-n.txt` (voynich.nu, IVTFF 2.0, version 2a of 02/02/2023, the same format and page variables as ZL), `corpus.py build it` → `data/corpus/tokens_it.tsv` (37,919 words, as Bouchard counts), `box.sources.pages(reading="it")`. `data/controls/naibbe/` (Greshko 2025, MIT, see its README).

**Commands** (from `data/`):

```
PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build it > corpus/build_it_run.txt
PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-12-16_misto uv run --project .. python ../workbench/b0/2026-12-16_prepis/transcription_check.py > results/2026-12-16_transcription_check/transcription_check_run.txt
PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 uv run --project .. python ../workbench/b0/2026-12-16_prepis/it_edit_capacity.py > results/2026-12-16_transcription_check/edit_capacity_run.txt
PYTHONPATH=../scripts uv run --project .. python ../workbench/b0/2026-12-16_prepis/q_seam_spaces.py > results/2026-12-16_transcription_check/q_seam_spaces_run.txt
PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze uv run --project .. python ../workbench/b0/2026-12-16_prepis/naibbe_facts.py > results/2026-12-16_transcription_check/naibbe_facts_run.txt
```

## (1) The facts on IT (`transcription_check_run.txt`, `edit_capacity_run.txt`)

| fact | measure | ZL (here) | IT |
|---|---|---|---|
| I394 | gallows held by a line, z above the page | +17.5 | +18.8 |
| I394 | run of e, z | +15.1 | +14.9 |
| I395 | border of the gallows at a paragraph | +0.0385 (z +15.1) | +0.0395 (z +15.8) |
| I395 | the same without the first line | +0.0004 (z +0.1) | +0.0078 (z +1.9) |
| I534 | p / f free / under, z | 0.378 / 0.187, +6.1 | 0.374 / 0.187, +6.0 |
| I396 | words of the page after p>k f>t, under / free | 0.120 / 0.141 | 0.126 / 0.158 |
| I412 | letters of 23 per word, hand 2 / hand 3 | 0.41 / 0.43 | 0.41 / 0.43 |
| I441 | -y then qo-, hands 1 / 2 / 3 | 1.59 / 1.68 / 1.78 | 1.56 / 1.67 / 1.76 |
| I448 | the same word next to itself, hands 2 / 3 | 0.0103 / 0.0078 | 0.0105 / 0.0080 |

- Every number holds on IT within the spread of its null. ZL gives the registered numbers again (I412 to the third decimal); I394's z differs from the registered +18.7 only by the order of the draws of its null.
- One shade: without the first line IT keeps +0.0078 of the border (z +1.9), ZL +0.0004. I395's sentence "without the first line the break vanishes" holds on IT at the edge, like its own limit in language A (+0.015, z +1.8).
- I412 is a check of one number, not a new verdict: the registration of 4 Dec cannot be resumed (its sha covers every module of `box.sources`, edited since); the reference of the language is read from its stored rows.

## (2) -y then qo- against the spaces and the lines kept (`q_seam_spaces_run.txt`)

| cut | ZL hands 1 / 2 / 3 | IT hands 1 / 2 / 3 |
|---|---|---|
| all pairs inside a line | 1.62 / 1.69 / 1.78 | 1.59 / 1.68 / 1.76 |
| after a certain space | 1.56 / 1.62 / 1.69 | (IT has no uncertain spaces) |
| after an uncertain space (pairs with the pair) | 2 / 16 / 15 pairs | – |
| lines both transcriptions read alike (1,810 of 4,130) | 1.64 / 1.62 / 1.73 | 1.64 / 1.62 / 1.73 |
| lines without `?` | 1.62 / 1.70 / 1.77 | 1.60 / 1.68 / 1.75 |
| glued `…yqo…` inside a word counted as pairs | 0 / 7 / 4 more, 1.62 / 1.69 / 1.78 | 1 / 4 / 2 more |

- The pair lives on the certain spaces; the uncertain ones carry 2 to 16 pairs of 1,300 to 1,500. The transcriber's doubt about a space does not make it.
- Keeping only the lines both editions read alike (the selection that made study 108's effect) leaves it where it was. Writing glued `yqo` is almost absent (0 to 7 in a hand), so a lost space cannot hide the pair either.

## (3) Naibbe and a Markov chain (`naibbe_facts_run.txt`)

Naibbe's ciphertext and a first-order chain over the words of ZL inside lines, each poured into the lines of ZL (the same pages, paragraphs and words per line):

| property | manuscript ZL | Naibbe | Markov over ZL words |
|---|---|---|---|
| I394 gallows held, z (held) | +17.5 (+0.071) | −1.5 (−0.006) | +10.6 (+0.039) |
| I394 run of e, z (held) | +15.1 (+0.081) | −2.7 (−0.011) | +11.6 (+0.058) |
| I395 border / without the first line | +0.0385 / +0.0004 | −0.0056 / −0.0063 | −0.0011 / +0.0015 |
| I441 -y then qo- | 1.78× | 0.95× | 1.76× |
| I448 the same word next to itself | 0.0093 | 0.0015 | 0.0089 |

- **Naibbe has none of the four.** A table cipher of Latin with respacing and reuse, Voynich-like in its words, does not write a line that holds its gallows, a paragraph border, the pair -y qo- or the repeated neighbour. These properties tell the manuscript from this kind of cipher.
- **The Markov chain has the pair statistics by construction** (I441 and I448 are properties of neighbouring words, which it copies). This agrees with I448: a generator with a state (here the word before) gives the repeated neighbour, a catalogue without one does not.
- **The chain gives about half of I394** (held gallows +0.039 of +0.071, run of e +0.058 of +0.081) with no state of the line, only by chaining neighbours inside the line. The line effect of I394 is above a first-order chain, but a part of it is the dependence of neighbours, not a setting of the line.
- The chain does not give I395: the paragraph border is not a property of neighbours.

**Limits.** One Naibbe run (its own generator, Latin, 28 Oct 2026); the chain is first-order over whole words and copies the manuscript's own pairs; the shapes are ZL's; I412 not measured on Naibbe or the chain.
