"""
Validate both complete readers on the project wheel and test the unseen neighbouring letters.
"""

import random
import string
from line40 import KEYS
from line40 import LINE
from line40 import fold
from common import WHEEL
from common import steps
from common import write
from line40 import cycle
from common import output
from fit_full import ITEM
from common import latin17
from common import sources
from scot_key import trial
from scot_line import BOOK
from fit_full import HABENT
from line40 import ALPHABET
from bodies_next import show
from fit_full import alphabet
from itertools import product
from patterns import references
from bodies_next import read_tsv

SEED = 1084014
EXAMPLES = {
    "item": (ITEM, "item animalium quedam habent corrium c"),
    "habent": (HABENT, "habent corrium cum pillo ut equus quedam la"),
}


def starts(key):
    return tuple(product(range(1, 69), key.homes))


def verify_cards(folder, key):
    rows = read_tsv(folder / (key.name + "_card.tsv"))
    direct = []
    for row in rows:
        field = row["state"].strip("()")
        tag = tuple(map(int, field.split(", "))) if field != "*" else None
        c = row["letter"]
        m = row["mark"]
        if m in ("-", "q"):
            assert key.special[tag] == m
            direct.append(("special", tag))
        else:
            assert (key.default if tag is None else key.edits[tag])[c] == (int(row["p"]), int(row["ring"]), m)
            direct.append(("move", tag, c))
    assert len(set(direct)) == len(rows) == len(key.default) + len(key.special) + sum(map(len, key.edits.values()))
    assert sorted(key.letters) == list(ALPHABET)
    assert fold(string.ascii_lowercase) == show(bytes(latin17.fold(string.ascii_lowercase)))
    moves = []
    rng = random.Random(SEED)
    for s, h in starts(key):
        choices = key.choices((s, h))
        stamps = tuple(w for _, _, w in choices.values())
        assert len(stamps) == len(set(stamps)) == 17
        assert all(w == u or not w.startswith(u) for w, u in product(stamps, repeat=2))
        pointer = cycle(53 + h - s)
        for c, (p, r, w) in choices.items():
            assert key.letters[(p - 1) % 17] == c
            j, b = key.turn((s, h), p, w)
            assert j == 1 + steps(h - 1, 0)[0][s - 1][p - 1]
            anchor = j if r == 1 else p
            mark = WHEEL.on_spoke(anchor - 1)[r]
            assert mark
            assert any("".join(mark.signs[mark.under : u]) == w for u in range(mark.under + 1, len(mark.signs) + 1))
            if w.startswith("q"):
                assert p == pointer and j == 53 and r == 1 and (p - 1) // 17 == (b - 1) // 17
            else:
                assert b == key.home
            assert key.decode(w, (s, h)) == (c, (j, b))
            for d in ALPHABET:
                encoded, end = key.encode(c + d, (s, h))
                assert key.decode(encoded, (s, h)) == (c + d, end)
            prefix = "".join(mark.signs[: mark.under])
            suffix = "".join(mark.signs[mark.under :])[len(w) :]
            moves.append(
                {
                    "key": key.name,
                    "outer": s,
                    "inner": h,
                    "under53": pointer,
                    "letter": c,
                    "pos": p,
                    "ring": r,
                    "contact": anchor,
                    "item": prefix + "[" + w + "]" + suffix,
                    "mark": w,
                    "stop": j,
                    "reset": b,
                }
            )
        msg = "".join(rng.choices(ALPHABET, k=1200))
        encoded, end = key.encode(msg, (s, h))
        assert key.decode(encoded, (s, h)) == (msg, end)
    assert len(moves) == 4624
    return moves


def score(key, msg):
    possible = [(start, hit) for start in starts(key) if (hit := key.decode(msg, start)) is not None]
    for start, (text, stop) in possible:
        assert key.encode(text, start) == (msg, stop)
    return possible


