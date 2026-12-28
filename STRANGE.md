# What is odd about the manuscript

The Voynich manuscript looks like a book: about 240 pages, plants, stars, bathing women, and some 39,000 words in a script nobody reads. Every time someone measures it, it looks like a language, then like a cipher, then like nonsense, and each time it refuses to be any of them. This page is a short tour of the oddities. The numbers come from our own measurements; the details, the checks and the scripts are in [Properties](PROPERTIES.md) and the [measurement tables](docs/FACTS.md).

![Seventeen signs of the circle f57v in four passes](images/znacky/f57v_rada_17x4.jpg)

## It looks like a language, but

- **Words, but no sentences.** The vocabulary is rich and open, and a word carries about as much information as a word of a real language. But the word before tells you nothing about the word after. Of 503 real texts we measured, even the weakest carries ten times more from one word to the next.
- **Nothing repeats.** In real texts the same four words in a row come back often, typically 87 times per thousand. In the manuscript almost never: 0 to 5 per thousand.
- **Neighbours are near-copies.** Words next to each other often differ by a sign or two: `qokeey qokey qokeed`. Whole phrases never repeat, but words keep echoing the one beside them.
- **A page has no topic.** In a book about plants and stars you would expect the words of a section to belong to it. Here they hardly do: words keep to their section barely more than if they were dealt at random.
- **The same label on different things.** The word `otedy` stands beside a figure in the zodiac, a woman in a bath and a pipe of water. Most labels that occur more than once name things that have nothing in common.

## It looks like a cipher, but

- **A sign carries too little.** A sign of the manuscript carries 2.2 to 2.6 bits. Of 503 texts only classical Chinese written by syllables carries as little; every other text starts at 2.7. A simple cipher keeps the information of the language it hides; this one has less.
- **No simple substitution breaks it.** Our cracker of letter-for-letter substitution breaks all 463 test texts in every language we gave it. The manuscript it breaks in none.
- **No key, no period.** A cipher with a repeating key leaves a rhythm in the text. We looked for one in many ways and found none.
- **Words are built like Lego.** Almost every word is a front, a core and an end, and each sign has its fixed place in the word, far more rigidly than in any language.

## It looks like nonsense, but

- **People cannot fake it.** Try typing gibberish fast and it starts echoing itself (`aspokd apokd pokasd`), or, if you try not to repeat, it turns into a flood of one-off strings. When 36 volunteers wrote invented text for a study by Gaskell and Bowern (2022), only 16 of them stayed in the range of real texts in how often words repeat; the manuscript stays there over all its pages, and its ten most common words cover a fifth of the text, as in Italian or Latin. More in [Why it is not a random hoax](NOT_A_HOAX.md).
- **Human gibberish has no seam.** In the volunteers' texts the end of a word says no more about the start of the next than in ordinary prose; only 3 of 35 reach the strength the manuscript has.
- **A combination lock inside every word.** `q` stands at the start in 99.4 % of the words that have it, and 99 % of the words have at most one tall sign. Nobody making things up keeps rules like that for 39,000 words.
- **Five scribes, one set of rules.** At least five hands wrote it, and all keep the same fine rules: `q` stands at the start of a word in 99 to 100 % of cases, `n` at the end in 98.7 to 100 %.
- **Almost no corrections.** In some 5,000 lines there are only three certain corrections by a scribe. Whoever invents or copies a meaningless text makes mistakes; these scribes hardly did.
- **The end of a word decides the start of the next.** The last sign of a word predicts how the next word begins, and it does so better than the whole word does. Of 83 languages only two come close, and only because their script writes syllables.
- **And it stops at the end of a line.** Across a line break that link vanishes completely, as if every line were written on its own.

## What has no counterpart

