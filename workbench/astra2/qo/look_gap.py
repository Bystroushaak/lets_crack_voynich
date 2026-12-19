"""
Check the end of one word, the start of the next, and a reversible writer's obligations.
"""

from common import folio
from common import write
from pathlib import Path
from common import output
from look_two import TABLE
from common import capacity
from common import readings
from look_two import pieces
from itertools import product
from look_check import options
from collections import Counter
from look_check import POINTERS
from look_source import TARGETS
from bodies_next import read_tsv
from look_check import POSITIONS
from zero_words import consensus
from look_two import next_pointer
from collections import defaultdict

SCENES = (
    ("f75v.14", 3, "qokedy", "qokedy"),
    ("f75v.46", 4, "qokedy", "qokedy"),
    ("f75v.60", 2, "qokedy", "qoky"),
    ("f7v.2", 3, "daiin", "qoky"),
    ("f43r.10", 8, "daiin", "qokedy"),
)


def audit(rows: list[dict]) -> None:
    for loc, pos, left, right in SCENES:
        place = loc.split(".")[0]
        for src in readings(place):
            row = folio(place, src)[loc][pos - 1 : pos + 1]
            assert tuple(t.written for t in row) == (left, right)
            assert all(not t.uncertain and len(t.variants) == 1 for t in row)
        assert any(
            t["line"] == loc
            and int(t["pos"]) == pos
            and t["word"] == left
            and t["right"] == right
            and t["strict"] == "1"
            for t in rows
        )
    assert all("q" not in w[1:] for marks in TABLE for w in marks)
    assert not options("qokedyqokedy", "free") and not options("qokedyqoky", "free")
    for w in TARGETS:
        ((p, x),) = options(w, "free")
        assert p == (3, 2)[len(x) % 2]
        assert options(w, "two") == options(w, "free")
    assert options("qoky", "free")[0][1] == options("qokedy", "free")[0][1][:2]
    assert options("qoky", "free")[0][0] != options("qokedy", "free")[0][0]
    for left, right in (((4,), (10, 14)), ((7,), (12, 6))):
        for size in range(4):
            for tail in product(POSITIONS, repeat=size):
                assert "".join(pieces(left + tail, 2)) == "".join(pieces(right + tail, 3))
                assert next_pointer(2, len(left + tail)) == next_pointer(3, len(right + tail))
    print("ZL and IT, supplied spaces, common prefixes, and two extensible collisions verified.", flush=True)


def gap_counts(rows: list[dict], folder: Path) -> None:
    summary = []
    joined = []
    for strict in (0, 1):
        chosen = [t for t in rows if int(t["strict"]) >= strict]
        turns = Counter(int(t["turn"]) for t in chosen)
        for policy in ("fixed", "end", "word", "one", "two", "three"):
            works = defaultdict(Counter)
            for t in chosen:
                nxt = t["right"]
                p, x = options(nxt, "free")[0]
                seen = {"one": 1, "two": 2, "three": 3}.get(policy, 0)
                key = () if policy == "fixed" else (t["end"],) if policy == "end" else (t["word"], *x[:seen])
                works[key][int(t["turn"])] += 1
                assert int(t["next"]) == p
            summary.append(
                {
                    "strict": strict,
                    "policy": policy,
                    "pairs": len(chosen),
                    "no_turn": turns[0],
                    "groups": len(works),
                    "splits": sum(len(c) > 1 for c in works.values()),
                    "best": sum(max(c.values()) for c in works.values()),
                }
            )
        for left, right in product(TARGETS, repeat=2):
            if not right.startswith("q"):
                continue
            p, t = options(left, "free")[0]
            q, u = options(right, "free")[0]
            possible = options(left + right, "free")
            assert possible == (((p, t + u),) if next_pointer(p, len(t)) == q else ())
            n = sum((s["word"], s["right"]) == (left, right) for s in chosen)
            if n:
                joined.append(
                    {
                        "strict": strict,
                        "left": left,
                        "right": right,
                        "n": n,
                        "after_left": next_pointer(p, len(t)),
                        "start_right": q,
                        "no_gap_ok": int(bool(possible)),
                    }
                )
    write(folder / "look_gaps.tsv", summary)
    write(folder / "look_joined.tsv", joined)
    for t in summary:
        print(*t.values())


def compares(words: Counter[str], folder: Path) -> None:
    rows = []
    ambiguous = []
    tied = []
    for mode in ("two", "free"):
        data = {w: options(w, mode) for w in words}
        forced = defaultdict(list)
        for w, t in data.items():
            if len(t) == 1:
                forced[t[0][1]].append(w)
        for x, members in sorted(forced.items()):
            if len(members) < 2:
                continue
            tied.append(
                {
                    "mode": mode,
                    "slots": " ".join(map(str, x)),
                    "words": " ".join(members),
                    "pointers": " ".join(str(data[w][0][0]) for w in members),
                    "n": " ".join(str(words[w]) for w in members),
                }
            )
        for even, odd in product(POINTERS, repeat=2):
            n, amb, other, amb_other = 0, 0, 0, 0
            for w, possible in data.items():
                reads = tuple((p, x) for p, x in possible if p == (even, odd)[len(x) % 2])
                if not reads:
                    continue
                n += words[w]
                if w not in TARGETS:
                    other += words[w]
                if len(reads) > 1:
                    if w not in TARGETS:
                        amb_other += words[w]
                    amb += words[w]
                    if (even, odd) == (3, 2):
                        ambiguous.append(
                            {
                                "mode": mode,
                                "word": w,
                                "n": words[w],
                                "starts": " ".join(str(p) for p, x in reads),
                                "slots": " / ".join(" ".join(map(str, x)) for p, x in reads),
                            }
                        )
            rows.append(
                {
                    "mode": mode,
                    "even": even,
                    "odd": odd,
                    "tokens": sum(words.values()),
                    "readable": n,
                    "ambiguous": amb,
                    "unique": n - amb,
                    "outside": other,
                    "outside_unique": other - amb_other,
                }
            )
        for field in ("unique", "outside_unique"):
            print(mode, field, max((t[field], t["even"], t["odd"]) for t in rows if t["mode"] == mode))
    write(folder / "look_parity.tsv", rows)
    write(folder / "look_collisions.tsv", sorted(ambiguous, key=lambda t: (t["mode"], -t["n"])))
    write(folder / "look_tied.tsv", tied)


def run(folder: Path) -> None:
    rows = list(read_tsv(folder / "look_pairs.tsv"))
    audit(rows)
    gap_counts(rows, folder)
    words = Counter(t["word"] for g in capacity.runs(consensus()) for t in g)
    compares(words, folder)


if __name__ == "__main__":
    run(output(__doc__))
