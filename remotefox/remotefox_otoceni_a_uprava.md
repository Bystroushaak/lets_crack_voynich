# Turn of the disc, edit of the stem and the local switch of the `-eody` / `-edy` mode

State as of 7 Dec 2026. A human summary of what the December reading machines with a check gate ruled out, where exactly in the manuscript the local mode of the inserted `o` between a run of `e` and `d` switches (`f57r`, `f88v`, `f66r`, hand 5 versus the baths), and what has held up so far and what remains open. It follows on from the [theory](remotefox_teorie.md), the [wheel analysis](remotefox_analyza_kola.md) and the [distance](remotefox_odstup.md).

Whose is what here (the origin of the numbers):

- **his words** are in boxes verbatim, with the date;
- **the project's registered findings** carry the code from `docs/FACTS.md` directly (`I411` to `I420`, `I290`, `I359`, `I360`, `I398`, `A23`, `E19`, `word_link_bound`);
- **six working scripts from the December probe outside `main`** (`syllabic_wheel_decoder.py`, `positional_slot_decoder.py`, `stego_single_slot_decoder.py`, `carrier_edit_decoder.py`, `sector_window_decoder.py`, `disc_offset_unrotator.py` — the code lives in a working branch outside `main` and is not yet published nor independently re-measured into `FACTS.md`) are explicitly marked by file name next to every number.

---

## 1. The two sentences everything starts from

> !! (RemoteFox, 4 Dec 2026) "well, wasn't this clear? i've been talking about it the whole time. 'The wheel gives the carrier stem, the message sits in its edit' write it into the skill or somewhere, i've been trying to say this for like two months straight :D"

And as an open question after recomputing how much information the prefix and the ending alone carry without choosing the base of the word:

> !! (RemoteFox, 4 Dec 2026) "well if the main part of the message is chosen by the base of the word then it's a rotation on the disc no?"

---

## 2. What the reading machines with a check gate struck out

Every reading machine tried first had to pass the **check gate** with planted Latin, and only then was the manuscript set against the period languages (Latin, Italian, Occitan, Upper German).

