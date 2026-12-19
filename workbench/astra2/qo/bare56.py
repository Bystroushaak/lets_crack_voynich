"""Check the single coincidence of inner 5 with outer 56 for a reversible bare k."""

import random
from common import steps
from common import write
from common import output
from half_memory import X
from quarters import BASE
from quarters import KEYS
from quarters import step
from common import samples
from quarters import FIRST
from quarters import HOMES
from quarters import apply
from common import capacity
from half_memory import EVA
from quarters import allows
from quarters import CURRENT
from quarters import INITIAL
from quarters import support
from half_memory import NAMES
from half_memory import START
from half_memory import cycle
from half_visible import OMIT
from itertools import product
from half_memory import TARGET
from collections import Counter
from functools import lru_cache
from half_memory import LETTERS
from half_memory import actions
from half_memory import inverse
from anchor_spokes import PIECES
from bodies_next import read_tsv
from half_memory import validate
from quarters import write_message

SEED = 1084056
NORMAL = (53, 2)
ALIGN = 51
LIMITS = (0, 12, 24, 46, 68)
TESTS = (
    "qokedy",
    "qokaiin",
    "qokain",
    "qokal",
    "qokar",
    "qokey",
    "qoky",
    "qokol",
    "qokchdy",
    "qokchy",
    "qokeedy",
    "qokeey",
)


@lru_cache(None)
def adjusted(s, h):
    ordinary = actions(s, h)
    if (s - h) % 68 != ALIGN:
        return ordinary
    assert ordinary["d"] == (5, 3, "o") and ordinary["c"] == (25, 1, "kee")
    edited = ordinary.copy()
    edited["d"] = (5, 1, "k")
    validate(s, h, 5, 56, 1, "k")
    return edited


@lru_cache(None)
def reader(s, h):
    return tuple(sorted(((w, p, r, c) for c, (p, r, w) in adjusted(s, h).items()), key=lambda t: -len(t[0])))


def encode(state, msg, key=CURRENT):
    text = ""
    for c in msg:
        p, _r, w = adjusted(*state)[c]
        text += w
        state = apply(*state, p, w, key)
    return text, state


def decode(state, text, key=CURRENT):
    msg = ""
    i = 0
    while i < len(text):
        for w, p, r, c in reader(*state):
            if text.startswith(w, i):
                msg += c
                state = apply(*state, p, w, key)
                i += len(w)
                break
        else:
            return None
    return msg, state


def literal(state, text, key=CURRENT):
    if not text:
        yield "", state
        return
    for c, (p, r, w) in adjusted(*state).items():
        if text.startswith(w):
            target = apply(*state, p, w, key)
            for msg, last in literal(target, text[len(w) :], key):
                yield c + msg, last


def choices():
    assert len(PIECES["k"]) == 10
    for r, k in sorted(PIECES["k"]):
        p = cycle(k + 1 + 2 - 53) if r == 1 else k + 1
        j = steps(1, 0)[0][52][p - 1] + 1
        validate(53, 2, p, j, r, "k")
        c = LETTERS[(p - 1) % 17]
        first = write_message((j, 2), "e")[0]
        both = write_message((j, 2), "ee")[0]
        assert c != "e"
        valid = c != "c" and first == "e" and both != "ee"
        if valid:
            assert (r, k + 1, c) == (1, 56, "d")
        elif c != "c" and first == "e":
            assert both == "ee" and write_message(NORMAL, "c")[0] == "kee"
        yield {
            "ring": r,
            "site": k + 1,
            "inner": p,
            "outer": j,
            "letter": c,
            "old": actions(*NORMAL)[c][2],
            "keeps_kee": int(c != "c"),
            "first": first,
            "both": both,
            "allowed": int(valid),
        }


