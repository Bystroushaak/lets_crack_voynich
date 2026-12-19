"""
One physical home and no extra turn at word spaces. Refit for each exchange.
"""

import tempfile
import numpy as np
from common import write
from common import output
from gate_seam import Pair
from zero_words import ABC
from gate_break import Test
from gate_joint import Lift
from gate_joint import make
from gate_joint import query
from gate_joint import binary
from gate_joint import family
from read_gate import SPECIAL
from zero_test import mappings
from collections import Counter
from gate_extend import Setting
from gate_joint import controls
from bodies_next import read_tsv
from gate_joint import certificate
from gate_joint import compile_all
from gate_break_null import prepare
from gate_break_null import mobilize


def single(k, row, step):
    return [(lift, d) for lift, d in family(k, row, step) if lift.gap == 0 and lift.home == lift.after]


def try_case(f, test, step, samples):
    idx, allowed, valid, matrix = compile_all(test, step, samples)
    for key, d in single(test.k, test.rim, step):
        routes = make(key, d, valid, matrix)
        hit, cmd = query(f, idx, routes, allowed)
        if hit < 0:
            continue
        yield key, d, cmd


def run(folder):
    base = mappings(ABC)
    tests = []
    for r in read_tsv(folder / "gate_clean_keys.tsv"):
        if r["n"] == "0" and r["gap"] == "0" and r["home"] == r["after"]:
            k = Setting(*(int(r[q]) for q in Setting._fields))
            tests.append(Test(k, tuple(map(int, base[k.row]))))
    assert [t.k.row for t in tests] == [66, 341]
    data = [
        Pair(r["page"], r["first"], r["last"], tuple(r["left"].split()), tuple(r["right"].split()))
        for r in read_tsv(folder / "gate_break_sites.tsv")
        if int(r["strict"])
    ]
    fixed = tuple((tuple(r["words"].split()),) for r in read_tsv(folder / "gate_clean_runs.tsv") if int(r["add"]) == 0)
    assert len(data) == 662 and len(fixed) == 4625
    turns, starts = prepare(tests, data)
    result = []
    actual = []
    with tempfile.TemporaryDirectory() as root:
        f = binary(root)
        controls(f)
        for side in (0, 1):
            values = Counter()
            for draw, after, moved, changed in mobilize(data, side):
                fail = np.count_nonzero((turns & starts[after]) == 0, axis=1)
                ok = np.argwhere(fail == 0)
                table = dict.fromkeys(("row", "step", "rim", "home", "actions"), "")
                n = 0
                if len(ok):
                    values["free"] += 1
                    groups = tuple((r.left, data[j].right) for r, j in zip(data, after, strict=True))
                    samples = fixed + groups
                    for step, i in ok:
                        test = tests[int(i)]
                        for v, d, m in try_case(f, test, int(step), samples):
                            assert isinstance(v, Lift)
                            table = {
                                "row": test.k.row,
                                "step": d,
                                "rim": " ".join(map(str, v.row)),
                                "home": v.home,
                                "actions": " ".join(SPECIAL[q] for q in m),
                            }
                            assert certificate(v, d, m, groups) == len(groups)
                            if not draw and not side:
                                actual.append(table.copy())
                            n += 1
                            if draw:
                                break
                        if draw and n:
                            break
                values["found"] += int(bool(n))
                result.append(
                    {
                        "side": side,
                        "draw": draw,
                        "moved": moved,
                        "changed": changed,
                        "free": len(ok),
                        "best": int(fail.min()),
                        "physical": int(bool(n)),
                        **table,
                    }
                )
                if draw in (0, 25, 100, 199):
                    print(side, draw, "included original", values, "hits on this draw", n, flush=True)
    write(folder / "gate_one.tsv", result)
    assert actual and any(t["step"] == 50 for t in actual)
    write(folder / "gate_one_keys.tsv", actual)


if __name__ == "__main__":
    run(output(__doc__))
