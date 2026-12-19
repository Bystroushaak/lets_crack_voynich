"""
Find physical paths around the Michael Scot phrase with only four fixed source positions.
"""

import random
from common import steps
from common import write
from read68 import trace
from bodies_next import X
from common import output
from route_wheel import Q
from common import latin17
from common import sources
from read68 import LETTERS
from bodies_next import show
from half_memory import BOOK
from route_wheel import HOME
from half_memory import START
from itertools import product
from half_memory import TARGET
from route_wheel import routes
from functools import lru_cache
from patterns import references
from route_wheel import options
from anchor_spokes import PIECES
from anchor_spokes import splits
from bodies_next import read_tsv
from route_wheel import walk_letters

SEED = 1084011
INDEX = 335011
LEFT = ("daiin", "sheeal")
RIGHT = ("qotey", "qokeey", "qokeey", "otedy", "qotaiin")
LINE = LEFT + (X,) * 3 + RIGHT
BODY = ("cue", "damh", "abe")
SPAN = 55


def reference(folder):
    for reading in ("zl", "it", "remotefox"):
        page = sources.page("f108v", reading=reading)
        row = tuple(t.written for t in page.words() if t.locus == "f108v.40")
        assert row == LINE
    assert not any(w for w in PIECES if any(u in w for u in ("ns", "lq", "yq", "yo")))
    assert tuple(splits(X)) and routes(2) == (("kee", "dy"),)
    assert {(r, i + 1) for r, i in PIECES["dy"]} == {(1, 46), (4, 62)}
    positions = [
        t
        for t in read_tsv(folder / "four_last.tsv")
        if t["book"] == BOOK and t["starts"].split()[5:8] == ["335012", "335015", "335019"]
    ]
    assert len(positions) == 19
    assert sum(t["arms"].split()[2] == "ab+e" for t in positions) == 3
    for name, data in references():
        if name == BOOK:
            before = show(data[INDEX - SPAN : INDEX])
            after = show(data[INDEX + len(TARGET) : INDEX + len(TARGET) + SPAN])
            assert show(data[INDEX : INDEX + len(TARGET)]) == TARGET and "m" + "".join(BODY) == TARGET
            break
    else:
        raise AssertionError(BOOK)
    assert before.endswith("animaliu") and after.startswith("ntcorrium")
    result = []
    at = 0
    for line in sources.corpora.words("latin", tokenizer="model", only=BOOK):
        for word in line:
            folded = show(bytes(latin17.fold(word)))
            if INDEX - 18 <= at <= INDEX + 105:
                result.append({"at": at, "word": word, "folded": folded})
            at += len(folded)
        if at > INDEX + 105:
            break
    assert "cuidamfiscescuedam" in "".join(r["folded"] for r in result)
    raw = {r["at"] + i: c for r in result for i, c in enumerate(r["folded"])}
    assert "".join(raw[z] for z in range(INDEX - 8, INDEX + 60)) == before[-8:] + TARGET + after[: 60 - len(TARGET)]
    write(folder / "scot_context.tsv", result)
    return before, after


def as_key(digits):
    return "".join(c + str(digits[c]) + " " for c in sorted(digits)).strip()


def core():
    for h in HOME:
        keys = {}
        short = set()
        for first in walk_letters(h, "cue", ("kee", "dy", "q"), {}):
            for both in walk_letters(h, "abe", ("kee", "dy", "q"), first):
                assert both["e"] == 7
                short.add(as_key(both))
                for middle in routes(3):
                    for key in walk_letters(h, "damh", middle + ("q",), both):
                        keys.setdefault(as_key(key), (key, []))[1].append(middle)
        yield h, short, keys


def initial(middle):
    head = {u[1:]: u[0] for u in splits(X)}[middle]
    return ("qo", "kee", "dy", head, *middle, "qo", "kee", "dy", "q")


@lru_cache(None)
def backwards(mark, position, h):
    return tuple(d for d in range(17) if d in options(mark, (position - d) % 17, h))


def walk(pos, h, key, text, marks, back):
    if not marks:
        yield key, pos
        return
    c = text[0]
    deltas = (backwards if back else options)(marks[0], pos, h)
    if c in key:
        if key[c] in deltas:
            new = (pos + (-1 if back else 1) * key[c]) % 17
            yield from walk(new, h, key, text[1:], marks[1:], back)
        return
    for d in deltas:
        if d in key.values():
            continue
        new = (pos + (-1 if back else 1) * d) % 17
        yield from walk(new, h, {**key, c: d}, text[1:], marks[1:], back)


@lru_cache(None)
def parts(words, back=False):
    if back:
        return tuple(sum(t, ())[::-1] for t in product(*(splits(w) for w in words)))
    return tuple(sum(t, ()) for t in product(*(splits(w) for w in words)))


def previous(h, key, before, n):
    if n == 0:
        yield key, (), (Q - key["m"]) % 17
        return
    ways = parts(LEFT[-n:], True)
    for trail in ways:
        for extended, at in walk((Q - key["m"]) % 17, h, key, before[::-1], trail, True):
            yield extended, trail[::-1], at


@lru_cache(None)
def menu(w):
    return tuple(sorted(splits(w), key=len))


