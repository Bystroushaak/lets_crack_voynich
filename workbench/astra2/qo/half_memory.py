"""One opposite inner setting carries a visible distinction through exactly one turn."""

import random
from common import WHEEL
from common import steps
from common import write
from bodies_next import X
from common import output
from common import latin17
from common import sources
from audit78 import details
from bodies_next import show
from four_routes import read
from itertools import product
from collections import Counter
from functools import lru_cache
from return_reader import NAMES
from bodies_next import read_tsv

BOOK = "latin_michael_scot_liber_introductorius"
LETTERS = "ibgtduocenmashlfr"
SPOKES = (52, 2, 20, 4, 5, 23, 7, 25, 9, 61, 62, 12, 30, 48, 32, 67, 34)
RINGS = (4, 4, 4, 4, 3, 3, 3, 3, 3, 3, 4, 3, 4, 3, 4, 3, 3)
MARKS = ["al", "l", "x", "r", "o", "f", "y", "ar", "e", "aiin", "dy", "kee", "s", "sh", "t", "v", "ch"]
DEFAULT = dict(zip(LETTERS, zip(SPOKES, RINGS, MARKS, strict=True), strict=True))
REPAIRS = {"a": (46, 4, "ar"), "m": (45, 4, "dar")}
STATES = tuple(product(range(1, 69), (2, 36)))
START = (44, 2)
TARGET = "mcuedamhabe"
EVA = X * 3 + "q"
SEED = 1084003


def cycle(i):
    return (i - 1) % 68 + 1


def symbol(p):
    return WHEEL.row[p - 1]


def visible(s, h):
    """What the writer sees under the three outside marks before turning."""
    under = {j: cycle(h + j - s) for j in (53, 8, 46)}
    keep = symbol(under[8]) == "m" and symbol(cycle(under[8] + 1)) == "f"
    take = symbol(under[46]) in ("l", "x")
    assert keep == (under[8] in (8, 25))
    assert take == (under[46] % 17 in (2, 6))
    assert not (keep and take)
    return under, keep, take


def validate(s, h, p, j, r, u):
    assert steps(h - 1, 0)[0][s - 1][p - 1] + 1 == j
    part = WHEEL.on_spoke((j if r == 1 else p) - 1)[r]
    assert any("".join(part.signs[part.under : b]) == u for b in range(part.under + 1, len(part.signs) + 1))


@lru_cache(None)
def actions(s, h):
    under, swap, dy = visible(s, h)
    choices = DEFAULT.copy()
    if swap:
        choices["c"] = (under[8], 1, "kee")
        choices["a"] = REPAIRS["a"]
    if dy:
        choices[LETTERS[(under[46] - 1) % 17]] = (under[46], 1, "dy")
        choices["m"] = REPAIRS["m"]
    q = under[53]
    choices[LETTERS[(q - 1) % 17]] = (q, 1, "q" if symbol(q) == "f" else "qo")

    inverse = {}
    for c, (p, r, u) in choices.items():
        j = cycle(s + p - h)
        assert LETTERS[(p - 1) % 17] == c
        assert r != 1 or j in (8, 46, 53)
        validate(s, h, p, j, r, u)
        assert u not in inverse
        inverse[u] = c
    assert len(choices) == 17 and set(choices) == set(NAMES)
    assert all(not u.startswith("h") for u in inverse)
    for u, v in product(inverse, repeat=2):
        assert u == v or not v.startswith(u) or (u, v) == ("s", "sh")
    return choices


def after(s, h, p, r, u, half):
    return cycle(s + p - h), 36 if half and u.startswith("q") and symbol(p) == "@171;" else 2


def encode(state, msg, half=True):
    stream = []
    for c in msg:
        p, r, u = actions(*state)[c]
        state = after(*state, p, r, u, half)
        stream.append(u)
    return "".join(stream), state


@lru_cache(None)
def inverse(s, h):
    return tuple(sorted(((u, p, r, c) for c, (p, r, u) in actions(s, h).items()), key=lambda z: -len(z[0])))


def decode(state, text, half=True):
    at = 0
    letters = []
    while at < len(text):
        for u, p, r, c in inverse(*state):
            if text.startswith(u, at):
                state = after(*state, p, r, u, half)
                letters.append(c)
                at += len(u)
                break
        else:
            return None
    return "".join(letters), state


def record(state, msg, half=True):
    for i, c in enumerate(msg, 1):
        s, h = state
        p, r, u = actions(*state)[c]
        state = after(*state, p, r, u, half)
        j, g = state
        data = details(s, c, p, h, u, j)
        assert data["ring"] == r
        yield dict(number=i, home=h, **data, reset=g)


def verify():
    assert sorted(LETTERS) == sorted(NAMES) and len(LETTERS) == 17
    assert all((p - 1) % 17 == i for i, p in enumerate(SPOKES))
    assert {s for s in range(1, 69) if symbol(s) == "f"} == {9, 26}
    assert {s for s in range(1, 69) if symbol(s) == "@171;"} == {14, 31, 48, 65}
    rng = random.Random(SEED)
    for state in STATES:
        for a, b in product(LETTERS, repeat=2):
            out, end = encode(state, a + b)
            assert decode(state, out) == (a + b, end)
        data = "".join(rng.choices(LETTERS, k=1200))
        for half in (False, True):
            out, end = encode(state, data, half)
            assert decode(state, out, half) == (data, end)
    print("All 2312 single contacts, 39304 pairs and 272 long messages checked", flush=True)


