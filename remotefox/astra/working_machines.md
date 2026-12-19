# Working machines

These are ciphers you can run in both directions. Each entry shows how
to use the machine and where its output disagrees with the manuscript.

> !! **[Turn the wheel by hand](../../tools/wheel_by_hand/index.html)** in five interactive examples.
> Try writing `aut ut ad` from position 34, then carry the setting forward
> from the two preceding words on f81r.22. The keys were fitted to short
> passages. Watch what happens to the first `a` when the start changes.

## 1. Turn both discs, return one

**Why this version falls short.** It recovered all 1,200 test letters,
but it could write only **one of 8,095** tested pairs of adjacent
manuscript words, `ol ot` on f69r.1. Even ignoring the space and
allowing any number of turns gave just 22 matches. Copying two whole
inscriptions per letter leaves very few ways to spell the observed text.

### Write the first letter

Imagine a regular copy of the [wheel on f57v](../remotefox_f57v_cipher_machine.md)
with 68 evenly spaced positions. The outer disc carries ring 1. The
inner disc carries rings 2, 3 and 4. For this demonstration, write
`abcdefghilmnorstu` four times around ring 2, once in each quarter.

![Start at outer 1 and inner 32. Turn both to inner 9 for i. Outer 46 gives karody and inner 9 gives shes. Return the inner disc to 32 and leave the outer disc at 46.](../../images/stroje/astra_two_discs.svg)

Watch the dots on the return stroke. Only the dark one comes back to the pointer.

![The two discs turn 23 places clockwise for i. The pointer reads karody from ring 1 and shes from ring 3. As karodyshes stays on the page, the inner disc returns to 32 and the outer stays at 46.](../../images/stroje/astra_two_discs_anim.svg)

For each letter, try its four copies in quarter order. Use the first
where the pointer touches a whole alphabetic inscription on each disc.
Copy ring 1, then ring 4 if available, otherwise ring 3. Put a space
after each stroke. You can stay still if the chosen copy is already
under the pointer.

The outer disc remembers the previous turn. In the first six letters
of the Latin test, `incifi`, the three occurrences of `i` produce
`karodyshes`, `dshes` and `ytyaros`.

### Why I added two arrows

Start the outer disc at 2 instead. Both `g` and `h` would produce
`karodyaiin`. To distinguish them, I marked inner position 8 with an
arrow to the previous spoke and position 10 with an arrow to the next.
At either mark, if the same outer inscription continues on the indicated
spoke, read ring 3. Now `g` gives `karodyaiin` and `h` gives `karodyshes`.

The arrows, moving discs and Latin key are my additions. With these
rules, each of the 50 readable outer positions gives 17 distinct
outputs. To decode, start at the same marks, find the one letter
that gives the recorded output, and repeat its turn before reading
the next group. This recovers the 17-letter version of the input.
The original spelling and word breaks were lost when preparing it.

[Try the encoder and decoder](../../data/results/2026-12-16_return/README.md)
or [follow the 1,200 strokes](../../data/results/2026-12-16_return/arrows_trace.tsv).

## 2. Choose which disc comes back

**Why this version also falls short.** From the original starting
marks it behaves exactly like machine 1. Even the best of 751 other
starts tested allows only 76 of the 8,095 manuscript pairs.

Keep the same alphabet, inscriptions and arrows. Now check where the
discs would end up after returning the inner disc. Skip copies that
lead to [one of the forbidden settings](../../data/results/2026-12-17_copy_rule/README.md).
If all four fail, try again with the outer disc returning. If two
letters would look alike, give one a different copy as described in
the rule. These restrictions are additions to the model.

![Five steps from inner 6 and outer 31. The outer disc returns on g and f. Both positions repeat after s.](../../images/stroje/astra_return_loop.svg)

1. Set the inner disc to 6 and the outer disc to 31.
2. Choose `g`. Turn both to inner 41, write `sheras`, then bring
   the outer disc back to 31. The inner disc stays at 41.
3. Write `l`, then `f`. The second outer return puts the inner
   disc back at 6 while the outer disc stays at 68.
4. Write `m` and `s`. Both discs are back at the start. Repeating
   `glfms` now repeats the entire loop.

The loop is a chosen example. In the 1,200-letter Latin test the outer
disc returned at most four times. [Try the encoder and decoder](../../data/results/2026-12-17_copy_rule/compact.py).

## 3. Distinguish two spokes without adding arrows

**Where this fails.** This machine writes just one of 8,095 tested
manuscript pairs with spaces, four with spaces removed and none of
4,946 complete strips. It illustrates how a stroke count and a mark
on the wheel *could* make a code reversible. I chose the rules after
looking at the ambiguous outputs of machine 1.

![Four single-letter trials. Spokes 7 and 8 touch the same aiin. Spokes 10 and 11 give d on different rings, but the numbered mark at 11 triggers a copy of the input.](../../images/stroje/astra_two_spokes.svg)

1. Use the same alphabet and turn as machine 1. Start at outer 2,
   inner 32. Try the four copies of the input in order. Skip an
   unusable outer inscription. Exclude items with v. Prefer ring 4
   inside and fall back to ring 3. If neither works, try the next
   copy. A numbered item on ring 4 counts as usable.
2. Write the outer item. For an inner item ending in `aiin` that
   covers two neighbouring spokes, write `ain` at the first and
   `aiin` at the second. Try `g` and `h` separately from outer 2.
   They give `karodyain` and `karodyaiin`.
3. On a numbered mark on ring 4, write the input letter itself
   after the outer item. Try `l` and `m` separately from outer 7.
   They give `qokard` and `qokarm`.
4. Keep the new outer position and return the inner disc to 32 after
   every stroke. From outer 2 the input `ghlm` now gives
   `karodyainpchchyhdshdyarlm`.

