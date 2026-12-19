# One disc, one fixed line and a fingertip

17 Dec 2026. A check of mechanical equivalence. There is no search for new
letter names or manuscript matches in this step.

I567 and I566 use the relative position after a shared turn and a return.
I567 restricts the available homes and the units. Keep the actual decisions
of readwolf, both cards from read54 and both ligatures from readqor. A circle
with clockwise sectors sits in front of one fixed line on a sheet. The
sector at the line decides whether to use the exceptional mark. Put a
finger on the **sheet** beside the chosen sector, then turn the circle
until a tagged home reaches the finger. Test with 17 sectors for the wolf
and 68 for the cards with a choice of quarter. The ordinary home might be
in any quarter. A change of quarter must be determined before turning.

Compare an implementation that only sees the physical sectors with the
two-disc transition at every legal start, for every input and ordered pair.
Read back joined strings independently, including 1,200-letter strings
from every start. Test a deliberately wrong direction and a return to
one fixed home on every exceptional move. Count immediately different
letters written and different future states separately. Check the two
Italian examples and the complete joined manuscript fixtures in both
directions. The terminal state compared is what the operator can observe
at the line. An absolute outer position can be lost.

Compute all reachable states and the coarsest partition with the same
future stroke sequence for every input. Check any minimum with an explicit
short distinguishing input for every different pair of classes. This
count is specific to a deterministic writer with no hidden notes. It
measures information needed by the rule, never the number of physical
rings used by a historical writer. A separate proof is needed for the
inverse and for any scheme relying on the absolute outer position.
