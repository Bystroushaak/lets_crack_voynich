# Can the I586 pointer reader recover hidden counts?

Use complete readable ZL and IT prose lines as in I586, excluding
f57v, f66r, f108v and fRos. Mark each a followed by one or more
i signs and then n within a word. Hide the number and try one,
two and three i signs. Mask other targets in the same word or
line too. Report cases outside this range separately. A prediction
requires exactly one allowed count or a unique minimum cost. Ties
and failures are abstentions. Retain all targets in the denominator.

* Test the existing I586 lookahead example in isolation, separating
  qokain and qokaiin from the rest. The rule already saw the data.
* Select a fresh setting by the I586 escape cost using only odd ZL
  lines with **no** target anywhere. Use the shortest distinguishing
  pieces with word resets and an arbitrary line start. Repeat with
  free distinguishing lengths. Score even ZL and IT. Treat IT as
  a reading check on the same book. Refit the other way as a check.
* Compare to always choosing two, and to the most frequent count
  for the same masked word in the training fold. Break frequency
  ties by the training marginal. Compare on identical positions.
  Also compare isolated words and the whole line with free word
  resets, using the same fitted geometry. Check whether neighbouring
  words resolve any ties. Use no other word's true count in scoring.
* Record what happens on the qok pair and on other masked words.
  Distinguish structural ambiguity from disagreements between
  transcriptions. Test planted counts and an independent search.