**To read it back**, start at the known outer position. Compare the
remaining text with the 17 outputs for that position. If both a
shorter and longer output fit so far, check the beginning of the next
stroke from the shorter output's new state. At most two more EVA
characters or the end of the message resolve the choice. Continue
from the chosen position. No spaces are needed for this machine.

[Try the encoder and decoder or inspect all 816 settings](../../data/results/2026-12-17_twospokes/README.md).

### What if the starting position is hidden?

From position 2, b gives `al`. From 56, t gives the same `al`.
Both finish at 40. Continuing the message cannot settle the difference.

One solution is to paint one of **five labels** at each eligible
outer position. Copy the label before writing. In this example
`2al` gives b and `4al` gives t. The label alone leaves several
possible starts. The text picks out the right one. Another solution
is always to encode the known input `do` first. Its 48 possible outputs
can be told apart even without spaces.

[Try both decoders and see why four labels fail](../../data/results/2026-12-17_start_marks/README.md).
The [separate manuscript test](../../data/results/2026-12-17_start_groups/README.md)
did not establish an equivalent rule for the signs at line starts.

## 4. Read one unit, converge at q

Take an invented key with 17 input letters and 17 possible outputs
at every outer position. Try to read `qotkks` even if you have lost
the starting position.

![Three readings of qotkks. Starts 1, 2 and 56 give t, s and n at q. They all reach outer 53 and read astra from otkks.](../../images/stroje/astra_q_reset.svg)

1. Begin with the inner disc at 32 and the outer at 1. For input
   `t` the key selects spoke 16. Turn both discs until that spoke
   is at the pointer. Ring 1 gives `q`. Leave the outer at 53 and
   return the inner to 32.
2. For `a` use spoke 1. Read `o` from ring 1. The outer stays at
   22 when the inner returns. For `s` use spoke 32. The discs stay
   put and ring 4 supplies `t`.
3. The next two inputs, `t` and `r`, both write `k`. The first
   comes from ring 3 and the second from ring 1. Finish with `a`
   on spoke 35, writing `s` from ring 4.

To reverse a step, look up the unique row with this starting position
and written unit. The input and next position follow. Start 2 would
give `sastra` instead of `tastra`. **All 68 starts agree from the
second letter on.** Only outer 53 supplies `q` on this grid.

I chose the message for illustration. The lookup table is large and
allows any sequence of its 17 units. It does not explain the strong
preference for `o` after `q`. That preference puts a testable demand
on the input. [Try the key and see the comparison with 21 books](../../data/results/2026-12-17_unit_reset/README.md).

## 5. Write an extra e without an extra turn

Can `qokedy` and `qokeedy` use the same number of input letters?
On this demonstration key, yes. Read from just after one `qo` up to
and including the next. Use the same shared turn as in machine 4,
with three additional cuts. The pointer can take `qo`, `ke` or `te`
from a single inscription. Every q is now written as part of qo.

![Paths for aebbr and debbm. In five turns one writes k e d y qo and the other ke e d y qo. Both finish at outer 53.](../../images/stroje/astra_two_e.svg)

1. Begin at outer 53 and inner 32. For input `a`, turn both discs
   to inner 18. Read `k` from ring 4. Return only the inner to 32.
   The outer stays at 39.
2. Try a different first input from the same start. For `d`, turn
   to inner 55. The outer now points to the k in `okees` at 8.
   Take `ke` together. Return the inner.
3. Both paths next encode `e` and write `e`. We now have `ke` on
   one path and `kee` on the other. The last three turns write
   `d y qo`. Both readers are back at 53.

The two messages were constructed for the diagram. The table
distinguishes six selected intervals up to the next qo. Stop early
at `ke` and there are two readings. On other spellings the home-32
table gives one reading at 504 of 1,842 ZL sites. It fails to give
any reading at 1,235. The [tables and the source-text test](../../data/results/2026-12-17_q_repeat/README.md)
show why even a perfect count on selected gaps is insufficient.

## 6. Keep one inner contact per letter and watch a diameter

This key fits in 17 entries. Each letter has a permanent spoke and
an inner sign. The outer disc can overrule it at just one diameter.
[Download the standalone Python reader](../../data/results/2026-12-17_inner_key/solis.py)
or follow [the five recorded turns](../../data/results/2026-12-17_inner_key/demo.txt).
The message `solis` is an illustration.

![At l in solis, inner 61 points to outer 19. A half turn selects the same l at 27. Outer 53 writes qo. The joined result is tfqoet.](../../images/stroje/astra_solis.svg)

1. Begin at outer 53, inner 7. Turn both discs until the spoke for
   the next letter reaches the pointer. Usually copy the assigned
   inner sign. Return only the inner to 7 after each step.
2. Watch outer 53. If it arrives at the pointer, write `qo` instead.
   If 53 is opposite the pointer, turn both discs half a turn and
   write `qo`. The spoke is another copy of the same input letter.
3. For `s` and `o`, spokes 49 and 13 write `t` and `f`. Outer 33
   is now at the pointer. For `l`, turn to 61. The pointer sees
   outer 19. The extra half turn takes the inner to 27 and the
   outer to 53. Write `qo`. Finish with `e` and `t` for `i` and `s`.
4. Read `tfqoet` in reverse by looking up each ordinary unit. At
   `qo`, turn both discs until outer 53 reaches the pointer and
   read the letter of the inner spoke. Return only the inner.

I selected home 7 after home 19 forced `qo` in place of the last
`y` in `qokeedy`. Key 52 reads 1,355 of 2,215 intervals at home 7.
On the evaluation pages 90 of 999 rearrangements equal or beat the
selected score. [Which messages could it actually encode?](../../data/results/2026-12-17_inner_key/README.md)

## 7. Recover after missing a unit

