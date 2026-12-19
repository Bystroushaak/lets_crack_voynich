# What can the hand decide at the beginning of a word?

The nearest experiments are I567 and I568 and the [eight-mark test](eight.md).
They ask what happens on each stroke. Try checking for an exception **only
at the start of an input word**. Both people must already know the spaces
and keep them. The disc carries one visible position. See the successive
[plans and changes of sample](word_gate_plan.md) and
[the Czech paper model](out/trikrat-qokol.pdf).

This assumption already limits the claim. [Fifteen agreed words](out/word_inside.tsv)
contain q after their first sign. Ten are flanked by clear word boundaries
in the agreement runs, including `qo shoqoky shor` on f49r.14. Nine
of the fifteen have just o before the internal q. An unmodified rule that
allows q only at an opening cannot cover this spelling. The tests below
select shorter stretches. They also leave out marks outside the inventory.

## The pen

[read_gate.py](read_gate.py) has a small separate example. The intended
letter is a, the pointer shows a, the exception is qo and the ordinary
mark for a is k. At the second a in `aa` the hand writes k even though
it is under the pointer. Thus `aa` writes `qok` and `a a` writes `qo qo`.
The space tells both hands when to test for an exception again.

[gate_four.py](gate_four.py) is the larger fitted model. At an opening,
compare the next input letter with the one under the line. If equal,
read the red length at the line, copy that much of qokar and hold the
paper next to the line. Otherwise, and on every internal letter, find
the copy of this letter with a green mark, copy the mark and hold the
paper beside that copy. Bring 11 to the nail for an ordinary opening,
45 on every other stroke. Release. Leave the disc still at spaces.

The reader can do the same. A q must occur at an opening and consumes
the prescribed piece. Its letter is under the line. Any other sign selects
its marked letter. At an opening, reject an ordinary letter equal to the
one under the line. Read aiin whole since i cannot start a mark. Likewise
read ch and sh together. This gives a unique inverse at a known start.
The letter names, lengths and choice of copies are fitted. The page
itself does not specify those instructions.

## Before deciding which length to use

[The screen](word_gate.py) checks all 751 placements of 17 different
marks admitted by the inner contacts. In slot order the only survivor
with one return on the earlier sample is row 200, zero-based,
`aiin y x l m f a s v e ch o r sh t k d`. Home 11. The search also
checked 35,717 incomplete placements with three marks omitted.
[The extension](gate_extend.py) restores full words and then admits
f, x and v. A fresh start is allowed at each q. A cut must fit within
the initial word. Any of q, qo, qok or qokar may be picked afresh.
This is a necessary test. The reader still needs a rule to pick one.

| Sample | q sites | With another word | One home, no space motion | With a separate q return and a space step |
|---|---:|---:|---:|---:|
| Earlier | 3,494 | 1,829 | 1 | 85 |
| Complete words | 3,613 | 1,912 | 1 | 43 |
| Full inventory | 3,639 | 1,934 | 0 | 27 |

Each of the last columns counts settings out of 12,767 or 3,689,663.
See [panels](out/gate_panels.tsv), [best keys](out/gate_17.tsv), [full settings](out/gate_17_motion.tsv)
and [partial settings](out/gate_14_motion.tsv). On the first sample
a fixed q misses at least 111 of 1,829 multiword passages. A fixed qo
misses at least 105 of the 1,796 eligible ones. The program checks
planted data, moved spaces and a direct rotation against the fast test.

After the exclusions for the [folio comparison](out/gate_deals.tsv),
48 settings tie with free cuts on 872 odd-folio passages. The first
misses 5 of 921 even-folio passages. Exchanging continuations within
the same fold, word count and menu of cuts, 111 of 199 refits tie or
improve this and 49 have a joint perfect fit. The solitary survivor
on the combined sample is weak evidence.

## What breaks on seventeen slots

Link two sites only where their words actually meet within an agreement
run. [gate_chain.py](gate_chain.py) gives 1,055 links on the earlier
sample. A successful cut at the first q puts the disc at a definite
slot before the second q. That slot must prescribe a cut that works
for the second passage. Even with a free start at each pair, none of
the 85 settings works with a fixed command per slot. The 27 on the
full panel fail there too. See [conflicts](out/gate_chain.tsv).