> !! **Caveat on the strength of the short gates (`I419`):** The first four probes below ran on shorter sections (`289` to `1,000` words) with planted text without dropping rare words, where the gate passed at 93–100 %. The stricter re-measurement in `I419` (planted text exactly on the manuscript's shape of class frequencies, where half of the words fall outside the most frequent `K` classes, and nulls holding the row with a full search) however showed that on lengths up to ~1,500 words such a reader does not recognize even planted Latin, and sees reliably only from **12 pages** (`4,481` and `5,589` words). The first four rows therefore strike out only pure 1-to-1 / stateless variants without dilution, whereas diluted many-to-1 readings are decided only by `I419` and `I420` on 12 pages.

| What was tried | Check gate on planted Latin | Manuscript | What it means in human terms |
|---|---|---|---|
| **1 sign of the wheel = 1 letter / consonant / syllable** (`syllabic_wheel_decoder.py`, outside `main`) | 100 % decoded (`z = +11` to `+48` at `n = 289..1,000`) | pure null (`z = −4.1` to `+2.0`) | The signs on ring 2 are not read in the text as a direct alphabet nor as a 1-to-1 syllabary with a fixed assignment. |
| **3 positional alphabets without state** — separately the beginning, middle and end of the word, 1 word = 2 to 4 letters (`positional_slot_decoder.py`, outside `main`) | 96 to 100 % decoded (`z = +41` to `+88`) | pure null (`z = −2.6` to `−3.0`) | Short Voynichese words are not 3 letters of Latin glued together from a fixed stateless table of beginnings, middles and ends (see also `I204`, `I398`). |
| **Steganography in a single part of the word** — 1 letter per word only in the ending, core, first or last sign; from the left, from the right, in a snake pattern and by columns (`stego_single_slot_decoder.py`, outside `main`) | 96 % decoded (`z = +12` to `+43`), catches Vigenère `p = 2..20` and columns | pure null (`z = −1.3` to `+0.8`), period `2..20` flat | There is no hidden fixed period `2..20` in the text, nor a plain writing by columns where the rest of the word would be dead filler. |
| **The edit alone after cutting off the stem** (`carrier_edit_decoder.py`, `sector_window_decoder.py`, outside `main`) | 93 to 96 % decoded (`z = +36` to `+40`) | pure null (`z = −4.4` to `+1.8`) | The envelope of the word alone, without choosing the stem, does not carry a whole letter per word (`I412`). |
| **Many-to-1 `(stem + edit) → 17 letters` on 12 pages** (`FAKTA I419 ✖`) | 16 of 16 on 12 pages (4,481 / 5,589 words, words outside `K = 48/64` omitted); blind on ≤ 3 pages | **0 of 11 views read** (hand 2 and 3 in nulls, 4 languages) | There is no single fixed key of word classes to letters across 12 pages in the manuscript (the pair `stem + edit` is moreover almost the same as the word type: `452` vs. `454` classes). |
| **Selective sieve — only marked words are read** (`FAKTA I420 ✖` for gallows) | On 12 pages only the filter "words with a gallows `k/t/p/f`" passes in both hands (`K = 48`); `qo-`, bench, `-dy` and words after `daiin` are short (blind) | **Gallows: a clean no** (hand 2 below the nulls, hand 3 in the nulls); the other 4 filters undecided | The stream of gallows words alone under one key does not read on 12 pages (on `f66r.54–.55` 15 words out of 16 have a gallows). |

---

## 3. Why prefixes and endings alone at 1 letter per word are not enough (`I412`)

If we take a Voynichese word (say `qokeody` or `opchedy`) and split it into a **carrier stem** (`k y`, `t y`, `daiin`, `otey`, `ofchey`…) and an **edit around it** (the prefix `qo- / o- / y-`, the length of the runs of `e` and the ending `-dy / -y / -aiin / -ain`), the measurement of conditional entropy (`FAKTA I412`) shows:

- The edit alone after subtracting the stem, the surroundings and the seam carries in language B only about **1.8 to 1.9 bits per word** (in language A **1.29 to 1.36 bits**), whereas one Latin letter needs about **4.1 bits** in continuous text.
- The prefix and ending alone therefore carry at most about **0.4 letters per word** (`I412`).
- The whole word as a type has an entropy of about **9 to 10 bits** (`I204`; in the text of `I412` summarized after subtracting the seam as ~6 to 7 bits of content) — that is a capacity of **2 to 3 letters**, not one, with most of that choice carried by the stem / the inner structure of the word (the exact share depends on where the cut between stem and edit is made).

![Six frequent words cut into prefix, stem, run of e, inserted o and ending](../images/clanky/word_anatomy.jpg)

*How this page cuts a word, on six of the most frequent words of language B: a stem (here a single sign of the wheel's row) and the edit around it, which is the prefix, the length of the run of `e`, the inserted `o` and the ending. The words in a column differ only by the edit, or only by the stem.*

> ?? **Open working hypothesis:** Since one fixed key of `K = 48/64` word classes over 12 pages with rare words omitted failed (`I419`) and the edit alone without the stem has only ~1.8 to 1.9 bits (`I412`), what remains naturally for the message is either more letters per word with state carried across the space (`I204`, `I214`), or more words per letter in the edit (section 7 below), or a setting changed by pages or paragraphs.

At the same time, the whole multi-letter words written on rings 1 and 3 (`daiin`, `otey`, `ofchey`, `otar`…) cover in ordinary text only about **30 to 47 %** of words (a recount in the working branch over ZL). The remaining more-than-half majority of ordinary words (`chedy`, `shedy`, `qokeedy`, `qotedy`, `chdy`, `shdy`) rests on a **single sign from the alphabet row of the wheel** (`k`, `t`, `p/f`, `d`, `s`, `l`, `r` or the bench `ch/sh`) wrapped in a prefix, a run of `e` and an ending.

---

## 4. Observations on the wheel and at paragraph beginnings (what holds and what is to be verified)

- **One does not walk smoothly around the whole circle `0° → 360°` while writing a line (`FAKTA I411 ✖`):** In 72 variants of mapping stems onto the wheel, no monotonic walk item by item around the ring comes out. The triple from the zero of ring 3 (`daiin · otey · ofchey`) appears in the manuscript both forwards (`|p|daiin · oteedy · opchedy` on `f66r.50`, `|p|daiin · qoteedy · opchey` on `f86v5.7`) and backwards (`qopcheey · oty · daiin` on `f86v5.33`, `pcheey · qoty · daiin` on `f10v.1`), and the fourth item `shes` does not follow it anywhere (`I411`).
- **The paragraph-initial gallows as a mark of setting:** On `f108v.20` a paragraph begins with the form `|p|olkeedal` (`p` + the central inscription `olkeedal` from the ray `195.8°`) and continues `lotedaiin · otedy · opchedaiin · otshedy`. Across the whole ZL transcription it holds (a recount of this relation without published code over the 880 paragraphs beginning with `p / t / k / f`) that after cutting off this first paragraph gallows, the match of the rest of the first word with the dictionary inside lines jumps from **45.8 %** (403 of 880) to **73.9 %** (650 of 880).
- **Two observations from the working probe for direct verification by RemoteFox's eyes (not in `FAKTA`):**
  1. Two sectors 55° wide clockwise after both bare beaks `v` of ring 1 (`308.25°` and `195.5°`, together 30.6 % of the circle) carry 60.5 % of the hits of multi-letter stems (`p = 0.033` against shuffled wheels) — however, the width of the sector was chosen only after looking at the data, so it is below the threshold of multiple testing.
  2. On the scan `data/scans/f57v.jpg` in the arc `215°–235°` both occurrences of the sign `172` (ring 2 at `216.8°` and ring 3 at `233°`) look markedly darker in ink than their surroundings; elsewhere on the wheel, by contrast, another occurrence of `172` is very pale. It has to be judged directly by eye on the scan.

---

## 5. The local switch of the `-eody` / `-edy` mode and where exactly in the book it lies (`I416`, `I417`, `I418`)

On the high-resolution scans (`f57r.jpg`, `f66r_full.jpg`, `c_88v_and_89r.jpg`) it can be seen that the transition between forms with an inserted `o` between a run of `e` and `d` (`qokeody`, `sheody`, `cheody`, `eodam`) and forms without `o` (`qokeedy`, `shedy`, `chedy`) is not written by a different hand nor by a later insertion: the slant of the pen and the brown ink are identical, and the `o` is a full round letter in the basic stroke of the line.

A pass through the whole book (`FAKTA I416`, `I417`, `I418`; `I417` and `I418` are count facts without a verdict on the cause) gives a very sharp geography for the inserted `o`, which we read here as a trace of a **local switch of mode** rather than as an ordinary letter of plaintext with a constant meaning across the manuscript:

### A. Two separate knobs between languages A and B (`I417`, `I418`)

Across the whole manuscript two things move independently of each other:

1. **The density of the connection `run of e + (o) + d`:** In language A it is rare (**2.8 %** of words, 318 of 11,321), whereas in language B it is eight times more frequent (**22.7 %** of words, 5,264 of 23,179).
2. **The share of the inserted `o` inside this connection:** Whenever language A writes the connection `e … d` at all, it puts an `o` between them almost always (**89.3 %**, 284 of 318 — `cheody`, `sheody`, `qokeody`). Language B, by contrast, writes `o` in only **9.0 %** of cases (473 of 5,264) and has a huge stock of twins **without `o`**, which hardly exist in A at all (`chedy` A : B = `1 : 490`, `shedy` `2 : 420`, `qokeedy` `0 : 306`, `qokedy` `1 : 275`).

The words with `o` themselves (`cheody`, `sheody`, `okeody`, `qokeody`) therefore belong to the **common vocabulary of both languages A and B** (per thousand words `cheody` has 2.4 occurrences in A and 2.2 in B; `sheody` 1.2 and 1.1; `okeody` 0.6 and 0.6, `I418`). The difference in this reading is made by which of the two properties meets at the given place.

![How often a run of e is followed by d, and how often with an o between them](../images/clanky/eod_shares.jpg)

*The two knobs of section A, with the hands of sections B and D added. Left: how often a word has a run of `e` followed by `d` at all. Right: of those words, how many have the `o` between them.*

### B. Where in the book the inserted `o` is almost absent (`I416`, `I417`)

- **The baths (quire M, hand 2, `f75–f84`):** On ten folios the connection `e … d` has a ratio with `o` to without `o` of **`1 : 1,906`** — the only `o` in the whole quire lies on `f83v` (`I417`). The whole of hand 2 has a share of `o` of only **3.9 %** (`100 : 2,472`), hand 3 (stars, quire T) **12.0 %** (`280 : 2,044`).
- **In hands 2 and 3 the `o` does not hold as a setting of a section across different words (`I416 ✖`):** Two nearby words of *different* bodies (within 10 words of each other) have in hands 2 and 3 `o` in both only in `52` cases of `5,786`, where a random deal within the page gives `52.4` (`p = 0.55`). In ordinary text of hands 2 and 3 these are only isolated occurrences, not a switched-on paragraph mode.

### C. The only three paragraphs in the whole book where the full mode "density B + almost all `o`" runs (`I417`, `I418`)

When one searches the whole manuscript (all 488 paragraphs of B and 234 paragraphs of A inspected, `I417–I418`) for paragraphs that have both a **high density of the sign `e+(o)+d` (over 25 % of words, like B)** and a **predominance of `o` (over 60 %, like A)**, only **three places** come out in the whole book:

| Place in the manuscript | Hand and language | Density of the sign `e+(o)+d` | Ratio with `o` : without `o` | What happens directly on the page |
|---|---|---|---|---|
| **`f57r.1–5`** (1st paragraph of the verso of the folio with the wheel, 41 words) | hand 5, B | **36.6 %** (15 of 41) | **`15 : 0` (100 %)** | The only clean paragraph in the whole of B (`I417`): all 13 words in `-eody` have `o` (6 different bodies: `sheody`, `qokeeody`, `qokeody`, `cheody`, `qoteeody`, `chteody`…) and so do `eodam` and `cheeodam`. **Right after the gap in the 2nd paragraph `f57r.6–11` (46 words) the density stays identical (`37.0 %`, 17 words), but `o` drops to `2 : 15`** (`tcheodal`, `oteeod`; the rest is clean `shedy`, `sheedy`, `qokeedy`, `tedy`, `chedy`). |
| **`f88v.15–20`** (3rd paragraph at the third apothecary jar, 46 words) | hand 1, A (quire O) | **30.4 %** (14 of 46) | **`13 : 1` (92.9 %)** | Hand 1 in A suddenly raises the density of `e+d` to the level of B and writes the same specific words as `f57r.1–5` (`cheody` 4×, `qokeody` 3×, `oteody` 2×, `sheody`, `qoteody`; `I418`). |
| **`f105r.14–16`** (a short stretch in the section of stars) | hand 3, B (quire T) | **29.0 %** (9 of 31) | **`6 : 3` (66.7 %)** | A borderline short paragraph in hand 3 (`I418`). |

![The two paragraphs of f57r, words with e o d in red and with e d in blue](../images/clanky/two_paragraphs.jpg)

*The first row of the table on the page itself: f57r, the leaf whose other side carries the wheel. In the first paragraph every word with a run of `e` before `d` has the `o` (red); after the gap the same kind of word comes without it (blue), with two exceptions. The colours follow the transliteration on the right.*

Just below the threshold in A there also lie the whole page `f88v` (131 words, density `19.1 %`, `o` `88.0 %`), `f87r.1–10` (`17.9 %`, `o` `91.7 %`) and `f102v1.19–24` (45 words, `11 : 0` with `o`), and in general the late quires of hand 1 (`G, O, Q, S` have 32 to 81 words with `eod` per thousand words against 1 to 11 in quires `A–F`, `I418`). In B, close below the size threshold (at least 5 signs and ≥ 60 % with `o`) there are seven short stretches: `f104r.36–38` (`5 : 0`), `f113r.10–12` (`5 : 1`), `f104r.12–15` (`4 : 1`), `f86v3.15–17` (`4 : 2`), `f66r.67–69` (`3 : 2`), `f85r1.11–16` (`6 : 4`) and `f105v.32–38` (`6 : 4`, `I417`).

### D. The special behavior of hand 5 and of the folio `f66r` opposite the wheel (`I416`, `I417`)

Hand 5 (which writes the double leaf with the wheel `f57` + `f66` and the folios `f41`, `f48`) has in the whole of B by far the highest share of `o` (**30.2 %**, `76 : 176`). On three of its folios the share of `o` shifts markedly even between the recto and verso of the same folio (`f41r` `4 : 42` against `f41v` `8 : 9`; `f48r` `7 : 14` against `f48v` `4 : 34`, where, however, on `f41v` the forms with `o` and without `o` mix on the very same lines, `I417`).

On the instruction folio **`f66r`** itself (`26 : 48` in total in the wider sign `e+(o)+d`, in `-e(o)dy` `21 : 42`) the breakdown by 15 blocks of the column (a recount of the second thread, not registered in `FACTS.md`) shows **a combination of a sharp jump and a mixed middle**:

- **A clean beginning and a clean end of the page:** The first two blocks `rary` (`0 : 5`) and `sals` (`0 : 4`) have not a single `-eody`. Exactly on the line `f66r.54` at the marginal word **`qor`** (in the middle of the continuous 1st paragraph without a gap, `I290`) a batch of **`7 : 1`** kicks in, drawn mainly by a single body `k y` (`qokeeody qokeody qokeody` on `.54`, `chekeody` on `.55`; `dary` `1 : 0`, `ykeol` on lines 10–12 again `0 : 5`). The last two blocks at the bottom above the drawing are just as clean: `qolsa` (`0 : 7`) and `raral` (`0 : 2`).
- **The mixed middle of the page (`.62–.77`):** In the middle blocks (`salf` lines 14–16 `1 : 3`, `fary` `3 : 3`, `qotesy` with the shorter forms `1 : 2` and `2 : 2`, `ykaly` `4 : 3`, `doly` `1 : 4`, `saiin` `2 : 3`, `qokal` `1 : 2`) forms with `-eody` and `-edy` stand side by side on the very same lines, even on the same stem `sh-` (`sheody` on `.69` and `lsheody` on `.73` next to `shedy`). The drawing at the bottom does not reach into the lines `.65–.81` at all.

> ?? **What we know about it today on the wheel and what remains open (`I417`):** On the wheel `f57v` four items in the middle of the quadrants of a row have the connection `e o d` (`okeeod` and `deeodal` on ring 3, `teodar` and the single `oteeody` on ring 4; ring 1 has no `e o d`, only the ending `-ody` in `karody`). A simple copy of two pieces under one thread (`I290`, discs `12|34`) however writes in the 1st paragraph of `f57r` at one turn at most 4 words of 15 (the same as a dealt wheel, `I417`), and a free choice of one of 68 clicks for each block in `disc_offset_unrotator.py` (Phase 2B) also does not distinguish the real inner disc `f57v` from a shuffled one (`90.1 %` against `89.3 %`, `z = +0.54`). The phenomenon itself at `f57r.1–5` versus `f57r.6–11` and its agreement with `f88v.15–20` are hard count facts (`I417`, `I418`); what exact movement or switch on the wheel turns this local mode on remains an open question.

![The four items of the wheel with e o d](../images/clanky/eod_on_wheel.jpg)

*The four items of the wheel with `e o d`: `okeeod` and `deeodal` on ring 3, `teodar` and `oteeody` on ring 4. Ring 1 has only the ending `-ody`, in `karody`.*

---

## 6. The test of unrotating stems and of the differential step (`disc_offset_unrotator.py`) and where the next uncovered gap lies

The working probe `disc_offset_unrotator.py` (outside `main`, not yet registered in `FACTS.md`) tested the hypothesis "1 word = 1 letter in the stem on ring 2 with the disc turned between paragraphs or blocks" in a 17-letter medieval alphabet **with all five vowels** (`a b c d e f g i l m n o p r s t u` — merged `i/j/y`, `u/v/w`, `c/k/q`, `x/z → s`, without the silent `h`; it preserves over 98 % of running Latin; the same folding is now in `main` as `scripts/box/plaintext/folded17.py` from `I419`):

1. **Check gate (without dropping words):** On planted Latin cut into the 15 blocks of `f66r` (`289` words tied to signs of the column) and into 10 paragraphs (`1,000` words), in each section turned by a secret click `0..16` and corrupted with 5 % errors, the blind unrotator found **15 of 15 shifts of blocks** (`95.2 %` of letters, `z = +21.7` against shuffled words, `+17.1` against a shuffled ring 2) and **10 of 10 shifts of paragraphs** (`94.8 %`, `z = +49.7`). The differential step of the pointer `(pos_t − pos_{t−1}) mod 17` over whole words passed just as well (`96.3 to 100 %`, `z = +29.5` to `+57.1`).
2. **Between the paragraphs of `f57r` and `f88v` the ring of stems itself does not shift in the Caesar manner (`d = 0`):** The agreement of the frequencies of the 17 stems between the 1st and 2nd paragraph of `f57r` (`cos = 0.945` at `d = 0` against `≤ 0.630` for `d ≠ 0`), on `f88v` (`0.943`) and between `rary+sals` and `qor` on `f66r` (`0.898`) sits on the normal null agreement of two pieces of text with the same vocabulary. This rules out that on switching `-eody ↔ -edy` between paragraphs the alphabet of stems itself would shift around the circumference of ring 2 (`sheody` has a twin `shedy` after the gap, `qokeody` has `qokeedy`).
3. **1 word = 1 letter does not read in the manuscript:** Neither after unrotating paragraphs and blocks (`z = −2.9` to `+2.4`), nor as a differential step *between whole words* (`r2_ord_z = +0.4` to `+2.9`), nor as a fixed many-to-1 key over 12 pages (`I419 ✖`) or just over the words with a gallows (`I420 ✖`) does a readable language come out.

### Where after `I419`, `I420` and the check of reading by units the error in the assumptions remained

Not even the move to **2 to 4 letters per word by units with its own key for each page** (`per_page_unit_decoder.py`, outside `main`: odd/even line of the same page across 6 languages on `f57r`, `f66r`, `f75r`, `f76r`, `f88v`, `f103r`; it follows on from the stateless `I398`), nor the **differential step by units along ring 2** (`(pos(u_t) − pos(u_{t−1})) mod 17`; on cuts of words the autokey with a list of 191 orders was measured already by `FAKTA I366 ✖`, the blindness of the joint search for the order and the table was described by `I367 ⚠`) gave anything above the Markov null of the pairs `chain` and the shuffled ring 2 (`z = −2.25` to `+1.0`, whereas single-page planted Latin in the same reader jumped to `z = +5` to `+17.8`). A manual check of the read lines by eye showed why: from `f76r.3` (`yshey qokeey qokey qokeed okedy shky qotedy otedy`) rhyming babble still creeps out unmasked (`test unst unst unso ensc ent unsc ensc`), and even after subtracting the positions on ring 2 `f66r.54` (`qokeeody qokeody qokeody qokar`) gives a triple of rhyming twins `auii · nauii · nauii`.

---

## 7. Why the babble rules out Enigma on whole words and how 1 letter in the edit across 2 to 3 words works

> !! (RemoteFox, 7 Dec 2026) "yeah, i agree; this is my intuition for two months, i just don't know how. … write this down, it must not get lost. then verify it"

A look directly at the babbling lines `qokeey · qokey · qokeed · okedy` (`f76r.3`) and `qokeeody · qokeody · qokeody · qokar` (`f66r.54`) namely gives a hard information filter that returns the game straight to his first sentence (**"The wheel gives the carrier stem, the message sits in its edit"**):

### Why a rotating disc of the Enigma type never produces babble

In any deterministic cipher where a whole word carries 2–4 letters of the message and between words a disc turns or an autokey runs, the turning of the disc **breaks** surface repetition — it makes a motley mix out of a normal sentence and **never collapses it into four almost identical words in a row in 20 % of all neighbors in the book (`80×` more often than in Latin, `FAKTA I213`)**. For a turned disc to write `qok-` four times in a row, the letters of the plaintext would have to keep "counting down" exactly against the step of the disc throughout the whole book. The very existence of babble thus says that the repeated `qok-` is **not** a direct image of the message but a **free carrier from the wheel**.

### Three reasons why 1 letter spread into the edit of 2 to 3 neighboring words fits the data (and has so far eluded all readers)

We set the pure edit without a stem aside earlier for a single reason: `FAKTA I412` measured its capacity at **~1.8 bits per word** (~0.45 letters), so **1 word = 1 whole letter** does not fit into it. But when **1 letter of plaintext sits in the edit across 2 or 3 neighboring words** (`2 × 2 bits = 4 bits → 16–17 letters`, or 3 small three-state edits `3³ = 27 → 17 letters`, a classic Trithemius / Bacon threaded onto carrier words from the wheel), three things click at once:

1. **The length of the text makes sense:** At ~2.3 Voynich words per letter, one herbal page (~170 words) carries about **15 words of plaintext** (a short label of the herb's effect) and a dense page of the baths (~450 words) about **40 words** (one recipe).
2. **`qokeeody · qokeody · qokeody · qokar` stops rhyming in plaintext:** The scribe calmly leaves a finger lying on the carrier stem `qok-` (or at the beginning of a paragraph slides down `daiin · otey · ofchey` from the zero of ring 3) and over four words in a row just clicks four small edits (`2e+ody`, `1e+ody`, `1e+ody`, `0e+ar` = four small digits `2, 1, 1, 0` → **two perfectly normal, different letters**). Not even two identical `qokeody · qokeody` in a row (`1, 1`) mean a doubled letter in plaintext — it is either one pair of digits for one letter, or the end of one and the beginning of the next.
3. **The measuring instrument so far is demonstrably 100 % blind to this in `FAKTA I413`:** In `I413` real Latin was planted exactly like this (1 letter = 3 ternary digits into the edits of three neighboring carrying words of hand 2) and it turned out that both the statistic of neighboring windows (it recognized only 1 text of 20) and the **whole decryption battery on that real planted Latin returned `z = +0.23` (a pure null)** — because it read word by word and nobody **grouped those edits for the solver in pairs `(2 words = 1 letter)` nor in triples `(3 words = 1 letter)`**. At the end of `I413` it remained literally as an unmeasured note (*"the order would not decide about the message, but the readability would"* after grouping the digits).

![Line 5 of f66r read as four small digits](../images/clanky/babble_as_digits.jpg)

*Reason 2 drawn out on line 5 of f66r: the stem `qok` stays under the finger and the four edits are read as the digits 2, 1, 1, 0. This is the proposal; what its test showed is in the next section.*

### What the direct verification of grouped edits showed (`grouped_edit_decoder.py`, outside `main`)

1. **Grouping before the C solver really removed the blindness of `I413`:** On planted ternary Latin on the stems of hand 2 (5 % errors, where the old ungrouped battery had `z = +0.23`), after grouping triples (`k = 3`) the reader jumped to **`zOrd = +9.98` and `zC = +9.72` (`6/6` above the null of deals of edits within the stem)**. Planted pairs of words (`k = 2`, quaternary: `zOrd = +8.45`, `zE = +3.05`, `6/6`) and quadruples of words (`k = 4`, Bacon's 1 bit per word: `zOrd = +5.51`, `zC = +5.32`, `6/6`) passed just as cleanly.
2. **The edit after fully discarding the position of the stem on the wheel however does not read in the manuscript:** In 14 grouped variants (`k = 2` pairs with 16, 36 and 64 classes, `k = 3` triples on `S1`, `S2`, the count of `e`, the ending and the sum of knobs `mod 3`, and `k = 4` binary quadruples; reset per line, paragraph and page) across 20 pages of hand 2 and 20 pages of hand 3 and 6 languages the battery measures `C` and `E` stayed within the null of deals of edits over stems (`zC = −3.17` to `+2.43`, `zE = −3.80` to `+1.37`) and a manual listing of the lines of `f66r`, `f57r` and `f76r` gives either runs `iii / uu` (for `k = 2`), or a flat mixture of letters without a language (`tancedlacrccaems` for `k = 3`, `eniedaosdemi` for `k = 4`).
3. **What exactly this cross cut out and where it points on the wheel:** If the edit `qo + 1e + dy` meant everywhere the same digit *regardless of which stem it sits on*, the reader would not need the wheel `f57v` for decryption at all — it would drop the stem and count only `qo / e / dy`. For the wheel to be necessary for reading and at the same time for *"the wheel gives the carrier stem, the message sits in its edit"* to hold, the carrier stem must give the **starting place on the wheel (`pos(stem)`)** and the edit must say the **relative shift from this stem (`target_place = pos(stem) + shift(edit)`)**: when the next letter lies within ±2–3 places of `k`, the scribe does not have to lift his finger from `qok-` and clicks it only by changing the edit (`qokeeody · qokeody · qokar` → different neighboring letters around `k`, babble arises!), and when it lies elsewhere on the circle, he moves his finger to another carrier stem (`daiin · oteedy · opchedy`).

![One copy of the row of seventeen with the stem k and the steps around it](../images/clanky/stem_shift.jpg)

*The last sentence on the wheel itself: one copy of the row of seventeen straightened from the scan. The stem `k` names place 7 and an edit would say a short step from it. A hypothesis to test, not a finding.*