Take the [example table](../../data/results/2026-12-17_sync/example_key.tsv)
and the [standalone reader](../../data/results/2026-12-17_sync/missed.py).
Put them in the same directory and run the reader with Python.
This is a deliberately constructed key. It uses the I565 convention
that also lets the writer take p immediately left of the pointer.

Start both readers at 12. The invented message `solislumen` gives
`d q o t t p q ar o e`. Skip the third written unit in one reader.

| Written | True letter | Damaged reading | Correct outer | Damaged outer |
|---|---|---|---:|---:|
| d q | so | so | 53 | 53 |
| o | l | missed | 44 | 53 |
| t | i | i | 68 | 9 |
| t | s | c | 13 | 61 |
| **p** | **l** | **o** | **38** | **38** |
| q ar o e | umen | umen | 24 | 24 |

At the first t the two readers happen to give the same letter
while their positions still differ. At p they give **different**
letters but reach the same position. Every subsequent unit now has
the same reading on both copies. The lost letter remains lost.

The table imposes this behaviour at p, d, k, s, y and q. With an
ordinary assignment p narrows 68 starts to at most two positions.
[See what happens on real openings, including pdaiin](../../data/results/2026-12-17_sync/README.md).

## 8. Keep two readings apart through o

Download [trace.py](../../data/results/2026-12-17_bench_o/trace.py)
and [home31.tsv](../../data/results/2026-12-17_bench_o/home31.tsv)
to the same folder and run the script with Python. You can also
pass individual units as arguments, for example `python3 trace.py ch o k ch y`.
This key is a constructed demonstration.

1. Return the inner disc to 31 after each stroke. Reading q leaves
   the outer disc at 53. Reading ch leaves it at 39.
2. In both cases the next input points to spoke 9. Both discs turn
   back 22 places. The two outer contacts are o in otey at 31 and
   the standalone o at 17.
3. The next k uses a different input on each path. Both readers land
   at 18. The following ch now has the same reading on both paths.

| Written units | Start | After first | After o | After k | After ch | After y |
|---|---:|---:|---:|---:|---:|---:|
| q o k ch y | 31 | 53 | 31 | 18 | 39 | 27 |
| ch o k ch y | 31 | 39 | 17 | 18 | 39 | 27 |

Normally o takes the reader to 31. Four positions per turn require
a second destination if e always goes to 49. In this example 39
is one of those positions. Predicting how the scribe writes the
bench from the two o destinations increases errors on held folios.
[Compare the handwriting and both repairs in I578](../../data/results/2026-12-17_bench_o/README.md).

Try `python3 trace.py q o k e e` and `python3 trace.py ch o p k k`.
Both examples end in the same four input letters. [I579 tests this
prediction on the manuscript and encrypted books](../../data/results/2026-12-17_bench_echo/README.md).

## 9. Turn to a letter, then change the reading pointer

![Four pink v directions on the second ring and three green reference marks on f57v](../../images/teorie/f57v_v_sipky.jpg)

Use the measured drawing. Number the pink arrows clockwise from
the upper left. Set a reference mark just clockwise of the top
at 14.3 degrees. Each input tells you where to turn ring 2.
Take two consecutive outer signs starting at the one whose centre
is closest to the active arrow. Keep ring 1 fixed.

| Step | Turn this input place to the mark | Look at arrow | Write |
|---|---|---:|---|
| 1 | Place 15 in quarter 2 | 1 | qo |
| 2 | Place 14 in quarter 1 | 4 | ka |
| 3 | Place 10 in quarter 4 | 3 | ld |
| 4 | Place 16 in quarter 3 | 2 | ar |

Each new input uses the next pointer counterclockwise. Choose its
letter in the quarter immediately clockwise of that pointer's own
quarter. To read backwards from the writing, look up each pair
under its pointer in the [key](../../data/results/2026-12-17_pointer_turn/key143.tsv).
Add one to the zero-based input column to recover the places above.

The sequence qokaldar occurs at f39r.11.9. Its neighbours on
either side fail. A different setting with an extra sign to
distinguish two colliding inputs allows qokeedy inside the sequence
**mq | ok | ee | dy**. The m is compulsory and is absent at all
277 ZL sites with a visible predecessor.
[Follow the checks and the alternative settings in I583](../../data/results/2026-12-17_pointer_turn/README.md).

## 10. Let the pointer set the minimum copy length

[Use the annotated wheel](../../images/teorie/f57v_v_sipky.jpg).
Number the pink pointers clockwise from the upper left as drawn.
Keep these labels when rotating ring 2. Try the five words from
f108v.40 at positions 2 to 6.

1. Choose an input slot in the **second quarter**. Align its centre
   with the fixed outer mark at 131.4° clockwise from the top.
2. Start with pointer 2. Take the nearest outer sign and copy
   clockwise. Pointers 1 and 2 start with one sign, 3 and 4 with
   two. If another input at this pointer starts the same way, keep
   going until the two readings separate. The longest copy is three
   signs. You can mark the lengths on the [table](../../data/results/2026-12-17_pointer_gap/dial.tsv)
   before starting.
3. Move to the next pointer counterclockwise. Aim the next letter.
   Continue through the spaces.

| Pointers | Input slots | Pieces | Written |
|---|---|---|---|
| 2 1 4 | 6 14 2 | sh · ee · al | sheeal |
| 3 2 1 4 | 5 4 14 11 | qo · k · ee · dy | qokeedy |
| 3 2 1 4 | 5 4 14 11 | qo · k · ee · dy | qokeedy |
| 3 2 1 4 | 5 4 14 11 | qo · k · ee · dy | qokeedy |
| 3 2 1 | 5 8 7 | qo · t · ey | qotey |

Save [recipe.py](../../data/results/2026-12-17_pointer_gap/recipe.py).
Run these commands in its directory. Python alone is enough.

