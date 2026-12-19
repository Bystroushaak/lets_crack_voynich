"""Replay a single illustrative setting forwards and backwards. Record the first failures."""

import csv
from common import folio
from common import write
from common import output
from common import latin17
from common import sources
from length_fit import pairs
from return_reader import NAMES
from return_reader import decks
from return_reader import inner
from return_reader import plain
from return_reader import joined
from return_reader import series
from return_reader import stroke
from length_verify import accepts
from length_verify import exhaust
from return_reader import example
from return_reader import read_text

D = decks()[33]
HOME = 2
RULE = "direct"


def deck_table():
    for i, c in enumerate(NAMES):
        ((p, r),) = inner(HOME)[i][D.symbols[i]]
        yield {"letter": c, "primary": p + 1, "opposite": (p + 34) % 68 + 1, "ring": r, "ordinary": D.symbols[i]}


def inverse(state, written):
    """Align the outer q, then read the inner spoke and its side without looking at k."""
    p = (HOME + 52 - state) % 68
    i = p % 17
    long = D.spokes[i] == p
    if not long:
        assert (p + 34) % 68 == D.spokes[i]
    assert written == ("qok" if long else "qo")
    return NAMES[i]


def check_group(trace):
    for s in trace:
        if s.wrote.startswith("q"):
            assert inverse(s.before - 1, s.wrote) == s.input
        else:
            assert D.symbols.index(s.wrote) == NAMES.index(s.input)


def control_text():
    words = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    assert any("beate" in row for row in words)
    p = example(D, HOME, HOME, RULE, "beate")
    assert joined(p) == "qokmqokm"
    assert [s.wrote for s in p] == ["qok", "m", "qo", "k", "m"]
    check_group(p)
    return p


def local_lines():
    for loc, stop in (("f66r.54", 8), ("f75r.38", 6), ("f77r.29", 5), ("f108v.40", 9)):
        number = loc.split(".")[0]
        a, b = [folio(number, reading)[loc][:stop] for reading in ("zl", "it")]
        assert [x.written for x in a] == [x.written for x in b]
        assert all(w.before == " " and not w.uncertain for w in a[1:] + b[1:])
        assert not a[0].uncertain and not b[0].uncertain

        text = "".join(w.written for w in a)
        trail = read_text(D, HOME, HOME, text, RULE)
        assert trail and example(D, HOME, HOME, RULE, plain(trail)) == trail
        check_group(trail)

        state = HOME
        replay = []
        for i, w in enumerate(a):
            piece = read_text(D, HOME, state, w.written, RULE)
            replay.extend(piece)
            for j, s in enumerate(piece):
                yield dict(line=loc, word=i + 1, spelling=w.written, step=j + 1, **vars(s))
            state = piece[-1].after - 1
        assert replay == trail


def failures():
    words = folio("f66r", "zl")["f66r.55"]
    lead = "".join(w.written for w in words[:2])
    assert lead == "ykeeodychoekeey"
    after = read_text(D, HOME, HOME, lead, RULE)[-1].after
    assert after == 5 and words[2].written == "okeody"
    blocked = stroke(D, HOME, after - 1, D.symbols.index("o"), RULE)
    assert blocked.landed == 19 and blocked.wrote == "qo"
    assert read_text(D, HOME, HOME, lead + "o", RULE) is None
    assert "cth" in words[6].written

    for tr in ("zl", "it"):
        text = "".join(w.written for w in folio("f66r", tr)["f66r.55"])
        assert all(read_text(D, HOME, s, text, RULE) is None for s in range(0, 68, 2))

    line = folio("f108v", "zl")["f108v.40"]
    assert line[9].before == "," and line[9].written == "qotaiin"
    assert read_text(D, HOME, HOME, "".join(w.written for w in line), RULE) is None
    print("f66r.55 fails at", blocked)
    print("f108v.40 fails when the doubtful gap before qotaiin is joined")


def check_selection(directory):
    key = decks()[52]
    rows = list(pairs(series()))
    training = [r for r in rows if r.source == "zl" and not r.held]
    assert exhaust(key, list(range(17)), 6, training) == (324, 357, 1)
    assert [w for i, w in enumerate(key.symbols) if (324 >> i) & 1] == ["d", "y", "e"]
    with (directory / "length_keys.tsv").open() as handle:
        records = [r for r in csv.DictReader(handle, delimiter="\t") if r["rule"] == "short"]
    best = max(int(r["train"]) for r in records)
    print("short training ties", [(r["key"], r["home"], r["held"]) for r in records if int(r["train"]) == best])

    for r in rows:
        x, y, z = [int(accepts(key, 6, (r.left, r.right), rule)) for rule in (0, "free_first", 324)]
        if x != y or y != z:
            yield {
                "sample": r.source,
                "part": "held" if r.held else "train",
                "site": r.where,
                "left": r.left,
                "right": r.right,
                "short": x,
                "free_first": y,
                "mask": z,
            }


def run(directory):
    write(directory / "deck33.tsv", deck_table())
    write(directory / "beate.tsv", [vars(s) for s in control_text()])
    write(directory / "lines.tsv", local_lines())
    failures()
    write(directory / "differences.tsv", check_selection(directory))


if __name__ == "__main__":
    run(output(__doc__))