def comparison(folder, key, reference):
    idx, raw = EXAMPLES[key.name]
    anchor = read_tsv(folder / "scot_shift_paths.tsv")[idx - 1]
    assert key.letters == alphabet(anchor)
    phrase = fold(raw)
    assert phrase == anchor["source"]
    begin = int(anchor["start"])
    stop = begin + len(phrase)
    assert reference[begin:stop] == phrase
    trace = trial(anchor, "same", "absolute" if key.name == "item" else "prefix")
    manuscript = "".join(LINE.split())
    assert key.encode(raw) == (manuscript, trace[-1][-2:])
    assert key.decode(LINE) == (phrase, trace[-1][-2:])
    assert key.decode(manuscript) == key.decode(LINE)
    assert list(key.walk(key.start, phrase, False)) == list(key.walk(key.start, manuscript, True))
    assert score(key, manuscript)
    assert trace[0][:2] == key.start
    history = []
    groups = []
    number = 0
    state = key.start
    for i, word in enumerate(LINE.split(), 1):
        utterance, new = key.decode(word, state)
        cuts = []
        for (s, h), c, p, r, w, (j, b) in key.walk(state, word, True):
            assert trace[number] == (s, h, c, p, r, w, j, b)
            number += 1
            q = cycle(53 + h - s)
            history.append(
                {
                    "key": key.name,
                    "word": i,
                    "turn": number,
                    "outer": s,
                    "inner": h,
                    "under53": q,
                    "letter": c,
                    "pos": p,
                    "ring": r,
                    "mark": w,
                    "stop": j,
                    "reset": b,
                    "slot": WHEEL.row[p - 1],
                    "sign53": WHEEL.row[q - 1],
                }
            )
            cuts.append(w)
        groups.append(
            {
                "key": key.name,
                "word": i,
                "outer": state[0],
                "inner": state[1],
                "written": word,
                "letters": utterance,
                "cuts": "|".join(cuts),
                "stop": new[0],
                "reset": new[1],
            }
        )
        state = new
    assert number == len(trace)
    assert "".join(v["letters"] for v in groups) == phrase
    assert state == key.encode(raw)[1]
    if key.name == "habent":
        assert key.special[(34,)] == key.special[(48,)] == "-"
        assert WHEEL.row[33] == "@172;" and WHEEL.row[47] == "@171;"
    if key.name == "item":
        five = [t for t in history if t["mark"].startswith("k")]
        assert [t["letter"] for t in five] == list("nlcbc")
        assert [t["mark"] for t in five] == ["kee", "kee", "ke", "ke", "kee"]
        assert [(t["outer"], t["inner"]) for t in five] == [(53, 64), (36, 13), (53, 13), (2, 13), (53, 47)]
    neighbours = []
    for edge, index, w in (("left", begin - 1, "rl"), ("right", stop, "dshedy")):
        c = reference[index]
        possible = sorted({key.choices(st)[c][2] for st in starts(key)})
        assert not any(w.endswith(u) if edge == "left" else w.startswith(u) for u in possible)
        neighbours.append(
            {
                "key": key.name,
                "edge": edge,
                "at": index,
                "letter": c,
                "word": w,
                "options": " ".join(possible),
                "choices": len(score(key, w)),
                "outer": state[0] if edge == "right" else "",
                "emitted": key.encode(c, state)[0] if edge == "right" else "",
            }
        )
    print(
        key.name,
        begin,
        stop,
        " ".join(r["letters"] for r in groups),
        len(score(key, manuscript)),
        "starts",
        neighbours,
        flush=True,
    )
    return history, groups, neighbours


def run(folder):
    for reading in ("zl", "it", "remotefox"):
        page = sources.page("f108v", reading=reading)
        lines = {i: [w.written for w in page.words() if w.locus == "f108v." + str(i)] for i in (39, 40, 41)}
        assert " ".join(lines[40]) == LINE and lines[39][-1] == "rl" and lines[41][0] == "dshedy"
    reference = show(next(raw for name, raw in references() if name == BOOK))
    moves, words, edges, traces = [], [], [], []
    for key in KEYS.values():
        moves.extend(verify_cards(folder, key))
        history, groups, neighbours = comparison(folder, key, reference)
        traces.extend(history)
        words.extend(groups)
        edges.extend(neighbours)
    for name, rows in (("choices", moves), ("trace", traces), ("words", words), ("edges", edges)):
        write(folder / ("line40_" + name + ".tsv"), rows)
    print("All 9248 contacts, 157216 ordered letter pairs, 544 long messages and both directions verified.")


if __name__ == "__main__":
    run(output(__doc__))