- Read with `python3 recipe.py --read sheealqokeedyqokeedyqokeedyqotey`.
- Write with `python3 recipe.py --write 6 14 2 5 4 14 11 5 4 14 11 5 4 14 11 5 8 7`.
- Try the other key with `python3 recipe.py --key 2264`.

This example was fitted to the passage. Three of the eight distinct
contacts used require the nearest-centre rule. The next q of qokeey
already fails. The entire five-word sample forces a four-input
repetition that is absent from 43 folded books. See the [limits
and controls in I584](../../data/results/2026-12-17_pointer_gap/README.md).

### Add the preceding daiin

Try `python3 recipe.py --collapse`. When a pair consists of identical
signs and its first sign alone distinguishes the slot, write it
once. This shortens ii at pointer 4, slot 5. The ee at pointer 1
remains necessary because ey, es and ef are possible there too.
Start with slots 10, 2, 5 and 14 for **d · a · i · in**.
You are back at pointer 2 and can continue through the five
words above. This addition was fitted to the preceding word.
The first six words now work, but iin followed by q remains
impossible at all 279 observed ZL boundaries.

## 11. Reset the pointer three times on f108v

**One fitted table writes all ten words of f108v.40 in 36 turns.**
Watch the middle six words. Each takes exactly four turns, so the
same pointer is ready for the next q. The operator intervenes only
before words 2, 3 and 9.

This uses a **different setting from section 10**. With the previous
table, even free pointer changes only get through qokee in word 7.
Shortening an unused entry from ys to y and switching from the expected pointer 4 to pointer 3
before word 7 extends the old example to eight words.

### Set the wheel

[Use the same four pink arrows on f57v](../../images/teorie/f57v_v_sipky.jpg).
Label them 1 to 4 clockwise from the upper left. Keep the labels
attached to the moving ring. Mark **107.9° clockwise from the top**
on the fixed outer ring. This mark was chosen by searching the drawing.

1. Start on pointer 4. For pointers 1, 2, 3 and 4 use input quarters
   4, 1, 2 and 3 respectively. Turn ring 2 until the chosen slot in
   that quarter meets the mark.
2. Copy the piece in the [table](../../data/results/2026-12-17_pointer_reset/key.tsv)
   for that pointer and slot. For instance, pointer 4 and slot 7 give
   **da**. Move clockwise to the next pointer, wrapping from 4 to 1.
   Pointer 1 and slot 11 now give **iin**. Together they write daiin.
3. Continue in order. At a reset, replace the expected pointer with
   the one indicated. Keep the mark, alphabet and table unchanged.

The pieces start at the nearest outer sign. If the arrow falls in
the gap just after that sign and before the next inscription, start
at the next sign. Copy clockwise until the piece identifies one of
the 17 slots at that pointer. Mark three longer copies in advance.
Use **ee** and **iin** at pointer 1, slots 4 and 11, and **oke** at
pointer 3, slot 4. The example uses only 12 of the 68 entries.

| Word | Reset | Pointers | Input slots | Copy | Written |
|---:|---|---|---|---|---|
| 1 | Start at 4 | 4 1 | 7 11 | da · iin | daiin |
| 2 | **2 → 4** | 4 1 2 | 17 4 16 | sh · ee · al | sheeal |
| 3 | **3 → 2** | 2 3 4 1 | 1 4 1 8 | q · oke · e · dy | qokeedy |
| 4 | | 2 3 4 1 | 1 4 1 8 | q · oke · e · dy | qokeedy |
| 5 | | 2 3 4 1 | 1 4 1 8 | q · oke · e · dy | qokeedy |
| 6 | | 2 3 4 1 | 1 15 1 15 | q · ot · e · y | qotey |
| 7 | | 2 3 4 1 | 1 4 1 15 | q · oke · e · y | qokeey |
| 8 | | 2 3 4 1 | 1 4 1 15 | q · oke · e · y | qokeey |
| 9 | **2 → 3** | 3 4 1 | 15 1 8 | ot · e · dy | otedy |
| 10 | | 2 3 4 1 | 1 15 11 11 | q · ot · a · iin | qotaiin |

Save [line.py](../../data/results/2026-12-17_pointer_reset/line.py).
Run `python3 line.py` to read the words back. The reader tries the
expected pointer first. If it cannot finish a word it tries the
others. Each word here has just one possible start. To write the
line, use @ for a pointer selection and / for a space.

`python3 line.py --write @4 7 11 / @4 17 4 16 / @2 1 4 1 8 / 1 4 1 8 / 1 4 1 8 / 1 15 1 15 / 1 4 1 15 / 1 4 1 15 / @3 15 1 8 / 1 15 11 11`

### Try another page

Run `python3 line.py --read "qokeedy qotedy qokeedy qokeedy qokeey"`.
Both transcriptions of **f77r.42** begin this way. The same table
reads the five words without a reset. The second word takes slots
1 15 1 8, combining the **ot** of qotey with the **dy** of qokeedy.

Then ZL has **s aiin al**. The table cannot supply the standalone s.
IT has **raiin al**. Two resets suffice, but the last word has three
possible readings. This disagreement gives no basis for choosing
between the transcriptions.

### What the operator still needs to know

The reader can spot a failed word after seeing the writing. A writer
still needs a reason to switch pointers at those three places.
With spaces ignored, six equally short reset paths fit f108v.40.
Even keeping whole words intact, over half of their distinct orders
need at most three resets. The original order is easy to fit.

Outside f108v, only **10 of 3,861** complete ZL prose lines pass
with resets between words. All ten are four words or shorter.
The repeated input 1 4 1 8 three times in a row also needs explaining.
[See the search, neighbouring lines and controls in I585](../../data/results/2026-12-17_pointer_reset/README.md).

## 12. Look one input ahead at q

Change just the second input from **10** to **12**. The first
pointer writes one more sign and the word gains an i. The two
final turns stay exactly the same.

