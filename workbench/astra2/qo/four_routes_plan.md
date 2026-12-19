# Four possible routes, one per quarter or otherwise

In the three-route calculation the shortest possible qo, kee, dy
reading had to be available in at least two settings. The remaining
four books fail on physical turns, without assuming compulsory q.
The input row has four copies. I570 uses four response trees, while
the three-route result allows a separate hidden exit state but only
three fixed readings.

Give X = qokeedy four arbitrary fixed routes through its first stroke
and remainder. Do not prescribe which quarter or which marker length
selects a route. As before, each route fixes the residual input and
the exit, and a following q from a given exit has a unique input
and a fixed resulting state. When immediately followed by X that
fixes its next route. The writer emits one nonempty forward grid
slice per source letter, none across word spaces. The reader need
only recover the word by its end. No refusal of repeated letters or
identical bodies across states. Keep the 17 occurrences and strongest
of the earlier conservative budgets, called slice in exit_states.
There can be a new setting between lines, but the passage in each
book must be contiguous and in order. Count X alignments only.
All other words remain free within bounds, except at immediate
exits and the same three finite gaps as in route_wheel_plan.

Five X words on rows 38 and 40 have a following q. Among these five
at least two repeat a whole residual input plus q. Where the three
on row 40 are different, the first X of row 38 may now be new.
Then its third X must be a route from the row 40 triple, or a repeat
of its first X. Include both options. Verify against forward parses
of small examples, including all new cases.

Start on the two books giving complete Latin and Italian phrases.
If tractable, extend to all 43. Keep an unrestricted placement check
separate from any constraints using the actual wheel. Physical tests
may begin with exact local restrictions such as a repeated one-letter
return requiring zero displacement, and the two dy positions from
route_wheel_plan. Retain all alignments of interest or use exact
necessary conditions to reject them. Never report a resource limit
as a negative. A positive relaxed match needs its own explicit
certificate before interpreting any of its settings.
