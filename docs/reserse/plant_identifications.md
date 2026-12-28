# Botanical identifications of herbal pages (a basis for a crib attack)

Data: `data/plants/identifications.tsv`, 324 rows (folio × candidate), 124 folios.
Survey 2026-10-02. Folios according to Zandbergen–Landini.

## Sources

Used (actually read):

| abbreviation in the TSV | source | how obtained |
|---|---|---|
| ELV, Petersen, O'Neill, Holm, Manley | voynich.nu, the quire pages (`q01`–`q17/index.html`, the section "Tentative identifications") + `extra/herb_oldid.html` (Petersen's manual transcription, Ethel Voynich's notebooks) | directly |
| Zandbergen | his own notes at the same place (f2v, f6v, f9v, f21r, f27r, f35v, f43v) | directly |
| Sherwood | edithsherwood.com `voynich_botanical_plants/plant_list.php` pp. 1–14 + "Plant Names Decoded" | only via web.archive.org (the domain is parked today) |
| Velinska, SteveD, DanaScott, O'Donovan, Novacna, Mazars&Wiart | Ellie Velinska, "Plant ID list" (2013): her own IDs + ones taken over with the author named | web.archive.org, snapshot 2014 (blog discontinued) |
| Tucker&Talbert | HerbalGram 100 (2013), "A Preliminary Analysis of the Botany…" | web.archive.org |
| Bax | "A proposed partial decoding of the Voynich script" (2014), PDF | web.archive.org (the original 403) |
| voynich.ninja, JKP | the thread "Most certain plant ID's?" (Koen G, 2018, tid 2608), first page | web.archive.org (the forum live 503) |
| — | N. Pelling, ciphermysteries.com 2014-02-21 (criticism of Bax) | directly |

Not used / unavailable:

- voynich.ninja live (503, MySQL "too many connections"): further pages of thread 2608 and the other plant-ID threads not read; the bold highlighting of "particularly large matches" was lost in the archive copy.
- Tucker & Janick 2016 (*Horticultural Reviews*), Janick & Tucker 2018, *Flora of the Voynich Codex* 2019: paid, not read. In the TSV there is only 2013 (about 30 herbal folios of the later ~60–166 phytomorphs).
- Voynich wiki tables, J. K. Petersen's blog (voynichportal.com): not tried; JKP only through quotations in the thread.
- Sherwood's later appendices with anagrams (a per-folio table of Italian names): only the introductory text was read, not the appendix.

## How `agreement` is computed

The number of **independent proposers** of the same genus for the given folio. The rules that tighten the result:

- `ELV+Petersen` = one unit (Zandbergen: it is clear from cross-references that they consulted each other's lists). O'Neill and Holm are separate botanists → separate units.
- Whoever merely takes over an identification with the author named is in `sources` as `X(agrees)` and **does not count** (Velinska "id by …", Bax everywhere except f16r/f27r/f31r, Sherwood at f1v and f9v, JKP inside the ninja list).
- `voynich.ninja` = one unit (the forum's consensus list; but it was checked against Zandbergen's table of old IDs, so it is not fully independent of ELV/Petersen).
- high = 3+, medium = 2, low = 1.

Counts: **folios** by the best candidate: high 13, medium 24, low 87. **Rows**: high 13, medium 32, low 279.

## High and medium

| folio | plant | n | who |
|---|---|---|---|
| f9v | Viola tricolor | 6 | ELV+Petersen, O'Neill, Dana Scott, Zandbergen, ninja, T&T (as V. bicolor) |
| f2r | Centaurea | 5 | O'Neill (cyanus), Holm, ELV, Sherwood, ninja |
| f2v | Nymphoides | 4 | ELV (Villarsia/Limnanthemum), Sherwood, T&T, Zandbergen |
| f17v | Dioscorea (Tamus) communis | 4 | ELV+Petersen, Sherwood, T&T (D. composita), ninja |
| f21r | Polygonum aviculare | 4 | Petersen, Zandbergen, ninja, Velinska |
| f6v | Ricinus communis | 3 | ELV+Petersen, Zandbergen, ninja |
| f16r | Cannabis sativa | 3 | Petersen, Sherwood, ninja |
| f18r | Calendula officinalis | 3 | ELV+Petersen, O'Neill, ninja |
| f24r | Silene | 3 | ELV+Petersen (lychnis/behen album), T&T, Steve D |
| f35v | Quercus + a climber (Hedera) | 3 | ELV+Petersen (uva quercina), Zandbergen, ninja |
| f87v | Primula (left plant) | 3 | Petersen, Sherwood, JKP |
| f94r | Botrychium lunaria | 3 | Petersen, Sherwood, Dana Scott |
| f96v | Chenopodium bonus-henricus | 3 | Petersen, Dana Scott, O'Donovan |
| f1v | Atropa belladonna | 2 | ELV+Petersen, ninja |
| f2v | Nymphaea | 2 | ninja, Petersen (Egyptian lotus) |
| f4v | Clematis | 2 | O'Donovan, Steve D |
| f5r | Paris quadrifolia | 2 | ELV+Petersen, ninja |
| f13r | Petasites / Tussilago | 2 | ELV+Petersen, T&T |
| f14v | Stachys (betonica) | 2 | Sherwood, Steve D |
| f15v | Paris quadrifolia | 2 | Petersen, Sherwood |
| f15v | Spigelia anthelmia | 2 | Novačna, JKP (an American plant) |
| f16v | Eryngium | 2 | ELV, T&T |
| f18r | Aster alpinus | 2 | Sherwood, ninja |
| f21r | Herniaria | 2 | ELV, ninja |
| f23r | Veronica | 2 | ELV+Petersen, ninja |
| f25r | Urtica | 2 | ELV+Petersen, T&T |
| f25r | Mentha | 2 | Petersen, O'Neill |
| f25v | Plantago | 2 | ELV+Petersen, ninja |
| f27r | Asarum europaeum (the smaller plant) | 2 | Petersen, Zandbergen |
| f32r | Mentha | 2 | ELV+Petersen, O'Neill |
| f32r | Prunella vulgaris | 2 | Petersen, ninja |
| f32v | Campanula | 2 | Petersen, Sherwood |
| f33r | Silene | 2 | Sherwood, Velinska |
| f36r | Geranium | 2 | ELV, Steve D |
| f42r | Arum | 2 | Petersen, Steve D |
| f42v | Aquilegia vulgaris | 2 | ELV, Sherwood |
| f43v | Dipsacus fullonum (the right plant) | 2 | ninja, Velinska |
| f47v | Doronicum pardalianches | 2 | Petersen, Holm |
| f53v | Hieracium | 2 | Petersen, Sherwood |
| f54r | Cirsium / Carduus | 2 | ELV+Petersen, Sherwood |
| f65v | Matricaria (chamomile) | 2 | ELV+Petersen, ninja; JKP explicitly rejects, wants Tragopogon |
| f87v | Bellis perennis | 2 | Velinska, JKP |
| f90r1 | Papaver somniferum | 2 | ELV+Petersen, Holm |
| f93r | Helianthus annuus | 2 | O'Neill, T&T; generally not accepted |
| f96v | Dioscorea | 2 | Sherwood, T&T |

According to the voynich.ninja thread (a summary from a search engine, I did not open page 8) the intersection of all lists is only the triple **f2v water lily / f6v Ricinus / f9v Viola**.

## Caveats

- Most identifications are disputed. Zandbergen himself marks as "realistic" only f6v, f9v, f21r; the rest he gives as "tentative".
- Sherwood = the opinion of one person (with her daughter), 125 identifications, restricted in advance to the Old World. Several of them collide with the otherwise strongest matches: for f6v she gives Eryngium and moves Ricinus to f9r.
- Sherwood, Velinska, Tucker & Talbert and Sherwood/Velinska for the foldouts give only "90r", "90v", "95r", "95v", "94v left/middle/right", "89v" without the panel. These rows I **left out** (Sherwood 90r/90v/94v/95r/95v/89v; T&T 90v Caulanthus, 95r Actaea; Velinska 90v, 95r, 95v). Actaea: voynich.nu has it at f95v2, Velinska and T&T write "95r"; the panel is unverified.
- T&T (New World, Nahuatl) contradicts the radiocarbon dating of the parchment 1404–1438; the Nahuatl reading was rejected by M. Pharao Hansen. Their rows have empty names (a medieval European name does not exist). Where they agree on a genus with Old World proposals (Viola, Nymphoides, Dioscorea, Silene, Urtica, Eryngium, Petasites), I count them as an agreement on the genus.
- ELV/Petersen: a transcription from manuscript notes, a number of names are garbled ("crassulatea", "osmodei", "hyrciacum aratum", "belledactrum"); only what has an obvious genus went into the TSV. Entries with a double question mark left out.
- Some folios have two plants (f27r, f43v, f87v); the first word of the page may then belong to either.

![The page f27r with two plants and two blocks of text](../../data/scans/f27r.jpg)
- Columns `names_*`: I filled in the names from my own knowledge of the pharmacists' tradition (Circa instans / Alphita / Dioscorides / Ibn al-Bayṭār and the like), **not from editions I read**; unverified against the sources. 241 rows have names, 83 are empty (New World, exotic or species unknown in medieval pharmacy). The names are at the level of genus/drug, not species.

## Earlier attempts to read the first word of the page as a plant name

**Leonell Strong (1940s)**: according to Pelling the first to assume it (English plaintext, polyalphabetic substitution).

**Bax 2014**: the procedure: identification of the plant (mostly Sherwood/Velinska) → search for the name in many languages → sign values. The readings:

| folio | word (EVA according to the critics) | Bax's reading | meaning |
|---|---|---|---|
| f2r | kydainy (1st para.), kydain + another word (2nd para.) | KNT/ə/IRN; KNT/ə/IR CH/ə/UR | centaurea; "Centaur Chiron" |
| f3v | 1st word | KA/ə/UR | "kaur" = hellebore (Kashmir/Punjab) |
| f29v | 1st and 2nd word | KA/ə/UR CHAR | Nigella sativa, "black seed" |
| f31r | 1st word | KOOTON | cotton (he himself admits that the drawing does not correspond to cotton) |
| f27r | 1st word | K-S-A-R | "kesar" = crocus/colchicum (speculative) |
| f41v | marginal word (keerodal) | KOORATU? | coriander |
| f15v/f16r | (p)oror, (t)oror | ARAR | juniper (Arab./Hebr. ʿarʿar); the plant on f16r |
| f68r | doary / doaro | TAURN | Taurus (at the Pleiades) |

Bax's values (Appendix 1, EVA → sound): k=/k/, y=/n/, d=/t,d/, r=/r/, m=/r/ (final), n=/r/ (in `in`=/ir/, `iin`=/ur/), sh=/kh, x, tʃ/, s=/s/, o=/a/, a=/ə, u, wa/, e=/o/, ee=long /o/. Abjad: part of the vowels is not written. The language is not determined ("rather Near East / Caucasus / Asia"). The glyphs are in the PDF as images; the EVA assignment I take from his line "EVA transcription".

**Criticism (Pelling 2014):**

- The first glyph of the herbal [pages A](../../MANUSCRIPT.md#two-forms-of-the-text-a-and-b) is almost always a gallows: EVA p 53×, t 24×, k 21×, f 10×. Under a plain substitution almost every plant name would begin with one of four letters (Tiltman's argument, ~50 years old). Bax gets around this by reading all gallows as K/C → almost all his names begin with C/K.
- "kydain" contains the ubiquitous "dain"/"aiin", a common suffix pattern, not part of a name.
- "keerodal" is most likely a scribal error for "karodal" ("eer" is extremely rare).
- The first words are not unique to a page (a comment there: "podaiir" is the first word of f55r and at the same time the beginning of the 3rd paragraph of f49r).
- Nine words on 200+ pages with a free language and an abjad = unlimited freedom of fitting.

**Sherwood ("Plant Names Decoded")**: the opposite conclusion: the first word is **not** a name; an Italian name (Florio 1611) is an **anagram** anywhere in the text of the page, her own alphabet "AVA" (glyphs = the Latin letters they resemble; EVA 8/"9" = b/a; gallows = p, l, tl). Examples: f4r "ccamus" → sumac (2nd line), f65r apio, f9v viola. She gives 111–112 "decoded" names; a method with anagrams and free spelling is unfalsifiable.

**Tucker & Talbert**: they read the labels at the pharmaceutical pages as Nahuatl, not the first words of the herbal pages.

## Consequence for the test

The distribution of the first glyph (p/t/k/f ≈ 108 pages of Herbal A) is by itself a strong argument against "[first word = name](../archiv/EXPERIMENTY_do_2026-10-29.md#je-prvni-slovo-stranky-herbare-jmeno-rostliny) under a plain substitution"; the test should allow for the variant "the gallows is a decorative/structural initial and the name begins only after it" and for the fact that there are really 3–13 fixed anchors, not 124.
