# Can a different final position for each q cut rescue a source?

I567 has a common return after the marker. I570 counts compatible
response trees for several starts. The three_bodies screen held just
one state after a q command, so the three remaining readings of
qokeedy had distinct plaintext initials. Waiting for the end of a
word in bodies_delay does not remove that restriction. The twenty
surviving dictionaries all require a two-letter reading, and none
can read six neighbouring q words or meet the separate conservative
minimum gap lengths.

Give the writer one final setting for each of q, qo and qok. The
setting may include more than an angle. Identical cuts still give
the same final setting. Keep one input for the q operation from any
given state. The remaining readings of X = qokeedy need no longer
have distinct initial letters. Even identical input strings may
serve as two or three different readings, each with a separate
final state. A reader must know the setting at a word boundary and
be able to finish reading that word at its end. The writer emits one
nonempty contiguous forward slice per source letter. There is no
crossing of word boundaries, silent input or jump between source
passages. The setting can change freely between lines. Keep the
same folded 43 books.

For a deliberately loose extension, allow up to three routes for
the first stroke of X with independent residual lengths from two
to six. They may even copy the same quantity and stop in different
settings. Require a route to determine the rest of the input to X
and its exit. Do not assume a displacement law, sign identities,
q priority, any alphabet order, or the key from f78r.

The available exits are nested.

* Only a unique input on the next q and a fixed next route when
  followed immediately by X. The other following words are free.
* A non-q cannot use that input. Irrespective of availability at
  other states, the same input after the same body must begin with
  the same written sign.
* The same complete following word from the same route has the
  same first input. Allow ch, o and q beginnings, with distinct
  first inputs for those three different signs.

Use the generous grid floor from bodies_delay. A fully sliceable
intervening word requires its minimum number of strokes. Give
everything else a whole-word input. Use raw upper counts, and
also sign counts with ch and sh kept together. Compare simple
one- and two-letter lower bounds and check what fails in the
smallest instructive case. Use the same one-per-word floor and
raw upper limit as the earlier loose run for calibration.

Implement a second solver. Four locations with X X imply that two
of the pairs have the same starting route. Starting just after
their q command, at least five input letters must recur. On row 40
there is X X X followed by q. If the three routes there differ,
the first X of row 38 must match one of them including its following
q input. Otherwise two of the three routes on row 40 already
repeat including the q input. Seed on these repeats. Check against
the first implementation and an independent exhaustive search
on small cases. Plant cases with coincident initials, identical
readings in separate states, and a violation. If a family survives,
save and verify the full witness and try the earlier adjacent word
constraints. If none survives, prefer the weakest conditions that
still suffice. Report failures as conditional source exclusions.
