"""
Independent physical motion, all legal openings and extensions of the four-slot reader.
"""

import random
from common import folio
from common import write
from pathlib import Path
from common import output
from gate_four import RIM
from gate_four import TOP
from gate_four import use
from gate_copy import SEED
from gate_four import turn
from common import capacity
from common import readings
from gate_172 import CENTRE
from gate_four import NAMES
from gate_four import SIGNS
from gate_four import starts
from zero_words import split
from gate_chain import groups
from gate_four import SELECTED
from collections import Counter
from functools import lru_cache
from gate_extend import EXAMPLE
from anchor_spokes import PIECES
from bodies_next import read_tsv
from zero_words import consensus

FIVE = "qokeedy qokeedy qokedy qokedy qokeedy ldy"
DEMO = {"f88r.27": SELECTED, "f75r.38": FIVE, "f95v1.6": " ".join(EXAMPLE)}


def motion(card: tuple[str, ...], n: int, c: str, first: bool) -> tuple[int, str]:
    disc = list(range(n, 69)) + list(range(1, n))
    j = NAMES.index(c)
    special = first and j == (n - 1) % 17
    mark = card[n - 1] if special else SIGNS[j]
    # Original lift, with an explicit turn by 34 at every space.
    finger = disc.index(n if special else RIM[j])
    home = 11 if special else 45
    while disc[finger] != home:
        disc = disc[1:] + disc[:1]
    return disc[0], mark


def absolute(text, top, card):
    output = []
    for word in text.split():
        bod = []
        for j, c in enumerate(word):
            top, ink = motion(card, top, c, j == 0)
            bod.append(ink)
        output.append("".join(bod))
        top = 1 + (top + 33) % 68
    return " ".join(output), top


def controls(cards):
    assert len(cards) == len(set(cards)) == 8 and TOP in cards
    assert [i + 1 for i, c in enumerate(zip(*cards, strict=True)) if len(set(c)) > 1] == [32, 34]
    assert all((p - 1) % 17 == i for i, p in enumerate(RIM))
    assert all(any(r != 1 and p - 1 == x for r, x in PIECES[t]) for p, t in zip(RIM, SIGNS, strict=True))
    rng = random.Random(SEED + 135)
    for card in cards:
        for i in range(1, 69):
            for x in range(1, 18):
                stroke = turn(i, x, True, commands=card)
                second = turn(i, x, False, commands=card)
                assert second.output == SIGNS[x - 1] and second.home == 45
                assert (stroke.end, stroke.output) == (
                    (motion(card, i, NAMES[x - 1], True)[0] + 33) % 68 + 1,
                    motion(card, i, NAMES[x - 1], True)[1],
                )
                assert (second.end, second.output) == motion(card, i, NAMES[x - 1], False)
                seq = (
                    NAMES[x - 1]
                    + "".join(rng.choices(NAMES, k=rng.randint(0, 5)))
                    + " "
                    + "".join(rng.choices(NAMES, k=5))
                )
                coded = use(seq, i, commands=card)
                assert absolute(seq, i, card) == coded
                assert use(coded[0], i, True, commands=card) == (seq, coded[1])
    print("Every position, ordinary and special openings, explicit rotations and round trips agree.", flush=True)


@lru_cache(None)
def body(w):
    a = split(w)
    if a is None:
        return None
    d = sum(45 - RIM[SIGNS.index(t)] for t in a)
    return (SIGNS.index(a[0]) if a else -1, d)


def kept(words, actions):
    good = []
    for i in range(68):
        pos = i
        for word in words:
            if word[0] == "q":
                cut = actions[pos]
                if not word.startswith(cut):
                    break
                t = body(word[len(cut) :])
                if t is None:
                    break
                pos = (44 + t[1]) % 68
            else:
                t = body(word)
                if t is None or t[0] == pos % 17:
                    break
                pos = (pos + t[1] - 34) % 68
        else:
            good.append((i + 1, pos + 1))
    return good


