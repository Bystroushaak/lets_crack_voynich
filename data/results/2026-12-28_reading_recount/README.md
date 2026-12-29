# Recount of STRANGE, SCRIBES and PROPERTIES in today's wheel alphabet (I169 to I171)

```toml
datum = "2026-12-28"
jmeno = "reading_recount"
rodina = ""
co = "The numbers of STRANGE.md, SCRIBES.md and PROPERTIES.md that the recount of 23 Oct counted in the reading valid then (ch = e e, sh a bench with s or d, a sign in a bench e + sign + e), counted again in today's canon with the same measure functions."
otazka = "What do the measures of the recount of 23 Oct (scripts/archive/analysis/canon_recount.py) give when ch and sh are signs of the wheel and a gallows in a bench is one sign off the wheel, and does any conclusion of the three pages change with them?"
mira = "The measure functions of canon_recount.py imported unchanged (book_measures, hand_measures, order_measures and through them forward, facts, machines_grille.seam_bits, seam_rule, ending_typology, seam_languages, order_beyond_seam, repeats), and drawing_restart.placed. One function pointed to its new home: seam_table_canon.split moved verbatim to box.language.seam_table.split (fc75a42d). The text from box.sources, ZL and IT separately, each word in its first (canonical) reading."
nula = "Each measure's own, as on 23 Oct (the shuffles of the original functions). No comparison with languages or machines is counted here; those stay from EVA."
kontrola = "The same code under the profile BENCH_BEFORE_7NOV on ZL against the stored column canon tee s of results/2026-10-23_canon_recount/canon_recount_run.txt: 295 of 295 numbers agree to their printed precision (sections 1 to 5 exactly). In section 7 (start after a drawing) the control column is the old line reader itself (drawing_restart.read_lines parses the raw transcription its own way: it keeps ZL alternatives as a:b, drops ? and the words of ligatures in braces, so 947 lines differ from box.sources); box.sources under the same reading gives at most 0.5 points less (all hands: first behind a drawing 0.5027 against 0.504, inside broken lines 0.2647 against 0.2684). The difference between the old and the new numbers is thus the reading, apart from that text gap of section 7."
skript = "data/results/2026-12-28_reading_recount/reading_recount.py"
verdikt = "partly"
vysledek = "Most conclusions of the pages hold in today's reading; two change. (1) Herbal A and herbal B differ in word length again: 3.34 to 3.43 against 3.65 to 3.69 units (23 Oct 4.17 against 4.24, EVA 3.76 against 4.21), less than in EVA. (2) The start after a drawing goes back to the EVA numbers (40 to 42 / 48 / 16 to 17 %): with sh a sign of its own the threefold difference between the start and the inside of a line holds, the twofold one of 23 Oct falls with the reading of sh. A sign carries 2.24 bits in B and 2.57 in A (23 Oct 2.06 to 2.12 and 2.27 to 2.33): still below every text of 503 except classical Chinese by syllables. Word length in B 3.93 to 3.99 units, sd / mean 0.40 to 0.42 (23 Oct 0.45, EVA 0.35, natural words 0.5 to 0.6). Hand 2 has 4.3 to 5.2 repeated fours per thousand (23 Oct 4.3 to 5.1), hands 1 and 3 none. The seam stays 0.24 to 0.26 bit; the last sign predicts the next word 1.63 to 1.65 times better than the word."
fakta = ["I169", "I170", "I171"]
skripty = ["data/results/2026-12-28_reading_recount/reading_recount.py", "scripts/archive/analysis/canon_recount.py"]
soubory = ["reading_recount.py", "reading_recount_run.txt"]
data_v_gitu = true
vyplneno = "28 Dec 2026"
```

RemoteFox asked for it on 28 Dec 2026 (chat, about the STRANGE page and its note that the numbers are in the old reading `ch` = `ee`): "tohle cely doprdele a cisla prepocitat pls"; and about PROPERTIES: "tohle taky muzeme updatovat pls? na zaklade mereni a tak". It continues the [recount of 23 Oct](../2026-10-23_canon_recount/README.md), which counted in the alphabet of the wheel valid then.

## What a range is

Today's canon (since 1, 7 and 9 Nov) reads `ch` and `sh` as signs of the wheel, a gallows in a bench (`ckh`, `cth`, `cph`, `cfh`) as one sign off the wheel, `k` and `t` as two letters, family `a` as one sign, `g` = `m`, bare `h` = `e`, `b` = `in`, `u` = `an`, `j` = `d`. Every unit has one reading, so the four fixed readings of the bench and of `sh` of 23 Oct are gone. **A range "X to Y" is now ZL against IT** (Takahashi's transcription, `sources.pages(reading="it")`): the spread of the transcription. RemoteFox's own page readings are not taken: the corpus layers that the measures use (`letters`, `careful`) are learned on the text and `box.sources` refuses them on his pages, and the control needs the ZL text of 23 Oct.