For row 200 there are 234 distinct conditions. No pair contradicts
itself. There is one contradictory triple. The bounds refer to the
slot **before the second q**. [The actual words](out/gate_172.tsv)
and [the short proof](gate_172.py) allow direct replay.

| Locus | First passage | Reachable slot | Next passage | Required command |
|---|---|---|---|---|
| f114v.3 | qotchd dol | 1 | qotchedy choty ol | q |
| f77v.14 | qeedeey olchey lchey | 17 | qedy or | q |
| f79r.14 | qotal | 17 or 1 | qol cheey chey | qo |

For instance, on the last row q takes qotal to 17, qo to 1.
Both would have to allow qo because a short q on qol would force
another q at chey. Allowing a free choice at just one slot works
for the pairs only at 17, with at least q, qo and qok available.
All five assignments to the other slots [fail on longer runs](out/gate_free_chains.tsv),
including f88r.27. The argument singles out a slot in this table.
It does not establish a role for sign 172 on the manuscript.

## What the four copies buy

On the earlier sample there are 2,439 chains, each with a free start.
First let a split slot choose any command on every visit. Zero of 17
singletons, zero of 136 pairs, 13 of 680 triples and 179 of 2,380
quadruples suffice. These are [relaxed lower bounds](out/gate_few.tsv).

Now the pen must see the **same command each time at the same physical
position**. Resolve each of k, o and t to either of its two allowed
physical copies. Choose one of four copies each for the ordinary
return H, post-q return B and space motion in whole quarters.
Shifting B and the initial positions together relabels the available
command positions, so fix B at 11. This leaves 128 combinations.
With all 68 commands free, 97 work, or 388 of 512 before fixing B.
No division of the four quarters into two pairs, even for all 17
slots, serves the full earlier panel. No three split slots suffice.

There is **one** placement with four split slots, 11, 15, 16 and
17. k at 16, o at 46, t at 49. H = 45, B = 11 and a half turn at
the end of each word. The internal letter moves are ordinary rotations
and commute with a half turn. Make the half turn just after the opening
stroke instead. H at 45 becomes 11 for an ordinary opening and B at 11
becomes 45 for a q opening. The positions at all word starts and the
printed commands stay the same. The [eight tied
command tables](out/gate_cards.tsv) differ only at 32 and 34.
See [the exact search](gate_whole.py), [minimum search](gate_min.py)
and [independent path cuts](gate_cuts.py). The last checks all 128
placements, including those rejected without a split limit.

[gate_four_check.py](gate_four_check.py) checks the marked copies,
all elementary motions, planted round trips and actual reading starts.
Each of the eight tables covers all earlier chains. Table 1 admits
141,972 starts in total. No chain has a unique one.
[Restoring words](out/gate_four_panels.tsv) leaves 2,523 of 2,524
and adding all signs in the inventory leaves 2,537 of 2,539.
A prefix of ordinary words leaves the same two failures.

* On f108v.1, `qokeedar otedy qokeedy lky ltal aiin oteo`,
  the second q needs a different length. With unrestricted commands
  86 of the 128 placements can fit the complete-word panel.
* On f95v1.6 try `qokshy dchdy shedy dkshey chefar otchdy ol shedar chdam`.
  q forces a further q at word 9, qo at word 7, qok at word 2.
  [Every stroke](out/gate_f95.tsv) can be checked. Even free cuts
  fail here for row 200. This is a different obstruction.

## Ordinary words still have to come from somewhere

With supplied spaces and constant ordinary marks, `chedy cheedy
shedy sheedy` require four whole input words even if arbitrarily
far apart. Searching [one folded vocabulary at a time](word_forms.py)
and [returning to the original tokens](word_origins.py) leaves ten
matches in five books. [All ten are numerals](out/word_numerals.tsv).
For instance, cxiv, cxxiv, lxiv and lxxiv give csiu, cssiu, lsiu
and lssiu. This is a warning about the agreed folding. It gives
no evidence of an Italian sentence.

Next see [what a space decides on f88r.27](gate_holdout.md)
and [what survives across lines](lines.md).
