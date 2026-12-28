# Archive of scripts

The scripts of the project that are no longer run lie here: crackers and their families (brute force, skeleton, sieve, solver, the old wheel cracker), generators and machines that were meant to produce a text, tools and figures for them, and the data that these families read. Old measurements are separate in [analysis/](analysis/README.md).

It is a frozen record of work from 1 to 29 Oct 2026, not a library. Nothing here is repaired, nothing is imported from here and nothing watches it: tests are not run and the modules the scripts stand on keep changing or moving, so a script that happens to finish today may not tomorrow. The archive does not go to the pool machines (the bundle carries only the top level `scripts/` and `box/`).

Whoever wants to reproduce a result checks out the commit that the FAKTA line cites (the FAKTA column below names the codes of the lines of `docs/FACTS.md` that cite the script) and runs the script there the way it was run then: from `data/` with `PYTHONPATH=../scripts`.

Tests of the archived scripts lie in `tests/archive/`; pytest does not collect them. Phase 1b of the refactoring (30 Oct 2026, `docs/distributed/refaktor/plan.md`) also moved here the files from which live code took names: those names were copied verbatim into `scripts/box/` and `scripts/figures/` (the file stayed here as it ran) and `metrics_machines.py` is a cut-off part of `metrics.py`. Tests of live modules that ran the archived ones are in `tests/archive/*_archived.py`.

179 files, sorted by the topics of [INDEX.md](../INDEX.md).

## Wheel f57v (15)

| file | what it does | FAKTA |
|---|---|---|
| `f57v_empty_bands_figure.py` | Draws figures for the empty bands of the f57v wheel: the scan with coloured bands, bands unrolled by quadrants with raised contrast and the sectors of the circular drawings of the whole book. |  |
| `f57v_geometry_figure.py` | Draws on the scan the geometry of the wheel as a table with a state: boundaries of quadrants, a ray through the ninth place, pairs of signs against each other and arrows of the four inscriptions of the centre outward to the row. |  |
| `f57v_join_four_times_figure.py` | Draws the join that ring 1 shows above signs 170 and 171 in every copy of the row, four strips one under another in one measure of angle, and counts whether the pair corresponds to a word ending and the start that the text gives after such an ending. |  |
| `f57v_pair_shapes_figure.py` | Cuts from the scan eleven groups of two or three marks of rings 1 and 3 with the word after them, unrolled and enlarged in one measure, with the reading of the day in the label. |  |
| `f57v_row_folded_figure.py` | The row of seventeen signs of the wheel folded at the ninth place: every place next to its mirror one, cut from the scan. |  |
| `f57v_seam_figure.py` | Draws on the wheel the neighbouring items whose last and first glyph form a seam of the text at least STRONG times more frequent than chance; for each kind of seam a count and an example from two words in a line. |  |
| `f57v_under_171_figure.py` | The signs of the wheel under the four 171 of the row drawn into the scan with our readings, next to the quadrants and the words of the f66r column that have two of those signs. |  |
| `f57v_wheel.py` | The f57v wheel as an object, an exact copy of the page, which can be turned and read; rings from the measured table, items by a rule, the centre from `f57v_drawing`. | I32 |
| `f57v_words_elsewhere_figure.py` | The words of the f57v wheel coloured by how many times the book writes them elsewhere (blue frequent, orange rare, red nowhere), drawn into the scan with the readings, with the counts of words at every place. |  |
| `kostra_canon_sh.py` | The skeleton read by the canon (`sh` = `e`+`s`/`r`/`d`+`e`, bench in open order) against the old reading: the coverage of the ten best devices of tier 2 on the true and the shuffled wheel, breakdown by word length, words with `sh`, a sample of 20 runs of the forward gate. |  |
| `line_setting_figure.py` | Draws a figure for line_setting.py: the agreement of a word with its own line minus the agreement with the line above and below by the distance of places, with the band of the null and two planted devices. |  |
| `opening_thrice_figure.py` | Cuts from the scans and composes one under another the start of ring 3 of the wheel on f57v and two paragraphs of the book beginning with the same three words (f66r.50, f86v5.7), each with a reading. |  |
| `wheel_rotation_search.py` | Is the seam a turn of the rings of the f57v wheel against each other? Rules of reading one sign from other signs by the real order and angles on the rings (a step along a ring, a turn). | I75 |
| `wheel_text_on_pages_figure.py` | Where the text of rings 1 and 3 of the wheel stands again on the pages of the book: the strip of ring 3 with line f66r.50 and the seam of the wheel with lines on f86v6. |  |
| `wheels_decryption/` | The f57v wheel as a machine turned from code (five wheels, `read()` and `rotate()`), with a demo; nobody imports it from outside the folder. |  |

## Folio f66r and columns of marks (4)