def reference(folder):
    n = 0
    words = []
    text = {}
    for line in sources.corpora.words("latin", tokenizer="model", only=BOOK):
        for word in line:
            data = show(bytes(latin17.fold(word)))
            if 334999 <= n <= 335031:
                words.append({"at": n, "word": word, "folded": data})
                for i, c in enumerate(data):
                    text[n + i] = c
            n += len(data)
        if n > 335031:
            break
    assert [v["word"] for v in words] == ["item", "animalium", "quedam", "habent", "corrium", "cum"]
    assert "".join(text[i] for i in range(335011, 335024)) == TARGET + "nt"
    write(folder / "scot_words.tsv", words)

    row = next(r for r in read_tsv(folder / "four_last.tsv") if r["book"] == BOOK and r["case"] == "1763")
    fixed = {s[0]: int(s[1:]) for s in row["key"].split()}
    assert len(fixed) == 14 and row["home"] == "2"
    assert all(LETTERS[(v + 1) % 17] == c for c, v in fixed.items())
    candidate = next(v for j, v in enumerate(read(folder / "four", BOOK), 1) if j == 1763)
    (key, _), n, trial = candidate
    assert n == 42 and key == (("cu", "e"), ("dam", "h"), ("ab", "e"), ("lem", "o"))
    assert trial[5:8] == ((335012, 2, 0), (335015, 3, 1), (335019, 2, 2))
    for name in ("zl", "it", "remotefox"):
        page = sources.page("f108v", reading=name)
        row = [v.written for v in page.words() if v.locus == "f108v.40"]
        assert row[1:6] == ["sheeal", X, X, X, "qotey"]


def local(folder):
    raw = list(record(START, TARGET))
    assert [v["spoke"] for v in raw] == [11, 25, 40, 9, 5, 12, 62, 65, 12, 19, 9]
    assert [v["after"] for v in raw] == [53, 8, 46, 53, 56, 66, 58, 53, 29, 46, 53]
    assert encode(START, TARGET) == (EVA, (53, 2))
    assert decode(START, EVA) == (TARGET, (53, 2))
    assert encode(START, TARGET, False) == (X * 2 + "qoardyq", (53, 2))
    assert decode(START, EVA, False) == ("mcuedamhcue", (53, 2))
    assert encode(START, TARGET + "nt") == (X * 3 + "qaiinr", (46, 2))
    assert decode(START, X * 3 + "qotey") == (TARGET + "dleo", (30, 2))
    # Every state that writes the final u of animalium before this example.
    previous = [(s, h, w) for s, h in STATES for w, t in [encode((s, h), "u")] if t == START]
    assert previous == [(23, 2, "f"), (57, 36, "f")]
    starts = {state for state in STATES if encode(state, TARGET)[0] == EVA}
    assert starts == set(product((10, 27, 44, 61), (2, 36)))
    assert not any(encode(state, TARGET, False)[0] == EVA for state in STATES)
    matches = []
    for state in STATES:
        got = decode(state, "sheeal")
        if got and got[1] in starts:
            matches.append(
                {"outer": state[0], "inner": state[1], "letters": got[0], "end": got[1][0], "reset": got[1][1]}
            )
        if state in starts:
            assert encode(state, TARGET + "nt") == (X * 3 + "qaiinr", (46, 2))
            assert decode(state, X * 3 + "qotey") == (TARGET + "dleo", (30, 2))
        assert encode(state, "u" + TARGET)[0] != "l" + EVA
    assert {v["letters"] for v in matches} == {"heei"}
    assert not any(decode(state, "daiin" + "sheeal" + EVA) for state in STATES)
    write(folder / "half_predecessors.tsv", matches)
    write(folder / "half_memory.tsv", raw)
    write(folder / "half_nomemory.tsv", record(START, TARGET, False))
    print("Before the fragment", previous, "after", encode(START, TARGET + "nt")[0], flush=True)


def inspection(folder):
    raw = []
    for half in (False, True):
        for text in (X, X * 2, X * 3, EVA, X * 3 + "qotey", "sheeal" + EVA):
            for state in STATES:
                got = decode(state, text, half)
                if got:
                    message, end = got
                    assert encode(state, message, half) == (text, end)
                    raw.append(
                        {
                            "half": int(half),
                            "text": text,
                            "outer": state[0],
                            "inner": state[1],
                            "input": message,
                            "end": end[0],
                            "reset": end[1],
                        }
                    )
    write(folder / "half_starts.tsv", raw)
    print(Counter((r["text"], r["half"]) for r in raw), flush=True)
    for deck in ("zl", "it", "remotefox"):
        rows = list(sources.page("f108v", reading=deck).lines())
        hits = [
            (ln[0].locus, j + 1)
            for ln in rows
            for j in range(len(ln) - 2)
            if all(t.written == X for t in ln[j : j + 3])
        ]
        print(deck, hits, flush=True)
        assert ("f108v.40", 3) in hits


def run(folder):
    verify()
    reference(folder)
    local(folder)
    inspection(folder)
    write(
        folder / "half_key.tsv",
        (
            {"input": c, "slot": LETTERS.index(c) + 1, "displacement": (p - 2) % 17, "spoke": p, "ring": r, "mark": u}
            for c, (p, r, u) in DEFAULT.items()
        ),
    )


if __name__ == "__main__":
    run(output(__doc__))