| First pointer | Input slots | Pieces | Word | Next pointer |
|---:|---|---|---|---:|
| 3 | 1 **10** 9 8 | qo · ka · i · n | qokain | 3 |
| 3 | 1 **12** 9 8 | qok · ai · i · n | qokaiin | 3 |
| 3 | 10 12 9 8 | d · ai · i · n | daiin | 3 |
| 2 | 12 9 8 | ai · i · n | aiin | 3 |
| 3 | 1 6 2 1 10 16 | q · ok · e · e · d · y | qokeedy | 1 |

### Write the two words

Use the [four pink arrows](../../images/teorie/f57v_v_sipky.jpg)
in their original clockwise numbering from the upper left.
The [table in lookahead.py](../../data/results/2026-12-17_pointer_cost/lookahead.py)
gives the pieces for each of the 17 slots on each pointer.

1. Mark **17.5° clockwise from the top** on the fixed rim. Select
   the input in the opposite quarter. Pointers 1, 2, 3 and 4 use
   quarters 3, 4, 1 and 2. Turn the input slot to the mark.
   Copy clockwise starting from the nearest outer sign. The table
   gives the fitted length. Advance one pointer counterclockwise.
2. Start on pointer 3, slot 1. Its outer inscription starts with
   **qok**. Look up the next input on pointer 2 before writing.
   Stop just before **o** if the next piece starts with o, or just
   before **k** if it starts with k. Otherwise take all of qok.
   At the end of a word take all three.
3. With slot 10 next, the piece is **ka**, so write **qo**.
   With slot 12 next, the piece is **ai**, so write **qok**.
   In either case finish with slot 9 on pointer 1 and slot 8 on
   pointer 4. You are back at pointer 3.

Save the script and run `python3 lookahead.py --write 1 10 9 8`
and `python3 lookahead.py --write 1 12 9 8`. The writer defaults
to pointer 3. Try `python3 lookahead.py --read qokalar shedy` to
see both failure modes.

### What these examples cost

The angle came from searching ordinary lines outside f108v.
At this angle every allowed reading of qokain starts with **qo**
on pointer 3, slot 1. Every reading of qokaiin requires **qok**
there. Letting one contact change length picked that very slot.
Removing the two words from training moved the exception elsewhere.

The fitted rule writes **8,326 of 16,145** isolated words on even
ZL folios with a free first pointer. It misses shedy. It gives
two ways to write qokalar from pointer 3, both ending ready for
pointer 2. Even knowing both pointers cannot separate these inputs.

| Slots | Pieces |
|---|---|
| 1 6 11 14 3 | q · ok · a · l · ar |
| 1 10 7 11 12 | qo · ka · l · a · r |

The rule still needs a way to choose the first pointer. Carrying
the pointer straight across spaces works less often than expected
after qokain and qokaiin. [I586 measures where a second operation
would have to help](../../data/results/2026-12-17_pointer_cost/README.md).

## 13. Keep your finger on the last pointer at a space

On [f40r](../../data/scans/f40r.jpg), find the fifth line and
follow it across the plant. The first ten words have the same
spelling in ZL and IT. The last word is **dag** in ZL and **dam**
in IT. The project's canonical REVA reading of ZL also gives dam.

> lokar qokar okar   okol ol chedy qokchd ar ar or dam

**One rule reads these eleven words in 28 turns with a single
possible path.** The writer needs the first pointer and the input
numbers grouped into words. All later pointer choices follow from
these instructions.

1. Keep the 17.5° mark and table of section 12. Start at pointer 4.
   Within a word, move one pointer counterclockwise after each input.
2. At a space, keep your finger on the pointer you **just used**.
   Start the next word there. If its first input is **10 or 13**,
   start it on pointer **1** instead.
3. The copy rule for q in section 12 can look across a space.
   At the very end there is no next piece.

For lokar, use slots 14, 5 and 14 on pointers 4, 3 and 2.
This leaves your finger on **2**. The first input for qokar
is 1, so begin there on pointer **2**. Further down, the two
copies of ar each take a single turn on pointer 3. At the next
space, input 10 brings the writer back to 1 for or.

| Word | Pointers | Input slots | Copy |
|---|---|---|---|
| lokar | 4 3 2 | 14 5 14 | l · ok · ar |
| qokar | 2 1 4 3 | 1 16 11 12 | qo · k · a · r |
| okar | 3 2 | 5 14 | ok · ar |
| okol | 2 1 4 | 6 10 14 | ok · o · l |
| ol | **1** 4 | **10** 14 | o · l |
| chedy | **1** 4 3 2 | **13** 1 10 16 | ch · e · d · y |
| qokchd | 2 1 4 3 | 1 16 12 10 | qo · k · ch · d |
| ar | 3 | 3 | ar |
| ar | 3 | 3 | ar |
| or | **1** 4 | **10** 10 | o · r |
| dam | 4 3 | 7 2 | da · m |

Download [hold_last.py](../../data/results/2026-12-18_pointer_handoff/hold_last.py).
Run `python3 hold_last.py` to try every initial pointer. It prints
the unique path and the command to write the line back. To write
just the first two words, run
`python3 hold_last.py --write 14 5 14 / 1 16 11 12 --start 4`.

### How far can we trust the example?

The rule won on odd ZL folios. Of 8,980 rules, it is the only one
that also reads the first ten words here on an even folio. The
line caught our attention as the longest result after the search.
Four of 48 distinct orders keeping the same initial signs at the
same positions also give one path. For the last sign the machine
allows d, e, k, m or r. It cannot settle the manuscript reading.

On even ZL folios the rule gives 435 uniquely readable triples
against 453.4 expected with matched neighbours. Only four of
1,900 complete multiword ZL lines pass, five after canonical
REVA conversion. The numbers in the table have no established
Latin names. [I588 gives the other examples and controls](../../data/results/2026-12-18_pointer_handoff/README.md).

