# Why the Voynich Manuscript Isn't Random Medieval Gibberish

Whenever someone meets the Voynich manuscript for the first time, the most reasonable skeptical question comes up within five minutes:

> *"Couldn't a 15th-century trickster—or a workshop trying to impress a wealthy buyer—just sit down and invent 240 pages of exotic-looking gibberish?"*

On the surface, it sounds plausible. People make up fake scripts and nonsense words all the time. And if you try to read Voynichese directly *as a plain language*, it really does behave like nonsense—nobody has ever extracted a single verified sentence of cleartext from its roughly 35,000–39,000 words (`35,057` in paragraph text, `39,008` across all loci including labels, I235).

The catch appears the moment you stop squinting at individual words and start **measuring what 35,000 words do together**.

Unaided human gibberish and plain natural prose leave measurable statistical fingerprints. Voynichese breaks away from ordinary European prose while simultaneously obeying strict positional, cross-word, line-level, and page-level constraints across 240 parchment pages—executed fluently with very few scribal corrections.

Here is what the measurements in [Facts (`FACTS.md`)](docs/FACTS.md) actually show, where existing hoax and cipher models stand, and why **"rule-bound nonsense" is the working signature of a 15th-century mechanical cipher**.

---

## 1. Try mashing a keyboard (and what happened when 36 real volunteers tried to invent gibberish)

Suppose you try to invent fake text right now by typing fast or making up syllables out of your head:

```text
aspokdap apokd apods oinasd ad nsapokdas pokaspokd aplasd posad pokasdpok aokmfaspokdas poads pokasdpo
```

Within a single line, `aspokd`, `pokasd`, and `apokd` immediately start echoing next to one another—or, when people consciously try *not* to repeat themselves, they swing the other way and coin an avalanche of one-off strings.

This has been tested directly on real people. In a study by Daniel Gaskell and Claire Bowern (2022, *"Gibberish after all?"*; [Literature](docs/reserse/LITERATURA.md)), volunteers were asked to write meaningless text, and the authors concluded that short human-produced gibberish samples can resemble Voynichese on several word-level metrics. When we re-measure the 36 public samples from their dataset alongside **481 real historical texts** (C9, `docs/FACTS.md`), we use their data to reach a different reading once book-scale and cross-word constraints are included:

- **Vocabulary richness in 150-word windows (C9):** Across the **36 human volunteers**, the share of distinct words scatters widely from **47% to 98%** (median **81%**). **16 of the 36** volunteers do land inside the natural-text band (**57% to 82%**, median **67%** across **481 real texts**), while the other 20 overshoot into heavy repetition or excessive novelty. The **Voynich manuscript** stays inside **57% to 72%** (C9), and its ten most common words cover **20–23%** of the corpus (C4)—right beside period Italian (**20%**), Castilian (**24%**), and Latin (**16%**).
- **Where human gibberish falls short (`docs/FACTS.md`):** On cross-word character boundaries, Gaskell and Bowern's volunteers behave like ordinary prose (**median `73 mbit`**), reaching the strength of Voynich B (**`207 mbit`** on that measure) in **only 3 of 35 people**. And because volunteer samples are only ~100–150 words long ([Word order](docs/pozorovani/poradi_slov.md)), they do not test holding the same structural invariants across 35,000 words, resetting at line breaks (E1), or shifting stroke counts page by page (I202, I219).

![Vocabulary discipline and scribal fluency: Gaskell & Bowern 2022 human gibberish data vs. 481 historical texts and Voynich scribal corrections](images/teorie/not_a_hoax_gibberish.png)

Now add the physical execution on the parchment:

- Paleographer Lisa Fagin Davis identified **five distinct scribes** (Hands 1 through 5; Hands 1–3 write the bulk of the text) collaborating across the codex ([The Scribes](SCRIBES.md)).
- Across **5,225 manuscript loci**, a scan-by-scan audit found **only 3 certain scribal corrections and 13 possible ones**—such as a tiny sign inserted above line `f81v.13`—and **none** changes one ordinary Voynich word into another ordinary word (P35, [Scribal corrections](docs/pozorovani/opravy.md)).

