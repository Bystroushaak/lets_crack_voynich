"""Read and write joined strings with a variable-length return to q on the I567 grid."""

import csv
import random
from common import folio
from common import steps
from common import write
from common import output
from common import RESULTS
from common import latin17
from common import samples
from common import capacity
from inner_keys import move
from inner_keys import inner
from writer17 import segment
from itertools import product
from writer17 import collision
from functools import lru_cache
from dataclasses import dataclass

START = 52
OPPOSITE = 18
FULL = (1 << 17) - 1
HOMES = tuple(range(0, 34, 2))
NAMES = latin17.LETTERS17
KEYS = RESULTS / "2026-12-17_inner_key" / "keys.tsv"


@dataclass(frozen=True)
class Deck:
    number: int
    symbols: tuple
    spokes: tuple

    @property
    def k(self):
        return self.symbols.index("k")


@lru_cache(None)
def decks():
    with KEYS.open() as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        choices = [
            (int(r["id"]), tuple(r["units"].split())) for r in reader if r["single"] == "1" and r["collision"] == "-"
        ]

    assert len(choices) == 6
    items = {}
    for number, alphabet in sorted(choices, key=lambda pair: pair[1]):
        assert collision(alphabet + ("qo",)) == "-"
        assert all("q" not in w for w in alphabet)
        primary = tuple(inner(6)[i][w][0][0] for i, w in enumerate(alphabet))
        assert all(p % 2 == 0 and p % 17 == i for i, p in enumerate(primary))
        items[number] = Deck(number, alphabet, primary)
    return items


@dataclass(frozen=True)
class Stroke:
    before: int
    input: str
    primary: int
    landed: int
    actual: int
    ring: int
    wrote: str
    after: int


@dataclass(frozen=True)
class BareQ:
    rule: object


def picks_long(rule, i, half):
    if rule == "direct":
        return not half
    if rule == "half":
        return half
    return bool(rule & (1 << i))


@lru_cache(None)
def stroke(deck, home, state, i, rule):
    p = deck.spokes[i]
    landed = steps(home, 0)[0][state][p]
    w, actual, ring, after = move(home, deck.symbols, state, i)
    half = landed == OPPOSITE
    assert (w == "qo") == (half or landed == START)
    assert actual == (p + 34 * int(half)) % 68
    if w == "qo":
        if isinstance(rule, BareQ):
            w = "qo" if picks_long(rule.rule, i, half) else "q"
        elif picks_long(rule, i, half):
            w = "qok"
    return Stroke(state + 1, NAMES[i], p + 1, landed + 1, actual + 1, ring, w, after + 1)


def write_text(deck, home, start, message, rule):
    state = start
    path = []
    for c in message:
        step = stroke(deck, home, state, NAMES.index(c), rule)
        path.append(step)
        state = step.after - 1
    return path


@lru_cache(None)
def ordinary(symbols, text):
    try:
        return tuple(symbols.index(w) for w in segment(symbols, text))
    except ValueError:
        return None


def read_text(deck, home, start, text, rule):
    state = start
    path = []
    while text:
        if text.startswith("q"):
            i = (START - state + home) % 17
            step = stroke(deck, home, state, i, rule)
            assert step.wrote in ("q", "qo", "qok")
            if not text.startswith(step.wrote):
                return None

            path.append(step)
            state = START
            text = text[len(step.wrote) :]
            continue

        body, _, _ = text.partition("q")
        letters = ordinary(deck.symbols, body)
        if letters is None:
            return None

        for i in letters:
            step = stroke(deck, home, state, i, rule)
            if step.wrote != deck.symbols[i]:
                return None
            path.append(step)
            state = step.after - 1
        text = text[len(body) :]
    return path


def joined(path):
    return "".join(row.wrote for row in path)


def plain(path):
    return "".join(row.input for row in path)


@dataclass(frozen=True)
class Chain:
    reading: str
    line: str
    slot: int
    held: bool
    bodies: tuple


def series(marker="qo"):
    for reading, book in samples():
        for group in capacity.runs(book):
            raw = "".join(t["word"] for t in group)
            bodies = raw.split(marker)[1:-1]
            first = group[0]
            if bodies:
                yield Chain(reading, first["locus"], first["position"], first["fold"] == 0, tuple(bodies))


def example(deck, h, start, rule, msg):
    path = write_text(deck, h, start, msg, rule)
    assert read_text(deck, h, start, joined(path), rule) == path
    return path


def check():
    rng = random.Random(567571)
    tests = 0
    for deck, home in product(decks().values(), HOMES):
        assert all(inner(home)[i][w][0][0] == deck.spokes[i] for i, w in enumerate(deck.symbols))
        for state in range(0, 68, 2):
            steps_here = [stroke(deck, home, state, i, "half") for i in range(17)]
            marks = [step.input for step in steps_here if step.wrote.startswith("q")]
            assert marks == [NAMES[(START - state + home) % 17]]
            tests += len(steps_here)

        for rule in (0, FULL, "direct", "half", 1 << deck.k, rng.randrange(FULL + 1)):
            msg = "".join(rng.choices(NAMES, k=300))
            example(deck, home, rng.randrange(0, 68, 2), rule, msg)

    print(tests, "physical moves checked,", len(decks()) * len(HOMES) * 6, "planted round trips")


def run(directory):
    check()
    deck = decks()[52]
    small = example(deck, 6, 60, "half", "tgt")
    assert joined(small) == "qokqok"
    assert [s.wrote for s in small] == ["qok", "qo", "k"]
    print("two copies", plain(small), joined(small))
    for step in small:
        print(step)

    for reading in ("zl", "it"):
        rows = folio("f75r", reading)
        top = "".join(w.written for w in rows["f75r.13"][3:7])
        bottom = "".join(w.written for w in rows["f75r.38"][:5])
        assert top == "qokedy" * 3 + "qokain"
        assert bottom == "qokeedy" * 2 + "qokedy" * 2 + "qokeedy"
        assert all(w.before == " " for w in rows["f75r.13"][4:7])
        assert all(w.before == " " for w in rows["f75r.38"][1:5])

    path = read_text(deck, 6, START, top[:-3], "half")
    assert joined(path) == top[:-3]
    assert write_text(deck, 6, START, plain(path), "half") == path
    print("f75r.13 partial", plain(path), joined(path), [s.wrote for s in path])
    assert read_text(deck, 6, START, top, "half") is None
    assert not any(read_text(deck, 6, s, bottom[:14], "half") for s in range(0, 68, 2))
    write(directory / "three_letters.tsv", [vars(step) for step in small])
    write(directory / "f75r13.tsv", [vars(step) for step in path])


if __name__ == "__main__":
    run(output(__doc__))
