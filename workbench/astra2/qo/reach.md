# How much of the outer ring can the pink pointers reach?

[Four Czech pages](out/kam-dosahne-sipka.pdf). The comparison
is to the I586 pointer family in `2026-12-17_pointer_cost`.
This tests that particular alignment of the rings. It assumes
no input language, alphabet names or frequency model.

## A continuous bound

Number the pointer quarters p and the input slot j. Denote the
angular centre of slot j in quarter p by M(p,j) in degrees. Pointer
p is at M(p,5). A common reference angle h gives the ray

`h + M(p,5) − M(p+offset,j)` modulo 360 degrees.

Here the selected input quarter follows the active pink pointer
with one fixed quarter offset. Include **all** 68 rays at once.
Their smallest containing arc has length 360 minus their largest
circular gap, independent of h. The [four measured widths](out/reach_grid.tsv)
are 92.325, 100.425, 101.625 and 97.15 degrees. They use ring 2
and the 157 outer signs, with ch and sh kept together, from the
project components. [reach.py](reach.py) also checks the rounded
centres and circular wraparound.

Give the writer even the signs up to three places either side of
the nearest outer sign. A ray that can supply q must be in the arc
214.7125 to 229.025 degrees. The nearest available arc for f starts
at 356.5875 degrees. [Minimum separation](out/reach_angles.tsv)
127.5625 degrees exceeds 101.625 by **25.9375 degrees**. The pen
cannot obtain both literal q and f at one reference setting under
this rule, in either order. Choosing the input and the next active
pointer freely does not help. A fixed input quarter independent of
the active pointer, a variable offset, merging f with p or changing
the reference are outside this bound.

[31 instances on 29 sides](out/reach_words.tsv) have q and f in
one word with identical locus, word index and text in ZL and IT.
One is qofol on f9v.1 at word 7. The RemoteFox column is blank on
sides without an actual custom reading. On [f66r.63](out/reach_f66.tsv)
the readings including RemoteFox and paper agree on pchof and
qotar on the same line. That example needs the setting kept through
the line. On .60 the readings differ at qopchy versus qofchy.
I have not used the disputed word for the bound.

## A neighbouring pair also tests the fixed quarter

The first eight words shared on f9v.1 are

`fochor oporody opy shor daiin qopchypcho qofol shol`.

[reach_pair.py](reach_pair.py) grants any starting pointer. For each
stroke it may take any allowed piece of one to three signs identifying
a slot at that pointer. A stroke can bridge a space. If it ends
exactly at a space, allow a free new pointer. Else keep the given
direction. Even the two outside ends may cut through pieces, but
never through an individual ch or sh. These grants are more generous
than a fixed readable table.

All **11,148** original I586 settings fail even
[`qopchypcho qof`](out/reach_min.tsv). The 8,264 following-quarter
settings already fail the continuous q and f bound. Of the 2,884
fixed-quarter settings only three can reach the preceding word
qopchypcho at all. The last o must begin a longer piece.

| Setting | Next sign required inside that piece |
|---|---|
| Nearest, fixed quarter 1, 321.9 or 322.0 degrees | d, f or r |
| Clip, fixed quarter 3, 134.3 degrees | d, f, k or s |

[All continuations](out/reach_tails.tsv) exclude q. Even choosing
the next pointer at the space cannot interrupt the current stroke.

Now allow f and p to stand for one another **after** constructing
the menus. This retains the original identifying pieces and only
relaxes the spelling test.

| Fragment | Literal settings | Merged settings |
|---|---:|---:|
| qopchypcho qofol | 0 | 25 |
| Add daiin on the left | 0 | 10 |
| Also shol on the right | 0 | 2 |
| Also shor on the left | 0 | 0 |

At 16.9 and 17.0 degrees the r of shor would have to continue with
a or o. The following word begins with d. [Per-setting results](out/reach_pair.tsv)
and [example paths](out/reach_pair_examples.tsv).

## Check the limits of the claim

[reach_reverse.py](reach_reverse.py) checks suffixes backwards with
a bit per possible angle, including all 115,200 combinations on the
tenth-degree grid before requiring a piece for every slot. It agrees
on the selected settings. One incomplete literal table on that grid
admits the pair. It fails on extending the excerpt. See the [separate
bounds](out/reach_bound.tsv) for missing slots and ambiguous pieces.

[reach_fine.py](reach_fine.py) uses the measured coordinates without
rounding them to tenths. It includes all switching points and the
intervals between them. The 0.00625 degree grid suffices because the
measured centres lie on multiples of 0.025 degrees and changes of
nearest centre occur at their midpoints. A tie takes the earlier
index. It also checks the clip rule and a direct ink hit with nearest
centre fallback. These are mathematical subdivisions of a transcription,
not an estimate of drawing precision.

On [these finer settings](out/reach_fine_summary.tsv) the literal
pair still fails with an identifying piece for every slot. Merging
f and p can admit the five-word fragment here. The first eight words
still fail if each piece must identify its slot, even permitting
missing slots and an f/p merger. They also fail with literal f and p
if ambiguous pieces are allowed. **Allowing both ambiguous pieces
and merged f/p admits paths.** Such paths leave a separate question
for the reader. These limits prevent extending the rejection to
all movable discs or all uses of the drawing.
