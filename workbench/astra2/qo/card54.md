# Two consecutive ad uno on f66r.54

[Ten Czech sheets](out/ad-uno.pdf) · [exercise](out/kolo.html) ·
[standalone keys](read54.py) · [initial question](fixed54_plan.md)

## A fitted writer

Use one ordinary cut from ring 3 or 4 for each input letter. A copy
under outer 53 takes priority. Write qokar at 43 and 60, the two p
copies, and qo elsewhere. After a q command, use the home in the
arrival quarter. Return to 1 after every ordinary input. The [full
table](out/card54_marks.tsv) gives the input label, sector, ring,
cut and source entry. The 26-stroke example uses longest match at
an ordinary contact. [A second card](out/inner54_sets.tsv) has a
prefix-free inventory and takes 28 strokes. It uses qok for its
short command. These lengths assume the indicated cuts stay inside
each written word on this line.

The 21-stroke lower bound from taking the shortest possible pieces
individually cannot be attained under these requirements. A required
piece may have no inner place, may compete for the same place, or
may create a permanent ambiguity. For example, taking o, od, dy and
y gives two readings of ody. Use one then the other, or swap them.
The two inputs for odyody coincide in their writing and final
setting. [Eliminating conflicts](out/inner54_stage.tsv) raises the
minimum to 26. The [physical trace](out/card54_trace.tsv) attains it.

## A ten-stroke cycle with a real input

Set outer 53 and inner 35. The letters a, d, u, n give
`ke · o · d · y`. For the last o, copy 9 is under 53. Its f selects
qo. The two settings are now 53 and 1. Repeat the same five letters.
The same ordinary signs appear. This time o has copy 43 under 53.
Its p selects qokar, returning to 53 and 35. The reader can see the
choice before consuming the exception. There is no counter for the
number of repetitions.

```sh
python3 finger.py --key ad
python3 read54.py --names bcfsehulodigmnrat --trace
python3 read54.py --key 28 --trace
```

With the selected labels and a starting pair 32 and 1 the
[first five words](out/card54_words.tsv) take the folded source
`egn | iadun | oadun | o | s`. This occurs at offset 110257 of
Anonimo Romano, *Cronica*, within `loro l[egni ad uno ad uno s]e
legavano`. The sixth word qokeeody needs
`rgn`. The book continues with `ele`. The complete eight-word line
can be read under made-up labels. There is no continuous reading
of its eight words from this selected occurrence.

## Why this fit is weak

* [Free starts](out/card54_starts.tsv) let 33 of the 68 outer
  positions pass the entire line on the short example. Every residue
  modulo 17 has a successful copy. A line initial alone supplies too
  little discrimination. The selected p pair is one of many possible
  ways to make an exception. See the [transfer comparison](out/transfer54_summary.tsv).
* [The grammar test](out/source54_grammar.tsv) screens 6,480 full-line
  signatures within its fixed inner inventory constraints. The
  [43 books](out/source54_books.tsv) give 216,308 first-three-word
  matches and 4,729 six-word matches. None reaches all eight.
  Allowing ordinary outer contacts in the [broader test](out/broad54_books.tsv)
  gives 1,241 preliminary paths at 577 starts. Every one has a
  short collision. The [scope](broad54_plan.md) keeps the rule
  that an ordinary letter has one fixed output and requires
  unambiguous reading without supplied cuts.
* [Away from f57v, f66r and f108v](out/same_book_manuscript.tsv), 2,415
  of 4,050 eligible q in ZL and IT agreement begin qok, including 123
  qokar. A denominator needs four known signs after q. This gives
  59.63% for qok and 56.59% for qok excluding qokar. [Writing the
  remaining stretches of Cronica](out/same_book.tsv) with the same
  alphabet, excluding the selected neighbourhood and trying all
  starts, gives at most 20.12% for qok over a complete stretch.
  The two [Scot keys](line40.md) are below 7% in their own book.
* For this fitted alphabet an ordinary k beginning right after qo
  must come from either a or g. The third such mark is at home and
  would force another q. Fix only the nine input labels used in the
  selected fit including the initial cue. [All 40,320 permutations
  of the eight remaining letters](out/same_letters.tsv), with all
  seventeen starts each, give upper bounds 15.65% and 14.94% for
  short qok on the two long stretches. See the [end correction and
  further relaxations](same_letters_plan.md).

This comparison concerns using the same card on the long stretches
of these particular books. Taking short selected excerpts, omitting
text, changing key or using a different source can change the rates.
The [next example](qor.md) changes the ordinary inventory and the
short exception to handle actual neighbouring rows.