def ordinary_prefix(group):
    result = []
    start = None
    for s in group:
        w = s["word"]
        if split(w.removeprefix("q")) is None:
            if result:
                yield start, tuple(result)
            result = []
        else:
            if not result:
                start = s
            result.append(w)
    if result:
        yield start, tuple(result)


def examples(cards, folder):
    rows = []
    traces = []
    for line, text in DEMO.items():
        page = line.split(".")[0]
        for src in readings(page):
            words = [w.written for w in folio(page, src)[line]]
            assert text == " ".join(words[1:] if line == "f95v1.6" else words)
        for j, card in enumerate(cards, 1):
            good = list(starts(text, commands=card))
            assert [(i, end) for i, _, end in good] == kept(text.split(), card)
            if line == "f88r.27":
                assert good
            if line == "f95v1.6":
                assert not good
            for i, plain, end in good:
                assert use(plain, i, commands=card) == absolute(plain, i, card) == (text, end)
                if line == "f88r.27":
                    assert plain.split()[3:5] == ["mnd"] * 2
                rows.append({"line": line, "card": j, "start": i, "plain": plain, "end": end})
            if card != TOP or not good:
                continue
            i, plain, _ = good[0]
            for j, (source, ink) in enumerate(zip(plain.split(), text.split(), strict=True)):
                before = i
                pieces = []
                for k, letter in enumerate(source):
                    step = turn(i, NAMES.index(letter) + 1, k == 0)
                    pieces.append(step.output)
                    i = step.end
                assert "".join(pieces) == ink
                traces.append(
                    {
                        "line": line,
                        "word": j + 1,
                        "text": ink,
                        "start": before,
                        "input": source,
                        "slots": " ".join(str(NAMES.index(c) + 1) for c in source),
                        "marks": " ".join(pieces),
                        "end": i,
                    }
                )
    write(folder / "gate_four_examples.tsv", rows)
    write(folder / "gate_four_trace.tsv", traces)
    for name in DEMO:
        print(name, Counter(r["card"] for r in rows if r["line"] == name), flush=True)


def run(folder: Path):
    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    controls(cards)
    examples(cards, folder)
    book = consensus()
    runs = list(capacity.runs(book))
    connected = {(s["locus"], s["position"]) for g in runs for s in g[1:]}
    stats = []
    rejected = []
    unique = []
    panels = {}
    for key in ("earlier", "closed", "full"):
        chains = groups(folder, key, connected)
        panels[key] = [(group[0].locus, group[0].offset, tuple(w for s in group for w in s.words)) for group in chains]
    before = []
    for g in runs:
        for s, words in ordinary_prefix(g):
            if any(w.startswith("q") for w in words):
                before.append((s["locus"], s["position"], words))
    panels["prefix"] = before
    for key, entries in panels.items():
        for j, card in enumerate(cards, 1):
            counts = Counter()
            for line, i, words in entries:
                possible = kept(words, card)
                counts["total"] += 1
                counts["pass"] += bool(possible)
                counts["starts"] += len(possible)
                counts["one"] += len(possible) == 1
                if not possible:
                    rejected.append({"panel": key, "card": j, "line": line, "start": i, "words": " ".join(words)})
                if card != TOP:
                    continue
                if possible:
                    full = " ".join(words)
                    st, end = possible[0]
                    t, got = use(full, st, True)
                    assert got == end and use(t, st) == (full, end)
                    if key == "earlier":
                        assert absolute(t, st, TOP) == (full, end)
                        unique.append(
                            {
                                "line": line,
                                "offset": i,
                                "words": full,
                                "possible": len(possible),
                                "top": st,
                                "letters": t,
                                "end": end,
                            }
                        )
                if line in CENTRE or not possible:
                    assert [(st, end) for st, t, end in starts(" ".join(words))] == possible
            if key == "earlier":
                assert counts["total"] == counts["pass"] == 2439
            stats.append({"panel": key, "card": j, **counts})
            if card == TOP:
                print(key, counts, flush=True)
    write(folder / "gate_four_sites.tsv", unique)
    write(folder / "gate_four_panels.tsv", stats)
    write(folder / "gate_four_reject.tsv", rejected)


if __name__ == "__main__":
    run(output(__doc__))
