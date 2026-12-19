# Require the exits as well as the repeats

For each W (qokeedy, qokedy) compare every start of W in an
uninterrupted run with WWW... Record exact common prefix length m
when there is a following difference and a right-censored length
when the run ends first. The agreement histogram is already known.
Here the reader must distinguish ordinary steps immediately in
the matched part of the text, including incomplete repeats. Use
one step for each ordinary o, k, e, d or y along the path. The
first q of each W starts an emission, with its length known from
the pre-contact state. Count a marker whose first q is visible
as a complete plaintext input, even if the visible text ends
earlier than the marker. Spaces carry no independent information.

For each choice i of first cut define N_i(m) as the number of
source positions matching the letters needed to produce the first
m printed characters starting just *after* the first marker.
Count every later q as one letter including its fixed continuation.
A deterministic reader and writer force exactly those letters.
A mismatch inside a mandatory marker is impossible. The next
input is fixed whenever q is reached. For each i, N_i(m)-N_i(m+1)
bounds observed exact divergences at m and N_i(m) bounds all
hits of length at least m together. Sum these capacities over i.
Grant an exact mismatch even at the very end of a source where
there might be no next input. Check every observed depth. Exact
and censored hits use different tests. If the forced path leaves
WWW... at an unusual longer marker, this projection needs a
change. Restrict conclusions here to the indicated choices.

Check both known blocks in the two-length test. For a triple
using only one, finish the other assignment or give a rigorous
upper bound. For three lengths start with triples that use all
three. Repeat on planted plaintext and small strings by literal
emission. Compare the earlier shuffled controls, a book with
both spellings under one key if any, and the same rule with
short and long e runs considered separately. Record the assumptions
needed for a failure each time. This comparison still measures
a necessary condition on reference books.
