# Can the hand stay on a repeated letter?

[Six Czech pages](out/podrz-pismeno.pdf) and a standalone
[writer and reader](hold.py). I586 describes the pointer geometry.
The [two-letter variant](look.md) changed the length of one q contact.
Here the input itself can pay for two copies of a repeated sign.

## One movement for two letters

Take the rounded I586 geometry `pair follow 0 clockwise 2023`.
The current pink pointer and the 17 input places are in the same
quarter. Bring the required input to the reference, use the nearest
outer sign and take the shortest identifying piece of one to three
signs clockwise. The pointers run 1, 2, 3, 4, 1. The table comes
from [these 68 contacts](out/hold_contacts.tsv).

* In okeey, pointers 2 and 3 at slot 4 both find the first e,
  outer index 113 starting at zero. Pointer 4 finds 114. At 3.4
  only, if the next input repeats the same letter, copy both e
  signs together, consume both input letters and advance just once.
* In opaiin, pointers 3 and 4 at 11 find the first i, index 97.
  Pointer 1 at 11 reads pa. Apply the same rule at 4.11 for ii.

The reader can consume ee at 3.4 as two repeated letters. If the
second e came separately from 4, only slot 4 could supply it.
That repeat would already have forced the first hand to hold.
The next pointer after 4.11 cannot start i. Thus ii there is safe
as well. The other ordinary menus are prefix-free within a pointer.

## Two word starts

Both conventions supply the spaces and reset the pointer at each
new word. At contact 1.1 made for an input letter, write qo before
slot 15, otherwise q. Read qo in qot since 2 has no ot.

* **Letter.** Start on 2 except for slots 1 and 3 which start on 1.
  In [the example](out/hold_examples.tsv), `uole uolle uile uille
  ale alle` gives `qokedy qokeedy qotedy qoteedy chedy cheedy`.
* **Marker.** Start on 2 except for slot 3 which starts on 1.
  Before initial slot 5 or 15 insert a stroke on 1.1 which consumes
  no letter, q before 5 and qo before 15. With different names the
  same six words now read `sum suum tum tuum cum cuum`. Choosing
  three more names makes qokain and qokaiin read sano and sanno.

At the start a q indicates pointer 1, and so does d unless the
word starts dal. Initial dar at 2.3 is unavailable and d followed
by a at 2 cannot then have l on 3. Otherwise start on 2. Only
the marker convention skips the initial q stroke. Re-encode as
a final check. [hold_check.py](hold_check.py) checks short words
exhaustively, long runs, negative cases and 30,000 random trials.

## What survives the scan?

Of the 11,148 original settings, 52 allow the e comparison and ten
allow e and i together. Just two supply both holds at the last
pointer still seeing the first of a double. [Physical choices](out/hold_geometry.tsv)
and [paths](out/hold_paths.tsv). The other, clip at 200.9 degrees,
also holds ch. It gives [a collision](out/hold_collision.tsv) on
okechch from `5 4 14 14` or `5 4 14 13` under the pointed paths.

On returning to the **unrounded measured centres**, 1.16 requires
at least 202.300 degrees and 1.10 at most 202.275. There is no
common rotation for all 68 rounded contacts. A nearby version at
202.26875 changes just one nearest sign and three shortest pieces.
On pointer 1 slots 2, 9 and 16 change from am, k, al to a, kar, kal.
Use `--fine`. The examples alone have 0.1875 degrees of open width.
Keeping both last-pointer holds leaves only 0.0125 degrees, about
0.246 pixels on a radius of 1,128 pixels. The two e rays fall on
the same written e even when their nearest centres differ. The
i ray hits a. [Rays](out/reach_hold.tsv) and [intervals](out/reach_hold_ranges.tsv).

A hand can use a written table. Inferring such a table from the fine
angular settings of this particular drawing would be unwarranted.

## What survives the books?

In Frezzi the [original spellings](out/hold_raw.tsv) are vole, volle,
vile, ville, ale and alle with counts 7, 24, 14, 1, 5 and 64.
In Kempis the corresponding six counts are 80, 15, 2, 91, 226
and 1. The last is quum. Neither sano nor sanno occurs there.
The words need only occur somewhere and were selected for the demo.

| Convention | Books with six forms | With eight | Shuffled six | Shuffled eight |
|---|---:|---:|---:|---:|
| Letter | 5 | 0 | 14 | 5 |
| Marker | 8 | 2 | 37 | 32 |

[61 book comparisons](out/hold_books.tsv). All [ten eight-form
solutions](out/hold_eight.tsv) in Sidrach and Crescenzi rely on
numeral-like items. Returning to the [22 contexts](out/hold_headings.tsv)
shows their use in headings. Adding aiin eliminates all ten.
In the six-form solutions at best one type of the tested neighbouring
pairs is attested. No book supports [the first five words on f75r.38](out/hold_five.tsv)
even under the relaxed repetition check. Its sixth word ldy is
unavailable with these conventions.

In 16,145 even-folio ZL tokens the [letter, marker and marker only
after y or line start](out/hold_scores.tsv) admit 3,875, 3,355 and
3,436. The fine versions give 3,861, 3,345 and 3,423. In all six
cases only [one complete multiword line](out/hold_lines.tsv) out
of 1,900 works, f108r.13 `ykeey raiin ar ail odaiin`. The letter
and marker examples give `fgllf bbmmh rr rmt ebmmh` and
`fguuf aanno ii inr manno`. This is a reversible exercise with
a poor fit to the text. A wider geometric problem appears already
in [one word on f9v](reach.md).