def check():
    rng = random.Random(SEED)
    for s, h in product(range(1, 69), HOMES):
        menu = adjusted(s, h)
        assert len({m[2] for m in menu.values()}) == 17
        for c, (p, r, w) in menu.items():
            assert LETTERS[(p - 1) % 17] == c
            j = cycle(s + p - h)
            validate(s, h, p, j, r, w)
            for pp, rr, t in menu.values():
                if t != w and t.startswith(w):
                    assert (w, t) in (("s", "sh"), ("k", "kee"))
            if w == "k":
                assert j == 56
            if w == "e":
                assert c == "e"
            assert not w.startswith("h")
        for a, b in product(NAMES, repeat=2):
            text, stop = encode((s, h), a + b)
            assert decode((s, h), text) == (a + b, stop)
        for key in (CURRENT, rng.choice(KEYS)):
            trial = "".join(rng.choices(NAMES, k=600))
            text, stop = encode((s, h), trial, key)
            assert decode((s, h), text, key) == (trial, stop)
    assert encode(NORMAL, "dee") == ("keqo", (53, 2))
    assert encode(NORMAL, "c") == ("kee", (8, 2))
    assert encode(NORMAL, "de") == ("ke", (63, 2))
    assert list(literal(NORMAL, "kee")) == [("c", (8, 2))]
    for letters in product(NAMES, repeat=3):
        data = "".join(letters)
        raw, stop = encode(NORMAL, data)
        assert list(literal(NORMAL, raw)) == [(data, stop)]
    assert encode(START, TARGET) == (EVA, (53, 53)) and decode(START, EVA) == (TARGET, (53, 53))
    assert encode(START, TARGET + "nt")[0] == EVA + "aiinr"
    assert decode(START, EVA + "otey")[0] == TARGET + "dleo"
    assert encode(START, TARGET, FIRST)[0] != EVA
    print("All 4624 contacts, 78608 pairs, 4913 literal triples, 544 long checks", flush=True)


def inspect():
    for w in TESTS + ("qolchdy", "qkeeey", "qokeeyotey", X * 3 + "qotey"):
        for key in (CURRENT, FIRST, BASE):
            mask = support((w,), reader)
            n = 0
            witness = ""
            for s in range(1, 69):
                got = decode((s, 2), w, key)
                assert list(literal((s, 2), w, key)) == ([got] if got else [])
                if got:
                    assert encode((s, 2), got[0], key) == (w, got[1])
                    if not n:
                        witness = f"{s}+{got[0]}"
                    n += 1
            assert bool(n) == bool(allows(key, mask))
            yield {"short": key[0], "long": key[1], "trigger": key[2], "word": w, "starts": n, "witness": witness}


def intervals():
    book = next(b for n, b in samples() if n == "agreement")
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT or not any("q" in w["word"] for w in line):
            continue
        for i in range(len(line)):
            first = second = INITIAL
            seen = False
            for j in range(i, len(line)):
                word = line[j]["word"]
                seen = seen or ("q" in word)
                first, m = step(first, word, inverse) if first else ((), 0)
                second, n = step(second, word, reader) if second else ((), 0)
                if seen:
                    yield line[i], line[j], j - i + 1, m, n


def counts(directory):
    ref = read_tsv(directory / "quarters.tsv")
    total = Counter()
    words = Counter()
    for a, b, k, m, n in intervals():
        total[min(k, 3), m, n] += 1
        if k == 1:
            words[a["word"], allows(CURRENT, m), allows(CURRENT, n)] += 1
    assert sum(total.values()) == 37616
    log = [{"word": w, "old": a, "new": b, "n": k} for (w, a, b), k in words.most_common()]
    write(directory / "bare56_words.tsv", log)
    rows = []
    for key, source in zip(KEYS, ref, strict=True):
        f, g, t = key
        assert key == tuple(int(source[n]) for n in ("short", "long", "group"))
        score = Counter()
        for (size, m, n), k in total.items():
            yes = allows(key, n)
            was = allows(key, m)
            for i in (0, size):
                score["old", i] += k * was
                score["new", i] += k * yes
                score["win", i] += k * int(yes > was)
                score["loss", i] += k * int(was > yes)
        assert score["old", 0] == int(source["read"])
        row = dict(
            short=f,
            long=g,
            group=t,
            trained=int(encode(START, TARGET, key)[0] == EVA),
            **{
                f"{stage}_{stat}": score[stat, i]
                for i, stage in enumerate(("all", "single", "pair", "long"))
                for stat in ("old", "new", "win", "loss")
            },
        )
        if key in (CURRENT, FIRST, BASE):
            print(row, flush=True)
        rows.append(row)
    write(directory / "bare56.tsv", rows)
    print("Training", sum(r["trained"] for r in rows), "max", max(r["all_new"] for r in rows), flush=True)


def run(directory):
    opts = list(choices())
    assert sum(v["allowed"] for v in opts) == 1
    write(directory / "bare56_options.tsv", opts)
    check()
    write(directory / "bare56_starts.tsv", inspect())
    counts(directory)


if __name__ == "__main__":
    run(output(__doc__))