| file | what it does | FAKTA |
|---|---|---|
| `f66r_rosetta_summary.py` | The sum of the full run of the Rosetta (I129): checkpoints one by one, configs_tried and composing configurations per circle × target × merged / by words for the manuscript, shuffled wheels and random targets; pieces finished / unfinished. | I129 |
| `f66r_wheel_alphabet.py` | Takes the row of seventeen on f57v as an alphabet in order and ring 4 as cipher signs; tries every turn and start of the alphabet to see whether the words of the f66r column or of the wheel come out as words of a language. | I93 |
| `f66r_wheel_languages.py` | Looks for a one-to-one sign-letter assignment (sudoku) under four readings of signs so that the words of the rings of the wheel and of the f66r column are words of languages, with an allowed error rate. | I98 |
| `lamac_f66r.py` | The Rosetta from Stateful Wheel as shards of the queue (family `f66r_stateful:`): programs of one input ring from a list made once (`--make-list`), both targets, merged and by words, inside a shard 3 shuffled wheels and 5 random targets; a checkpoint by units. | I129 |

## Line and page (1)

| file | what it does | FAKTA |
|---|---|---|
| `line_boxes.py` | Finds on the scan the position of every line without knowledge of the transcription and only then compares it with the transcription; for a gallery where a reader points at a line and sees its transcription. |  |

## Word (3)

| file | what it does | FAKTA |
|---|---|---|
| `normalized_transliteration.py` | Makes a copy of the transcription in which the signs that RemoteFox read from the scans as other signs are written as what they are (`g`, `b`, `u`, `j`, `z` and a bare `h`, `c`, `I`). |  |
| `part_catalog.py` | Makes a catalogue of word parts (prefixes, cores, endings of paragraph text) and of what combines with what. | G11 |
| `unglued.py` | Produces the manuscript with the glued words cut (a careful and a loose form), stores it as a corpus readable like the original transcription and measures the properties of the text on it. | A18, A19 |

## Languages (1)

| file | what it does | FAKTA |
|---|---|---|
| `sieve_scan.py` | Runs the whole sieve of facts (facts.py) on every period text of at least 12 thousand words, laid out like the Italian reference, and reports the score from the general facts. | A2 |

## Crackers (95)