def following(h, key, after, n, tag=False):
    if n == 0:
        yield key, ("q",)
        return

    def add(i, pos, letters, known, marks):
        if i == n:
            if tag:
                assert RIGHT[i].startswith("q")
                for nxt, _ in walk(pos, h, known, letters, ("q",), False):
                    yield nxt, marks + ("q",)
            else:
                yield known, marks
            return
        for seq in menu(RIGHT[i]):
            rest = seq[int(i == 0) :]
            for nxt, y in walk(pos, h, known, letters, rest, False):
                yield from add(i + 1, y, letters[len(rest) :], nxt, marks + seq)

    yield from add(0, Q, after, key, ())


def contacts(h, key, at, source, trail):
    assert len(source) == len(trail) and len(set(key.values())) == len(key)
    moves = steps(h - 1, 0)[0]
    prior = 17 if not at else at
    for i, (c, u) in enumerate(zip(source, trail, strict=True)):
        for p in range((h + key[c] - 1) % 17 + 1, 69, 17):
            after = moves[prior - 1][p - 1] + 1
            r = next((r for r, pos in ((1, after), (3, p), (4, p)) if (r, pos - 1) in PIECES[u]), None)
            if r is not None:
                break
        else:
            raise AssertionError((h, key, prior, c, u))
        assert (after - prior) % 17 == key[c]
        if "q" in u:
            assert after == 53
        yield {"turn": i + 1, "h": h, "before": prior, "input": c, "p": p, "ring": r, "mark": u, "after": after}
        prior = after


def certificate(h, key, middle, before, after, lead, tail, at):
    marks = lead + initial(middle)[:-1] + tail
    source = (before[-len(lead) :] if lead else "") + TARGET + after[: len(tail) - 1]
    result = list(contacts(h, key, at, source, marks))
    assert "".join(marks) == "".join(r["mark"] for r in result)
    return result


def entries():
    for h, short, keys in core():
        for key, arms in keys.values():
            yield h, key, arms[0]


def verify(pairs):
    expected = list(trace(START, TARGET))
    host = {c: (j + 1 - 2) % 17 for j, c in enumerate(LETTERS) if c in TARGET}
    assert (2, host) in [(h, k) for h, k, _ in pairs]
    moves = tuple(t["mark"] for t in expected)
    assert initial(("o", "kee", "dy")) == moves
    assert len(list(contacts(2, host, 44 % 17, TARGET, moves))) == len(moves)
    rng = random.Random(SEED)
    for h in HOME:
        # Construct the plaintext from chosen physical contacts on the exact whole line.
        key = dict(zip(LETTERS, rng.sample(range(17), 17), strict=True))
        chars = {d: c for c, d in key.items()}
        pos = rng.randrange(17)
        begin = pos
        words = []
        for w in LINE:
            marked = next(s for s in menu(w) if not w.startswith("q") or s[0] == "qo")
            payload = ""
            for u in marked:
                d = rng.choice(options(u, pos, h))
                pos = (pos + d) % 17
                payload += chars[d]
            words.append((payload, marked))
        message = "".join(t for t, _ in words)
        marks = sum((m for _, m in words), ())
        assert len(list(contacts(h, key, begin, message, marks))) == len(message)
        trail = sum((m for _, m in words[:2]), ())
        before = message[: len(trail)]
        first = message[len(trail)]
        assert any(z == begin for _, z in walk((Q - key[first]) % 17, h, key, before[::-1], trail[::-1], True))
        after = "".join(t for t, _ in words[5:])[1:]
        path = sum((m for _, m in words[5:]), ())
        assert any(m == path for _, m in following(h, key, after + "a" * 40, 5))
    print("All 17 planted whole lines and the actual eleven-stroke example checked.", flush=True)


def trial(pairs, before, after, l, r, tag=False, save=None):
    total = 0
    backup = set()
    for h, key, middle in pairs:
        found = None
        for extra, lead, at in previous(h, key, before, l):
            # A different initial middle cut has no effect past the fixed q.
            k = as_key(extra)
            if (h, k) in backup:
                continue
            backup.add((h, k))
            found = next(following(h, extra, after, r, tag), None)
            if found:
                final, tail = found
                check = certificate(h, final, middle, before, after, lead, tail, at)
                assert "".join(t["mark"] for t in check) == "".join(LEFT[2 - l :] + (X,) * 3 + RIGHT[:r]) + (
                    "q" if tag or not r else ""
                )
                if save is not None and not total:
                    save.extend(check)
                total += 1
                break
    return total


def run(folder):
    before, after = reference(folder)
    pairs = list(entries())
    verify(pairs)
    base = []
    for h, short, keys in core():
        base.append({"home": h, "edge": len(short), "all3": len(keys), "ways": sum(len(v[1]) for v in keys.values())})
    assert sum(t["all3"] for t in base) == len(pairs)
    write(folder / "scot_base.tsv", base)
    print("Initial settings", len(pairs), before[-15:], TARGET, after[:31], flush=True)
    data = []
    examples = []
    for l in (0, 1, 2):
        for r, tag in (
            (0, False),
            (1, False),
            (1, True),
            (2, False),
            (2, True),
            (3, False),
            (4, False),
            (4, True),
            (5, False),
        ):
            proof = []
            n = trial(pairs, before, after, l, r, tag, proof)
            data.append({"left": l, "right": r, "last": int(tag), "count": n})
            examples.extend(dict(left=l, right=r, last=int(tag), **row) for row in proof)
            print(l, r, int(tag), n, flush=True)
            if not n:
                break
    write(folder / "scot_counts.tsv", data)
    write(folder / "scot_examples.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