### Hide the spaces

Cover the space in `qokchd ar` on f40r.5. After copying `qo · k · ch`
your finger is on pointer 4. You can finish the same string of signs
in two ways. A slash marks a space.

| Reading | Next two inputs | Pointers | Copy |
|---|---|---|---|
| Recorded `qokchd ar` | 10 / 3 | 3 / 3 | d / ar |
| Try `qokch dar` | / 7 12 | / 4 3 | / da · r |

Both readings leave your finger on **3**. Both take 28 inputs for
the whole line. No amount of following text can tell these paths
apart using the pointer alone. The visible space can.

Here is an even smaller change on [f80v.22](https://voynich.rfox.eu/site/g/i/data/scans/f80v.jpg.html#f80v.22.3).
Start on 1. Change just one input and move a space past `l`.

| Reading | Inputs | Pointers |
|---|---|---|
| Recorded `ol chey dal` | 10 **14** / 12 4 16 / 11 | 1 **4** / 4 3 2 / 2 |
| Try `o lchey dal` | 10 / **7** 12 4 16 / 11 | 1 / **1** 4 3 2 / 2 |

Pointer 4 at slot 14 and pointer 1 at slot 7 both give `l`.
At `ch` the two readings already agree again. Every word in
both versions occurs at least 20 times on odd ZL folios.
The second spacing is a test of the machine. It makes no claim
about what the scribe wrote.

[I590 counts the alternatives](../../data/results/2026-12-18_pointer_spaces/README.md)
and shows which five spaces suffice on f40r.5 if you know the word count.

### Let a second disc choose the next pointer

Here is a way to distinguish both pairs above without writing an extra
mark. It depends on where the writer starts the second disc.

1. Add a disc with positions 0 to 16. Put its zero at a fixed mark.
   Use the same input slots and pointers as in section 13.
2. Hold the second disc still while aiming for the first letter of
   each word. For the remaining letters let it turn with the input
   dial. Moving from slot 10 to slot 14 advances it four ticks.
   Count a whole quarter of 17 slots as one circuit.
3. At a space, look at the mark. **If it shows zero, start the next
   word on pointer 2.** Otherwise keep the last pointer. Inputs 10
   and 13 still take priority and start on pointer 1.

Start the f80v.22 example on pointer 1 with the second disc at zero.

| Write | Input slots | Second disc after word | Next pointer before overrides |
|---|---|---:|---:|
| ol | 10 14 | 4 | 4 |
| chey | 12 4 16 | 8 | 2 |
| dal | 11 | 8 | 2 |

Try stopping after `o` instead. You have aimed once and the second
disc is still at zero. The next word now starts on pointer 2. Slot 7
there gives `rok`, so you cannot use it to start `lchey` with `l`.

For f40r.5, start at zero before `lokar`. Its first and last inputs
are both 14, so the disc comes home. Your finger is already on 2.
By the end of `chedy` the disc shows 1. Follow the two readings from
there, using a slash for a space.

| Reading | Input slots | Disc after each word | Pointer for the following `ar` |
|---|---|---|---:|
| qokchd / ar | 1 16 12 10 / 3 | 10, 10 | 3 |
| qokch / dar | 1 16 12 / 7 12 | 12, 0 | 2 |

The second reading brings the disc home. You can still write `ar`
on pointer 2 by using slot 14. Now write `or` with inputs 10 and 10
in both readings. Both finish on pointer 4. The second disc still
shows 10 in the first reading and zero in the second.

**Only the last sign settles the choice.** With 10 showing, use
pointer 4 for `da` and 3 for `m`. At zero you must start on 2,
which offers `dal` or `dar`. So the IT ending `dam` selects the
recorded spacing. The ZL ending `dag` blocks both. Cover that
last sign and both spacings work.

**Where it breaks.** The short example starts at the third word of
f80v.22. Begin one word earlier at `qokal` and both spacings work.
On f40r.5, hide all spaces and supply the word count. The new rule
actually increases the number of possible input strings from 12,247
to 15,041. [I591 tests all 120 rules and the remaining examples](../../data/results/2026-12-18_pointer_follower/README.md).

### Three marks on the second disc

Try the last five words of [f77r.25](https://voynich.rfox.eu/site/g/i/data/scans/f77r.jpg.html#f77r.25.4).
Start on pointer 3 with the second disc at zero. Use the same
two discs as above. Replace the return at zero with three marks.
When starting the next word, follow the mark on the second disc.

| Position | Action |
|---|---|
| 9 | Start on pointer 4 |
| 12 | Step one pointer clockwise |
| 14 | Step one pointer counterclockwise |
| Anywhere else, including zero | Keep the pointer just used |

Incoming inputs 10 and 13 still start on pointer 1. This takes
priority over every mark. To reproduce the recorded text, try
these inputs.

| Word | Inputs | Copy | Disc after the word |
|---|---|---|---:|
| qokal | 1 6 11 14 | q · ok · a · l | 13 |
| shedar | 16 4 4 | sh · e · dar | 1 |
| dal | 11 | dal | 1 |
| chedy | 13 1 10 16 | ch · e · d · y | 4 |
| daror | 4 10 10 | dar · o · r | 10 |

Now move the space past `sh`. Write `qokalsh` with 1 10 7 16,
then `edar` with 1 10 14. Your finger finishes on pointer 2 in
both readings. The second disc now shows 11 instead of 1.

Copy `dal chedy` using exactly the same inputs in both readings.
You finish on pointer 2 again. Look at the second disc.

* **4** keeps pointer 2. Copy `dar · o · r`.
* **14** sends you to pointer 1. You can still copy `dar`, but
  pointer 4 has no single `o`. No sequence of inputs finishes
  `daror` from here.

Try [three_marks.py](../../data/results/2026-12-18_pointer_delay/three_marks.py)
with [hold_last.py](../../data/results/2026-12-18_pointer_handoff/hold_last.py)
in the same directory. Run `python3 three_marks.py`, then
`python3 three_marks.py "qokalsh edar dal chedy daror"`.

**The starting point matters.** These three marks were chosen on
four other examples. Here they select the visible break. But start
one word earlier on `shedy` and the table cannot even write that
word. On other folios seven delayed decisions favour the ZL break
and three favour a shift. Two of the seven test the same break in
opposite directions. [I592 gives the search and controls](../../data/results/2026-12-18_pointer_delay/README.md).

### When the same input needs two pointers

On [f107r.19](https://voynich.rfox.eu/site/g/i/data/scans/f107r.jpg.html#f107r.19.7)
the three marks can read the last five words from `dy`. Add the
preceding `cholal` and every starting position fails. Here is why.

The only way to write `dy` is slot 10 on pointer 3 for `d`, then
slot 16 on pointer 2 for `y`. At a space the rule for 10 sends us
to pointer 1, which writes `o`. Starting a test at `dy` bypasses
that rule because the first pointer is free.

Try one exception. Look at the pointer selected by the three marks.
**If it is 3 and the second disc shows zero, let incoming slot 10
stay on 3.** Otherwise use the existing rules. For this demonstration
start on pointer 2 with the second disc at 16.

| Word | Inputs | Copy | Disc after the word |
|---|---|---|---:|
| cholal | 15 10 14 16 | ch · o · l · al | 0 |
| dy | 10 16 | d · y | 6 |
| cheeody | 15 2 1 8 16 | ch · e · e · od · y | 7 |
| okeeey | 6 2 1 4 16 | ok · e · e · e · y | 0 |
| cheodaiin | 13 1 8 12 9 8 | ch · e · od · ai · i · n | 12 |
| aldy | 11 14 10 16 | a · l · d · y | 0 |

Compare `ar or` on f40r.5. After `ar` the pointer is also 3,
but the second disc shows 10. Slot 10 must go to pointer 1 for
the `o` of `or`. This is a concrete use for the extra position.

The exception was fitted to the example. Only a start at 16 lets
these six words through. Even allowing every initial position
cannot add the preceding `aiin`. [I593 tests the cost of the
priority rule and the evidence for resets](../../data/results/2026-12-18_pointer_start/README.md).

### Use the opposite copy of 10

Try [f57r.5](https://voynich.rfox.eu/site/g/i/data/scans/f57r.jpg.html#f57r.5.2).
The middle word is `daiin`. Compare two ways of writing the same
four inputs. Moving the first contact half a turn changes every
piece that follows it in the word.

| First pointer | Input 10 | Input 12 | Input 9 | Input 8 | Result |
|---|---|---|---|---|---|
| 1 | o | ch | k | v | ochkv |
| 3 | d | ai | i | n | daiin |

**A conservative repair.** Use the three marks above. Replace
the special case at zero with this instruction at a space.

1. For an incoming 10, inspect at most two further inputs in the
   same word. Start on pointer 3 if the word begins `10 12 9`
   or if the whole input word is `10 16`.
2. Otherwise start 10 on pointer 1 as before. Keep the existing
   priority for 13. Leave a 10 inside a word alone.

Start on pointer 3 with the second disc at zero. Try the entire
three-word line.

| Word | Inputs | Copy | Disc after the word |
|---|---|---|---:|
| qokcho | 1 15 10 | qok · ch · o | 9 |
| daiin | 10 12 9 8 | d · ai · i · n | 7 |
| cheeodam | 12 4 5 10 7 2 | ch · e · e · o · da · m | 14 |

### A hook that the hand cannot predict

On [f76v, lines 13 and 14](https://voynich.rfox.eu/site/g/i/data/scans/f76v.jpg.html#f76v.13.4)
find the two copies of `qol`. Look at the bench immediately to the
right of each copy. Both transcriptions record a small hook in the
upper line and a bare bench in the lower one.

| Position | First word | Middle word | Following word |
|---|---|---|---|
| f76v.13.2–4 | sheedy | qol | **sh**eedy |
| f76v.14.1–3 | qokeedy | qol | **ch**eedy |

Try a rule that lets the writer add a hook to initial ch wherever
a literal sh is unavailable. Use the [I601 entry rule](../../data/results/2026-12-18_pointer_first_read/README.md).
The first word starts on pointer 2 at disc position 5 above and
pointer 3 at position 8 below. Each excerpt allows just one of
the 68 settings.

1. At the first e of the first word, both hands reach pointer 1,
   slot 2, disc position 9.
2. Finish `e d y` and write `qo l`. You are on pointer 1, slot 7,
   disc position 12 in both lines.
3. Move one pointer clockwise to 2. Input 15 gives ch. Use
   `2 1 10 16` to finish `e e d y`. In the upper line add a hook
   to ch. In the lower line leave it bare.

The settings agree for six steps before the choice. The five
inputs of the last word also agree. A writer remembering only
those steps and inputs would have no way to choose the hook.
Neither excerpt extends one more word to the right.

If we cover up 1,382 initial benches in ZL and predict a hook
whenever the pointer departs from its ordinary row, we get 632
right. Always choosing ch gives 891. The optional spelling adds
1,622 readable excerpts and only three complete lines.
[See I604 for the scan guide, other cases and matched controls](../../data/results/2026-12-19_pointer_marked/README.md).

Try a check without wheels. Read the beginnings of
[f21r.11](https://voynich.rfox.eu/site/g/i/data/scans/f21r.jpg.html#f21r.11.3)
and [f42r.21](https://voynich.rfox.eu/site/g/i/data/scans/f42r.jpg.html#f42r.21.3).
Both start with `shol chol`. The third word is `shol` on f21r
and `chol` on f42r. Both transcriptions agree. Both pages are
assigned to hand 1 and Currier A in the catalogue. Even knowing
every preceding word in the line and the letters after the bench
leaves this choice open.

### Eight words on f54v

On [f54v.4](https://voynich.rfox.eu/site/g/i/data/scans/f54v.jpg.html#f54v.4.1)
return to the I594 rule for input 10. The change matters at the
last word. Start on pointer 2 at zero.

| Word | Inputs | Copy | Disc after the word |
|---|---|---|---:|
| dar | 4 | dar | 0 |
| chor | 15 10 10 | ch · o · r | 12 |
| cheky | 13 1 9 16 | ch · e · k · y | 15 |
| chol | 15 10 14 | ch · o · l | 14 |
| okaiin | 5 12 9 8 | ok · ai · i · n | 0 |
| chody | 12 8 16 | ch · od · y | 4 |
| chol | 15 10 14 | ch · o · l | 3 |
| dy | 10 16 | d · y | 9 |

The last two inputs would have given `o · sh` from pointer 1.
From 3 they give `d · y`. This is the only complete path from
disc position zero across all four choices of starting pointer.
Disc position 13 also works if you allow a different start.

Save [opposite.py](../../data/results/2026-12-18_pointer_bench_entry/opposite.py)
beside [hold_last.py](../../data/results/2026-12-18_pointer_handoff/hold_last.py).
Run `python3 opposite.py --narrow` for f54v.4 or
`python3 opposite.py --narrow "qokcho daiin cheeodam"` for f57r.5.

**What the repair costs.** The writer now inspects upcoming input
letters. The rule was designed around two frequent words. It cannot
keep an earlier internal `osh` or `ochk…` reading, although neither
occurs in the tested lines. Of 3,587 multiword ZL lines outside
the four fitting folios, only 13 read completely with this version.
[I594 compares the shorter instruction, the losses and the order controls](../../data/results/2026-12-18_pointer_bench_entry/README.md).

### Eight words at the end of f107r.19

Try the last eight written words on
[f107r.19](https://voynich.rfox.eu/site/g/i/data/scans/f107r.jpg.html#f107r.19.5).
ZL marks the gap after `ylar` with a comma. IT gives it an ordinary
space. Keep the written space in both cases.

Use the narrow rule above. At an active gap, try one extra instruction.
If the last contact was pointer 4 at input 8 and the incoming input
is 15, start on the opposite pointer, 2. This takes precedence over
the second disc. That one addition suffices for this example.

1. Begin on pointer 2 with the second disc at 7. Write `ylar`.
2. Leave a space but keep stepping as within a word. The input
   stays at 12. Pointer 3 gave `r`, then pointer 2 gives `ai`.
   Finish `aiin` on pointer 4 at input 8.
3. Treat the six remaining spaces as active. At the first one,
   input 15 invokes the extra instruction. Copy `ch` from pointer 2.
   No further half-turn is needed.

| Word | Inputs | Copied pieces | Disc after word |
|---|---|---|---:|
| ylar | 16 7 11 12 | y · l · a · r | 3 |
| aiin | 12 9 8 | ai · i · n | 16 |
| cholal | 15 10 14 16 | ch · o · l · al | 0 |
| dy | 10 16 | d · y | 6 |
| cheeody | 15 2 1 8 16 | ch · e · e · od · y | 7 |
| okeeey | 6 2 1 4 16 | ok · e · e · e · y | 0 |
| cheodaiin | 13 1 8 12 9 8 | ch · e · od · ai · i · n | 12 |
| aldy | 11 14 10 16 | a · l · d · y | 0 |

The 33 inputs finish on pointer 2 with the second disc back at zero.
Across 17 initial disc positions and 128 ways to handle the gaps,
only the combination above works. The previous word `sheey` has
no path in the table. The starting position of 7 was selected by
the search. We cannot derive it from the preceding text.

Save [walk.py](../../data/results/2026-12-18_pointer_distance/walk.py)
beside [hold_last.py](../../data/results/2026-12-18_pointer_handoff/hold_last.py)
and run `python3 walk.py`. The demo includes two other half-turn
conditions which never fire on this passage. The three conditions
were fitted to the manuscript. On firm gaps the improvement in
two-word readings is also typical of shuffled neighbours with the
same visible initials. [I599 gives the controls and lost readings](../../data/results/2026-12-18_pointer_distance/README.md).

### Can the wheel tell the order of the words?

On [f81r.22](https://voynich.rfox.eu/site/g/i/data/scans/f81r.jpg.html#f81r.22.1)
the writer above can produce the first eight words from phase zero.

```text
qotal chedy qol ol daiin ol chedar ol
```

It stops at the ninth word, `oly`. Keep `qotal` in place and try
every order of the other seven words. Because `ol` occurs three times,
there are 840 distinct orders. The machine can produce 352 of them.
Even a long match can leave many possible orders.

To measure this across the manuscript, take consecutive runs of at
least four words the table can write individually. Set the disc once,
keep the first word fixed, and count how often the machine reaches
the end with every gap active. It cannot reset after a difficult word.
Each row below compares 930 passages with permutations of the same words.

| Text | Initial disc setting | Complete in recorded order | Mean complete after shuffling |
|---|---|---:|---:|
| ZL manuscript runs | Zero | 124 | 121.40 |
| Same runs | Any one starting position | 328 | 319.05 |
| Messages written by this machine from zero | Zero | 930 | 219.61 |
| Messages written from random positions | Reader assumes zero | 503 | 179.32 |

The test detects order in these synthetic messages. Their inputs are
random sequences of groups sampled from readable words. Historical
plaintext could have different properties. On the manuscript runs,
the small advantage mostly disappears once the first two words stay
in place. [I603 gives the survival counts and controls](../../data/results/2026-12-18_pointer_runs/README.md).
