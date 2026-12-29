# A literature survey for our findings (1 Oct 2026)

Marking: **[V]** = I downloaded the primary source (curl, raw HTML/PDF → text) and read the relevant passage; **[V-sek]** = read only as a citation in another [V] source; **[S]** = a secondary source, a search-engine excerpt or a forum post that only refers elsewhere; **[?]** = from memory, unverified.
The forum voynich.ninja hides links and attachments (graphs, PDFs) from the logged-out; numbers from posts are [V], but I did not see the attachments.
Unavailable: nsa.gov (Tiltman 1967, D'Imperio 1978 → 403), Medium (Edwards → 403), Davis 2020 in Manuscript Studies (paywall, not tried). I did not use WebFetch for numbers, everything cited is from raw text.

The numbers of FACTS.md concerned: H3–H10, G5–G7, E11, I2, I9, section M.

---

## 1. The sheet (bifolio) as a unit of text

### What is published

**Layfield & Davis 2026b**, "Singulion Structure and the Voynich Manuscript", Digital Medievalist 19 (online 10 Jul 2026), doi:10.4000/16k0a, https://journals.openedition.org/digitalmedievalist/2331 **[V, the whole text]**. The closest prior art, practically our H5.
- Method: LSA (TF-IDF, SVD, k = 75, "documents" of 40 words), ZL 2a, cosine between whole pages; three relations: *confoliate* (recto/verso of a folio), *facing* (opposite pages in today's binding), *conjoint* (the inner sides of the same sheet). Controls: the Aberdeen Bestiary, Speculum Humanae Salvationis.
- Table 8 (average per quire, confoliate / facing / conjoint):

  | quire | confoliate | facing | conjoint |
  |---|---|---|---|
  | 1 (herbal) | 0.266 | 0.246 | 0.399 |
  | 2 | 0.273 | 0.301 | 0.206 |
  | 3 | 0.276 | 0.268 | 0.394 |
  | 4 | 0.320 | 0.201 | 0.296 |
  | 5 | 0.403 | 0.339 | 0.430 |
  | 6 | 0.355 | 0.166 | 0.448 |
  | 7 | 0.326 | 0.138 | 0.336 |
  | 13 (baths) | 0.530 | 0.460 | 0.603 |
  | 20 (stars) | 0.568 | 0.438 | 0.600 |

- Table 10 (overall): Voynich confoliate 0.383 / facing 0.298 / conjoint 0.433; Aberdeen 0.428 / 0.398 / 0.207; Speculum 0.398 / 0.398 / 0.277. Table 11 (p): Voynich conf/facing 0.005, conf/conj 0.168, facing/conj 0.000.
- Verbatim: "For the Voynich, however, it is the facing score that tends to be the lowest of the three while the confoliate and conjoint scores are higher."
- The authors' conclusion: the manuscript was intended as a pile of unsewn "singulions"; an attempt to reconstruct the order by exhausting permutations (maximizing the facing score): baths 77|82, 78|81, 75|84, 76|83, 79|80 (0.461 → 0.517), stars 105|114, 104|115, 106|113, 107|112, 108|111, 103|116 (0.438 → 0.526). **The herbal was excluded from reordering** ("each page is a distinct botanical topic").
- A contradiction within their own presentation: Davis on the forum (13 Dec 2025, thread 5131) writes "We did NOT find that correlation across conjoint bifolia in the herbal section" [V, forum], but Table 8 shows it in quires 1, 3, 5, 6, 7 (the opposite only quire 2, undecided quire 4).

**Layfield & Davis 2026a**, "The Application of Latent Semantic Analysis to the Voynich Manuscript", Digital Humanities Quarterly 20(1), https://dhq.digitalhumanities.org/vol/20/1/000857/000857.html **[V, the passages on A/B and coherence]**. The average score at A→B transitions 0.206, B→B 0.332; 77 % of the lowest 5 % of scores are herbal→herbal transitions at a page break.

**Timm 2026**, "The Singulion and the Sequence: A Methodological Review of Layfield and Davis 2026" **[S: I read only the abstract and the author's replies in the thread https://www.voynich.ninja/thread-5911.html; the PDF is behind a login]**. The abstract: "The empirical core of the first hypothesis, an elevated textual similarity within physical bifolia, is real and independently confirmed. The reading-order interpretation built upon it, however, is underdetermined by the data" and "page-to-page similarity reflects proximity of production rather than continuity of meaning", which is exactly the interpretation of our H6/H10. In the thread [V]: "Pages on the same bifolium share vocabulary characteristics that they do not share with pages on other bifolia — even adjacent ones in the same quire"; an example EVA `m` in quires 1–3 (sheets 3|6 and 17|24 a lot, 2|7 and 20|21 not at all). The abbreviation **BAAFU** ("Bifolio As A Functional Unit") according to Timm from December 2022 [S].

**Teddington 1998** (minutes of the meeting, 21 Jun 1998), https://www.voynich.nu/extra/teddington.html **[V]**: "The order in which the pages are bound may not be the order in which they were written, causing statistically dissimilar material to be brought together. Individual bifolios are relatively homogeneous. (see René's bigram data plots)" and "Analysis should be done on 'bifolio' order (i.e. take four pages at a time)."

**Stolfi 1999**, Notes 052 "Reordering the biological pages by shared key words" and 053 "Reordering the pages by word and element frequencies", https://www.ic.unicamp.br/~stolfi/voynich/Notes/053/Note-053.txt **[V 053 whole, 052 only grep]**. The first published attempt at reconstructing the order from text statistics: a vector of word frequencies per folio/sheet, the square of the Euclidean distance, exhausting the physically possible bindings for 5 sheets of the baths. A sentence on the matrix of the 10 most frequent words: "According to this matrix, the two halves of each bifolio are more similar to each other than to other folios. The only exception is bifolio A." He refers to the same by Zandbergen and Landini on digraphs (Teddington).

**Zandbergen** (voynich.nu) **[V]**:
- https://www.voynich.nu/origin.html : "There is every reason to believe that the Voynich MS was basically produced bifolio per bifolio (or foldout folio), as the properties discovered by Currier (different hands and different text statistics throughout the MS) are generally consistent for each bifolio."
- https://www.voynich.nu/extra/sp_origin.html : "The interesting task of identifying the original page order has not been completed, and has mainly been driven by Nick Pelling."
- https://www.voynich.nu/extra/rz_lang.html (2024): "The herbal pages classified by Currier as A language, that appear near the pharmaceutical pages towards the end of the MS, have been grouped together with the pharmceutical pages, because it was already known from earlier experiments that their text properties are more similar to those of the pharmaceutical pages." — **that is our H6**. The numbers: the bigram `eo` in 4.89 % of words of the early herbal A, in 24.66 % of words of the group "pharma text + late herbal-A". Further: "the old observation after Currier's work, that all four (or more) pages in a bifolio tend to be classified the same, still largely holds, but there are plenty of exceptions."
- https://www.voynich.nu/extra/curabcd.html (2019): the code `hp` = 10 pages of herbal A among the pharma; the dialect "Ap mostly used in the Pharma section, but also in some of the higher-numbered Herbal-A pages".
- https://www.voynich.nu/extra/lang.html (1997–98): in the stars (Q20) three sheets (ff. 103, 107, 108, 111, 112, 116) in the dialect "Bio-B", the other three differently.

**Currier 1976** (transcription https://www.voynich.nu/extra/curr_main.html) **[V]**: language and hand go together by folios; the notion "one man took one off and did his thing, in his own language". The word "bifolio" does not occur in the transcription; L&D attribute the observation "each of the scribes consistently wrote both sides of any particular page" to D'Imperio 1978, p. 45 [V-sek].

**Davis 2022**, "Voynich Paleography", CEUR-WS 3313 keynote2, https://ceur-ws.org/Vol-3313/keynote2.pdf **[V]**: "the scribal work in the botanical section varies by bifolia – not by page, text, or quire. This is utterly atypical and provides additional evidence that the current sequence of bifolia is not original." On Q15: the outer foldout "a series of botanical pages that would seem to have been intended for the first section", so by the images it would belong to the herbal; by the text (Zandbergen, we) it goes with the pharma. **Davis 2020** (Manuscript Studies 5(1):164–180) [S]: 5 scribes, with the exception of 57|66 and 85|86 each sheet is written by one scribe [V-sek via L&D].

**Timm 2014**, arXiv:1407.6639, p. 17 **[V]**: "For the glyph groups which occur seven or eight times, this happens more often on subsequent sheets (37 times) than on the front- and back of a page (5 times)." Note: the example `qodal` on f51v, f52r, f53v, f54v shows that the "sheets" here are consecutive *folios*, not sheets; Timm cites this in 2026 as evidence for the sheet, which does not follow from the text of 2014.

**Sterneck, Polish & Bowern 2021**, arXiv:2107.02858 **[V, whole]**: LDA/LSA/NMF by pages (Takahashi), MCA against scribe, language, section. The conclusion: "computationally derived clusters match closely to a conjunction of scribe and subject matter"; "scribe, NMF topic, and Currier language are not the same". **They test neither the sheet nor the quire** (the quire number is just a column in a table). The only echo of H6: after excluding 7 short herbal pages (among others f65r, f65v, f90r2) the herbal and the recipes separate → "those seven folios provide some link … between recipes and botanicals".

**Forum, independent confirmations** [V, posts without attachments]: nablator (14 Dec 2025, thread 5131): the Jaccard of the vocabulary of pages of Q20: 4 of 10 versos are not closer to their conjoint recto than to the following one; dashstofsk (26 Feb 2026): Q13 and Q20 "written sheet-by-sheet", features: frequent words, prefixes, suffixes, pairs of signs, words with gallows, once-only words; Stolfi (18 Sep 2026): "I am satisfied that the Scribe penned the book bifolio by bifolio." Bunn, https://julianbunn.org/Voynich/Folios_Similarities.htm [V]: the Jaccard of the vocabulary of all pages, the most similar to f1v is f24r (without analysis by sheets).

**Pelling**: 2013, https://ciphermysteries.com/2013/05/30/evidence-of-bifolio-reordering-in-the-voynich-manuscript [V]: codicological evidence of reordering (drawings across the spine, quire numbers, tears of the parchment), not textual; *Curse of the Voynich* 2006 [V-sek]. On L&D: "rests on a wobbly foundation of text similarity metrics" (https://ciphermysteries.com/2025/10/11/lisa-fagin-davis-the-materiality-of-the-voynich-manuscript) [V].

I found nothing by Emma May Smith, Marco Ponzi, Koen Gheuens or Feaster directly on similarity by sheets; Wladimir D (the sewing of quires, a "foreign bifolio" in Q2) only [S, forum].

### Verdict
**Known.** Text similarity within a sheet is published (Teddington 1998, Stolfi 1999, Zandbergen, Layfield & Davis 2026, Timm 2026) and so is "late herbal A goes with the pharma" (Zandbergen 2019/2024). Reconstruction of the order from the text: Stolfi 1999 (baths), L&D 2026 (baths, stars). **Partly new in our work:** (a) herbal A separately with three relations measured on endings/prefixes and the rare vocabulary instead of LSA and with p-values; L&D set the herbal aside and Davis claims that the effect is not there; (b) H10 (no drift in reading order) as a direct measurement; (c) H9 (which spelling choices go with the sheet).

---

## 2. The continuum between A and B

### What is published
- **Currier 1976** [V]: he already has intermediate steps: astro "mostly A but without some of the more pronounced A features", recipes "modified B (i.e., contains certain A characteristics)". Distinguishing features (a)–(f); the glyphs dropped out of the HTML transcription, according to Zandbergen [V] and Davis 2022 [V] they are: the final `-dy` (B), `chol`/`chor` (A), the initial `cth` (A), "unattached finals" (B); the other two items [?].
- **Teddington 1998** [V]: "if pages are reordered a bit, the change in characteristics from A to B are a continuous trend"; Roe's objection: two ellipsoids projected so that the ends overlap; Zandbergen: "the N-space clouds are not separated in any dimension".
- **Zandbergen 2019**, curabcd.html [V]: vectors of 355 bigrams per page, successive orthogonalization. "…his criteria for distinguishing the languages did not allow him to see that the overall statistics demonstrate that there is a continuum, and the other (not herbal) pages actually 'bridge the gap'." The first axis points from the baths to the herbal A (rms 0.051). "The 'bridging' between the two languages is located exclusively on the foldout pages."
- **Zandbergen 2024**, rz_lang.html [V]: language C (astro/cosmo/zodiac) as an intermediate step. The share of words with `ed`: early herbal A 0.10 %, pharma 0.56 %, zodiac 6.49 %, cosmo 8.22 %, herbal B 16.46 %, Q20 17.69 / 20.61 %, baths 27.94 %. The series "chol, cheol, cheody, chedy". Words in `q-`: herbal A 9.15 %, baths 24.35 %, zodiac 1.41 %. `qol` mainly in the baths (1.6 % of words). A reference to **Guy 1997** (Cryptologia): one sign in A systematically where another in B [V-sek; the glyphs dropped out of the HTML, `o` ↔ `e` is my guess from the following series chol → chedy, verify]; that would be our H1 (`chol` ↔ `chedy`).
- **Timm 2014** [V]: `chody`/`shody` in A against `chedy` in B, in general `od` ↔ `ed`; "the pages using Currier B were written after the pages in Currier A". **Timm & Schinner 2020**: cosine between all pairs of pages, "no sudden transition … gradual evolution" [V-sek via L&D 2026a].
- **Parisel 2026b**, arXiv:2604.25979v2 [V, whole]: against a pure continuum. A Beta-Binomial mixture on 11 ratios of pairs of signs chooses k = 2 (BIC), 89.2 % accuracy; but A/B explains only 29.3 % of the variance between folios. The decomposition: (1) a **discrete** switch `cho`/`che` per folio (195 of 197 folios unambiguously, p₁ = 0.682, p₀ = 0.160, bimodality 0.661, holds even within the herbal), (2) word templates (`chXdy`, `shXdy` switchable; `chXl`, `chXey`, `chXol` fixed), (3) a **continuous** gradient `d/l`, independent of the switch (r = −0.016). Cramér's V: d/l 0.375, or/ar 0.337, s/r 0.228, e/ee 0.203, ol/al 0.147, y/dy 0.056. He does not test `qo-`.
- **Layfield & Davis 2026a** [V]: the transition A→B "very abrupt".
- **Bowern & Lindemann 2021** [V]: in B `qo-` is about 2× and `-dy` about 3× more frequent; after deleting both the h2 of A and B is almost the same (2.23 / 2.24).
- **Lindemann 2022**, CEUR-WS 3313 paper9 [V, the conclusion]: A is morphologically more complex than B (MATTR/MCW).
- **Zattera 2022** [V]: A and B are "only major divisions" among at least five "languages".
- Donald Fisk, PCA "caterpillar-shaped cloud" [S, a mention in thread 5751].

### Verdict
**Known.** Both smoothness and intermediate steps are in Zandbergen since 1998, all our features are named (`-edy`/`ed`, `qo-`, `-ol/-or` against `-al/-ar`, `chol` ↔ `chedy`; `lk` I did not find in the sources read [?]). **Beware of a conflict:** our H7 ("the main thing is a smooth transition") stands against Parisel's [discrete switch](../archiv/EXPERIMENTY_do_2026-10-29.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che) `cho/che` and the steep jump at L&D; new in our work is at most the quantification "the 1st axis 52 %, 35× above noise" and H2 (A–B smaller than the fluctuation within A).

---

## 3. "Words built as syllables / as numbers"

### (a) Stolfi
- **"The Generalized Chinese Theory"**, 23 Nov 1997, https://www.ic.unicamp.br/~stolfi/voynich/00-EXPORT/97-11-23-tonal/ [V]: the prefix = a tone (about 4), the midfix = an initial consonant (24), the suffix = a final (30); he himself states the problems (multi-sign midfixes, a long tail of rare suffixes, "unifixes" without a consonant).
- **Prefix-midfix-suffix** (1997), https://www.voynich.nu/hist/stolfi/prefix-midfix-suffix.html [V]; **OKOKOKO**; **"A grammar for Voynichese words"** (2000), https://www.voynich.nu/hist/stolfi/grammar.html [V]: crust–mantle–core; "normal words account for over 88% of all label tokens, and over 96.5% of all the tokens".
- **"On the VMS Word Length Distribution"**, 23 Dec 2000, https://www.voynich.nu/hist/stolfi/word-length-distr.html [V]: the lengths of word types = a binomial distribution for 9 coin tosses shifted by 1, the center 5.5. "…all these hints point towards Voynichese words being 'numbers' rather than linguistic entities. Therefore, the encoding is probably a codebook-based cipher." His own objection: "such a system would have been extremely slow to write and read". Ibid.: the presence of gallows and the presence of a "bench" in a word are both about 50 % and independent of each other.
- **"Chinese Theory Redux"**, 18 Jan 2002, https://www.ic.unicamp.br/~stolfi/voynich/00-EXPORT/02-01-18-chinese-redux/ [V]: after measurements on Vietnamese (VIQR), pinyin and Tibetan (35,027 tokens; types 6,525 Voynich, 1,706 Vietnamese): "the East Asian monosyllabic languages *do* have symmetric, binomial-like word length distributions, just like Roman numerals"; the explanation slots: "almost all scripts follow the model of Roman numerals, where one value for each slot is assigned as 'default' and not written". The only quantitative comparison is word length.
- **Note 002** "Transforming Chinese into Voynichese" [V]: the pairing of the frequencies of the components of pinyin and Voynich did not work out: "That's no good", "Suggestive, but not really a match", "We can't get a god match". **Note 111** [V]: slot lengths of the Vietnamese syllable.

### (b) Words as numbers / a codebook
- **Tiltman 1967** [V-sek, a quotation at Zandbergen, https://www.voynich.nu/a3_para.html]: Peter Long proposed that groups with `a…` are Roman numerals (`iij`, `xxv`); Tiltman: "it produces many impossible ones".
- **Currier 1976** [V]: repeated groups "would have to be numbers"; the edge coupling could be explained if the "words" were "syllables, letters, even digits"; D'Imperio ibid.: a code or a synthetic language where groups from one part of the code combine with groups from another.
- **Friedman** (a synthetic language), **Brumbaugh** (letters → digits 0–9 → signs) [V-sek, https://www.voynich.nu/solvers.html]: Brumbaugh's output "very far from convincing".
- Forum: Anton, "Any chance for nomenclator?" (25 Feb 2023, thread 3956) [V]: ~8,100 types → a nomenclator of 16,200 items ≈ 49 pages; "Voynichese is a numeric cipher?" (4 Jun 2026, thread 5798, 23 pages) [V only the intro].
- **Against:** Reddy & Knight 2011 [V]: the reading "syllables or digits" is "unlikely given the rarity of repeated sequences"; Stolfi himself (slowness); Zandbergen 2026 on labels (see 6): a generator/code would need special rules for labels.

### (c) Slots
- **Zattera 2022**, CEUR-WS 3313 paper10, https://ceur-ws.org/Vol-3313/paper10.pdf [V]: 12 slots; "regular" 27,114 tokens (86.6 %) = 2,617 types (51.3 %); "separable" 3,249 tokens (10.4 %); "unstructured" 954 (3.0 %); his formal grammar 62 % of tokens. The conclusion: "Since no natural language exhibits such a slot structure, any simple substitution cypher … should at this point be clearly ruled out." Not tested on syllabic transcriptions; Stolfi 2002 claims the opposite.
- Older slots: ThomasCoon (voynich.ninja, 30 Oct 2016), Zandbergen 2021 (Rugg's grille as a slot alphabet) [V-sek, a3_para.html].

### The syllable hypothesis: what speaks against
- **Rozanova & Temerev 2026**, arXiv:2608.17096, §3.10 "A token is not a syllable" + Table 12 [V]: pinyin of Bencao Beiyao and of the Three Kingdoms at 10,729 tokens has 335–749 types and 10–20 % hapaxes; Currier A 3,343 types and 72.2 % hapaxes; the order of neighboring tokens 5.2–6.4 % of entropy against −0.5 / +0.4 %. "A syllabary is a closed inventory whose syllables carry sequential structure; Voynich tokens are neither closed nor sequentially constrained."
- **Reddy & Knight 2011** [V]: binomial lengths are also had by Arabic (Buckwalter) and English without vowels → an abjad; the predictability of letters "similarly to Pinyin". Zandbergen (a4_word.html) [V]: texts without vowels have a much higher entropy than Voynich.

### Verdict
**Known.** "A word = a syllable with slots" is Stolfi 1997–2002, "like Roman numerals / a codebook" Tiltman 1967 and Stolfi 2000, slots Zattera 2022. Our G5 and [section M](../FACTS.md#m-fact-sieve-scripts-archive-facts-py-tests-archive-test-facts-py) ("only classical Chinese in pinyin gets into the range") is a quantitative **replication of Stolfi 2002 by a different measure** and must be stated together with the counterargument of R&T (a closed inventory, the order); that, by the way, our section M confirms ("Chinese … no seam and a strong linkage"). **New in our work:** the breadth of the comparison (503 texts, 84 groups) and the measures of endings; the thesis itself not.

---

## 4. Few endings × every stem takes almost all of them

### What is published
- **Tiltman 1967** [V-sek, Zandbergen a3_para.html]: a table "roots" × "suffixes"; "Every combination of a 'root' and a 'suffix' gives a valid word" (272 words); "each of these combinations … has its own characteristic frequency which it maintains throughout the MS and independent of context". That is qualitatively our G5.
- **Stolfi 1997** (PMS) [V]: baths, 4,666 words with a hard core: suffixes `-dy` 1,728, `-y` 1,239, `-aiin` 422, `-al` 254, `-ol` 245, `-ar` 157, `-ain` 86, `-or` 66 (the first eight = 90 %); prefixes: empty 1,859, `qo-` 1,296, `o-` 607, `ol-` 255, `l-` 209. The number of endings per stem he does not state.
- **Reddy & Knight 2011**, §4.3 [V]: Linguistica (MDL), "signatures" = sets of affixes shared by the same stems; without numbers on the count of endings.
- **Bowern & Lindemann 2021**, §3.2 [V]: three fields; the suffixes `-y -dy -l -r -m -iin -in`; the fields are the source of the low h2.
- **Lindemann 2022** [V]: MATTR/MCW → "middle range of morphological complexity", between Romance/Germanic and Semitic/Slavic; it excludes Turkic, Philippine, probably Uralic and Celtic.
- Bunn, "Prefix Stem and Suffix Analysis", https://julianbunn.org/Voynich/Voynich_PSS_Analysis.htm [V]: the top 10 suffixes of the herbal and the recipes (in both `y` leads ~0.11), a comparison with Latin (Augustine).
- Emma May Smith, "[ey] and [dy] Feature Patterns" (thread 4340) [S, not read]; mjtemkin (thread 5878, class = a two-sign suffix): see `word_order_literature.md`.

### Verdict
**Partly known.** That there are few endings and they combine freely with stems is Tiltman 1967 and Stolfi 1997. **New in our work:** both measures as numbers (the number of endings for 90 % of tokens; endings per stem) and their calibration on 503 texts and 85 groups (G5, G6). I found no published typological calibration of endings except Lindemann's MATTR/MCW, which measures something different.

---

## 5. Predictability of spaces from surrounding glyphs

### What is published
- **Rozanova & Temerev 2026**, §3.11 [V]: "The raw flanking pair alone also predicts space presence out of quire: held-out AUC is 0.980 and the reduction from marginal cross-entropy is 71.9% over 162,330 positions, positive in every quire fold." (one glyph from each side, training on 15 quires, test on the sixteenth). BPE on lines without spaces (64 merges): the units cross only 2.5 % of certain spaces, 20.3 % of uncertain ones, 60.0 % of all positions; Latin 15.5 %. Internality: an uncertain space 0.494, a certain one 0.029.
- **quimqu**, "Confirmation that spaces are really spaces" (14 Nov 2025, https://www.voynich.ninja/thread-5049.html) [V]: BPE without spaces, 265 segments, "correctly recovers around 90 percent of word beginnings and endings", both boundaries correct for ~8 of 10 words; Latin 82 % / 67 %.
- **Zandbergen**, a4_word.html §4.3 [V]: before and after spaces there are only a few certain signs, "as if this were similar to the rules in the Arabic script that certain characters cannot be connected to the next character. Such spaces would not be real word spaces."
- **Marco Ponzi**, "labels as words" (11 Sep 2016, thread 738) [V]: a test of spaces through labels (numbers in 6).
- Koen Gheuens, "Spaces and Entropy" (3 May 2022, thread 3791) [V]: without spaces h2 rises ~10 % (the median of the comparison texts 9 %).
- Currier 1976; Smith & Ponzi 2019 (see `anchors.md`).

### Verdict
**Known.** Our E11 (94–96 % from two signs on each side; the surroundings remove 68–80 % of the uncertainty) corresponds to R&T (71.9 % from one pair). **New in our work:** the comparison with 503 texts (median 58 %; pinyin 88–89 %, Castilian tables 83 %) and the 2+2 window.

---

## 6. Labels against running text

### What is published
- **Zandbergen 2026**, "Some special properties of labels in the Voynich MS", https://www.voynich.nu/extra/labels.html (last changed 11 Sep 2026) [V, whole]. RF 1b, uncertain spaces ignored. In total 1,029 [labels](../popisky/PREHLED.md). Zodiac: 299 labels, the most frequent 5× (`otaly`, `okal`), 238 hapaxes = 80 %; pharma: 234 labels, the most frequent 3×, 89 %; a comparison at 299 words: the circles of the zodiac 65 %, astro/cosmo 62 %, stars 59 %, herbal A 57 %, herbal B 56 %, pharma 54 %, baths 42 %. "For the zodiac labels, these two [`ok`, `ot`] cover 52% of all word tokens and for the pharma labels 32%." "The most frequent words in the MS text (such as 'daiin', 'chedy', 'chol') do not appear as labels words." Zodiac and pharma share only 13 types. The first words of the paragraphs of the stars (292) have a distribution closest to labels; the first words of the paragraphs of the herbal 78 %. He does not state how many labels occur in the text ("many if not most label words do appear in the running text").
- **Marco Ponzi 2016**, https://www.voynich.ninja/thread-738.html [V]: Takahashi, 504 distinct one-word labels of length ≥ 4: 235 (47 %) are in the text as a word; 21 (4 %) as a sequence of words; 37 (7 %) as part of a longer word; 39 (8 %) only after deleting all spaces; **172 (34 %) nowhere**.
- The thread **2013** "Matching 'pharma' / 'small plants' labels in context" (2020) [V only the comment of RenegadeHealer; Ponzi's PDF is an attachment]: "the pharma labels do not recur in the paragraphs next to them … Even with a lot of reasonable equivalencies, matches between labels and paragraphs are still rare."
- **Stolfi** Note 042 "Label occurrences in the text", 060 "Complete and strict label concordance" [V 042]: a concordance of the labels of f101v2 against the whole text (`otol` 76 occurrences, `yty` 23, `orar` 22, …).
- **Zandbergen 2024**, rz_lang.html [V]: words in `q-` in the pharma labels 0.47 %, zodiac 0.29 %, others 1.70 % (text 14 %); "unattached finals hardly appear at all in labels (9 out of over 2000)". **Bowern & Lindemann 2021** [V]: labels do not have `qo-`.
- The thread 6044 (Karlov, 27 Aug 2026) [V intro]: a proposed test "corresponding plants herbal ↔ pharma share rare sub-word structures"; it concerns our I4.

### Verdict
**Known.** I1–I3 are in Zandbergen 2026 (our 53 % `ok-/ot-` in the zodiac = his 52 %), I5 is qualitatively in the thread 2013. **Beware of I2:** our "47 % do not occur in the text" against Ponzi's "47 % occur as a word, 34 % nowhere": a different set and a different transcription, but a coincidence of the number with the opposite meaning is worth a recomputation. **New in our work:** I2 the first part (13 % among the 100 most frequent types against 45 % for a random word) and a numerical check at I5.

---

## 7. Gallows as separators

### What is published
- **Morningstar 2001**, "Gallows Variants as Null Characters in the Voynich Manuscript", MS paper, UNC, doi:10.17615/z51f-vq07 [V only the abstract]: the hypothesis "gallows variants … are null characters"; Spearman on 9 modified samples + Latin, Arabic; the removal "effected the statistical measures…" (the abstract on the page is cut off; according to a search-engine excerpt "in ways inconsistent with null characters" [S]).
- **Bunn 2021**, "The Gallows and Benched Gallows", https://voynichattacks.wordpress.com/2021/06/24/the-gallows-and-benched-gallows/ [V]: the number of glyphs between two gallows ignoring spaces, within a line: the mode 5 for `t`, `k`, 7/6 for `p`, `f`, 3 after a bench gallows; "GG" almost does not exist ("Just as capital letters are uncommonly found together"). The motivation: cipher discs, gallows at fixed intervals. The closest thing to our cut, but without a test of dependence between pieces.
- **Stolfi 2000** [V]: a word has a gallows in ~50 % of cases, independently of the "bench".
- **Currier 1976** [V]: `p`, `f` 90–95 % on the first lines of paragraphs; they are not variants of `t`, `k` (never followed by `e`). **Stafford 2022**, CEUR-WS 3313 paper13 [V only grep]: gallows as paragraph initials, `p`/`f` in the top line, differences of scribes. **Davis 2022** [V]: `p` = an abbreviation of `ke`, `f` = `te` (`pe` only 2×, `fe` 0×).
- Koen Gheuens, "Entropy Hunting IV: nulls" (2020), https://herculeaf.wordpress.com/2020/09/28/entropy-hunting-iv-nulls/ [V]: h2 after removing individual glyphs; Pelling in a comment: nulls you recognize by flat contact tables, not by entropy.

### Verdict
**New in our work, but against a hypothesis that nobody seriously defends.** The [test "cut before a gallows → dependence between pieces"](../archiv/EXPERIMENTY_do_2026-10-29.md#je-vysoky-znak-skutecny-oddelovac-slov) (I9, gain 0.000 / 0.001 against a median of 0.094 for 450 texts) I found nowhere. Published are only gallows as nulls (Morningstar, refuted), as initials/ornaments (Currier, Stafford), as abbreviations (Davis) and spacing (Bunn). Cite Bunn as the closest.

---

## 8. Abbreviations / shorthand with a lossy encoding

### Who proposed it
- **Feely 1943** [V-sek, voynich.nu/solvers.html]: a simple substitution of heavily abbreviated Latin; Tiltman: "unacceptable medieval Latin, in unauthentic abbreviated forms".
- **Currier 1976** [V]: `y` (the shape "9") as a Latin abbreviation con-/cum-/-us at the beginning and end of a word, as the origin of the sign, not as a reading.
- **D'Imperio 1978**: an overview of abbreviation and shorthand hypotheses [?, unavailable].
- **Pelling 2006**, *Curse*: a verbose cipher + abbreviations [?].
- **Gibbs 2017** (TLS) [V-sek via B&L 2021]: "a type of abbreviated Latin"; B&L: "deeply unconvincing".
- **Lockerby 2017**, https://science20.com/patrick_lockerby/patterns_of_latin_in_the_voynich_manuscript-225418 [V intro]: "written almost entirely using a form of Latin shorthand, or breviographs"; without a test.
- **Davis 2022** [V]: partial: `p`, `f` as abbreviations, "bridge gallows" as ligatures; she offers an expanded transcription.
- Geoffrey Caveney / JKP 2020 (comments at Koen's) [V]: `y` as a universal ending/abbreviation "for a wide variety of grammatical suffixes".
- Helmut Winkler, "The Voynich-Ms as a concatenation of abbreviations" (23 May 2023, thread 4008, 7 pages) [S, only the title and an excerpt].
- Edwards 2024, "abbreviated Latin revisited" (Medium) [S, 403]; "truncation effect" [V]: after cutting off the first and/or last glyph the share of hapaxes falls.

### Statistical tests
- **Lindemann & Bowern 2020**, arXiv:2010.14697, §4 + Fig. 14 [V, grep]: "abbreviated Latin has higher conditional character entropy than unabbreviated Latin"; **Bowern & Lindemann 2021** [V]: Secreta Secretorum with abbreviations h2 3.4, without them 3.2; "The only manipulation of this type that brings the conditional entropy to Voynich levels is systematic conflation of phonemic distinctions, such as conflating all vowels to a single character… or sorting all characters in the word into alphabetical order." **Bowern & Gaskell 2022** [V grep]: the abbreviated Secreta among 22 manipulations.
- Reddy & Knight 2011 [V]: an abjad; Hauer & Kondrak 2016 (alphagram + without vowels) [S].

### Verdict
**The hypothesis known since 1943, the concrete shape not.** The model "[first letters + an ending class](../archiv/EXPERIMENTY_do_2026-10-29.md#sifry-na-dvou-slotech-slova-zkratka-zacatek-trida-konce)" I did not find; the closest is Caveney/JKP (`y` = any ending) and Davis (`p`/`f`). The published tests measure only the character entropy of real scribal abbreviations (it comes out in the opposite direction); a test of lossy shortening at the level of words (hapaxes, order, edges) is not in the literature. If we have one, it is **new in our work**; cite L&B 2020 and B&L 2021 as a previous negative result.

---

## What to still check before claiming novelty

1. **Timm 2026 (a review of L&D)**: get the PDF (behind a login on voynich.ninja): according to the abstract it contains an independent confirmation of similarity within a sheet and three proposed experiments; it may also cover our control relation "a neighboring folio from another sheet".
2. **L&D Table 8 against H5 by quires**: recompute our three distances separately for quire 2 (there the other way round: conjoint 0.206 < facing 0.301) and quire 4 (undecided). Wladimir D: Q2 is sewn 1+2+1, possibly a "foreign" sheet.
3. **The order of writing within a sheet**: dashstofsk claims that the most similar are pages on the same *side* of the sheet; our H5 says "the side of the sheet does not decide". His PDF is an attachment, I did not see it.
4. **Parisel 2026b against H7**: try his `r_cho` on our blocks: if the switch is really bimodal by folios, a "smooth transition" holds only for `d/l`, `ed`, `qo-`.
5. **I2**: compare the definition with Ponzi 2016 (504 types, length ≥ 4, Takahashi) and settle 47 % against 34 %.
6. **Davis 2020** (Manuscript Studies) and **D'Imperio 1978** p. 45: the primary for "sheet = one scribe" and for Currier's observation; now only [V-sek].
7. **Tiltman 1967**: the primary for "every root × suffix"; now only a quotation at Zandbergen.
8. **Emma May Smith** (agnosticvoynich.wordpress.com) and **Marco Ponzi** (viridisgreen): I did not go through the blogs systematically; for questions 4 and 6 there may be more there.
9. **Stolfi Note 052**: read it whole (the conclusion on the structure of the baths: not nested sheets, "E bM4 conclusion").
10. **`lk` as a feature of B**: not named in the sources read; verify at Currier (tables) and Zandbergen.
