# Read a sequence without ever choosing between two input strings

I597 fixed the active gaps and found collisions. I600 made a word
invertible given its starting arm, yet the I599 guarded joint test
still has 486 outside ZL spans with different inputs at a fixed
initial arm. Address only the decision at the gap. This plan follows
inspection of the I597 and I600 examples.

Keep every gap active. Start the first word on a supplied arm and
follower position. Use the I600 spelling with three following
contacts at P3/1. This gives one possible input per arm. The follower
is advanced by the net difference inside the word, unchanged at an
active gap. The next input word starts as follows.

* Ordinary arm B is the I592 motion with only the three marks:
  stay, or at 9 select P4, at 12 turn clockwise, at 14 counterclockwise.
* Proposed arm A is I594 with the three guarded half turns of I599.
  The preceding arm, last slot and follower determine both rules once
  the new input word is given.
* If A differs from B, try to spell the word on A. Allow this move
  only if the resulting spelling is impossible on B and no other
  nonordinary proposal could give that spelling from the same
  previous setting. Otherwise use B for this word. An ordinary
  spelling always wins when reading. At a tie of two proposals
  both fall back to their own ordinary spellings.
* In the deterministic version the reader writes the recovered input
  back to reject a departure from the recipe. A permissive control
  also accepts the ordinary option when an alternative is legible.
  The two may write the same input differently, but neither may ever
  allow two readings at a known start. No unsignalled flips or lifts.

Control variants: only B, the unguarded proposal, and a simpler
permission demanding that the spelling be impossible at **all**
other arms, or be ruled out within the next three contacts. Test
every distinct short input at every reachable expression of a gap
setting. Round-trip a Latin plant and shuffled letters including
unknown initial arm. Count changes from the frozen joint baseline
in both sources and within-line order controls. Show the known
four shifted gaps, f54v.4, both f108r collisions and the two
qokcheody cases. Exclude 40, 58, 80 and 108 in the main counts.
The fitting in both halves for I599 makes all transfer descriptive.

Expect no collisions at all under the guaranteed versions. Predict
that ordinary precedence will resolve the competing ch on f108r.8,
that the two qokcheody contexts survive, and that some old entries
are lost. A three-contact **prefix** check will probably lose
cheodal because the word shares a long beginning with cheodar.
Distinguish mechanical readability from actual coverage, independent
support, the assignment of letters and linguistic sense.
