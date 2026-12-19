"""
Refit the free cut tables on f66r.54 and six words of .55 for each physical arrangement.
"""

import tempfile
from common import folio
from common import write
from common import output
from gate_joint import Lift
from gate_joint import Test
from gate_joint import make
from gate_joint import cases
from gate_joint import query
from zero_words import split
from gate_joint import binary
from read_gate import SPECIAL
from collections import Counter
from gate_joint import physical
from bodies_next import read_tsv
from gate_joint import sequences
from gate_joint import write_back
from gate_joint import compile_all

LINE = ("qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary")
RF = ("ykeeody", "choekeey", "okeody", "chekeody", "qokeey", "dyky")
IT = ("ykeeody", "choekchy", "okeody", "chekeody", "qokeey", "dyky")
BONUS = ((LINE, RF), (LINE, IT))


def verify():
    for source in ("zl", "it", "remotefox", "paper"):
        page = folio("f66r", source)
        first = page["f66r.54"]
        last = page["f66r.55"]
        assert tuple(t.written for t in first) == LINE
        assert tuple(t.written for t in last[:6]) == (IT if source == "it" else RF)
        assert all(w.before == " " for w in first[1:] + last[1:6])
        assert all(not w.uncertain and len(w.variants) == 1 for w in first + last[:6])
        assert last[6].written == "chctho" and split(last[6].written) is None
    print("Both openings confirmed, seventh word chctho outside inventory", flush=True)


def start(key, d, cmd, sample):
    for i in range(1, 69):
        slots = physical(key, d, cmd, sample, i)
        if slots:
            assert write_back(key, d, cmd, slots, i) == sample
            return i
    return 0


def run(folder):
    verify()
    fixed = sequences(folder, False)
    tables = [r for r in read_tsv(folder / "gate_joint.tsv") if int(r["passes"])]
    assert len(tables) == 245
    out = []
    with tempfile.TemporaryDirectory() as root:
        f = binary(root)
        for k, rim, step in cases(folder, False):
            tests = [r for r in tables if int(r["row"]) == k.row and int(r["base"]) == step]
            if not tests:
                continue
            t = Test(k, rim)
            extensions = [compile_all(t, step, fixed + s) for s in (BONUS[:1], BONUS[1:], BONUS)]
            for r in tests:
                key = Lift(tuple(map(int, r["rim"].split())), int(r["home"]), int(r["after"]), int(r["gap"]))
                d = int(r["step"])
                cmd = tuple(r["actions"].split())
                chosen = [int(bool(start(key, d, cmd, u))) for u in BONUS]
                possible = []
                for idx, allow, valid, matrix in extensions:
                    hit, arr = query(f, idx, make(key, d, valid, matrix), allow)
                    possible.append(int(hit >= 0))
                    if hit >= 0:
                        marks = tuple(SPECIAL[a] for a in arr)
                        for x in ((len(possible) - 1,) if len(possible) < 3 else (0, 1)):
                            assert start(key, d, marks, BONUS[x])
                assert chosen[0] <= possible[0] and chosen[1] <= possible[1]
                assert min(chosen) <= possible[-1] <= min(possible[:2])
                out.append(
                    {
                        "row": k.row,
                        "base": step,
                        "home": key.home,
                        "after": key.after,
                        "gap": key.gap,
                        "step": d,
                        "rim": r["rim"],
                        "fixed_rf": chosen[0],
                        "fixed_it": chosen[1],
                        "rf": possible[0],
                        "it": possible[1],
                        "both": possible[2],
                    }
                )
            print(
                k.row,
                step,
                len(tests),
                Counter((r["rf"], r["it"], r["both"]) for r in out if r["row"] == k.row),
                flush=True,
            )
    assert len(out) == len(tables)
    write(folder / "gate_transfer.tsv", out)
    print("Chosen", Counter((r["fixed_rf"], r["fixed_it"]) for r in out))
    print("Refit", Counter((r["rf"], r["it"], r["both"]) for r in out))


if __name__ == "__main__":
    run(output(__doc__))