Whatever procedure produced the book, its scribes wrote it down cleanly at calligraphic speed without visible trial-and-error editing on the parchment.

---

## 2. Inside every word: a rigid combination lock and four-station railway

In ordinary European alphabetic writing—Latin, Italian, German, Czech—letters roam fairly freely across the start, middle, and end of a word (`t-r-a`, `a-r-t`, `r-a-t`).

A Voynich word does **not** work like ordinary European spelling. Across the corpus, words snap together from three fixed compartments (`[Prefix] + [Core] + [Ending]`, A4) where individual signs are pinned to specific slots (A1, A3, A7, A12):

![Anatomy of a Voynich word: three rigid positional slots across the corpus](images/teorie/not_a_hoax_word_lock.png)

Look at the measured numbers across the corpus:

- **`q` is locked to position 1:** Out of all words containing `q`, **99.4%** place `q` at the very start (almost always as `qo-`). Middle or end of a word: **0.6%** (A1).
- **`n` and `m` are locked to the end:** `n` stands at the end of its word **98.8%** of the time; `m` **96.2%** of the time (A1). Words ending in `-am` appear **27× more often at the end of a manuscript line** (`135` per thousand line-final words vs. `5` inside a line, A30, E4) than inside a line.
- **At most one tall gallows per word:** Two gallows signs (`k`, `t`, `p`, `f`) occur in the same word only **1%** of the time (so **about 99%** of words carry zero or one gallows, A7; in the script, a gallows can also sit nested inside a `ch` bench as `ckh`, `cth`, `cph`, `cfh`, [The Manuscript](MANUSCRIPT.md), [Catalogue](docs/gramatika/KATALOG.md)).
- **Opposite neighbor laws inside the same slot:** After `k`, the letter `e` follows **39%** of the time in raw EVA; after `p`—another tall gallows in the very same slot—`e` follows **under 1%** of the time (`p` takes `ch` **54%**, `o` **17%**, `a` **12%**, A12). Plain `ch`/`sh` cores stand **99–100%** without a prefix (D3). And runs of `i`-strokes (`ain`, `aiin`, `aiiin`, `air`, `aiir`) are followed **95.4%** of the time by `n` (**85.7%**) or `r` (**9.7%**, I225).
- **Positional rigidity (`0.80`):** Overall positional fixity is **0.80** (A3)—stiffer than ordinary European prose (**0.58–0.71**), matched by Vietnamese (**0.80**) and Sanskrit (**0.81**), and exceeded by Chinese read by syllables (**0.96**).

When you lay the actual parchment signs onto those compartments, the word structure reads like a **one-way four-station railway** with hard neighbor bans ([Grammar synthesis](docs/gramatika/SYNTEZA.md)):

![Visual Grammar Map: four-station word railway and forbidden neighbor moves with real parchment signs](images/teorie/not_a_hoax_grammar_rails.png)

---

## 3. The Seam Paradox—and an X-ray of a real parchment line (`f76v.8`)

Rigid word slots alone could still remind a sceptic of Gordon Rugg's classic **Cardan grille / syllable table** proposal (Rugg 2004; Zandbergen 2021; [Literature](docs/reserse/LITERATURA.md)): *"Maybe the author built a slotted table of prefixes, cores, and endings to assemble plausible-looking words."*

The real squeeze comes from what happens **between neighboring words** inside a line:

![The Seam Paradox: near-zero word-to-word prediction paired with a strong last-sign seam that collapses across every line break](images/teorie/not_a_hoax_seam_paradox.png)

Three measured facts sit right on top of each other here:

