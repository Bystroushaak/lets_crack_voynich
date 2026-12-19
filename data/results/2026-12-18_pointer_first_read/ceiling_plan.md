# Which words are impossible under every choice at their edges?

Diagnostic for the I601 coverage ceiling after seeing the I602 examples.

I586 minimized the number of single-sign escapes in complete lines.
I598 bounded the movement between individually readable words.
Here keep the same fitted I586 pieces as I601 but give up every
constraint on the neighbouring words. Ask about the interior of a
visible word. No recovered language or new entry rule is involved.

* Count words and complete lines with every word eligible independently.
  First use I601 spelling, then permit every q length at each P3/1,
  then even allow incomplete contacts at both visible ends. Every
  starting row is available at every word. Check the last extension
  with a second implementation on character strings.
* A fragment is intrinsically excluded by the internal motion if
  it cannot occur even inside an arbitrarily extended continuous
  output. Enumerate minimal excluded contiguous fragments on the
  literal sign segmentation used by I586. Both the prefix and
  suffix one sign shorter must be possible. Count occurrences of
  a fragment at most once per token. Different fragments may overlap.
  Compare identical positions in the two transcriptions. Separately
  test words without any sign absent from the repertoire.
* Allow an arbitrary new row after every contact as a ceiling.
  Distinguish lack of any piece, impossible neighbouring pieces
  and a forced change to the row schedule. Tabulate the minimum
  count and possible internal sites of row changes with both word
  edges free. This is an optimistic lower bound with arbitrary
  input and free q lengths. A jump is not a proposed writing rule.
* In particular expect shedy to fail in every ordinary continuous
  context, even though shdy and chedy work. Determine all one-jump
  places for shedy. Inspect the failed positions in f10r.1 and
  f76r.56. Do not select among table geometries or change the
  meaning of a sign after the count.
* Test planted interior substrings cut from known output and
  check costs against exhaustive short runs. Use the same outside
  sample as I601. Movable spaces inside the word, inserted letters,
  and a different set of contacts are changes of model.
