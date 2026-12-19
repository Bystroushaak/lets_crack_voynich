"""Test uniform physical extensions of k on f78r with actual q and k destinations."""

import numpy as np
from near import Local
from common import WHEEL
from common import steps
from common import write
from common import output
from anchor_books import SPAN
from anchor_books import scan
from anchor_books import parts
from anchor_books import spell
from functools import lru_cache
from patterns import references
from return_reader import NAMES
from collections import defaultdict

Q = 52
TARGETS = (17, 34)
ACTIONS = (("k", ("e", "d", "y")), ("k", ("e", "dy")), ("ke", ("d", "y")), ("ke", ("dy",)), ("ked", ("y",)))
DA = {1: ("dal",), 2: ("d", "al"), 3: ("d", "a", "l")}
PLANTS = (("ibf", "iog", "bb", "iog", "fd"), ("imn", "mog", "es", "nog", "ic"))


def fast_pieces():
    out = defaultdict(set)
    for r in (1, 3, 4):
        for i in range(68):
            a = WHEEL.on_spoke(i)[r]
            if not a:
                continue
            for j in range(a.under + 1, len(a.signs) + 1):
                out["".join(a.signs[a.under : j])].add((r, i))
    return out


PIECES = fast_pieces()


def splits(text):
    if not text:
        yield ()
    for n in range(1, len(text) + 1):
        if text[:n] in PIECES:
            for rest in splits(text[n:]):
                yield (text[:n],) + rest


def family(u):
    if u.startswith("k"):
        return "K"
    if u.startswith("q"):
        return "Q"
    return u


def traces(k, body, factors):
    a, b, c, h, d = factors
    assert len(a) == len(body) and len(d) == 2
    tail = DA[len(c)]

    def via_q(b):
        return ("o", k) if len(b) == 3 else (k,)

    def to_q(b):
        return ("q",) if len(b) == 3 else ("qo",)

    return (
        ("K", a + b[0], body + to_q(b)),
        ("Q", b[1:], via_q(b)),
        ("K", a + c + h[0], body + tail + to_q(h)),
        ("Q", h[1:], via_q(h)),
        ("K", a + d, body + ("o", k)),
    )


def tree(paths):
    forward = {}
    back = {}
    for start, msg, labels in paths:
        assert len(msg) == len(labels)
        context = (start,)
        for c, u in zip(msg, labels):
            if forward.setdefault((context, c), u) != u or back.setdefault((context, family(u)), c) != c:
                return False
            context += (u,)
    return True


def displacement(paths, forced):
    digits = {}
    in_use = set()
    roots = {"K": 0, "Q": 1}

    def visit(i, j, state):
        if i == len(paths):
            return True
        _start, msg, labels = paths[i]
        if j == len(msg):
            return i + 1 == len(paths) or visit(i + 1, 0, roots[paths[i + 1][0]])
        c = msg[j]
        target = roots.get(family(labels[j]))
        if target is not None:
            options = [(target - state) % 17]
        elif c in digits:
            options = [digits[c]]
        else:
            options = range(17)
        for v in options:
            nxt = (state + v) % 17
            if forced and target is None and nxt in (0, 1):
                continue
            if c in digits:
                if digits[c] == v and visit(i, j + 1, nxt):
                    return True
            elif v not in in_use:
                digits[c] = v
                in_use.add(v)
                if visit(i, j + 1, nxt):
                    return True
                del digits[c]
                in_use.remove(v)
        return False

    seq = sorted(paths, key=lambda r: len(set(r[1])))
    paths = seq
    return visit(0, 0, roots[paths[0][0]])


@lru_cache(None)
def options(offset, k_target, u, forced):
    if family(u) == "K":
        return ((k_target - offset) % 68,) if (1, k_target) in PIECES[u] else ()
    if family(u) == "Q":
        return ((Q - offset) % 68,) if (1, Q) in PIECES[u] else ()
    pts = {((j - offset) % 68 if ring == 1 else j) for ring, j in PIECES[u]}
    return tuple(p for p in sorted(pts) if not forced or (p + offset) % 17 not in (0, 1))


