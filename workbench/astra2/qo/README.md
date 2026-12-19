# What does the writer know before drawing q?

These experiments use the 68 places of f57v at commit `e56d5b80`.
The [machine register](../../../remotefox/astra/machines.toml) and the
I563–I571 result directories give the starting point. All keys below
are **invented**. No reading of the manuscript has been established.
See [how the two investigations overlap](compare.md) and
[how to repeat the checks](reproduce.md).

[Český souhrn](souhrn.md) · [Návod](CTI-ME.txt) · [13 PDF a samostatné ukázky](out/kolecka.zip)

[The two manuscript pages](out/sedmnact-mist.pdf) give a check on
E22, I7, I61 and I71. Splitting 169 from v, 28 or 30 of the 34
column entries occur somewhere in the repeated row. Only the two
s letters change membership between the two matched readings.
Their separation of 17 is the only literal match between the halves.
[All shifts and the exact controls](out/column_pairs.tsv).

## A two-minute check

Start with [Kam se ztratila otáčka?](out/jedna-otacka.pdf).
After `qotey` and `qol ol` the same wheel shows 33 before d. The
next ordinary d puts it at 61. The whole proposed input word is
identical. The manuscript has dain and daiin. The [calculation](dain.md)
grants arbitrary lengths at q and tests a counter, a separate digit
and a change of motion. Also compare [the four bench spellings](bench.md).
The reader can tolerate a free spelling choice even when the writer
cannot predict it from the word.

