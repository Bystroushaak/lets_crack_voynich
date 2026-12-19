"""
Two fitted, reversible keys for f108v.40. No third-party dependencies.

Each instruction gives input, inner contact, ring, and output. For example
c16.3.ke means c at inner 16, copy ke from ring 3. Ring 1 uses the outer
arrival. A dash disables the q command and q shortens the usual qo.
All other strokes return to the ordinary home. A q stroke returns to
the copy of home in the arrival quadrant. Every number is one-based.
"""

import argparse

LINE = "daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin"
ALPHABET = "abcdefghilmnorstu"
FOLD = str.maketrans("jyvwkqxzp", "iiuuccssf")

ITEM = """
* f35.3.ty c2.3.aiin m54.3.al o4.4.r t5.4.m h23.3.f i41.4.as b25.3.ar u43.3.v e44.4.e r45.3.cho n63.4.x a13.3.o d14.4.s g49.4.to l16.4.l s34.3.che
1.13 i58.1.dy d31.4.y -
2.13 b25.1.ke
4.13 e10.4.d
8.13 o4.3.y u9.3.e e10.4.d
9.13 q
12.13 i58.3.daiin
16.13 u60.1.y
29.13 -
31.13 r28.1.d
36.13 l16.3.kee
39.13 i58.3.d
45.13 n63.1.y
46.13 i7.3.y q
53.13 c36.1.ke
53.30 f18.4.k m3.3.t g15.1.chch -
53.47 c2.1.kee m3.3.tey
53.64 n12.3.kee -
57.13 t22.1.she d31.4.y
67.13 r45.1.ote a13.3.od
"""

HABENT = """
* l35.3.ty r2.4.l d3.3.te b4.4.r e5.3.o g57.4.ky a7.4.aiin t42.4.s o9.3.e h27.4.ar i45.3.cho f63.4.x s13.4.f u31.4.y m49.4.to c67.3.v n34.3.che
2 o9.1.l m66.1.e
3 c16.3.kee
4 i62.4.dy
8 c16.3.ke
25 l35.3.t d37.4.d u48.1.ke m49.1.s
27 b55.4.she t25.3.ar
29 c50.3.d
33 r19.3.d
34 n51.1.al -
39 r36.3.y u14.3.l
42 l35.3.t d37.4.d m66.1.s q
48 a41.1.dy -
59 e5.4.m f12.3.kee s13.3.o
62 h10.4.d c16.3.kee
65 e56.4.e o26.3.o q
"""


def cycle(i):
    return (i - 1) % 68 + 1


def fold(text):
    return "".join(c for c in text.lower().translate(FOLD) if c in ALPHABET)


class Reader:
    def __init__(self, name, source, start, absolute):
        self.name = name
        self.start = start
        self.absolute = absolute
        self.home = start[1]
        self.homes = tuple(range(1 + (self.home - 1) % 17, 69, 17))
        self.special = {}
        self.edits = {}
        for line in source.strip().splitlines():
            field, *entries = line.split()
            cells = {}
            state = tuple(map(int, field.split("."))) if field != "*" else None
            for entry in entries:
                if entry in ("-", "q"):
                    self.special[state] = entry
                    continue
                place, r, w = entry.split(".")
                cells[place[0]] = (int(place[1:]), int(r), w)
            if state is None:
                self.default = cells
            else:
                self.edits[state] = cells
        self.letters = "".join(self.default)
        assert "".join(sorted(self.letters)) == ALPHABET

        self._options = {(s, h): self._options_at((s, h)) for h in self.homes for s in range(1, 69)}

    def choices(self, state):
        if state not in self._options:
            raise ValueError(f"Expected an outer position in 1..68 and inner in {self.homes}")
        return self._options[state]

    def _options_at(self, state):
        s, h = state
        q = cycle(53 + h - s)
        row = state if self.absolute else (q,)
        actions = {**self.default, **self.edits.get(row, {})}
        command = self.special.get(row, "qo")
        if command != "-":
            actions[self.letters[(q - 1) % 17]] = (q, 1, command)
        return actions

    def turn(self, state, p, mark):
        s, h = state
        home = self.home
        if mark[0] == "q":
            home = 1 + (home - 1) % 17 + 17 * ((p - 1) // 17)
        return cycle(s + p - h), home

    def walk(self, state, text, read):
        cursor = 0
        while cursor < len(text):
            cells = self.choices(state)
            if read:
                c = next((x for x, (_, _, w) in cells.items() if text.startswith(w, cursor)), None)
                if c is None:
                    return
            else:
                c = text[cursor]
            p, r, u = cells[c]
            nxt = self.turn(state, p, u)
            yield state, c, p, r, u, nxt
            cursor += len(u) if read else 1
            state = nxt

    def encode(self, source, start=None):
        state = start or self.start
        marks = []
        events = self.walk(state, fold(source), False)
        for _, _, _, _, w, state in events:
            marks.append(w)
        return "".join(marks), state

    def decode(self, text, start=None):
        state = start or self.start
        letters = []
        text = "".join(text.split())
        used = 0
        events = self.walk(state, text, True)
        for _, c, _, _, w, state in events:
            letters.append(c)
            used += len(w)
        if used < len(text):
            return None
        return "".join(letters), state


KEYS = {
    "item": Reader("item", ITEM, (12, 13), True),
    "habent": Reader("habent", HABENT, (16, 25), False),
}


def run(key, args):
    state = tuple(args.start) if args.start else key.start
    read = args.encode is None
    text = "".join((args.decode if args.decode is not None else LINE).split()) if read else fold(args.encode)
    print(key.name, "from", state)
    if args.trace:
        print("outer inner  input  place  ring  mark   stop home")
    done = 0
    output = []
    events = key.walk(state, text, read)
    for (s, h), c, p, r, u, state in events:
        if args.trace:
            print(f"{s:>5} {h:>5} {c:>6} {p:>6} {r:>5} {u:>6} {state[0]:>5} {state[1]:>4}")
        output.append(c if read else u)
        done += len(u) if read else 1
    print("".join(output), "to", state)
    if done < len(text):
        print(f"Stopped after {done} characters. Unread {text[done:]}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", choices=tuple(KEYS))
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode", help="Latin source, reduced to latin17")
    group.add_argument("--decode", help="Written EVA without unknown signs")
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--start", type=int, nargs=2, metavar=("OUTER", "INNER"))
    arguments = parser.parse_args()
    for title, reader in KEYS.items():
        if arguments.key is None or arguments.key == title:
            run(reader, arguments)