## How the measures name signs in today's reading

The measures name glyphs as on 23 Oct (gallows `k t p f`, `-n` an `a`-family unit with `n` or a bare `n`, `-am` the unit `am`, word start `y`/`s`/`d`). Today a bench, `ch` and `sh` are signs of their own: a word on `sh` does not start with `s`, a bench is not a `k` or `t`, and `ch` can be a core of its own (the four commonest cores are now empty, `k`, `t`, `ch`). Not carried to the pages for that reason: "two gallows in one word" (SCRIBES, 0.9 to 2.5 %): in EVA and on 23 Oct a bench counted as a gallows, today it would not, so the number would change its meaning, not only its reading (today 0.7 to 1.8 % without benches; in the run).

## Old and new numbers

Form B as written unless said otherwise; hands 1 / 2 / 3. "Control" is the same code under `BENCH_BEFORE_7NOV` on ZL. Pages: S = STRANGE.md, H = SCRIBES.md, P = PROPERTIES.md.

| measure | 23 Oct | control | today ZL / IT | on the page |
|---|---|---|---|---|
| word entropy (bits) | 9.522 | 9.522 | 9.654 / 9.724 | S vocabulary, P vocabulary |
| distinct words in the first 20,000 | 3,884 to 3,967 (tee s 3,905) | 3,905 | 4,180 / 4,244 | P vocabulary |
| once among types (9,000 words) | 0.6719 | 0.6719 | 0.6805 / 0.6793 | S vocabulary |
| trigram words: once among types | 0.7335 | 0.7335 | 0.7097 / 0.7039 | S vocabulary |
| word-bigram gain (bits) | 0.002582 | 0.002582 | 0.002111 / 0.001078 | S vocabulary, P order |
| bits per sign, B | 2.057 | 2.057 | 2.235 / 2.239 | S sign carries too little, P |
| bits per sign, A | 2.271 | 2.271 | 2.574 / 2.571 | S, P |
| positional rigidity | 0.8111 | 0.8111 | 0.7886 / 0.789 | S fixed places |
| glyph rule × (length + 1) / word entropy | 1.193 | 1.193 | 1.141 / 1.149 | S fixed places |
| word length B (sd) | 4.524 (2.015) | 4.524 (2.015) | 3.928 (1.662) / 3.989 (1.614) | P word length |
| word length A (sd) | 4.329 (1.905) | 4.329 (1.905) | 3.56 (1.525) / 3.624 (1.501) | P word length |
| Zipf top-20 length ratio | 0.7736 | 0.7736 | 0.8146 / 0.8398 | S frequent words, P |
| ending agreement | 1.046 | 1.046 | 1.046 / 1.034 | S endings |
| seam (bits) | 0.2488 | 0.2488 | 0.2602 / 0.2418 | S, P (unchanged 0.24 to 0.26) |
| coupling inside / across line (mbit) | 251.8 / 1.886 | 251.8 / 1.886 | 263.2 / −0.84; 244.4 / 9.33 | S rules are fine |
| last sign / word as predictor | 1.597 | 1.597 | 1.628 / 1.648 | S, P |
| four commonest cores | 0.4899 (- k t e) | 0.4899 | 0.4679 / 0.4594 (- k t ch) | S, P |
| four commonest cores, A | 0.4273 | 0.4273 | 0.3722 / 0.364 | P |
| four commonest cores, careful B | 0.6627 | 0.6627 | 0.6366 / 0.6348 | S, P |
| `qok` after `-y` / `qot` | 0.6768 / 0.4093 | the same | 0.6772 / 0.4149; 0.6785 / 0.4157 | S one core in three forms |
| `ok` after `-n` / `ot` | 0.661 / 0.81 | the same | 0.6699 / 0.8263; 0.6775 / 0.8314 | S |
| bare `k` after `-o` / bare `t` | 0.5802 / 0.5714 | the same | 0.5405 / 0.4783; 0.3934 / 0.3636 | S |
| hands: bits per sign (windows of 500) | 2.127 / 1.939 / 2.086 | the same | 2.365 / 2.065 / 2.243; 2.363 / 2.072 / 2.244 | H table |
| hands 4 / 5: bits per sign | 2.328 / 2.08 | the same | 2.595 / 2.272; IT hand 4 has 489 words, no window / 2.285 | H table |
| hands: last two units for 90 % | 32.6 / 29.29 / 40.35 | the same | 44.85 / 34.24 / 48.09; 44.3 / 32.86 / 46.52 | H, P |
| hands 4 / 5: the same | 55 / 33 | the same | 62 / 40; – / 38 | H |
| hands: endings by word cut | 9.55 / 11.67 / 11.74 | the same | 10.05 / 12.38 / 12.7; 9.9 / 12.33 / 12.43 | H table, P |
| hands 4 / 5: the same | 11 / 11 | the same | 11 / 12; – / 12 | H table |
| hands: seam, points gained | −0.71 / 5.76 / 4.51 | the same | −0.67 / 5.74 / 4.47; −0.56 / 5.85 / 4.05 | H table |
| hands 4 / 5: the same | 0 / 2.83 | the same | −2.27 / −2.06; – / −0.77 | H table |
| hands: seam (bits) | 0.1243 / 0.2523 / 0.2514 | the same | 0.148 / 0.2683 / 0.2586; 0.1193 / 0.2493 / 0.2395 | H |
| hands, careful: seam (bits) | 0.1844 / 0.3515 / 0.3825 | the same | 0.2083 / 0.3751 / 0.3958; 0.1915 / 0.3667 / 0.3917 | H |
| hands: line start / inner word with y, s, d | 0.4265 / 0.4336 / 0.4763; 0.3201 / 0.2468 / 0.1473 | the same | 0.3596 / 0.4037 / 0.4374; 0.2175 / 0.1294 / 0.0624 (IT 0.354 / 0.399 / 0.4361; 0.2209 / 0.1272 / 0.0628) | H basis of the script |
| hands: once among types | 0.6768 / 0.6654 / 0.6708 | the same | 0.6868 / 0.6706 / 0.683; 0.6916 / 0.6673 / 0.6808 | H |
| hands: distinct words in the first 10,000 | 2,598 / 2,113 / 2,737 | the same | 2,852 / 2,240 / 2,924; 2,906 / 2,302 / 2,982 | H |
| hands: word-bigram gain (bits) | 0.0023 / 0.0009 / 0.0022 | the same | 0.0025 / 0.0010 / 0.0023; 0 / 0.0004 / 0.0009 | H |
| hands: frequent words in bursts | 1.35 / 1.517 / 1.408 | the same | 1.41 / 1.549 / 1.419; 1.365 / 1.556 / 1.28 | H |
| hands: seam depth, second / first sign | 0.1345 / 0.0028 / −0.0182 | the same | 0.1569 / 0.0047 / −0.0198; 0.1889 / 0.0089 / −0.0409 | S, H, P |
| hands: seam left without the 50 commonest words | 0.8001 / 0.6555 / 0.6292 | the same | 0.8038 / 0.6466 / 0.6694; 0.8692 / 0.6683 / 0.7036 | S, H |
| herbal A / B: seam (bits) | 0.1115 / 0.1997 | the same | 0.1475 / 0.2148; 0.1237 / 0.1901 | S, H |
| herbal A / B: word length | 4.174 / 4.236 | the same | 3.343 / 3.646; 3.426 / 3.689 | S, H (conclusion changes) |
| hand 2: fours per 1000, respaced (seam kept) | 4.349 (2.438) | the same | 4.349 (1.796); 5.154 (1.487) | S, H, P |
| hands 1 / 3: fours per 1000, respaced | 0.7955 / 0 | the same | 0 / 0; 0 / 0 | S, H, P |
| hand 2: fives and sixes per 1000 | 1.186 | the same | 1.186; 1.189 | P (unchanged 1.2) |
| gain above the seam, edge words dropped (bits) | 0.0126 / 0.0199 / 0.0109 | the same | 0.0117 / 0.0185 / 0.0082; 0.0074 / 0.0173 / 0.0115 | P |
| all hands: d, y, s first behind a drawing / first of a line / inside broken lines / inside | 0.504 / 0.536 / 0.2684 / 0.2237 | the same (old line reader) | 0.4162 / 0.4784 / 0.1564 / 0.12; 0.4026 / 0.4757 / 0.1704 / 0.1196 | S after every drawing, H, P (conclusion changes) |

Run from `data/`: `PYTHONPATH=../scripts timeout -s KILL 900 ~/voynich_venv/bin/python3 results/2026-12-28_reading_recount/reading_recount.py > results/2026-12-28_reading_recount/reading_recount_run.txt`. Output: [reading_recount_run.txt](reading_recount_run.txt), script [reading_recount.py](reading_recount.py).

## Not recounted

- Numbers of other measurements that the pages give in the wheel alphabet of their own date (I145, I188, I200, I203, I204, I207, I213, I214, I225 and similar): they are not measures of the recount of 23 Oct.
- Comparisons with languages and machines, and the EVA numbers in brackets: from EVA, as before.
- Section 6 of 23 Oct (what follows `p` and `f`, endings): not on the three pages in the wheel alphabet.
