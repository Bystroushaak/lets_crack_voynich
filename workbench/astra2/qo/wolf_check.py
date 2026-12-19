"""
Recheck the simple Sacchetti key against VM2 and every clean agreement run.
"""

import random
import readwolf as wolf
from common import steps
from common import write
from common import output
from literal_end import X
from common import samples
from wolf_fit import MARKS
from common import capacity
from bodies_next import show
from collections import Counter
from inner54 import prefix_free
from patterns import references
from anchor_spokes import PIECES
from bodies_next import read_tsv

CALL = "al lupo"
CRY = "re al lupo al lupo al lupo e"
INK = "al" + 3 * X + "qot"
BOOK = "italian_sacchetti_trecentonovelle"
SEED = 1086040


def verify():
    rng = random.Random(SEED)
    assert len(set(wolf.NAMES)) == 17
    assert prefix_free([w for c, p, r, w in wolf.TABLE] + ["qo"])
    for k, (c, p, r, w) in enumerate(wolf.TABLE):
        assert (p - 1) % 17 == k and (r, p - 1) in PIECES[w]
    moves = []
    for s in range(1, 69):
        for c in wolf.NAMES:
            p, r, u, j = wolf.turn(s, c)
            assert j == 1 + steps(0, 0)[0][s - 1][p - 1]
            assert ((j if r == 1 else p) - 1) in [x for a, x in PIECES[u] if a == r]
            assert ((j - 53) % 17 == 0) == (r == 1)
            assert wolf.decode(u, s) == (c, j)
            for x in wolf.NAMES:
                msg = c + x
                raw, end = wolf.encode(msg, s)
                assert wolf.decode(raw, s) == (msg, end)
            moves.append({"s": s, "input": c, "copy": p, "ring": r, "mark": u, "stop": j})
        msg = "".join(rng.choices(wolf.NAMES, k=1200))
        encoded, finish = wolf.encode(msg, s)
        assert wolf.decode(encoded, s) == (msg, finish)
    return moves


def check_trace(folder):
    assert wolf.fold(CALL) == "allufo"
    assert wolf.encode(CALL, 53) == ("keedyqo", 53)
    assert wolf.encode(CRY, 33) == (INK, 33)
    assert wolf.decode(INK, 33) == (wolf.fold(CRY), 33)
    assert wolf.encode(CALL * 20, 53) == ("keedyqo" * 20, 53)
    assert all(wolf.decode(X, s)[0][1:] == "alluf" and wolf.decode(X, s)[1] == 31 for s in range(1, 69))
    assert wolf.turn(31, "o") == (23, 1, "qo", 53)
    assert {wolf.turn(s, "a")[2] for s in range(1, 69)} == {"qo", "k"}
    assert wolf.turn(33, "a")[2] == "k"
    assert wolf.turn(33, "l")[2] == "e"
    nearby = [r for r in read_tsv(folder / "literal_sources.tsv") if r["book"] == BOOK]
    assert [r["word"] for r in nearby[2:11]] == [
        "gridare",
        "al",
        "lupo",
        "al",
        "lupo",
        "al",
        "lupo",
        "e",
        "accostandosi",
    ]
    source = {int(r["at"]) + i: c for r in nearby for i, c in enumerate(r["letters"])}
    assert "".join(source[i] for i in range(54289, 54312)) == "a" + wolf.fold(CRY) + "a"
    state = 1
    rows = []
    words = []
    for j, w in enumerate(wolf.LINE.split(), 1):
        old = state
        msg, state = wolf.decode(w, state)
        events = list(wolf.walk(msg, False, old))
        assert events == list(wolf.walk(w, True, old))
        assert tuple(u for s, c, p, r, u, t in events) == MARKS[j - 1]
        words.append(
            {"number": j, "word": w, "start": old, "source": msg, "moves": "|".join(MARKS[j - 1]), "end": state}
        )
        for s, c, p, r, u, end in events:
            k = len(rows) + 1
            rows.append(
                {
                    "turn": k,
                    "word": j,
                    "start": s,
                    "letter": c,
                    "pos": p,
                    "ring": r,
                    "mark": u,
                    "stop": end,
                    "book": source.get(54285 + k, ""),
                }
            )
    key, end = wolf.decode(wolf.LINE)
    assert len(rows) == len(key) == sum(map(len, MARKS)) == 45 and state == end == 33
    assert key[3:27] == "l" + wolf.fold(CRY) + "lf"
    assert all(r["book"] == r["letter"] for r in rows[4:25])
    assert [r["book"] for r in (rows[3], rows[25])] == ["a", "a"]
    assert wolf.encode(key) == (wolf.LINE.replace(" ", ""), 33)
    for w in ("dshedy", "kar", "qokeey", "sheeal"):
        assert any(wolf.decode(w, s) for s in range(1, 69))
    write(folder / "wolf_trace.tsv", rows)
    write(folder / "wolf_words.tsv", words)
    print("Both ways", key, words[:6], flush=True)


def supply(folder):
    rows = []

    def count(source, pattern):
        return sum(source.startswith(pattern, i) for i in range(len(source)) if source[i] == pattern[0])

    for name, b in references():
        text = show(b)
        pair = "alluf" + "oalluf"
        rows.append(
            {
                "book": name,
                "n": len(b),
                "single": count(text, "alluf"),
                "call": count(text, "allufo"),
                "double": count(text, pair),
                "triple": count(text, pair + "oalluf"),
                "cry": count(text, wolf.fold(CRY)),
            }
        )
    write(folder / "wolf_supply.tsv", rows)
    print([x for x in rows if x["book"] == BOOK], flush=True)
    for target in ("call", "double", "triple", "cry"):
        print(target, max(rows, key=lambda x: x[target]), flush=True)


def demand(folder):
    rows = []
    for label, book in samples():
        seen = Counter()
        for line in capacity.runs(book):
            for i, tok in enumerate(line):
                if tok["word"] != X:
                    continue
                rest = "".join(t["word"] for t in line[i + 1 :])
                seen["X"] += 1
                seen["call"] += int(rest.startswith("q"))
                seen["pair"] += int(rest.startswith(X))
                if tok["page"] == "f108v":
                    seen["page_X"] += 1
                    seen["page_call"] += int(rest.startswith("q"))
                    seen["page_pair"] += int(rest.startswith(X))
                if rest.startswith("q"):
                    rows.append(
                        {"sample": label, "line": tok["locus"], "start": tok["position"], "text": X + " " + rest[:12]}
                    )
        print(label, seen, flush=True)
    write(folder / "wolf_sites.tsv", rows)


def run(folder):
    moves = verify()
    write(folder / "wolf_contacts.tsv", moves)
    check_trace(folder)
    demand(folder)
    supply(folder)


if __name__ == "__main__":
    run(output(__doc__))
