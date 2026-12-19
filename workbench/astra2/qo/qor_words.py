"""
Necessary ordinary vocabularies for the three marked lines of the qor block.
"""

from short54 import A
from short54 import B
from short54 import C
from short54 import D
from common import folio
from common import write
from inner54 import cuts
from short54 import LINE
from common import output
from column66 import column
from inner54 import collision
from inner54 import footprint
from itertools import product
from inner54 import restricted
from functools import lru_cache
from inner54 import prefix_free
from itertools import combinations

SECOND = "ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin"
THIRD = "dsheol okaiin sheodaiin"
COMMON = frozenset(["aiin", "ch", "d", "e", "k", "o", "r", "t", "y"])
VARY = (("dar", "ar", "a"), ("she", "sh"), ("ol", "l"))
LABELS = ("y", "d", "o")


def validate():
    signs = [(a, b, c) for a, b, c, i in column() if b == "qor"]
    assert signs == [(f"f66r.{54+i}", "qor", u) for i, u in enumerate(LABELS)]
    for name in ("remotefox", "zl", "it", "paper"):
        page = folio("f66r", name)
        block = panel("tch", name == "it", False)
        for i, words in enumerate(block, 54):
            row = page[f"f66r.{i}"]
            assert all(not w.uncertain and len(w.variants) == 1 for w in row)
            assert tuple(w.written for w in row) == words
    assert not cuts("chctho")
    assert cuts("rotaiin") == (("r", "o", "t", "aiin"),)
    assert cuts("okaiin") == (("o", "k", "aiin"),)


def panel(bench="tch", it=False, open_bench=True):
    middle = SECOND.replace("choekeey", "choekchy") if it else SECOND
    if open_bench:
        middle = middle.replace("cth", bench)
        assert "".join(middle.split()).replace(bench, "cth") == "".join(
            (SECOND.replace("choekeey", "choekchy") if it else SECOND).split()
        )
    return LINE, tuple(middle.split()), tuple(THIRD.split())


def permits(terms):
    if restricted(terms):
        return False

    clash = collision(terms)
    return not clash or sum(map(len, clash)) > 8


@lru_cache(None)
def extension(terms, word):
    return tuple((terms | footprint(x), x) for x in cuts(word) if permits(terms | footprint(x)))


@lru_cache(12000)
def vocabularies(words):
    order = sorted(range(len(words)), key=lambda i: (len(cuts(words[i])), words[i]))
    states = {frozenset(): (0, ())}
    for i in order:
        more = {}
        for old, (prior, sections) in states.items():
            for new, cuts_ in extension(old, words[i]):
                cost = prior + len(cuts_)
                if new not in more or cost < more[new][0]:
                    more[new] = cost, sections + ((i, cuts_),)
        states = more

    answers = {}
    for terms, (cost, sections) in states.items():
        aligned = tuple(x for _, x in sorted(sections))
        assert tuple("".join(v) for v in aligned) == words
        assert footprint(sum(aligned, ())) == terms
        answers[terms] = (cost, aligned)
    return answers


def choices(terms, w):
    return tuple(t for t in cuts(w) if footprint(t) <= terms)


def forced(data):
    return frozenset.intersection(*data)


def reduced(words, required, whole=None):
    candidates = list(dict.fromkeys(words))
    for k in range(1, len(candidates) + 1):
        for subset in combinations(candidates, k):
            if whole is not None and whole not in subset:
                continue
            if not required <= set().union(*(set().union(*map(footprint, cuts(w))) for w in subset)):
                continue
            data = vocabularies(subset)
            assert data
            if required <= forced(data) and (whole is None or all(whole not in t for t in data)):
                return subset
    raise AssertionError(required)


def run(folder):
    validate()
    scores = []
    menus = []
    for bench, it in product(("tch", "cht"), (False, True)):
        words = sum(panel(bench, it), ())
        permitted = vocabularies(words)
        print(bench, it, len(permitted), min(n for n, v in permitted.values()), sorted(forced(permitted)), flush=True)
        if not it:
            assert set(permitted) == {COMMON | set(x) for x in product(*VARY)}
        for terms, (cost, groups) in sorted(permitted.items(), key=lambda g: (g[1][0], sorted(g[0]))):
            scores.append(
                {
                    "bench": bench,
                    "reading": "it" if it else "remotefox",
                    "n": cost,
                    "prefix": int(prefix_free(terms)),
                    "marks": " ".join(sorted(terms)),
                    "cuts": " ".join("|".join(p) for p in groups),
                    "first": sum(map(len, groups[:8])),
                    "options_A": len(choices(terms, A)),
                    "options_B": len(choices(terms, B)),
                    "options_C": len(choices(terms, C)),
                }
            )
            if not it and bench == "tch":
                for word in sorted(set(words) | {"qor"}):
                    menus.append(
                        {
                            "row": len(scores),
                            "word": word,
                            "options": " ".join("|".join(k) for k in choices(terms, word)),
                        }
                    )
    write(folder / "qor_words.tsv", scores)
    write(folder / "qor_cuts.tsv", menus)
    # The five letters are enough to force literal e, o, d, y after k.
    targets = frozenset("keody")
    witnesses = []
    for it in (False, True):
        words = sum(panel("tch", it), ())
        for tag, required in (("keody", targets), ("split", frozenset())):
            if not required <= forced(vocabularies(words)):
                continue
            proof = reduced(words, required, D if tag == "split" else None)
            print(tag, it, proof, flush=True)
            witnesses.append(
                {"test": tag, "it": int(it), "needed": " ".join(sorted(required)), "words": " ".join(proof)}
            )
    write(folder / "qor_forced.tsv", witnesses)


if __name__ == "__main__":
    run(output(__doc__))