On page 8, try [Oresme's three words](dain.md#one-letter-past-a-good-reading).
Start on 34. The initial a in `aut` produces q. The next a in `ad`
produces d. The same key reads `qol ol daiin` back into Latin.
The next source letter and the two earlier manuscript words
independently break the match. [All five hits](out/dain_joins.tsv).

```sh
python3 one_lap.py --trace
python3 one_lap.py --way short
python3 one_echo.py --trace
python3 one_home.py --names esbcofghilmundrta --start 34 --write "aut ut ad alienigenas"
python3 one_choice.py
```

## Try these two discs

Both writers take **one source letter at a time**. Both need the
input word divisions. The only memory carried between strokes is
the position visible at a fixed line. These are different invented
keys. No such red length table has been identified on f57v.

| Try | What is determined by the hand | What breaks |
|---|---|---|
| [Three qokol on f88r.27](out/trikrat-qokol.pdf) | With [one exception at a word opening](gate.md), read the three as qo·k·o·l, q·o·k·o·l and qok·o·l. The [space before or](gate_holdout.md) forces the last cut on this placement. | Adding one split slot removes the forced equality of the fourth input with chol. On f95v1.6 even free lengths fail. |
| [Ella or stella on f66r.55](out/ella-stella.pdf) | Always return 11 to the nail. A difference in word 2 leaves 1 or 33 before word 5, through two identical words. qokeey has four or six inputs. | [Five new fragments fail](lines.md), including f111r.13 at either lshedy or al. The names giving Italian words were fitted. |

```sh
python3 gate_four.py --boccaccio --trace
python3 one_home.py --compare
python3 one_home.py --miss
```

Keeping the disc still at a space differs from the earlier all-stroke
rule below. Check the word openings, carried state and sample in each
note before comparing numbers. The [plans](word_gate_plan.md) record
where the sample changed.

## With the four pink pointers

* [Dare and dire](out/dare-dire.pdf) starts from I586. A rule using only
  the next letter at 3.1 inherits a collision on qokaikar. [Three
  exceptions using two letters](look.md) give a reader at a known start.
  Only one of 1,900 whole even-folio ZL multiword lines works.
* [Hold on a repeated letter](out/podrz-pismeno.pdf) explains how two
  input letters can occupy one movement. [Unrounded centres](hold.md)
  leave a window of 0.0125 degrees for both special contacts.
* [How far can the pointer reach?](out/kam-dosahne-sipka.pdf) The
  [q and f bound](reach.md) applies even if any pointer is available.
  The two neighbouring words on f9v.1 test the other quarter rule too.

[Five Czech sheets on the first pointer](out/ctyri-sipky.pdf)

[An input-driven word start](pointer.md) makes I585 writable without
a list of three changes. It assumes that input spaces are supplied.
[All eleven minimal paths agree for 24 turns](pointer_source.md).
The two matching stretches of Michael Scot require arbitrary extra
settings. There are also two matches in the letter shuffles.

```sh
python3 word_start.py --edges --trace
```

## Start with a human hand

* [The wolf, in Czech](out/al-lupo.pdf). Sheets 2, 7 and 8 give
  a 17-place instrument. A writer with the input `al lupo` touches
  a, l, l, u, f, o in sequence. The agreed spelling folds p into f.
  The line at the top shows b, r, e, o, r, o and b again. The pen
  leaves `k e e d y qo`. A reader can turn the circle back through
  the same sequence of settings by reading forward. The fit to
  [Sacchetti and the failure immediately outside it](wolf.md) explain
  why a grammatical-looking passage is dangerous.
* [When q is compulsory, in Czech](out/kdy-prijde-q.pdf). Sheets 6
  and 7 make two 17-place gauges. The question is whether any fixed
  placement of the marks can avoid writing q too soon. Try the two
  possible starts on `qotedy dokedy dol lkeey` on f84v.13. Both put
  k under the exception line. [Full argument with eight marks](eight.md)
  and [the earlier intervals from q to q](zero.md). These tests need
  no proposed language, source text or names of the input letters.
* [Ad uno ad uno, in Czech](out/ad-uno.pdf). A reader of two successive
  copies of the same input can see different q lengths on the last
  stroke. See [the f66r.54 example](card54.md) and
  [keeping the setting over three entire lines](qor.md).

## How to use the earlier all-stroke disc

Draw a line on a sheet. Set the required sector at the line. To write
a source letter, first check whether it is at the line. If so, write
the exception printed there, starting with q. Otherwise find the marked
copy of the letter and copy its ordinary sign or group. Place a nail on
the **sheet** beside the chosen sector. Keeping the nail still, rotate
the disc until the specified home mark reaches it. Release. A single
home suffices for the wolf. The 68-place examples also use the quarter
visible at the line.

To read, a q selects the sector at the line. This supplies both the
letter and the full exception to consume. For another mark find the
ordinary sector, check that its letter is allowed and use the same
motion. An agreed lookup rule must distinguish overlapping marks.
These examples recover the joined input in the agreed alphabet.
Original spelling, spaces and an unknown first setting remain open.

```sh
python3 finger.py --key wolf
python3 finger.py --key ad
python3 eight.py
python3 eight_hands.py --card B f107v.8
```

## How much survives the neighbours?

* [Four possible returns](out/ctyri-navraty.pdf) and
  [the four-home reader](four_homes.md) explain how the marked copies
  might switch the interpretation of a repeated word. The
  [paragraph test](paragraph.md) grants four readings freely and
  compares 43 books. It includes a contradiction on three short
  stretches of Torrella.
* [Two readings of a whole line](out/dva-klice.pdf) and
  [their limits](line40.md) explain how two overlapping parts of
  Michael Scot can produce the same ten words on f108v.40.
  [Amor and amore](out/amor-amore.pdf) shows the earlier return test.
* [Three lengths for q](out/tri-delky.pdf), [the earlier Kempis
  card](out/servus-tuus.pdf), [what must follow](out/co-musi-cist.pdf)
  and [other experiments and their controls](evidence.md) give the
  previous attempts. The small cards below are specific to those attempts.

## Earlier card with three cuts

For this candidate the writer selects **one letter of the source**.
A stroke can copy one or more signs. The spaces in the demonstration
are for alignment. The reader need not see the cuts between strokes.

Leave the outer disc where the preceding letter put it. Return the
inner disc to 6. At a given outer place one source letter forces a
turn to outer 53, where qokar begins. Another forces a turn to 18.
For the remaining letters a card gives the copy of the input letter
and the sign or signs to take. It needs 17 defaults and 30 changes.
These settings were fitted. There is no evidence for such a card on
the manuscript page.

At 53 the small disc is still in the position reached during the turn.
Use that position to copy q, qo or qok. The reader who sees q can
make the turn to 53 first. This exposes both the input letter and how
much to cross off. Only then return the inner disc to 6. Nothing else
has to remember the cut. In the printed trial positions 13, 14, 31
and 64 take q, position 47 takes qok, and all others take qo.

On [f80v.8, words 5–9](out/ink171_trace.tsv) start on outer 14.

| Input | Strokes | Written | Outer stop |
|---|---|---|---|
| chih | sh · e · o · l | sheol | 12 |
| bsne | qok · ch · d · y | qokchdy | 29 |
| busno | qo · k · ch · d · y | qokchdy | 63 |
| bime | q · o · t · y | qoty | 23 |
| ne | d · y | dy | 28 |

The three b strokes reach inner 47, 30 and 64 in that order. On the
first two the visible word is identical, although the second takes
one extra source letter. In both cases the reader knows where the
first stroke ends before touching k. The preceding word `qokain`
has no literal path on this card. The displayed input is a mechanical
round trip with no demonstrated meaning.

## Why the promising Latin fails

On f78r.7 the folded input `auditseruustuusseruustuus` can give
`qokal otedy qokedy qokedy dal qokedy qokedy`. Nearby in the same
source, a fragment of *dominus nobis ne forte* can give four words
on f78r.15. I selected the source, positions, strokes and card after
seeing both fragments. The neighbouring letters fail, as does the
intervening text. The search kept eleven of seventeen displacements
fixed. Even completing the other six any of 720 ways does not save
the following two much weaker conditions.

* **Before q.** Outer 18 is the k position. In this alphabet e advances
  one place modulo 17, forcing the next q. The text must then be able
  to end in k, ke, ked or kedam immediately before this q. Credit a
  missing left context at each line and drawing, the first q for free,
  and every possible source offset. On f77r and f77v together the
  longest match is [169 of 215](out/edge_order.tsv). The next q is
  f77v.25 word 8, after `sheedy`. Each side separately can pass.
* **After q.** In `qokeedy` the unread part is `okeedy`, `keedy` or
  `eedy`. If each begins from the same state and the reader decodes
  immediately, the very next input letter has at most three choices.
  In [all 159,724,800 placements](out/followers.tsv) on the 28 exact
  words of f108v the minimum is **five**. A possible extra q at the
  uncertain sign does not change it. With k fixed at 18, the 74 shared
  `qokee` and `qoked` beginnings require at least nine. Even ignoring
  order, three letters can cover at most 70 visits in a full window.
  Choosing an unrelated source position and phase on every line
  [lets all 37 relevant lines pass](out/followers_lines.tsv).

Both checks use the order of visits to q, independent of the 30 card
changes. A reset of the angle at a known boundary, a jump to another
place in the source, an alternative plaintext alphabet and a spelling
rule that changes a marker are distinct hypotheses. The line check
grants the first two together. The results here cannot distinguish them.

## What would change the interpretation?

A working reader should carry the same key across neighbouring words
and explain how a person recovers the first setting. For this trial
the marginal column of f66r does not supply such a setting. Predicting
the next unselected line from a visible instruction would be much
stronger evidence than another short fitted phrase. An alternative
worth distinguishing is a visible setting that survives q. If the
reader can see it too, the three suffixes could have more than three
readings. A free choice made in retrospect would give the reader no
way to recover the input.