1. **Whole Word 1 gives near-zero help in guessing Whole Word 2 (F1, F26).**  
   Across **503 real texts from 84 language groups**, knowing the previous word yields a median **0.250 bits** of information about the next word; the single lowest natural text in that scan is a Sanskrit medical verse at **0.020 bits** (`0.012 bits` in the 83-language C14 set). Voynichese sits below every one of them: **0.005 bits in Voynich B and 0.003 bits in Voynich A** (`0.001–0.002 bits` in the wheel alphabet, F1, I171). And along a paragraph across distances **2 to 24 words**, there is no hidden periodic peak of word linkage either—at most **0.0164 bits** above a seam-preserving null (F26). *(Note: F3 shows that near-zero word gain by itself also occurs in a simulated letter-per-word cipher `0.011` and a self-citation generator `0.000`, so F1 rules out plain unencrypted prose rather than every non-cipher recipe on its own.)*
2. **Yet the *final character* of Word 1 strongly steers the *opening characters* of Word 2 (D1, D2, D5, D7, I171).**  
   Across the space between two words inside a line sits a character seam of **0.24 bits (`245 mbit`) in Voynich B** and **0.13 bits in Voynich A** (D1; `0.24–0.26 bits` in I171). Crucially, the **last character alone** predicts the start of the next word **1.38× better than the entire preceding word** in raw EVA (`1.26×` in A, D5; **1.63–1.65×** in the wheel alphabet, I171), and the seam preference holds even after words that occur only once in the entire manuscript (`qo-` after `-y` is **14% vs. 7%** on hapaxes, D7)! Among natural languages, ordinary texts sit at `0.28–0.58` (phonological rules like ancient Greek movable `-ν` can reach `1.37`, D5); in C14, **6 of 83** languages have a cross-word seam as large as Voynich B, but **0 of 83** have a seam of that size carried by the final character alone.
   - Look at cores starting with **`k`** in the wheel alphabet (I171, recounted on 28 Dec 2026; raw EVA `k`/`t`-merged counts from D2 in brackets):
   - After a word ending in **`-y`** (`shedy`), the next `k`-word takes **`qok-`** (`qokeedy`) **68%** of the time (EVA D2: **59%**).
   - After a word ending in **`-n`** (`daiin`), the next `k`-word takes **`ok-`** (`okeedy`) **67–68%** of the time (EVA D2: **74%**).
   - After a word ending in **`-o`** (`cheo`), the next `k`-word takes **bare `k-`** (`keedy`) **39–54%** (the lower number in the Takahashi transcription) of the time (EVA D2: **53%**).
   - And when a `k`-core word stands completely alone as a drawing label with no preceding word, it defaults to **`ok-` 92% of the time** (D9).
3. **Across every physical line break, that seam collapses (E1).**  
   Inside a line, sign-to-sign linkage across a word space is **247 mbit in Voynich B** and **138 mbit in Voynich A**. Across a line break—from the last word of one line to the first word of the next—it drops to **5 mbit in B** and **4 mbit in A** (E1). In normal Italian prose wrapped into lines, the link continues right across the line break (**67 mbit → 44 mbit**).

You can watch the four-station word grammar and the cross-word seam chaining together directly on a real strip of 15th-century parchment (`f76v`, line 8, Hand 2). Notice two honest details right on this line: first, `ochedy` (Word 2) is one of the `<1%` `o + ch` exceptions to D3; second, the `-y → qok-` seam rule is a strong tendency rather than a 100% deterministic law—here one of the two `k`-words after `-y` takes `qok-` (`sheedy → qokeedy`, **68%** in I171) while the next takes `ok-` (`qokeedy → okeedy`, **29%** in D2). Crucially, `qokeedy` and `okeedy` on the very same line are **not** two different grammatical inflections—they are **one and the same `[k + eedy]` core** wearing different front bumpers ([Grammar synthesis 1.1](docs/gramatika/SYNTEZA.md)):

![X-Ray of real manuscript line f76v.8: six consecutive parchment words decomposed into slot bricks and live seam arrows](images/teorie/not_a_hoax_line_xray.png)

