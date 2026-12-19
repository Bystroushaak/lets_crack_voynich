"""Check the four temporary homes and the alternation argument on the wheel."""

import random
from read68 import Card
from read68 import slot
from read68 import turn
from common import WHEEL
from common import steps
from common import write
from read68 import HOMES
from read68 import Marks
from read68 import PAPER
from read68 import cycle
from read68 import table
from read68 import trace
from common import output
from half_memory import X
from quarters import KEYS
from read68 import decode
from read68 import encode
from read68 import letter
from common import samples
from common import sources
from read68 import LETTERS
from common import capacity
from half_memory import EVA
from read68 import contacts
from read68 import settings
from quarters import support
from half_memory import START
from half_visible import OMIT
from itertools import product
from half_memory import TARGET
from itertools import pairwise
from collections import Counter
from half_memory import validate

Y = "qokedy"
DY = (2, 6, 19, 23, 36, 40, 53, 57)
STATES = tuple(product(range(1, 69), HOMES))
PAIRS = (Y + Y, Y + X, X + Y, X + X, Y * 3, Y + X + Y, X + X + Y + Y + X)
CASES = (
    ("f75r.13", 4, (Y, Y, Y)),
    ("f75r.38", 1, (X, X, Y, Y, X)),
    ("f76r.52", 2, (Y, X, Y)),
    ("f79v.19", 5, (Y, Y, Y)),
    ("f84r.15", 4, (Y, X, Y)),
    ("f108v.38", 2, (X, X, "chey", X, Y)),
    ("f108v.40", 3, (X, X, X, "qotey")),
)
SEED = 10852172


def masks():
    for mask in range(256):
        positions = tuple(p for i, p in enumerate(DY) if (mask >> i) & 1)
        if 19 in positions and 40 in positions:
            yield positions


def spelling(s, h, marks):
    """Check actual wheel signs and physical moves without using card text as a source."""
    a = contacts((s - h) % 68, marks)
    assert len({w for p, r, w in a.values()}) == 17
    for c, (p, r, w) in a.items():
        j = steps(h - 1, 0)[0][s - 1][p - 1] + 1
        assert j == cycle(s + p - h) and letter(p) == c
        validate(s, h, p, j, r, w)
        if w[0] == "q":
            assert j == 53 and r == 1
            assert (w == "q") == (WHEEL.row[p - 1] == "f")
        if w == "k":
            assert r == 1 and j == 56
        if w == "e":
            assert c == "e" and p == 9
        if w == "kee" and r == 1:
            assert j == 8 and WHEEL.row[p - 1] == "m" and WHEEL.row[p] == "f"
        if w == "dy" and r == 1:
            assert j == 46 and WHEEL.row[p - 1] in ("l", "x")
        assert w[0] != "h"
        for _, _, u in a.values():
            assert w == u or not u.startswith(w) or (w, u) in (("s", "sh"), ("k", "kee"))


def readings(state, text, card=PAPER):
    if not text:
        yield "", state
        return
    s, h = state
    for c, (p, r, w) in contacts((s - h) % 68, card.marks).items():
        if text.startswith(w):
            for m, last in readings(turn(s, h, p, w, card), text[len(w) :], card):
                yield c + m, last


def verify():
    assert len(tuple(masks())) == 64
    for p in range(1, 69):
        glyph = WHEEL.row[p - 1]
        assert (glyph == "@171;") == (slot(p) == 14)
        assert (glyph == "@172;") == (slot(p) == 17)
        assert (glyph == "v") == (slot(p) == 5)
        assert (glyph == "f") == (p in (9, 26))
    rng = random.Random(SEED)
    for s, h in STATES:
        spelling(s, h, PAPER.marks)
        for a, b in product(LETTERS, repeat=2):
            raw, last = encode((s, h), a + b)
            assert decode((s, h), raw) == (a + b, last)
        data = "".join(rng.choices(LETTERS, k=1200))
        out, last = encode((s, h), data)
        assert decode((s, h), out) == (data, last)
    for origin in ((53, 2), (53, 19), (53, 36)):
        assert encode(origin, "dee") == ("keqo", (53, 2))
        for letters in product(LETTERS, repeat=3):
            msg = "".join(letters)
            out, last = encode(origin, msg)
            assert list(readings(origin, out)) == [(msg, last)]
    for h in HOMES:
        for u in (X, Y):
            assert bool(decode((53, h), u[1:])) == (u == X and h == 53)
    print("Physical tests passed on 272 starts, 78608 pairs, 14739 literal triples and 272 long messages", flush=True)


def admissible(text, card):
    return [(s, v) for s in range(1, 69) if (v := decode((s, 2), text, card))]


def compact(card, title):
    row = {"dy": " ".join(map(str, card.marks.dy)), "extra": title}
    for tag, w in zip(("yy", "yx", "xy", "xx", "yyy", "yxy", "xxyyx"), PAIRS, strict=True):
        row[tag] = len(admissible(w, card))
    row["latin"] = int(encode(START, TARGET, card)[0] == EVA)
    return row


