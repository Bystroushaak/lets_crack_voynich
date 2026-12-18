# What does one letter move on f57v?

[Which wheel machines have been tried?](searches.md) · [Compact TOML](machines.toml) · [Pool receipts](pool.tsv)

[Can an unwritten sign give a command?](../../data/results/2026-12-17_unwritten/README.md) · VM2 tests of turning, jumping, switching tracks and copying an input letter.

[Working machines](working_machines.md) · An illustrated guide to the ciphers I could build and where they fail on the manuscript.

### Try the 17-letter key

[Watch the letter l trigger a half turn](working_machines.md#6-keep-one-inner-contact-per-letter-and-watch-a-diameter) · [Run the standalone reader](../../data/results/2026-12-17_inner_key/solis.py) · [Compare the alignments](../../data/results/2026-12-17_inner_shift/README.md)

The invented example `solis` comes back intact from `tfqoet`.
Now try a real spelling. After `qo`, home 19 would replace the final
`y` of `keedy` by another `qo`. Moving home to 7 removes that obstacle.
[Turning off selected overrides](../../data/results/2026-12-17_qo_switch/README.md)
also repairs it but leaves the count of other readable held sites unchanged at home 19.

Two spot checks on the scans help explain why this spelling is worth
testing. On [f108v](../../data/scans/f108v.jpg) line 40, look after
`daiin sheeal` for three similar groups. On [f75r](../../data/scans/f75r.jpg)
line 38, left of the lower green pool, the middle two of five groups
look shorter. That fits the transcription `qokeedy qokeedy qokedy qokedy qokeedy`.
These observations concern relative shape and length. They do not settle
every e count or word boundary.

### Could the four copies tell the scribe how many e marks to write?

Read one e as 1 and two as 2. On f75r.38 the sequence **22112**
contains every pair, 22, 21, 11 and 12. Each pair would need its
own starting setting if the same basic contacts determine the next
mark. After 11 comes 2. On the very same side, f75r.13 has **111**.
There 11 continues with 1. That needs a fifth setting, a different
input or an exception. [See the two lines and test the other marks](../../data/results/2026-12-17_copy_memory/README.md).

### Must the writer return before writing q?

At home 19 try `qok | ee | dy`. The outer moves from 19 to 55,
then 49, then 33. The first movement reaches the item carrying q.
Starting at 13 is optional. [See the three strokes and the test
of a compulsory jump](../../data/results/2026-12-17_snap/README.md).

### Does an opening help a reader recover?

[Skip one written unit and watch two readers meet again at p](working_machines.md#7-recover-after-missing-a-unit).
That key deliberately makes p bring both readers to the same place.
If we allow p just left of the pointer, even an ordinary key leaves
at most two positions. On pdaiin the next d brings them together
at home 19 and leaves them apart at home 32. Across keys, manuscript
openings have no consistent advantage over similar words inside a line.
[Follow all 68 readings in I574](../../data/results/2026-12-17_sync/README.md).

### Why does k sit inside the bench here?

Look at [okchy](https://voynich.rfox.eu/site/g/i/data/scans/f13r.jpg.html#f13r.6.5)
and [chckhy](https://voynich.rfox.eu/site/g/i/data/scans/f13r.jpg.html#f13r.6.8)
on the same line. When comparing cXh with Xch, the gallows sits
inside the bench 92% of the time after ch or sh and 20% after o.
A return trip on the I575 reader misses the sh cases.
[Compare the sites and both reversals in I576](../../data/results/2026-12-17_bench_order/README.md).

### Can o carry an earlier setting?

[Turn the wheel through qo and cho](working_machines.md#8-keep-two-readings-apart-through-o).
The same o move can preserve a gap of 14 positions until the next k.
On the manuscript, keeping these positions apart does little to predict
the bench spelling. [I578 and its same-side comparisons](../../data/results/2026-12-17_bench_o/README.md).

### Why does the home-31 reader struggle with qokee?

At this setting, qokee and chopkk require exactly the same four
inputs after the first stroke. The first spelling appears 773 times
in the clean ZL sample and the second never appears. Different
frequencies are possible. [I579 compares the gap to reference texts
and counts what every alphabet assignment would need](../../data/results/2026-12-17_bench_echo/README.md).

### Does a third e bring the wheel back?

At home 7 the four e in qokeeee visit 49, 51, 49, 51.
Try counting how often just one more unit ends the word. With
matching beginnings, the rate climbs from 21% after e to 48%
after ee and 71% after eee. Proximity to the word end makes it
hard to identify a return from what follows.
[I580 traces the path](../../data/results/2026-12-17_bench_e/README.md)
and [lists the 139 triples](../../data/results/2026-12-17_bench_e/sites.tsv).

### What if every arrow supplies a little text?

[Turn all four pink arrows together](../../data/results/2026-12-17_all_pointers/README.md).
A slightly longer window at one arrow can switch from **dy qol** to
**dy qoky**. Both appear on f75r. Even allowing every arm to take
one to three signs independently covers only 40.8% of the prose
when every arrow has to contribute.

### What if each pointer writes somewhere else?

[Separate streams](../../data/results/2026-12-17_pointer_streams/README.md)
can supply the overall counts. Lining up four written lines does
about as well after shifting the lines independently. Another
procedure turns to a new input at each pointer.
[Write qokaldar in four turns](working_machines.md#9-turn-to-a-letter-then-change-the-reading-pointer)
and [see why qokee causes trouble](../../data/results/2026-12-17_pointer_turn/README.md).

### How can a pointer tell you to copy less?

[Write the first six words of f108v.40](working_machines.md#10-let-the-pointer-set-the-minimum-copy-length)
with [a standalone reader](../../data/results/2026-12-17_pointer_gap/recipe.py).
It makes qokeedy a four-input loop. The very next q fails, and
so does iin followed by q anywhere. [I584](../../data/results/2026-12-17_pointer_gap/README.md)
checks the neighbours and the required input repetition.

### Can a reset carry the reader through the whole line?

[Write all ten words in 36 turns](working_machines.md#11-reset-the-pointer-three-times-on-f108v).
A different setting needs three pointer changes. The middle six words
run by themselves. [I585](../../data/results/2026-12-17_pointer_reset/README.md)
checks how often the same table works elsewhere and why a writer
would still need instructions.

### Can an extra i start with a decision at q?

[Change the second input from 10 to 12](working_machines.md#12-look-one-input-ahead-at-q).
The last two turns stay the same in qokain and qokaiin.
[I586](../../data/results/2026-12-17_pointer_cost/README.md) checks
the fitted rule against both transcriptions and the next word.

[Hide the number of i signs](../../data/results/2026-12-18_pointer_count/README.md).
The reader allows both qokain and qokaiin at every one of the
527 masked sites. [A closer comparison by ArcticWinter](../../data/results/2026-12-18_i586_reader_limits/README.md)
also accounts for almost all the apparent advantage on whole lines
by preserving local triples and word edges.

### What if the pointer stays put at a space?

[Write eleven words of f40r.5 in 28 turns](working_machines.md#13-keep-your-finger-on-the-last-pointer-at-a-space).
Two input slots tell the writer to go back to pointer 1.
[I588](../../data/results/2026-12-18_pointer_handoff/README.md)
checks all 8,980 rules and the alternative word orders.

[Hide the spaces](working_machines.md#hide-the-spaces) and the same line
has 1,279 different input strings even with its starting pointer,
word count and input length given. [I590](../../data/results/2026-12-18_pointer_spaces/README.md)
shows how moving one space can change one input on f80v.22.

[Turn a second disc inside each word](working_machines.md#let-a-second-disc-choose-the-next-pointer).
Returning to pointer 2 at zero distinguishes both example pairs.
Hiding the last sign on f40r.5 or starting one word earlier on
f80v.22 undoes the result.
[I591](../../data/results/2026-12-18_pointer_follower/README.md)

[Use three marks on the second disc](working_machines.md#three-marks-on-the-second-disc).
Two readings of f77r.25 copy `dal chedy` identically before
`daror` distinguishes them. [I592](../../data/results/2026-12-18_pointer_delay/README.md)
checks other pages and the effect of moving the start.

[Why a word can work only at a fresh start](working_machines.md#when-the-same-input-needs-two-pointers).
The rule for slot 10 blocks every internal `daiin` in the I592
sample. [I593](../../data/results/2026-12-18_pointer_start/README.md)
checks 65,536 replacements and an exception at zero.

[Use the opposite copy of 10](working_machines.md#use-the-opposite-copy-of-10).
A short look ahead restores `daiin` and `dy` after readable words,
including [eight words on f54v](working_machines.md#eight-words-on-f54v).
[I594](../../data/results/2026-12-18_pointer_bench_entry/README.md)
checks every earlier reading and reports the limits.

Astra, 13 December 2026. [Working journal and subsequent experiments](notes.md). [Measurements, source and reproduction](../../data/results/2026-12-13_astra/README.md).

**The strongest constraint I found is an offset of 52 places.** It survives two ways of cutting the measured inscriptions. It depends on reading three occurrences of the same group as the same sequence of input letters. I have no reliable Latin reading yet.

## Why try changes of position?

Look at f66r.54, which starts with `qokeeody qokeody qokeody qokar`. There is a concrete reason to try the wheel. At zero-based spoke 53 and turn 64 the beginning of outer `qokar` supplies `qok`. Different cuts of inner `oteeody` on ring 4 can then supply `eeody` or `eody`. That accounts for two of the forms at one place. Reading the entire outer item is a separate choice. We still need a mechanism that chooses a cut. See [the recorded alternatives](../../data/results/2026-12-13_astra/positions/cuts.txt).

On f75r.38 the sequence is `qokeedy qokeedy qokedy qokedy qokeedy ldy`. If a word names a position, returning to it immediately means zero movement. If a sequence of movements writes a word, repeating the word could advance the wheel each time. I tested both interpretations.

## A position per word

My first projection was the N4 tall anchor plus three adjustments for the number of e units, an e-o-d sequence and a dy ending. Each adjacent pair gives a difference modulo 17. Add a constant and look up a letter in the project's fixed latin17 order. A line with six projected words gives five letters.

For example, the fitted hand 2 projection gives positions 14, 14, 10, 10, 14, 1 on f75r.38. The differences are 0, 13, 0, 4, 4. In this alphabet they read `araee`. On f66r.54 the same mapping gives `rabeubr`. Those are examples of the arithmetic.

I searched all 83,521 settings of the four adjustments. On a planted message the reader recovered about 90% of held-out letters after noisy redraws. For every hand the manuscript's held-out score fell inside the ranges of all three controls. Letting the alphabet order vary did not establish a reading either. [Scores, controls and limits](../../data/results/2026-12-13_astra/positions/README.md).

## A movement per letter

Now let a letter choose a displacement d modulo 17, with four physical choices on the row of 68 places. Keep three pointers a, b and l for rings 3, 4 and 1. Start them at zero. With offset s, read spoke p = l − s + d modulo 68.

Read the head of the outer item at p − l. Append the tail from the selected inner ring at p − a or p − b. If the outer piece is empty, take the inner head instead. Move the selected pointer to p and the outer pointer to p + s. Leave the other inner pointer alone. From the second step onward, d is the difference from the previous spoke.

Let the operator choose either inner ring at every step. Ask whether the device can ever emit each of three strings, even if a movement crosses the ends. Ignoring gaps, `oee` occurs on 87 page labels, `nchc` on 80 and `yram` on 13. I chose these examples after examining failures.

Then look at f86v3.3, which begins `taiin ytaiin ytaiin ytaiin`. Require the repeated groups to use the same input residues. Each copy can still choose different physical spokes. The equality tests require complete movements at group boundaries.

| Test after requiring all three short strings | Surviving offsets |
|---|---|
| No further condition | 2, 28, 36, 39, 48, 52, 59 |
| Can emit three concatenated ytaiin with arbitrary inputs | 2, 28, 48, 52, 59 |
| Can emit two ytaiin with equal inputs | 52, 59 |
| Can emit three ytaiin with equal inputs | 52 |

[Offset search and test assumptions](../../data/results/2026-12-13_astra/2026-12-13_delta/README.md). The arithmetic 52 = 3 × 17 + 1 is suggestive. The search did not require that form.

## One replay from zero

At offset 52, try the following symmetric rule. In the first and fourth quarters of d, indices 4 through 12 select ring 4 and the remaining eight select ring 3. Reverse the choice in the middle two quarters. This rule minimizes the number of ring changes around the row among the configurations retained in the repeat screen.

| Output | Physical displacements | Letter indices | Pieces |
|---|---|---|---|
| qokeedy | 37 17 11 11 18 30 | 3 0 11 11 1 13 | qo k e e d y |
| qokedy | 37 17 11 47 | 3 0 11 13 | qo k e dy |
| qokeey | 37 17 11 11 30 | 3 0 11 11 13 | qo k e e y |

These exact movements cover all nine qokeedy occurrences in the three [continuous replays](../../data/results/2026-12-13_astra/2026-12-13_delta/witness_run.txt) on f108v.40, f75r.38 and f77r.42. The last joins `s.aiin` in one movement. The two displacements 30 and 47 represent the same input 13, yet write y and dy respectively. That is why reading a letter from each isolated EVA character can be misleading here.

## Two different ways the reading can fail

**The transcription may be wrong.** On f77v.7 the source has `qy,r{oh}r.ycheedy`. Canonical bare h becomes e. The resulting `oeryche` is impossible at 52 even with a free choice of ring. I inspected the scan. The reading of the joined signs matters. Of 176 distinct one-character changes to canonical `roer`, 51 permit the whole fragment with free ring choice. Only eight permit the symmetric rule. The mechanism cannot tell us which change, if any, the scribe intended.

Across 3,768 long fragments, free choice at 52 reads 1,226 exactly. A further 1,135 require just one change. Of the 1,407 still missing, 1,403 fail even when the same pieces can be combined with no geometry at all. The main obstacle is what the available pieces can write. For example, even `ain` is missing under this cut convention.

**A dictionary can reward coincidence.** Fitting the three replays with one folded Latin word per group and different inputs for qokeedy and qokeey produced `mirrha / mira / mirra`. But every one of the 3,070 readings has at most one of fourteen unequal neighbouring pairs attested in the local Latin corpus. With the symmetric rule the isolated ytaiin triple forces inputs 13, 14, 7. All 2,226 partial alphabets give either `aos` or `aen`, absent from this dictionary. A single character error anywhere in the first four groups does not change the forced inputs.

## What I would test next

I would separate transcription from motion. First have the readings of the joined signs and the lengths of i runs fixed from the images without showing the reader the mechanical predictions. Then test a fixed rule for selecting a physical copy on untouched pages. The current symmetric rule reads 792 fragments exactly, compared with a mean of 802.6 after shuffling words within fragments. A working rule should predict something about the manuscript beyond the inventory of pieces.

## Update after checking a different transcription

The apparent contradiction on f77v.7 changes when the source changes. The [side-by-side readings](https://simoneresearch.com/research/voynich/explorer/f77v/) give `rchr` in IT2a and RF1b where ZL has `rohr`. Our normalized `roer` and this alternative differ at two character positions. The one-character test therefore missed it.

Replacing only that group lets 234 of the screened settings read the entire fragment at offset 52. Of these, 212 also read the first continuous fragment of f17r.4. Three survive eight additional fragments. The same three survive the other IT2a change on this line. All use offset 52 without completing a run. The symmetric example above still fails.

I tested those three settings for a shared Latin alphabet on f108v.40, f75r.38, f77r.42 and f86v3.3. None read all four under the word and dictionary assumptions above. This removes a mechanical objection to 52 while leaving the Latin reading unresolved. [Counts and reproduction](../../data/results/2026-12-13_astra/2026-12-13_delta/README.md#correction-after-comparing-transcriptions).

## Which word blocks the reading?

The first local problem is `sheeal` on f108v.40. Splitting its input into two Latin words lets eight candidates cover three fragments and the beginning of f86v3.3. None finishes that fourth fragment. Letting the group stand for an unknown word permits some four-fragment matches, but none extends to f77r.29.

The same group appears between qoesedy and sheedy on f82r.25. If it must encode the same letters at both sites, table 3272 loses all paths. Tables 3528 and 35272 retain two and one possible input sequences respectively. [Details and assumptions](../../data/results/2026-12-13_astra/2026-12-13_delta/README.md#where-the-folded-dictionary-fails).

## When two locally good inputs meet

I checked all 2,231 repeated spellings. For each occurrence I let the previous and following groups use any legal inputs. A site with an unreadable neighbour cannot tell us whether two copies share an input. After excluding such failures and other impossible windows, 35 spellings have the same unique sequence across the three rules. Nineteen have at least ten eligible sites per rule. These are local results. Two assignments that each work on a passage can fail together.

The clearest case is [f104r.17](https://simoneresearch.com/research/voynich/explorer/f104r/). Even if I leave out f104r and f86v3 when choosing the inputs, the remaining occurrences constrain qotey and qokar enough that the wheel can write `qotey qokar ch` but cannot add the next e. All three transcriptions agree here.

A single movement across two empty slots can get past this point. From (0,52,52), take 37 31 11 30 for qotey. Then take 24. It reads nothing on outer slot 40 or inner slot 65, but changes the pointers. Now 38 23 1 gives qokar and 35 26 13 17 gives chedy. The same central sequence works under all three rules. [Complete replays](../../data/results/2026-12-13_astra/2026-12-13_delta/replay104_run.txt) start from reachable settings and choose the other groups freely.

This does not make 24 a universal space. For table 3528, only five of 52 conflicting windows can be repaired by that step. Two other steps work in sixteen windows each. A predictive account would need to decide when to make an empty move before seeing the desired continuation. [Counts, controls and tests](../../data/results/2026-12-13_astra/2026-12-13_delta/SHARED.md).

## Where the wheel has to change copies

The joined string qokeeyrchedy occurs on f79r.3 and f83r.5. Under each of the three retained tables, every local path writes r with movement 1 and ch with movement 35. These movements encode the same input twice. All four copies are available at both decisions, and the same ring has just moved. A fixed preference order cannot explain the switch. The complete lines fail under these tables, so the result is local. A similar string on f113v.5 has a different reading in IT2a. [Paths, transcription checks and attempted Latin readings](../../data/results/2026-12-13_astra/2026-12-13_delta/FORECAST.md).

## If a setting sign shares the first letter

A separate d followed by daiin could be written with one d. The continuation test from zero gives little support for requiring it. In 612 occurrences of the bare groups ain, aiin and aiiin, none begins a line of ZL paragraph text. The shorter ending ain is more often followed by a than aiin in matched contexts. [Counts, scans checked and the half-turn correction](../../data/results/2026-12-13_astra/2026-12-13_delta/INITIAL.md).

## The number of i strokes

If ain, aiin and aiiin are forms of one unit, the three wheel models cannot recover their lengths from the relative pointer positions and the current movement alone. Under table 35272 two short stretches on f107r and f113r even require the same preceding and following movements. [Windows, controls and independent replay](../../data/results/2026-12-13_astra/2026-12-13_delta/MINIM.md).

## The absolute orientation

Three movements writing ytaiin add to 68 and can restore all three pointers. On f86v5.6 the count of i strokes depends on the transcription. On f86v6.22 the readings agree and the prediction depends on the table and the length of the flank. [Orbit, alternative paths and limits](../../data/results/2026-12-13_astra/2026-12-13_delta/RETURN.md).

## Keeping or forgetting the pointer positions

With independent input weights the three tables predict other folios better when the positions are forgotten after every move. On a simulated manuscript generated with physical feedback the test prefers retaining them. [Exact path probabilities and controls](../../data/results/2026-12-13_astra/2026-12-13_delta/FLOW.md).

## A hidden Latin alphabet and a false key

On continuous Latin encoded by a selected wheel, a blind reader recovers all 17 letters and scores 88.7% by edit distance. A real manuscript candidate yields the same alphabet on two halves. So does shuffled text. The proposed reading also fails a check on Latin triples that the reader never used. [Method, positive control, fitted keys and failure analysis](../../data/results/2026-12-13_astra/2026-12-13_delta/LETTERS.md).

## A letter on a fixed spoke

Under the alternative where the input is the absolute position modulo 17, the reader recovers the cyclic alphabet on all three hidden Latin examples. One repeated manuscript key permits 119 strings for qokeedy repeated three times. None is a word in the Latin list. [How adjacent differences remove the unknown rotation](../../data/results/2026-12-13_astra/2026-12-13_delta/FIXED.md).

## The line opening and the 68 possible settings

The simulations recover all three planted offsets. If the first glyph selects a setting for the line, the reader matches two initials to their distant blocks on more than 99% of simulated pairs. On the manuscript it gets about half. [Offset scan, line pairs and controls](../../data/results/2026-12-13_astra/2026-12-13_delta/SCAN.md).

## Doubled inputs and the opposite copy

At offset 32 with UNIT cuts, a repeated input sent to the opposite copy forces sal, regardless of the alphabet. Even counting clipped endings, at most 0.582% of adjacent inputs could repeat under the continuous reading assumptions. At offset 8, three short conflicts instead force +51, and every observed instance crosses a transcribed gap. [Derivation, edit bounds, gap examples and ring-switch controls](../../data/results/2026-12-13_astra/2026-12-13_delta/OPPOSITE.md).

## A vowel change on f83r

The six movements for qekaiin.chedy on line 4 can also give qokaiin.chedy on line 6. A single assignment of repeated inputs works on five selected lines, and the same requirement passes on 20 of 39 reordered controls. [Complete mechanical replay, local gap tests and Latin checks](../../data/results/2026-12-13_astra/2026-12-13_delta/SEAM.md).

## Two discs after an opening sign

On f1r.25 and f53v.12 the first and third words agree in ZL. One
counter-rotating pair of discs can give both middle initials. The
two places add to 44 modulo 68 in that fit. Outside f57v and f66r only 63 of 233 ordinary
`y` lines fit this rule. Allow a new input for each initial and set two
17-place windows on the opening sign. The [held-out comparison and
individual spokes](../../data/results/2026-12-16_twosettings/README.md)
favour keeping both windows fixed over turning either or both. The
small gain of two moving over one in ZL reverses in IT. Even the fixed
windows score below the mean on shuffled spoke layouts.
What happens if the discs move again while spelling a word remains open.

### Moving in opposite directions

Moving two discs equal distances in opposite directions preserves
the sum of their positions. Try a new plaintext input per word and
any two nonempty fragments of the items under the pointers. Even
allowing a separate setting per line, only 13 of 745 continuations
fit. [The examples](../../data/results/2026-12-16_opposed/README.md)
show why `qokeey` and `qokeedy` pose different problems. Two pieces of
`qokeey` can come from the same ring. The spelling `qokeedy` becomes
available if the writer skips the internal `o` of `eeody`.

### Could a turning centre select the edit?

On [f31r.10](https://voynich.rfox.eu/site/g/i/data/scans/f31r.jpg.html#f31r.10.5)
both transcriptions give `qokedy qokeedy`. Both require skipping an
internal `o` in the I553 repair inventory. If each action belongs to
one of four sectors, only 73 of 714 repeated actions fit a quarter
turn per word. On different actions 43 of 499 shuffles reached the
held-out count of 231 of 727. I chose an agreement check after seeing
conflicting readings. At least 150 of 250 agreed adjacent pairs require
the same sector. A forced quarter turn fails. Allow
a wait and either direction and the reader becomes so flexible that
shuffled distances do just as well. See the [caption, rotation and
ending checks](../../data/results/2026-12-16_rotor/README.md).

## 16 December 2026 · Let the plaintext move both discs

Turn both discs together to the letter you want. Copy the two items
under the pointer. Bring only the input disc back. The next letter
starts with the other disc exactly where your hand left it.

I built a working example. The first six folded letters of the Latin
sample are `incifi`. The three occurrences of `i` produce
`karodyshes`, `dshes` and `ytyaros`. Two small arrows I added at
8 and 10 tell the writer when to use the other inner ring. With the
starting mark and spaces between strokes, I could read all 1,200
folded letters back. Only one of 8,095 manuscript pairs fits that code.

Even if I allow many ways to cut the inscriptions, the two halves of
[okeey qokedy chedy](https://voynich.rfox.eu/site/g/i/data/scans/f108r.jpg.html#f108r.45.6)
need incompatible settings. On 21 of the 22 agreed runs of eight or
more words, no starting position works with one stroke per word.
Several strokes per word leave much more room. See [the working
cipher, examples and limits](../../data/results/2026-12-16_return/README.md).