In our working hypothesis ([RemoteFox's theory](remotefox/remotefox_teorie.md)), a stateful mechanical aid—such as concentric rotating rings—explains intuitively *why* a cross-word seam and a newline reset would coexist with near-zero word-to-word prediction: if finishing Word 1 leaves a disc or pointer at a sector that supplies the opening prefix of Word 2 while the core of Word 2 encodes the next fresh piece of input, neighboring words stay unlinked while their touching edges stay coupled, and resetting the aid at the margin cuts the seam at every newline. *(Important caveat: this remains a working hypothesis—no concrete wheel procedure tested so far writes the manuscript, and none of the 74 machines and ciphers we built reproduces such a text all at once; [What is odd](STRANGE.md), `docs/FACTS.md`.)*

---

## 4. Line-position shifts, page-level shifts, and the wheel on `f57v`

Two further large-scale patterns appear across lines and pages:

![Measured line-start vs. line-end shift and page-level state shift, alongside natural language and modern vs. 15th-century cipher regimes](images/teorie/not_a_hoax_drift_and_cipher.png)

- **Shift between the start and end of a line (I95, I96):** Across all three main hands (Hands 1–3), the share of `a`-family words (`aiin`, `ar`, `al`) rises from **33%** at the first word of a line to **52%** at the second-to-last word (I95), while the share of `t` among `k`/`t` gallows rises from **27%** at the second word to **38%** near the end of the line (I96)—and both drop back to **33%** and **27%** on the next line. *(Reservation noted in I95: against a null model that holds each word's position in the line fixed, `z = −2.0` to `+0.9`, so this measurement shows a dependence on **place in the line** rather than a cumulative walk carried by the preceding words.)*
- **The wheel drawn on folio `f57v`:** Folio **`f57v`** carries a four-ring circular diagram whose **second ring** (inside an outer ring of words and mark groups) repeats a **row of 17 signs four times in a row** (68 places, with ring 4 carrying the same 17 signs once in another order; [RemoteFox's theory](remotefox/remotefox_teorie.md), [Folio f57v as a Cipher Machine](remotefox/remotefox_f57v_cipher_machine.md)). Moreover, 12 of 14 mark-and-word groups on rings 1 and 3 match the manuscript's cross-word seam pairs (`p ≈ 0.004–0.015`, I90).
- **Page-by-page stroke shifts (I202, I219, I220):** Even when holding the consonant skeleton of a word fixed, the number of `e`-strokes shifts systematically by page across all three main hands (`z = 9.9 / 11.0 / 10.3`, with no extra coupling between neighboring words on the same page, I219). In **Hands 2 and 3**, the number of `i`-strokes in the `a`-family (`ain` vs. `aiin` vs. `aiiin`) shifts even more strongly by page (`z = 31.8` and `49.1`, while **Hand 1 at `z = 3.1` is undecided**, I220). In I202, adjacent pages show a post hoc autocorrelation of **`r(1) = +0.31 / +0.38 / +0.40`** across Hands 1 / 2 / 3 that fades to **`r(16) ≈ 0`** sixteen pages away—consistent with a per-page setting nudged by a small step from page to page.

---

## 5. "Looked at as a language, it's super-complicated nonsense!" — Yes: that is what ciphertext *is*

At this point, people often look at all those fussy rules—*what sign may follow what, `k + e` at 39% vs. `p + e` under 1%, where benched gallows sit, how many `i` strokes go into `aiin`, prefixes steered by the previous word's last letter while word-to-word gain stays at `0.003–0.005 bits`*—and say:

> *"See?! Looked at as a language, that is completely insane, rule-obsessed nonsense! No real human language works like that!"*

**And they are 100% right.** Read directly *as an unencrypted natural language*, Voynichese makes no linguistic sense—it is morphology without syntax ([Grammar synthesis](docs/gramatika/SYNTEZA.md)), governed by strict local and positional rules.

Which is also, **by definition, what a nontrivial cipher tries to do to plaintext**.

When you encipher a message, the output is **ciphertext**: its whole purpose is to break up recognizable sentence flow so an outsider can no longer predict the next word from the previous one.

| Regime | Rigid local / positional rules? | Do whole words predict neighboring words? | What an outsider sees |
| :--- | :--- | :--- | :--- |
| **Plain natural language** | Moderate (normal spelling & morphology) | **Yes — strongly** (median `0.250 bits`, F1) | Readable sentences; `0 of 503` texts match two hard Voynich properties at once (C12, C14, C16, C17) |
| **Tested generators (74 machines/ciphers & volunteer gibberish)** | Partial (can match slot tables or vocabulary windows separately) | Near-zero in copying generators (F3), but **miss the full bundle** | Volunteer seams median `73 mbit` vs. B `207 mbit`; none of the 74 machines/ciphers writes such a text ([What is odd](STRANGE.md)) |
| **Modern cipher (AES / One-Time Pad)** | **None visible** (flat white noise) | **Zero** (`0.000 bits`) | Featureless randomness — **impossible to reverse-engineer the device from ciphertext alone** |
| **15th-century mechanical cipher (working Voynich hypothesis)** | **High** (slot lock, last-sign seam, line reset, page-level shift) | **Near zero** (`0.003–0.005 bits`, F1; `≤ 0.0164` out to lag 24, F26) | **"Rule-bound nonsense"** — hides sentence order, but leaks mechanical structure |

By **modern** cryptographic standards, leaking visible structure—fixed character slots, a `247 mbit` cross-word seam, a newline reset to `4–5 mbit`, and page-by-page stroke shifts—is a cryptographic **weakness**. Modern ciphers are engineered to hide every trace of structure.

By **1420s** standards, however—when European diplomatic ciphers were still primarily monoalphabetic substitutions augmented with homophones, nomenclators, and nulls—flattening word-to-word predictability to `0.003–0.005 bits` across 35,000 handwritten words would be remarkably effective.

And for anyone trying to crack it today, **that leaked structure is our reverse-engineering handle**. You cannot reverse-engineer white noise; you *can* test concrete 15th-century procedures against the exact tracks left across 5,225 lines of parchment.

---

## Summary: what we know, and what remains open

- **Have we read the plaintext or proved the exact wheel procedure yet?** No—zero verified words of cleartext so far, and none of the concrete wheel-reading procedures tested to date (including our latest distributed trials) passes the blind decryption controls yet ([Introduction](INTRO.md), [Where we are](docs/STATUS.md)).
- **What must any serious hoax or cipher explanation account for?** It cannot just match Zipf's law or 150-word vocabulary windows in isolation. It would have to account simultaneously for vocabulary discipline (C9), the positional slot grammar (A1, A3, A7, A12), the last-character seam (D1, D5, I171) collapsing to `4–5 mbit` across line ends (E1), the line-position profile (I95, I96), the page-level `e` and `i` shifts (I202, I219, I220), and fluent execution with `3` certain (`+13` possible) corrections (P35). We have not found a non-cipher procedure that satisfies them together.
- **Where to dig deeper next:**
  - **[Folio f57v as a Cipher Machine (Illustrated)](remotefox/remotefox_f57v_cipher_machine.md)** — scans of the four-ring wheel on `f57v`, step-by-step diagrams of the working hypothesis, and the margin signs on `f66r`.
  - **[What Is Odd About the Manuscript](STRANGE.md)**, **[Properties on One Page](PROPERTIES.md)**, and **[Grammar Synthesis](docs/gramatika/SYNTEZA.md)** — the broader paradoxes and positional grammar without heavy jargon.
  - **[Facts (`FACTS.md`)](docs/FACTS.md)** — every measurement cited above (C4, C9, C12, C14, C16, C17, F1, F3, F26, A1, A3, A4, A7, A12, A30, D1, D2, D3, D5, D7, D9, E1, E3, E4, G11, P35, I90, I95, I96, I171, I202, I219, I220, I225, I235) with corpus controls, caveats, and scripts.