def physical(paths, k_target, forced, homes=range(68), fixed=False):
    inputs = {}
    letters = {}
    shown = {}
    written = {}
    roots = {"K": k_target, "Q": Q}
    paths = sorted(set(paths), key=lambda path: (len(set(path[1])), path))

    def visit(i, j, state):
        _, msg, labels = paths[i]
        if j == len(msg):
            return i + 1 == len(paths) or visit(i + 1, 0, roots[paths[i + 1][0]])
        c = msg[j]
        u = labels[j]
        f = family(u)
        offset = (state - home) % 68
        for p in options(offset, k_target, u, forced):
            letter = p % 17
            if fixed and NAMES[letter] != c:
                continue
            if letters.get(letter, c) != c or inputs.get(c, letter) != letter:
                continue
            if shown.get((state, f), c) != c or written.get((state, c), (u, p)) != (u, p):
                continue
            new_c = c not in inputs
            new_link = (state, c) not in written
            letters[letter] = c
            inputs[c] = letter
            shown[state, f] = c
            written[state, c] = u, p
            if visit(i, j + 1, (offset + p) % 68):
                return True
            if new_c:
                del letters[letter], inputs[c]
            if new_link:
                del shown[state, f], written[state, c]
        return False

    for home in homes:
        if visit(0, 0, roots[paths[0][0]]):
            for start, msg, labels in paths:
                s = roots[start]
                for c, u in zip(msg, labels):
                    label, p = written[s, c]
                    assert label == u and p % 17 == inputs[c]
                    s = steps(home, 0)[0][s][p]
                    assert any((r, s if r == 1 else p) in PIECES[u] for r in (1, 3, 4))
                    assert s == roots.get(family(u), s)
                    if forced and family(u) not in roots:
                        assert s % 17 not in (0, 1)
            return home + 1
        assert not inputs and not letters and not shown and not written
    return 0


def check():
    assert set(splits("edy")) == {("e", "dy"), ("e", "d", "y")}
    assert set(splits("dal")) == set(DA.values())
    assert set(splits("ok")) == {("o", "k")}
    assert set(splits("qok")) == {("q", "o", "k"), ("qo", "k"), ("qok",)}
    assert (1, 17) in PIECES["ked"] and (1, 34) not in PIECES["ke"]
    for k, data in zip(TARGETS, PLANTS):
        seq = traces("k", ("e", "d", "y"), data)
        assert tree(seq) and displacement(seq, True) and physical(seq, k, True, (18,), fixed=True) == 19
    assert not displacement((("K", "a", ("q",)), ("K", "b", ("q",))), False)
    print("both I575 trails, literal cuts and conflicting letter assignment checked", flush=True)


def candidates(seq):
    for p, x, n, ids in scan(Local(seq)):
        a, b, _c, h, d = p
        if d != 2 or b < 2 or h < 2:
            continue
        near = ids[(ids >= x + n) & (ids <= x + SPAN)]
        if not len(near):
            continue
        factors = tuple(map(spell, parts(seq, x, p)))
        for y in near:
            y = int(y)
            text = factors + (spell(seq[y + a : y + a + d]),)
            yield p, x, y, text


def assess(x, y, factors, cut, body):
    paths = traces(cut, body, factors)
    valid = tree(paths)
    sums = valid and displacement(paths, False)
    forced = sums and displacement(paths, True)
    options = TARGETS if cut == "k" else TARGETS[:1]
    landing = next(((k + 1, h) for k in options if sums and (h := physical(paths, k, False))), (0, 0))
    always = next(((k + 1, h) for k in options if landing[0] and forced and (h := physical(paths, k, True))), (0, 0))
    return {
        "x": x,
        "y": y,
        "gap": y - x,
        "at_least_56": int(y - x >= 56),
        "A": factors[0],
        "B": factors[1],
        "C": factors[2],
        "H": factors[3],
        "D": factors[4],
        "k": cut,
        "after": " ".join(body),
        "tree": int(valid),
        "sum_ok": int(sums),
        "forced_sum": int(forced),
        "target": landing[0],
        "home": landing[1],
        "forced_target": always[0],
        "forced_home": always[1],
    }


def run(directory):
    check()
    rng = np.random.default_rng(780715)
    rows = []
    for j, (name, seq) in enumerate(references(), 1):
        for mode, raw in (("source", seq), ("shuffled", rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes())):
            for p, x, y, text in candidates(raw):
                for cut, body in ACTIONS:
                    if len(body) == p[0]:
                        rows.append(dict(mode=mode, book=name, **assess(x, y, text, cut, body)))
        if j % 5 == 0:
            print("books", j, "rows", len(rows), flush=True)
    write(directory / "anchor_spokes.tsv", rows)
    summary = []
    for mode in ("source", "shuffled"):
        for cut, body in ACTIONS:
            items = [r for r in rows if r["mode"] == mode and r["k"] == cut and r["after"] == " ".join(body)]
            for lower in (0, 56):
                keep = [r for r in items if r["gap"] >= lower]
                counts = {
                    field: sum(bool(r[field]) for r in keep)
                    for field in ("tree", "sum_ok", "forced_sum", "target", "forced_target")
                }
                summary.append(
                    dict(
                        mode=mode,
                        k=cut,
                        after=" ".join(body),
                        minimum=lower,
                        hits=len(keep),
                        books=len({r["book"] for r in keep}),
                        **counts,
                    )
                )
    write(directory / "anchor_physical.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
