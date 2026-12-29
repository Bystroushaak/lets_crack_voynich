# Figures: `figures`

The package of figures of the project. In phase 1b of the refactoring (30 Oct 2026) it held only the helpers that the figures at the top level of `scripts/` took from archived modules (bodies verbatim); the figures themselves moved here in phase 3 (30 Oct).

| module | what | from |
|---|---|---|
| `f66r_signs` | signs of f66r as the figures draw them: `tokens`, `Token`, `groups_of_signs`, `shown`, `glyphs` | `f66r_wheel_match.py` (archive) |
| `ring_words` | `is_word`: an item of a ring of f57v is read as a word | `f57v_ring_order.py` (archive) |
| `device_tables` | tables of the device with step 2: `start_table`, `rest_of` | `wheel_device_step2.py` (archive) |
| `device_text` | the short text on which the device was tried: `PLAIN`, `MADE_UP`, `LINE`, `ROW`, `units_of` | `wheel_device_trial.py` (archive) |

Example: `from figures.f66r_signs import groups_of_signs`.

## Figures

Run from `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/figures/<script>.py`; what the web builds from them and where is told by `scripts/tools/site/config.py`.

| script | what it does |
|---|---|
| `abeceda_table.py` | Makes a table of the signs of the EVA alphabet: frequency of the sign in the book, its place on the f57v wheel, occurrence in the column of signs of f66r and samples of the sign cut from the scans (for the page remotefox_abeceda.md). |
| `alberti_formula_figure.py` | Draws Alberti's cipher disc after De componendis cifris in one setting, with the printed alphabets and an enciphered example (into the chapter on the wheel as a cipher aid). |
| `alphabet_figure.py` | Composes a picture of all signs of the transcription cut from the scans, including rare letters, runs of commas and numbered signs of the wheel, and prints a table of frequencies for MANUSCRIPT.md. |
| `alphabet_sheet.py` | Makes the alphabet of the manuscript for printing on one A4: for each sign a letter, a black drawing and samples cut from the scans by the boxes of lines. |
| `article_figures.py` | Illustrations for the pages of `remotefox/` that had none: items and straight lines drawn into the scan of the wheel, items straightened from the scan, single lines cut from the leaves with their reading, a word cut into stem and edit, two charts of numbers quoted from FAKTA. Output `images/clanky/`. |
| `astra_two_discs_anim.py` | Animates the first stroke of [I555](../../data/results/2026-12-16_return/README.md) using the saved trace and the f57v spoke inventory. The two discs write `karodyshes` for `i` and leave the outer disc at 46. |
| `bare_c_figure.py` | Cuts from the scans ten random occurrences of a bare `c` in paragraph text with the neighbouring words and composes them into one picture for the eye. |
| `eva_errors_figure.py` | Cuts from the scans words where ZL writes a rare sign (`j`, a bare `c`, a lone `h`, a final `g`) next to their twins with the common sign, every word with `b` or `u` on its own, and the words RemoteFox reads differently from ZL; under each cut ZL in blue and REVA in red where it differs (`data/remotefox_word_readings.tsv` before the rules); words without a usable line box are cut by hand (`MANUAL`); counts the occurrences and ZL's own hesitations (for remotefox_eva_errors.md). |
| `eva_errors_alphabet_figure.py` | The two alphabet tables of remotefox_eva_errors.md: the signs of EVA as ZL writes them, the rare ones in red with an arrow to their sign in REVA, and the signs of REVA, each with a traced drawing, samples from the scans and its count in ZL. |
| `f49v_figure.py` | Draws the scan of folio f49v with the transcription of the column of marks before the lines (in red) and the words of the lines (in blue) for the page of the analysis of the wheel. |
| `f57v_beaks_figure.py` | Cuts from the scan every `v` of the f57v wheel (rings 1 to 4) unrolled and enlarged, so that one can judge where the beak points; nothing is measured. |
| `f57v_contained_words.py` | Draws on the scan of the wheel with the transcription the places where a word standing by itself lies inside a longer word of the wheel; the word ar has its own picture (dar until 2 Nov 2026, when it is read d as). |
| `f57v_frames_figure.py` | Draws two pictures for the hypothesis that rings 1 and 3 show frames around one core: a section of ring 3 unrolled from the scan with the bench written as e and brackets above the symmetric words of ring 1. |
| `f57v_discs_exploded_figure.py` | The picture at the top of README.md: the f57v wheel with our Latin reading over the scan, and its four rings drawn as separate discs on one pivot, exploded, each with its items at their measured angles (schematic, one possible layout). |
| `f57v_odd_signs_figure.py` | Cuts from the scans the signs of the f57v wheel that the transcription reads r, s or a and RemoteFox does not: a section of ring 4 unrolled and enlarged and the signs of the second column of f66r read s, r or sh. |
| `f57v_quarters.py` | Draws the quadrants of the f57v wheel: the scan with the boundaries of quadrants, the start of the rings with the scribe's lines, every quadrant straightened into lines, rays across the row of seventeen and lines from the inscriptions of the centre outward to the edge, with tables of what they cross. |
| `f57v_readings_figure.py` | Cuts from the scan every place where the project reads the wheel differently from the transcription (a block per table row: the band of the ring around the item with the reading under it), including e against c. |
| `f57v_row_two_r_figure.py` | The fourth and the twelfth place of the row, which the transcription reads both as `r`, cut from the scan side by side, with the lone signs `s` and `r` of rings 3 and 4 for comparison. |
| `f57v_sign_192_figure.py` | The sign of the twelfth place of the row next to the places where the transcription writes sign 192: the starts of lines of f49v, line 19 of f1r and its fifth word, cut from the scans. |
| `f57v_strips.py` | The f57v wheel as strips for agents: the scan unrolled by angle, five strips one above another (`dairal`, rings 1 to 4), what stands on one ray stands in one column; ticks at the measured starts of the items of the row numbered 1 to 17 in a quadrant, quadrant starts in red (the null 308.55° is the line of the start of the discs on the parchment, not the beak; according to RemoteFox probably later, the beaks are the bare `v` next to it: r1 309.2°, r4 307.1°, r3 294.0°), under each strip the reading of the items from `box.sources.wheel`; grey, ~120 kB per quadrant. Outputs `images/teorie/f57v_strips_q1.jpg` to `q4.jpg`, `f57v_strips_all.jpg` |
| `f57v_turntable.py` | The f57v wheel cut into the centre and four rings for manual turning in a browser; writes the page, the SVG layers and the images of the rings, offers `ring_items()` to other scripts. |
| `f57v_v_arrows_figure.py` | The sign `v` of the wheel read as an arrow out of the wheel and as a variable: pictures of lone `v`, of pairs with another sign, of the `dairal` insertion and of the fourth ring with a list of what the line from the centre crosses. |
| `f57v_virtual_wheel.py` | A virtual f57v wheel for manual turning in code: four rings and the inscriptions of the centre, steps `show`, `find`, `ray`, `turn`, `step`, `align`, `same`, `word`, `clicks`, `settings` from the command line. |
| `f66r_blocks_figure.py` | Which signs of the second column of f66r belong to which word of the first: the reading of the project and the reading of RemoteFox drawn next to the scan, with the words marked where the rule of the project and the position diverge. |
| `f66r_column_words_turned_figure.py` | Fifteen words of the left column of f66r cut from the scan, each four times: as it stands, mirrored, flipped and turned by half a turn. |
| `f66r_compound_signs_figure.py` | Two pictures for hypotheses about compound signs: the crossbar in the bench (`cth`, `ckh`) as a compound and `ain`, `air`, `aiin` as one sign, cut from the scan together with the corresponding places of the wheel. |
| `f66r_corner_drawing_figure.py` | The drawing in the lower left corner of f66r (a lying figure, two circles, a cylinder) enlarged with labels and the ink dimensions of each of the three things on the scan. |
| `f66r_corner_words_figure.py` | The words in Latin script by the drawing in the lower left corner of f66r cut from the scan: the corner of the folio and under it three words enlarged with raised contrast. |
| `f66r_figure.py` | Folio f66r with the transcription written over the scan: reading of words, columns of words and signs; provides `read_rows()`, `paired_off` and the positions of words along the lines for scripts about f66r. |
| `f66r_paper_diff_figure.py` | The places of f66r where RemoteFox's paper transcription differs from the ZL transcription, cut from the scan and enlarged, with both readings under each crop. |
| `f66r_wheel_lines.py` | Draws the f57v wheel with the reading on the left and folio f66r on the right and connects with lines the words of the f66r column to the nearest places of the wheel by the hand-drawn table LINKS. |
| `f66r_wheel_parts.py` | Cuts the words of the f66r column into parts by the rules of the project and draws with lines where on the f57v wheel each part stands; nothing is chosen by hand. |
| `f76r_figure.py` | Folio f76r with the transcription written over the scan: above every word the reading in RemoteFox's notation (normalized transcription), on the left in red nine signs of the margin; a picture for the page about the wheel. |
| `grammar_tables.py` | Prints as text the tables of the grammar of words of two scribes (beginnings, cores, endings and what may follow across the seam); for hands 1 and 5, i.e. the f57v wheel and folio f66r. |
| `label_crops.py` | For every label word used at least MINIMUM_USES times composes a picture with a tile for each use (the label in a red box, the drawing, a thumbnail of the scan) for judging by eye. |
| `label_images.py` | Draws for pages with labels a map of the page with numbered labels in circles and the detail of each label by data/labels/<page>.json. |
| `label_pages.py` | Makes a page for every folio with labels: the scan with numbered labels, for each word lines of text with the same word, an overview and a dictionary of labels, reading by pages with the labels marked. The functions `read` are also read by other scripts. |
| `lamac_design_figures.py` | Diagrams for `docs/distributed/system.md`: the flow from the text through units, the state of each unit and the key of the state to letters and score, and the two places where the key is compared (random states, check). |
| `lamac_system_figures.py` | Draws pictures for the pages about the cracker: the architecture of the cracker and the life of one job, three families of the cracker, the sieve (36 measures against the null), the check of the wheel cracker before and after the repair and one run of a theory by pieces with a verdict. |
| `ring_strips.py` | Unrolls the four rings of the f57v wheel into straight strips with a common axis of the angle and signs them with the words from f57v_prstence.tsv at their angles. |
| `scribe_transitions.py` | Draws tables and pictures of transitions between words for hands 1, 2, 3 and 5 and the same tables with axes in the order of the rings of the f57v wheel; a sheet for viewing, not a test. |
| `seam_table_figure.py` | Draws the seam as a table: what the last sign of a word says about the start, the first sign and the end of the next word (neighbouring words in a line, both longer than one sign). |
| `state_tagged_words_figure.py` | Draws for state_tagged_words.py two strips of points in bits per word: what the neighbouring word says as written, and after marking by the state. |
| `system_diagram.py` | Draws an SVG diagram of the measuring system: sources of text, forms of the corpus, the set of measures and the comparison of two sources; every box links to its page. |
| `theory_page_figures.py` | Draws pictures and tables of the f57v wheel for the pages of theory and analysis of the wheel: the wheel on the scan, the transcription on white, the transcription over the scan, strips of rings, the same words in the rings, the scan of f66r. |
| `wheel_as_manual_figures.py` | Eight pictures for trial 27: what of the seven measured rules of the text stands on the wheel (words without a mark, the row of seventeen, boundaries of copies of the row, o l d r, counts of e, gallows). |

The descriptions come from the pages of [scripts/INDEX.md](../INDEX.md) (agents wrote them from docstrings, nobody verified them line by line); what a script does exactly is told by its docstring.