- **The line is a unit.** A quarter of the lines start with an extra sign that does not belong to the first word. Some endings live almost only at the end of a line: words in `-am` are 27 times more frequent there than inside.
- **After a drawing it starts again.** When a plant interrupts a line, the word after the drawing begins like the first word of a new line.
- **Where writing stops, words change.** At the end of a line, before a drawing and at the end of a paragraph, words with a run of `e` (`-edy`, `-eey`) become half as frequent, and words with the tall signs become rarer.
- **Two "languages" that are one.** The book has two dialects, A and B, with different words and spelling. Measured, they are at least as close to each other as two works in one real language.
- **The page sets the words.** How many `e` and `i` stand in the words changes from page to page, and neighbouring pages are alike, as if something had been set for each page and moved a little for the next.
- **A wheel of signs.** On f57v stand concentric rings of single signs, seventeen signs four times around (the picture above). We take the wheel as the tool the text was written with, and look for how it was used.

## Altogether

No real text we measured has the hard properties of the manuscript at once. We tried 197 families of machines and ciphers, among them more than a million programs of the wheel, and the lab added 195 more runs; none writes a text like it. Whatever made it was not an ordinary language, not a simple cipher and not careless nonsense.

## The human side

RemoteFox's objections from the debate of 3 and 4 Oct. They are not measurements, but every explanation must satisfy them. They follow from the [considerations outside measurement](docs/archiv/HYPOTHESES_2026-10-29.md#considerations-outside-measurement) and from the section [Execution](docs/archiv/SIFRA_2026-10-13.md#provedeni).

- **Rules for a few pages.** A description of the word shape, the seam, the line and the sheet takes several pages. In the fifteenth century even the constitution of a state did not have that many rules. Who would invent them and why?
- **Five people kept them.** You cannot teach five scribes an invented language so that they do not err. And a scribe who copies a table in which he sees no sense errs more, not less.
- **There were no good ciphers then.** All period ciphers are broken easily today. For this one to resist, somebody would have had to design it against analyses that arose hundreds of years later.
- **A cipher must be readable.** What cannot be read back quickly, neither the writer nor the addressee will use. For a serious matter it tolerates slow reading, but not deciphering onto a paper that then lies there.
- **The pictures are open.** Whoever hides a text usually does not show what it is about. Here it is visible that it is about plants, baths and stars; hidden is only what is said about them.
- **Nobody watched the rules, and yet they hold.** Composing words by a prescription is, without a computer, mechanical work on paper. In it one errs, nobody sees the errors and they are not easy to verify. And there was no reason to try: for hundreds of years nobody would tell the difference from a roll of dice. The rules that hold the text could thus not have been kept consciously. They must fall out of the procedure by themselves, as a side effect: of a language, of a habit of the hand, or of an aid.
- **Chance would look different.** A text that arose without rules would have lots of errors and no structure. This one has structure everywhere and almost no errors.

### The book shows its tool

RemoteFox reads f57v together with f66r as the device and an example of its use ([Folio f57v as a cipher machine](remotefox/remotefox_f57v_cipher_machine.md)). What on the parchment points that way:

- **Made for a hand, not a protractor.** The row of 17 signs stands four times around the wheel. Hand-drawn quarters are not equal, so turning a disc to a named sign works where an angle would not.
- **Five signs that never write words.** Five signs of the row (`v`, `169v`, `170`, `171`, `172`) never stand in an ordinary word of the book. On a cipher wheel those are what you set, not what you write.
- **One deliberate difference.** The four copies of the row are identical except at place 9: `f` in the first two quarters, `p` in the other two.
- **One `q` for the whole book.** The wheel has `q` exactly once, in `qokar` on the outer ring, and 13.9 % of the words of the book start with it.
- **The wheel speaks the book's edges.** The signs of the wheel are the ones the book writes at the edges of words and lines, 21 of 23 kinds.
- **The manual is on the same sheet.** f66r, the other half of the same parchment sheet, has a column in its margin written with the wheel's own signs; `169` and `172` stand nowhere else in the book.

![The wheel on f57v with our transcription above each ring: words in blue, single marks in red, signs found only on the wheel in violet](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

## Where next

- What the text does, in detail and with numbers: [Properties](PROPERTIES.md).
- Every theory with its state: [Theories](docs/HYPOTHESES.md).
- What we do now: [Where we are](docs/STATUS.md).
- All the numbers: [measurement tables](docs/FACTS.md).
