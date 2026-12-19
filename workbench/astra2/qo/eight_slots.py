"""
Verify the printed demonstration against physical slots and audit the two remaining placements.
"""

from common import WHEEL
from common import folio
from common import write
from inner54 import cuts
from common import output
from eight_hands import A
from eight_hands import B
from inner54 import inner
from common import readings
from eight_data import RULE
from zero_free import ORDER
from eight_data import EIGHT
from eight_joint import check
from inner54 import map_sites
from itertools import product
from eight_hands import STRIPS
from collections import Counter
from anchor_spokes import PIECES
from bodies_next import read_tsv

TWO = "qotedy ltedy otedam"


def verify():
    for reading in readings("f107v"):
        snippet = folio("f107v", reading)["f107v.8"][6:9]
        assert [x.written for x in snippet] == TWO.split()
        assert all(not x.uncertain and len(x.variants) == 1 for x in snippet)
    assert [w for w in WHEEL.row[14::17]] == ["y"] * 4
    assert {w for w in PIECES if 15 in inner(w)} == {"t", "to", "tod", "todal"}
    assert cuts("dam") == (("d", "a", "m"),)
    assert all(inner(w) and pos in inner(w) for pos, w in enumerate(B.rim, 1) if w)
    assert tuple(A.rim.index(w) for w in EIGHT) == RULE
    assert A.rim[A.home - 1] == "d" and B.rim[B.home - 1] == "e"
    for top in range(1, 18):
        for i in range(1, 18):
            if i == top:
                assert B.after != B.home
                continue
            end = 1 + (top + B.home - i - 1) % 17
            assert end != B.home
            if i == B.home:
                assert end == top
    for word in ("to", "tod", "todal"):
        assert all(w in B.rim for w in word)
        assert "".join((word, *word)) == "".join((*word, word))
        assert 2 * (len(word) + 1) < 17


def prove_slots(folder):
    keys = [row for row in read_tsv(folder / "eight_joint_keys.tsv") if row["panel"] == "front"]
    assert len(keys) == 14
    witnesses = []
    for row in keys:
        for h, scale in product(range(1, 18), range(1, 17)):
            pos = {c: 1 + (int(s) * scale + h - 1) % 17 for c, s in zip(EIGHT, row["values"].split(), strict=True)}
            if any(j not in inner(w) for w, j in pos.items()):
                continue
            assert pos["t"] != 15
            choices = [z for z in map_sites(ORDER) if all(z[c] == j for c, j in pos.items())]
            after = 1 + (h - int(row["start"]) * scale - 1) % 17
            gap = int(row["space"]) * scale % 17
            if choices:
                assert len(choices) == 1 and (h, after, gap) == (9, 2, 0)
                assert choices[0] == {w: j for j, w in enumerate(B.rim, 1) if w}
            witnesses.append(
                {
                    "home": h,
                    "after": after,
                    "gap": gap,
                    "table": " ".join(f"{w}{p}" for w, p in pos.items()),
                    "extensions": len(choices),
                }
            )
    assert len(witnesses) == 2
    write(folder / "eight_slots.tsv", witnesses)
    pieces = []
    for p, w in enumerate(B.rim, 1):
        if w:
            for r, j in sorted(PIECES[w]):
                if r != 1 and j % 17 + 1 == p:
                    assert WHEEL.on_spoke(j)[r]
                    pieces.append(
                        {"slot": p, "mark": w, "ring": r, "pos": j + 1, "source": "".join(WHEEL.on_spoke(j)[r].signs)}
                    )
    write(folder / "eight_physical.tsv", pieces)


def hands(folder):
    trace = []
    for tag, card in (("A", A), ("B", B)):
        for loc, words in STRIPS.items():
            if tag == "A" and loc == "f107v.8":
                continue
            for cut in ("q", "qo", "qok"):
                if not words.startswith(cut):
                    continue
                total = (card.home - card.after) % 17
                for step, (top, mark, p, hold, stop) in enumerate(card.trace(words, cut), 1):
                    assert 1 + (card.home - 1 - total) % 17 == top
                    total += (p - card.home) % 17
                    assert (total % 17 == 0) == (stop is None)
                    if stop is not None:
                        assert stop == 1 + (card.home - 1 - total) % 17
                    trace.append(
                        {
                            "card": tag,
                            "line": loc,
                            "words": words,
                            "cut": cut,
                            "step": step,
                            "top": top,
                            "mark": mark,
                            "place": p,
                            "tick": hold,
                            "end": stop or "q",
                            "total": total,
                        }
                    )
    a = [t for t in trace if t["card"] == "A" and t["line"] == "f84v.13" and t["end"] == "q"]
    assert [(t["cut"], t["mark"], t["total"]) for t in a] == [("q", "k", 34), ("qo", "k", 68)]
    b = [t for t in trace if t["card"] == "B" and t["line"] == "f107v.8"]
    assert [(t["cut"], t["mark"], t["total"]) for t in b if t["end"] == "q"] == [("q", "y", 68), ("qo", "o", 68)]
    assert Counter(t["mark"] for t in b if t["cut"] == "q") == Counter(t["mark"] for t in b if t["cut"] == "qo")
    write(folder / "eight_hands.tsv", trace)
    print(
        "Contradictions",
        [(t["card"], t["line"], t["cut"], t["mark"], t["total"]) for t in trace if t["end"] == "q"],
        flush=True,
    )


def extensions(folder):
    data = [
        r
        for r in read_tsv(folder / "zero_extended.tsv")
        if r["sample"] == "agreement" and r["words"].startswith("qo") and not r["words"].startswith("qo k")
    ]
    assert len(data) == 3441
    assert all(
        any(B.works(r["words"], q) for q in ("q", "qo", "qok") if r["words"].startswith(q))
        for r in read_tsv(folder / "eight_front.tsv")
    )
    counts = []
    errors = []
    for k in range(8, 15):
        code = tuple((B.rim.index(w) + 1 - B.home) % 17 for w in ORDER[:k])
        misses = []
        for r in data:
            w = r["words"]
            ok = check(w, code, (B.home - B.after) % 17, 0)
            if k == 14:
                assert ok == any(B.works(w, q) for q in ("q", "qo", "qok", "qokar") if w.startswith(q))
            if not ok:
                misses.append(r)
        if k == 8:
            assert [r["words"] for r in misses] == [TWO]
        counts.append(
            {
                "known": k,
                "last": ORDER[k - 1],
                "tried": len(data),
                "miss": len(misses),
                "joined": len({r["words"] for r in misses}),
            }
        )
        for r in misses:
            errors.append({"known": k, "line": r["line"], "pos": r["start"], "words": r["words"]})
    write(folder / "eight_extensions.tsv", counts)
    write(folder / "eight_blockers.tsv", errors)
    print(counts, flush=True)


def run(folder):
    verify()
    prove_slots(folder)
    hands(folder)
    extensions(folder)


if __name__ == "__main__":
    run(output(__doc__))