| file | what it does | FAKTA |
|---|---|---|
| `acrostic_solve.py` | Reads the column of first glyphs of lines as a message in a simple substitution and solves it with a strict solver against a trigram model of languages; calibration by its own enciphered text and a simulation of the habit. | E16 |
| `bruteforcer_figures.py` | Draws pictures for the page about the cracker: the state of a word on the wheel, how a word becomes signs and the key of the state, the architecture of the functions of the cracker and one annealing move. |  |
| `build_inverse_native.py` | Compiles the native core of the inverse sieve (`inverse_native.c`) for x86 and aarch64 and writes `inverse_native_lib.py`. |  |
| `build_native.py` | Builds `lamac_native.c` for aarch64 and x86_64 on the Pi (gcc 12 in a pinned Debian, x86_64 through qemu), without libc and without undefined symbols, and writes `lamac_native_lib.py`; `crosscheck` replays cases with the Python oracle (two readings of glyphs, two languages) here and in amd64 under glibc 2.28: sums to 1e-9, the chain bit for bit the same on both architectures. |  |
| `build_native_sieve.py` | Compiles the native core of the sieve (`native_sieve.c`) for x86 and aarch64 and writes `native_sieve_lib.py`. |  |
| `content_stream_climb.py` | Looks by annealing for a symbol-letter key on the stream of the unbound part of a word (the last glyph, ending, count of `e`, core) and judges the share of the lexicon against a shuffled window, with a check by language text. | I108 |
| `core_cipher.py` | Solves the cores of words as a substitution of consonant skeletons: looks for the core-symbol key by climbing with restarts against a bigram model of the language; calibration by Italian with renamed glyphs. |  |
| `crib_plants.py` | Looks for one glyph-letter key under which on as many herbal pages as possible some word reads as the name of the depicted plant; a check by dealing the plants to pages at random. |  |
| `dev/` | The unfinished tier 5 of the skeleton (a key annealed on even pages, evaluated on odd ones), not classified, the check failed. |  |
| `f66r_column_languages.py` | Could the fifteen words of the left column of f66r be words of a European language transcribed sign by letter? Looks for an injective mapping sign to letter into the lexicon of a group from `data/period` against the null and the check. | I92 |
| `f66r_column_latin.py` | Is a mapping sign to Latin letter under which the words of the f66r column are words of medieval Latin rarer than for random words of the book and as frequent as for enciphered Latin words? | I92 |
| `fingerprints.py` | Fingerprints of the mechanism (16 Oct): ten numbers that a device with a wheel leaves in the text regardless of the language under it (bits of the seam, a gallows after `-y`/`-n`, drift along a line, colour of a paragraph …), measured the same on the manuscript and on a cipher; `readings`, `read_word` and `piece_readings` read a word or a piece in the alphabet of units. |  |
| `fingerprints_report.py` | The sum of a full run of the sieve with state in fingerprints: which programs under which rule of turning are nearest to the manuscript and whether nearer than their null. |  |
| `homophone_solver.py` | Solves a script in which a letter has several signs: the key is an arbitrary sign-letter function searched by annealing against a trigram model of the candidate language; calibrates on period texts with variants of signs. |  |
| `hruba_cap2_plant_try.py` | The check cap: a plant with homophones (the most frequent letters have two cells of the key) searched by a run of `lamac_hruba` with `--cap 1` and `--cap 2`. |  |
| `hruba_plant_truth.py` | Why the annealing of brute force beats the true key on its own check: a planted program built exactly as in `lamac_hruba`, pieces of the planted text against the pieces that the device cuts out of the read word, and a greedy output (without annealing) with a ceiling over the marks of items and without pieces outside items. |  |
| `hruba_s2_family_best.py` | The best programs of every family s2 of brute force on the manuscript (vs single, min of the gains, how many at the threshold +0.40) from checkpoints one by one; programs without dependence on the turn excluded. | I140 |
| `hruba_s3b_cells_check.py` | The candidate s3b: the occupancy of the cells of the program on the manuscript against the draws of the null `regrouped_cells` and the gain against the mean of K draws (sd over draws); it recognizes a gain standing on a single draw and a null that does not hold the occupancy. |  |
| `hruba_s3b_family_check.py` | The family s3b of brute force on the manuscript from checkpoints one by one: the rank of the planted program in the checks and the distribution of rank = min(gain, diff) by language (median, MAD, p99, max, how many at +0.15), separately without programs that do not care about the turn; the 25 highest by z. | I143 |
| `hruba_s3c_rescore.py` | Rescoring of selected programs by the score s3c (a null from fragments of the program holds the occupancy of cells exactly, K draws, overlap above 0.25 = not measurable): candidates s3b and random parts. |  |
| `hruba_score_summary.py` | The rank of the planted program in the checks of the score s2 and s3 (also for truncated runs, from lines) and the distribution of gain / diff on the manuscript and the null. |  |
| `inverse_native.c` | The native core of the inverse sieve (reading a coarse text back into cells and the word → next word linkage). |  |
| `inverse_native.py` | Calls the native core of the inverse sieve through ctypes; Python stays the oracle and a fallback with the same numbers. |  |
| `inverse_native_lib.py` | A generated module with the compiled core of the inverse sieve for both architectures (base64, sha256). |  |
| `kostra.py` | The skeleton of the wheel with a state (16 Oct): `Skeleton` (circle, cut, family, printout, reach, reading, when it turns, step, seam, empty letter, group, form) → `Device`; `encipher` (plaintext into the layout of the pages of the manuscript), `Unwinder` (a word into candidate items of letters), the null `shuffled_device`; reads in the alphabet of units (`kostra.ALPHABET`). |  |
| `kostra_alphabet.py` | Tier 3 of the skeleton: the Latin alphabet stands on the row of seventeen alphabetically and no key is searched; a bigram Viterbi over unrolled lines, 14,008 readings × settings, nulls shuffled wheels and random orders of the alphabet; `--silent` for a silent set of letters. | I132 |
| `kostra_anneal.py` | Tier 5 of the skeleton: a key annealed under the language detector only over what tiers 1 and 2 left standing; it does not run until the score in `lamac` is repaired and a new check passes. |  |
| `kostra_fingerprints.py` | Tier 1 of the skeleton: eight of the ten fingerprints of the mechanism without searching for a key; which configurations write a text whose fingerprints lie as near to the manuscript as the manuscript to itself. |  |
| `kostra_gate.py` | The forward gate of the skeleton: the coverage of the words of the manuscript by pieces of the device, a threshold from a calibrated plant, the shape of enciphered French against the ranges of the manuscript (36 measures); a verdict IN/OUT per device. |  |
| `kostra_gate_summary.py` | Joins the pieces of a run of `kostra_gate.py` into a summary: how many devices are IN and OUT, bands of coverage, shared copied pieces and the shape of the best devices against the manuscript. |  |
| `kostra_identity_check.py` | Why tier 2 (measure v3) at `k4c23signs2signrnearest` deviates at k 0: the same d on the true wheel, with words shuffled only within a page, with one common setting of all pages and with the device identity (every sign itself); the table wheel → sign. |  |
| `kostra_inscription.py` | Tier 4 of the skeleton of the wheel with a state: 300 readings of the Latin of f66r against the inscription above it, all configurations of the skeleton, the key as a constraint search; a check with a planted inscription. | I130 |
| `kostra_inscription_canon_check.py` | The check of `kostra_p4c` before the pool: does the search in units of the canon find a planted inscription of the length of the real one and does it keep the null tables down? | I150 |
| `kostra_inscription_report.py` | The sum of tier 0 (printouts of `seam_constraints`), tier 4 (checkpoints `kostra_p4`) and the state of the Rosetta. | I130, I131 |
| `kostra_inscription_subst.py` | Tier 4 with a substitution reading: on the output of the wheel every sign may be swapped for its partner from the marks of rings 1 and 3 (both directions, anywhere in a word); null = a table of random pairs of the same size. | I150, I164 |
| `kostra_inscription_variants.py` | Tier 4 with a reading letter by letter as RemoteFox dictated it (1,920 readings in 41 patterns, with the null as a shortcut 2,880 in 123), instead of 300 readings of Latin. | I131 |
| `kostra_p2v2_coverage.py` | The coverage of the words of the manuscript in the checkpoints of tier 2 by the measure v2 per device (the best, median, distance from the nulls); bands of coverage. | N19 |
| `kostra_p2v2_join.py` | Tier 2 v2 of one shard that ran by pieces (`--part i/n`): are the pieces complete, and does the manuscript unrolled over all configurations of the shard give fewer bits per letter on the true wheel than on the nulls (max-statistic, p, distance). |  |
| `kostra_p2v2_s8_g24_summary.py` | Tier 2 of the skeleton on a small grid, group 2 to 4: verdicts divided into measured / not measured (coverage 0.5), coverage and checks from the checkpoints of the family one by one. | I142 |
| `kostra_p4c_candidates.py` | The candidates of the Rosetta f66r from `kostra_p4c` (the device `copy4proj_above` of cut 34): a reconstruction of the solution (reading, key, pieces), the freedom of the device against the others, nulls with fresh tables, inscriptions of the same shape from the manuscript and a planted program. | I155 |
| `kostra_page_setting_check.py` | Is the outlier of tier 2 (measure v3) at k 0 a fingerprint of the page? The diversity of 59 tables of the true and the null wheels, a setting selected on half a page (odd/even word) measured on the other half, neighbouring pages on the same setting. |  |
| `kostra_sieve.py` | Tier 2 of the skeleton as a sieve (measure v4): under which configurations does the manuscript unroll on the true wheel into fewer bits than on the shuffled ones? |  |
| `kostra_unwind.py` | Tier 2 of the skeleton: the manuscript unrolled onto the places of the wheel without a key; the measure v2 (bits per letter without a penalty for an uncut word, below coverage 0.5 not measured) against 19 shuffled wheels; the inner check of every group (planted text) decides whether a part is evaluated. | I144 |
| `lamac.py` | The basic cracker (13 Oct): a key sign → 0 to 3 letters for every state of the device, one language score, random states as the null, a check and a checkpoint; the basis of the other crackers (`Job`, `Scorer`, `allowed`, `starting_key`). | I115, I117 |
| `lamac_hruba.py` | Brute force, stage 1: each of the 111,859 different tables of programs of the wheel as a device of the cracker, a short annealing (20,000 moves) of the key and the turn (the wheel turns once per page, or by the indicator of a line or the last sign of the previous word: `--turns indicator\|prevword --step K --direction ±1`), the score s2 (a limit of letters per sign, a foreign piece is dropped, a cell of the key is a sign), ranking of programs; the manuscript is read in the alphabet of units; check `--plant`, homophones option `--cap 1\|2`. | I120, I153, I199 |
| `lamac_hruba_rank.py` | An overview of brute force: shards by language with a bar, how many programs beat the reading without a wheel, a histogram of the smaller of the two gains, the best programs and a verdict in words. | I120 |
| `lamac_hruba_read.py` | Brute force, stage 2: one program read in full (key, turn, language model) and the read pages printed under the lines of the manuscript; the same reading and rules of turning as stage 1; option `--cap 1\|2`. |  |
| `lamac_hruba_resplit.py` | Recuts the coarse shards of a language into finer ones (programs by `i % N`) and puts aside the coarse checkpoints as `resplit_hruba_*`. |  |
| `lamac_jadro.py` | The core of a word as a letter or a syllable (`--unit letter. | I121 |
| `lamac_jednotky.py` | The cracker chooses the units: is the text a language when the right groups of glyphs are read as letters? A set of candidate groups that the cracker joins or divides. |  |
| `lamac_kolo.py` | A two-stage cracker over the f57v wheel: `load_rings` (four rings with arcs), `CLICK`, `TURNS`, `WheelJob` (annealing of the turn by states and of one key, swapping two letters every third move). |  |
| `lamac_native.py` | Annealing of the wheel crackers in C (`lamac_native.c` through ctypes), optional: the same moves, costs and acceptance as `lamac_kolo.WheelJob.anneal_wheel` (a fixed step) and `lamac.Job.anneal` with one state, its own generator; the alphabet, the trigram table, the symbols of the key and the output of every position at every turn come from Python as data. If the library is missing, the sha256 or the architecture does not match, or `VOYNICH_NATIVE=0`, Python runs; a printout line `anneal backend: …` says which. |  |
| `lamac_native_lib.py` | Generated (`build_native.py`): the shared objects of annealing for aarch64 and x86_64 in base64 with the sha256 and the sha256 of the source from which they are; travels with the code at deploy. |  |
| `lamac_prstenec3.py` | The cracker of procedure (b) of 13 Oct: letter → sign of the row → the same sign on ring 4 → what lies above it on ring 3; the wheel turns by a place at every new line; decoding backwards. |  |
| `lamac_ramstav.py` | A frame is a state, a core is content: a word in the wheel alphabet → front frame + core + back frame, annealing of the key core → letter (cap1, cap2, unit, frame); the null shuffles cores only within hand × front frame × place in the line. | I149, I191 |
| `lamac_sito.py` | The sieve of programs of the wheel (14 Oct): program × cut × language, Old French enciphered forward and 36 measures against the ranges of the manuscript, the null a shuffled wheel; reads the manuscript through the conversion `to_wheel` (before the canon), stopped. | I122, I124 |
| `lamac_slovo.py` | A word as a letter: is every word of the text one letter of a language, thousands of words for the same letter? Without the wheel. | I117 |
| `lamac_slozeny.py` | A composite cracker over the wheel (13 Oct): the encipherment starts on ring 2, a turn moves a letter to another place of the row and under it is read what stands on the ring of a part of a word (beginning, core, ending). |  |
| `lamac_solver.py` | Annealed rungs of the ladder of the reverse solver as shards (cut, order inside `cth`, list, rung): 144 shards with their nulls and a check. | I126 |
| `lamac_teorie.py` | The cracker of the theory from the page "The Latin alphabet on the row" (13 Oct) with its open questions as variants (an open side, a written ring, a turn per page or line). | I123 |
| `letter_hmm.py` | An attack on the hypothesis that every word writes one letter with free filler: an HMM whose hidden states are the letters of a language, the emissions of words are learned by EM; compares languages by bits per word on held-out paragraphs. |  |
| `null_hmm.py` | An attack on a letter cipher with empty words: an HMM where the letter chain runs also across filler words and the emissions are learned by EM on even paragraphs; the score against a model with independent letters. |  |
| `parts_hmm.py` | An attack on a verbose homophonic cipher where every part of a word (prefix, core, ending) writes one letter: an HMM for each language with emissions by slot, the score in bits per symbol. |  |
| `read_samples_nospace.py` | Produces samples for blind reading without spaces: a trigram model of letters, a solver with several signs per letter, a check of recovering a language's own text and samples of Voynich B; the key into nospace_read_key.txt. |  |
| `read_samples_partial.py` | Produces a check of blind reading: the true text with a part of the letters systematically swapped (about 40 and 60 percent) next to a decoded Voynich B; the key into partial_read_key.txt. |  |
| `read_samples_strict.py` | Produces samples for blind reading after the strict solver: Voynich B solved under a language model, an enciphered foreign text and the true text with eight percent wrong letters; the key into substitution_read_key.txt. |  |
| `read_samples_variants.py` | Produces samples for blind reading after a solver with several signs per letter (homophone_solver.py): Voynich B, the contentless recipe gen_e and the true text with eight percent errors; the key into homophone_read_key.txt. |  |
| `reverzni_solver.py` | The reverse solver of the wheel: cut a word of the manuscript into pieces that the program can write and find the turn; all words of a line must share one turn; a gate and a ladder of freedom. | I126 |
| `seam_constraints.py` | Cutting off families without a key (RemoteFox 16 Oct: "inversely, constraints"): a family "letter → piece, a setting common to a pair of words" (text, page, line, page × place = a step per word with a return to the page, every step and angle, both input circles, every program, emission and key) must produce the seam of the manuscript (suppressed and amplified pairs ending → beginning) from the table of the language; the limit Lmin/Lmax over all sets of letters, cells selected on even pages, a test on odd ones, checks a member of the family / the seam with a state / an extreme member. |  |
| `sieve_profile.py` | Where the time of the sieve (`sieve_pool.py`, `l2x` / `l2xd`) goes on real cores. |  |
| `sieve_survivor_read.py` | Asks whether any of the survivors of the sieve `l2xd2` (measure 2, merged alphabet) reads its hand; breaks each one like `hand2_survivor_read.py`, with its own check. | I183, I184 |
| `sieve_two_phase.py` | Can a small sample of texts rule out a core before the full pass of tiers 2+3 of the sieve, without ruling out a core that the full pass lets through? | I176 |
| `sieve_word_length_gate.py` | Word length in the texts of the sieve against the manuscript: is M22 (the mean word length in coarse symbols) a fixed gate, or are the cells with long words dropped? |  |
| `sito_stateful.py` | The sieve with a state (16 Oct): a wheel that turns during writing, 145 rules of turning × unit × five transcriptions of endings, 36 measures or fingerprints of the mechanism. | I128 |
| `solver_kolo.py` | A soft constraint solver over the wheel: a hidden position on the wheel at every word of a line, a step k per word, a reset at a line, emissions of frames tied to the wheel; the true wheel against shuffled ones and nulls; a step k per word no (I147). | I147 |
| `solver_kolo_motion.py` | A solver over the wheel with a learned motion: M1 one table of shifts between words, M2 a table by the last unit of the previous word, M3a one step per sign, M3b a table per sign; the verdict against 19 shuffled wheels and nulls of the seam, place and line, a check with planted standing, step and table. | I156 |
| `solver_tokens.py` | Solves a substitution for B against the first text of each language group under four ways of cutting a text into marks (every EVA sign separately, ch and sh as one mark and others). |  |
| `state_sudoku.py` | Looks for a free key sign to letter for every state of the device (a class of a word, half of a line, the last sign of the previous word) with one language score over all states; annealing. |  |
| `state_sudoku_fast.py` | Sudoku by states with incremental scoring: a move changes the letter of one sign in one state and only the affected positions of the decrypted text are recomputed; the same data and states as state_sudoku.py. | I113 |
| `substitution_climb.py` | Asks whether some distinct text in the manuscript (a ring, radial text, labels, f66r, the wheel) is not a European language written sign by letter; looks for the sign-letter map by annealing. | I102 |
| `substitution_solver.py` | Solves a plain substitution by searching against every period text: a trigram model of letters from the first half of the text and a hill-climbing solver of the sign-letter map for the manuscript and the checks. |  |
| `syllable_fill.py` | The hypothesis that a word of the manuscript is a syllable: assigns syllables of the target language to words, fills them in and tests whether two neighbouring filled syllables form a real word. |  |
| `syllable_hmm.py` | The hypothesis that every word writes one syllable of a plain text: the hidden states are the most frequent syllables of the language, the transitions are its bigrams; the real text against a shuffled one. |  |
| `table_solver.py` | Looks for a table in which every word type is always the same letter or a null, by annealed Gibbs sampling with a language model score; the unit of a type is a word, a tail or a word with a state. | F27, F29, F30, I36 |
| `wheel_assembly.py` | A slot-based machine with content: word = prefix + core + ending from sets, French selects the core; 16 parameters, annealing against 36 measures. |  |
| `wheel_assembly_summary.py` | A summary of runs of the slot-based machine by seeds: measures, coverage, check, shared parameters, the most often missing measures. |  |
| `wheel_brute.py` | A brutal walk through the wheel as a machine: the alphabet of the row of seventeen, the way of turning before a word (static, by the last glyph, by the place in the line) and the score of language detectors. | I109 |
| `wheel_device_solver.py` | Can a device with a wheel be broken from its output? The solver is given written lines of Latin from a device with step 2 and looks for the placement of words on the wheel, the key. | I41 |
| `wheel_device_solver2.py` | The second solver of a device with a wheel: looks for a wheel under which read units follow each other, from rows of words and the turn under which it was written. | I54 |
| `wheel_device_solver3.py` | The second solver with the shift of a page as another unknown (it sorts pages into groups of quadrants by what they write) and with a measure weighted against chance. | I58 |
| `wheel_device_solver_scale.py` | How much text does the solver of the wheel need to find the key? Runs the first solver on Italian texts of growing length. | I49 |
| `wheel_pair_solver.py` | A constraint search over theories of the setting of the wheel by the sign A on every pair (sign, word) from f49v, f76r, f66r, the wheel and added letters at lines; it eliminates theories. | I100 |
| `wheel_pair_solver_null.py` | The second null to wheel_pair_solver.py: the items of the read ring are shuffled among places and the theory is scored again, to separate the table of the added letter from the setting of the wheel. |  |
| `wheel_programs.py` | A brutal walk through procedures on the f57v wheel: `Program` (a start on circle 1 to 4, at most two moves, printout, a second path), `Wheel.run(prog, item, turn)` → a piece of text, `distinct()` merges programs with the same table (111,859 in the first list, 631,256 in the second). | I120 |
| `word_solver.py` | A direct attempt at decryption by H-north: a word as a core and a class of the suffix, the key of the core searched for consonants by climbing on even pages, the score on odd ones. |  |

## Machines (27)

| file | what it does | FAKTA |
|---|---|---|
| `bruteforce.py` | Tries by brute force mechanisms (language, unit, number of homophones, choice of a homophone, nulls, transposition) that encipher a real period text and scores the result with the sieve of facts. |  |
| `cipher_family.py` | Tries a family of economical ciphers on three parts of a word (pairs, syllables, triples, consonants, turning of circles, running key) that write the words beginning + core + end from a period text, and compares with the manuscript. |  |
| `cipher_marks.py` | Tries ciphers built on the row of seventeen marks from f57v (table, quadrants, marks of lines, counting, passwords) and asks whether they produce the properties of the manuscript from period texts. |  |
| `composite.py` | Composes all the measurements into one writing procedure (sentences by lines, words without vowels, the prefix rule `qo`, marks of the start of a line, two variants of a consonant) and writes Italian with it; judges on unused features. |  |
| `disc_cipher.py` | Writes the texts from data/period with a cipher disc of cores and endings turned every 300 words and measures whether a trace of the order of letters remains (like core_gain). |  |
| `gen_a.py` | Generates a text without content by a simple procedure (a trigram model of word shapes, a Zipf dictionary, dictionaries of paragraphs) and lets it through the sieve of facts. | C7 |
| `gen_c.py` | Extends gen_a with the memory of a sheet: a word is copied from an earlier place of the sheet with probability COPY and possibly changed, so that clusters and hapaxes arise. |  |
| `gen_d.py` | A generator without content with a setting by sheets (a taste for endings and beginnings of cores) and with newly formed long words; scores it with the sieve of facts. |  |
| `gen_e.py` | Writes a contentless procedure as rules and tables that a scribe could follow (core, ending, linkage to the previous word) and scores it with the sieve of facts. |  |
| `grille_figures.py` | Draws into svg pictures of a turning grille (windows, a square in four positions, copying by lines) and two graphs from grille_test: composite profiles and periodograms. |  |
| `h20.py` | A generator of words by a template (prefix, a core from consonants, an ending by the last sound) built from the measured facts of Voynich and applied to Italian; scores it with the sieve of facts. |  |
| `head_ciphers.py` | Builds ciphers feasible in the head on the slot structure of a word (a core and an ending from small tables by frequency): pairs of letters, syllables and others; produces a ciphertext from a text. |  |
| `j_cipher.py` | Produces ciphers made in the head (pairs of two-glyph codes, padding, a habit of sticking to the glyph written last) from period texts and lets them through the sieve of facts without the glyphs of Voynich. |  |
| `keyword_cipher.py` | Tries to repair the best cipher from the head with three edits (dropping the most frequent words, gluing neighbouring words, another); scores the ciphertext with the sieve of facts. |  |
| `machine_prism.py` | A rod with ten rings as a cipher: can a text be written on it (a syllable as a number, a word as a number, a syllable in three pieces) and does the result resemble the manuscript? Also draws a picture of the machine. |  |
| `machines_appended.py` | Machines S4 to S8 over two layers of the dictionary built on S1 from machines_synthesis: a big sheet, an appendage instead of a prefix, long discs, a chain, a glossary; they close the holes of S1 in words written once and in the dictionary. |  |
| `machines_edges.py` | Machines derived from the edges of a line and the chain of words: rates of a part of a word by sheets, pages, paragraphs and lines, memory between words, the seam, the first and last word of a line; examples AQUA and pictures. |  |
| `machines_grille.py` | A turning grille (a square with windows, turned four times) rearranges words produced by a syllable table or two discs; the variants G1 to G3 are compared with the manuscript. |  |
| `machines_labels.py` | Machines derived from labels, the sheet and the grammar of a word: what the text does with the first glyph of a label, how the favour of pieces divides between a line, a folio, a sheet and a quaternion, which cells of the table are missing. |  |
| `machines_selfsync.py` | A cipher that chooses the row of the table by the last glyph of the word just written: do the regularities of the manuscript (the seam, words written once, the favour of endings) fall out of the procedure by themselves? Machines N0, D1, P1 and others, measured on 36 measures. |  |
| `machines_synthesis.py` | A synthesis of the three machines of mechanismus.md with a common sheet (cores of words x the count of `e` with a back piece) and a copy: the start of a word from the seam, the start of a line from a table, the line break. Other machines share it. |  |
| `machines_words.py` | Machines where one written word is one word of the text: first a test whether it suits the manuscript (word length in pieces, words once, the curve of frequencies, labels), then eight machines; checks and a planted signal. |  |
| `mark_figures.py` | Draws SVG devices M8 to M11 over the row of seventeen marks from f57v (a wheel, a sliding strip, a turned disc, a sheet with a table): at rest, step by step for AQUA and the result. |  |
| `mechanism_figures.py` | Draws into SVG the seven devices M1 to M7 from the document mechanismus.md (a disc, an abbreviation, a table, the seam, a net, a syllable cipher, two discs) with the steps of writing a word and a sample of input and output. |  |
| `synthesis_figures.py` | Draws machines S1 to S3 from machines_synthesis.py as objects in the hand (a table, strips of prefixes and the seam, a grille, cells or a wheel) with the word AQUA written step by step. |  |
| `wheel_device_step2.py` | A device with a wheel, step 2: the start of the written word is determined by a table of the last glyph of the previous word and the first glyph of the rest, copied from the text of language B. | I40 |
| `wheel_device_trial.py` | A quick trial of a device with an outer wheel by page and an inner wheel by the last glyph on a short Latin and Italian text. | I39 |

## Labels (2)

| file | what it does | FAKTA |
|---|---|---|
| `label_crib.py` | Looks by brute force whether the labels of the zodiac and astronomy spell known names (signs, months, planets, stars): collects from pairs label-name the matching parts of a glyph-letter key. | I20 |
| `numerals.py` | Produces a text from numbers written in Roman numerals (three kinds of streams of numbers) and tests how many facts about the manuscript such a text satisfies. |  |

## Library (3)

| file | what it does | FAKTA |
|---|---|---|
| `cut_texts.py` | Gives the scripts about grammar after cutting common texts: the manuscript in four forms, languages glued and cut again, checks and nulls with the same shuffling. |  |
| `facts.py` | Measured facts about Voynich B as checks with tolerances (range from B, pure Italian must fail); score(lines) says which facts a candidate text satisfies. | C1, F6 |
| `table_cipher_bench.py` | Bench for solvers of a table cipher (one word = one letter from a table): lines of the manuscript, a planted plain text with a key, null texts with a preserved seam and plain text from period/. |  |

## Web and maintenance (3)

| file | what it does | FAKTA |
|---|---|---|
| `paper_transcript_pdf.py` | From RemoteFox's paper transcription of folio f66r (papir_prepis.txt in the root) makes a table for printing as a PDF on A4 portrait to landscape. |  |
| `reading_files.py` | Produces files for reading by eye: the whole transcription in raw EVA by pages with the address of every line, cut into parts of roughly PART words. |  |
| `reverse_index.py` | Produces a reverse index of the words of the manuscript as written: for every word and kind of occurrence (paragraph, label, circle, ray, start and end of a line) one number per page. |  |

## Other (25)

| file | what it does | FAKTA |
|---|---|---|
| `agent_samples.py` | Produces blind samples (Voynich B, B with shuffled words, output of gen_d, a Latin herbal) in random alphabets so that a language model reads them and looks for grammar. |  |
| `lamac_native.c` | the native core lamac_native of a dead family; the pattern X.c + X_lib.py + build for box/native |  |
| `lamac_verdict.py` | the entry of a dead family of the pool (verdict), the queue deleted | I148 |
| `metrics_machines.py` | the part of metrics.py that phase 1b cut off (cut, see above): modes tables, machines, verify, languages, compare, summary, markdown and the measures from the sieve of facts and the generators of machines; verbatim | C12, C14, C15 |
| `native_sieve.c` | the native core native_sieve of a dead family; the pattern X.c + X_lib.py + build for box/native |  |
| `native_sieve.py` | a dead family of crackers (brute force, sieve, skeleton, solver, the old cracker) | I177 |
| `native_sieve_lib.py` | a dead family of crackers (brute force, sieve, skeleton, solver, the old cracker) |  |
| `sieve_axes.py` | a dead family of crackers (brute force, sieve, skeleton, solver, the old cracker) |  |
| `sieve_check.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_check3.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_check3_axes.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_check3_marker.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_check3_seam.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_data.py` | a dead family of crackers (brute force, sieve, skeleton, solver, the old cracker) |  |
| `sieve_f_regime_check.py` | a dead family of crackers (brute force, sieve, skeleton, solver, the old cracker) |  |
| `sieve_marker_survivors.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_pilot_survivors.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_pool.py` | the entry of a dead family of the pool (sieve_pool), the queue deleted | I168, I175, I177, I181, I187, I205 |
| `sieve_pool_check.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_pool_check_m3.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_pool_check_m3u.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_pool_check_m4.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_seam_survivors.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `sieve_targets.json` | sieve data (targets, conditions, survivors) for a family that is not run |  |
| `verify_collect.py` | the assignment puts it into the pool, but it verifies only the checkpoints of the sieve (sieve_axes.MEASURE, sieve_pool.space_of); the sieve is not run |  |
