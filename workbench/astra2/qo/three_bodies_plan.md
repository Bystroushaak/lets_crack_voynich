# How many distinct readings of a repeated word can fit in one paragraph?

The follower check on f108v fixes eleven displacements from f78r.
On rows 34 through 52 both transcriptions share 17 complete qokeedy
words. Just three different single letters after the q stroke still
suffice there in one Kempis placement. Remove the displacement law,
the input alphabet, k and q priorities, all constraints at other q
words, and allow every other word to be arbitrary. Compare near_plan
and mixed_plan. Those used four pairs or two rows, different e cuts,
and information from unequal continuations.

Use one output stroke per plaintext letter, a single reading state
after the q stroke, a fixed reversible local key, and no contact across
the ends of the selected words. With forward grid slices at the marker,
qokeedy can begin with q, qo or qok. Starting after that stroke each
remaining literal suffix has one reading. Call those three strings
bodies. They start o, k and e respectively in the output, so their
input initials are distinct. Their allowed lengths in input letters
are 3 through 6, 2 through 5, and 3 or 4 respectively by exhaustive
segmentation. Different bodies may have the same length. No initial
k location is required. A fourth apparent route, qokar, cannot start
a written qokeedy.

Start with these weak restrictions. Ignore all other words. Put
an unknown input for each q just before its body. If the word
following qokeedy also begins with q, that one input is determined
by the preceding body, because there is a single q operation at
the end of that body. No requirement that this operation be available
elsewhere. When the following word is itself qokeedy, its body is
determined as well. All these pairs are within a line. Allow
unconstrained changes of phase between rows and arbitrary filler
for all intervening text, from one per intervening word to one per
written raw character, taking the wider range across ZL and IT.
Offer the option of even shorter fillers as a sensitivity check.
Never require the observed Latin from f78r or the identity of the
other letters. Bodies end at the last character of their word.
No unobserved filler, silent inputs, extras from labels or omitted
material between the selected words. A mere line restart has no
cost. Every gap in the input may vary independently. Use all 43
texts in the I563 reference set, with the same punctuation-free
latin17 folding, and a shuffled control if useful.

Index the triple on row 40. When all three bodies occur in the
triple, the first body on row 38 followed by its q must repeat one
of three known strings within 121 places. Otherwise two of the
three strings on row 40 must agree. Check the search against a
separate literal enumerator on short strings, plant one-, two-
and three-body examples, try a deliberately broken case and
verify every complete witness. Record shorter variants. Passing
only says that repeated plaintext groups can be located. Failure
is conditional on a common q state and the 43 available sources.