def checks(directory):
    base = []
    enlarged = []
    count = 0
    for dy in masks():
        for kflag in (False, True):
            marks = Marks(dy, (5, 39) if kflag else (5,))

            def menu(s, h, *, m=marks):
                return table((s - h) % 68, m)

            accepted = [support((w,), menu) for w in PAIRS]
            assert not (accepted[0] & accepted[5])
            count += len(KEYS)
            ordinary = Card(marks, 53, settings({14: 36}))
            tally = compact(ordinary, "opposite" if kflag else "first")
            assert bool(tally["yy"]) == (53 not in dy)
            for tag, mask in zip(("yy", "yx", "xy", "xx", "yyy", "yxy", "xxyyx"), accepted, strict=True):
                tally["any_" + tag] = mask.bit_count()
            base.append(tally)
        for add in (False, True):
            marks = Marks(dy, (5, 22, 39) if add else (5, 39))
            for last in HOMES:
                card = Card(marks, 53, settings({14: 36, 17: last}))
                tally = compact(card, "three" if add else "two")
                tally["on172"] = last
                success = bool(tally["yy"] and tally["yxy"])
                assert success == (last == 19 and add and 53 not in dy and 2 not in dy)
                assert tally["latin"]
                enlarged.append(tally)
    assert count == 34816
    write(directory / "dy_options.tsv", base)
    write(directory / "four_homes.tsv", enlarged)
    print(
        count,
        "two-mark settings checked, enlarged solutions",
        sum(bool(r["yy"] and r["yxy"]) for r in enlarged),
        flush=True,
    )


def paper(directory):
    assert encode(START, TARGET) == (EVA, (53, 53)) and decode(START, EVA) == (TARGET, (53, 53))
    assert decode(START, EVA + "otey")[0] == TARGET + "dleo"
    assert encode(START, TARGET + "nt")[0] == EVA + "aiinr"
    initial = admissible(EVA, PAPER)
    fit = [s for s, (msg, end) in initial if msg == TARGET]
    assert fit == [10, 27, 44, 61]
    prev = admissible("sheeal" + EVA, PAPER)
    assert {m for s, (m, last) in prev if m.endswith(TARGET)} == {"heei" + TARGET}
    assert not admissible("daiinsheeal" + EVA, PAPER)
    for name in ("zl", "it", "remotefox"):
        for locus, i, terms in CASES:
            row = sources.page(locus.split(".")[0], reading=name)
            words = tuple(t.written for t in row.words() if t.locus == locus)
            assert words[i - 1 : i - 1 + len(terms)] == terms
    book = next(b for n, b in samples() if n == "agreement")
    bundles = list(capacity.runs(book))
    pair_counts = Counter()
    for ln in bundles:
        if ln[0]["page"] in OMIT:
            continue
        seq = [t["word"] for t in ln]
        for a, b in pairwise(seq):
            if a in (X, Y) and b in (X, Y):
                pair_counts[a, b] += 1
    assert pair_counts == {(Y, Y): 12, (Y, X): 9, (X, Y): 7, (X, X): 10}
    print("Agreement pairs", pair_counts, flush=True)
    windows = []
    for locus, i, terms in CASES:
        segment = next(ln for ln in bundles if ln[0]["locus"] == locus and any(t["position"] == i for t in ln))
        j = next(j for j, t in enumerate(segment) if t["position"] == i)
        assert tuple(t["word"] for t in segment[j : j + len(terms)]) == terms
        list(terms)
        for left, right in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if left > j or right > len(segment) - j - len(terms):
                continue
            more = [v["word"] for v in segment[j - left : j + len(terms) + right]]
            raw = "".join(more)
            matches = admissible(raw, PAPER)
            utterances = set()
            for s, (msg, last) in matches:
                assert list(readings((s, 2), raw)) == [(msg, last)]
                assert encode((s, 2), msg) == (raw, last)
                utterances.add(msg)
            windows.append(
                {
                    "locus": locus,
                    "slot": i,
                    "left": left,
                    "right": right,
                    "text": " ".join(more),
                    "possible": len(matches),
                    "different": len(utterances),
                    "start": matches[0][0] if matches else "",
                    "first": matches[0][1][0] if matches else "",
                }
            )
    write(directory / "paper_windows.tsv", windows)
    trace_rows = []
    for title, text in (("latin", EVA), ("same", Y * 3), ("mixed", Y + X + Y), ("five", X + X + Y + Y + X)):
        starts = admissible(text, PAPER)
        assert starts
        s = 44 if title != "five" else starts[0][0]
        msg, end = decode((s, 2), text)
        if title == "latin":
            assert msg == TARGET
        assert encode((s, 2), msg) == (text, end)
        trace_rows.extend(dict(trial=title, **r) for r in trace((s, 2), msg))
        print(title, "starts", len(starts), s, msg, end, flush=True)
    write(directory / "paper_trace.tsv", trace_rows)
    for h in (2, 19, 36, 53):
        print(
            "home",
            h,
            "k",
            decode((53, h), "kedy"),
            "kee",
            decode((53, h), "keedy"),
            "o",
            decode((53, h), "okeedy"),
            flush=True,
        )


def run(directory):
    verify()
    paper(directory)
    checks(directory)


if __name__ == "__main__":
    run(output(__doc__))
