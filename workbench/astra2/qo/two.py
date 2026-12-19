"""Check a two-address inverse on the odd spokes of the qokar inscription."""

import random
from common import WHEEL
from common import steps
from common import write
from common import output
from itertools import product
from functools import lru_cache
from return_reader import HOMES
from return_reader import NAMES
from return_reader import decks
from dataclasses import dataclass
from return_reader import ordinary

EXTENSION = {"q": "o", "qo": "k"}
ADDRESSES = ((52, 54), (54, 52))


@dataclass(frozen=True)
class Two:
    number: int
    home: int
    start: int
    other: int
    mark: str

    @property
    def deck(self):
        return decks()[self.number]

    @property
    def long(self):
        return self.mark + EXTENSION[self.mark]

    @property
    def extra(self):
        return self.deck.symbols.index(EXTENSION[self.mark])

    def allowed(self):
        return (self.extra - self.home) % 17 in (0, (self.other - self.start) % 17)

    def arrive(self, state, target):
        return (target - state + self.home) % 17

    def move(self, state, i):
        return _advance(self, state, i)

    def encode(self, state, letters):
        pieces = []
        for i in letters:
            state, out = self.move(state, i)
            pieces.append(out)
        return state, "".join(pieces)

    def decode(self, state, text):
        assert self.allowed()
        letters = []
        while text:
            if text[0] == "q":
                addr = self.other if text.startswith(self.long) else self.start
                i = self.arrive(state, addr)
                state, out = self.move(state, i)
                if state != addr or not text.startswith(out):
                    return None
                letters.append(i)
                text = text[len(out) :]
            else:
                front = text.partition("q")[0]
                body = ordinary(self.deck.symbols, front)
                if body is None:
                    return None
                state, actual = self.encode(state, body)
                if actual != front:
                    return None
                letters.extend(body)
                text = text[len(front) :]
        return state, tuple(letters)

    def clash(self, state):
        one = (self.arrive(state, self.other),)
        two = (self.arrive(state, self.start), self.extra)
        results = []
        for letters in (one, two):
            last, text = self.encode(state, letters)
            assert text == self.long
            extended = letters + (self.arrive(last, self.other),)
            assert self.encode(state, extended) == (self.other, self.long * 2)
            results.append("".join(NAMES[i] for i in extended))
        return results

    def info(self):
        return {
            "mark": self.mark,
            "key": self.number,
            "home": self.home + 1,
            "short_at": self.start + 1,
            "long_at": self.other + 1,
            "readable": int(self.allowed()),
        }


@lru_cache(131072)
def _advance(reader, state, i):
    p = reader.deck.spokes[i]
    row = steps(reader.home, 0)[0][state]
    j = row[p]
    assert j == (state + p - reader.home) % 68
    for address, text in ((reader.start, reader.mark), (reader.other, reader.long)):
        if (j - address) % 34 == 0:
            assert row[(p + int(j != address) * 34) % 68] == address
            return address, text
    return j, reader.deck.symbols[i]


def machines(mark):
    for number, (a, b), h in product(decks(), ADDRESSES, HOMES):
        yield Two(number, h, a, b, mark)


def check():
    for step, index in ((52, 0), (54, 3)):
        hit = WHEEL.on_spoke(step)[1]
        assert hit.signs == ("q", "o", "k", "ar") and hit.under == index
    rng = random.Random(5355)
    for mark, extra in EXTENSION.items():
        table = list(machines(mark))
        valid = [m for m in table if m.allowed()]
        assert len(valid) == 24
        plant = valid[3]
        known = tuple(rng.choices(range(17), k=400))
        end, written = plant.encode(52, known)
        assert [m for m in valid if m.decode(52, written) == (end, known)] == [plant]
        assert set(known) == set(range(17))
        print("planted and recovered", plant, flush=True)
        for m in table:
            assert [w for w in m.deck.symbols if w.startswith(extra)] == [extra]
            assert m.allowed() == (m.move(m.start, m.extra)[1] != extra)
            left = right = ""
            for start in range(0, 68, 2):
                if not m.allowed():
                    a, b = m.clash(start)
                    if start == 52:
                        left, right = a, b
                    continue
                pre = (m.arrive(start, m.start), m.arrive(m.start, m.other))
                msg = pre + tuple(rng.choices(range(17), k=200))
                final, text = m.encode(start, msg)
                assert text.startswith(m.mark + m.long)
                assert m.decode(start, text) == (final, msg)
            yield dict(**m.info(), message_1=left, message_2=right, joined=m.long * 2 if left else "")


if __name__ == "__main__":
    write(output(__doc__) / "two_keys.tsv", check())
