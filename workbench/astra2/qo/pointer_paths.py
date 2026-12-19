"""
Enumerate every fixed-length path on the I585 line within the recorded reset bounds.
"""

import re
from common import write
from common import output
from word_start import ROW
from word_start import TABLE
from collections import Counter
from bodies_next import read_tsv
from collections import defaultdict

SIGNS = re.compile("ch|sh|.")
TARGET = tuple(SIGNS.findall(ROW.replace(" ", "")))
EDGES = [0]
for w in ROW.split():
    EDGES.append(EDGES[-1] + len(SIGNS.findall(w)))
WORDS = set(EDGES[1:-1])
FLEX = set(range(1, len(TARGET)))
CENTRE = "qokeedy" * 3


def load_tables(folder):
    full = defaultdict(dict)
    for row in read_tsv(folder / "pointer_domains.tsv"):
        key = int(row["h"]), int(row["d"]), int(row["word"]), int(row["relaxed"])
        point = int(row["pointer"]), int(row["slot"])
        full[key][point] = tuple(tuple(SIGNS.findall(w)) for w in row["possible"].split())
    assert len(full) == 4
    for table in full.values():
        assert len(table) == 68
        for (p, x), pool in table.items():
            assert all(v[: len(pool[0])] == pool[0] for v in pool)
            for y in range(1, 18):
                if y == x:
                    continue
                assert table[p, y][-1][: len(pool[0])] != pool[0]
    return full


def frozen():
    return {(p, x): (tuple(SIGNS.findall(word)),) for p, row in enumerate(TABLE, 1) for x, word in enumerate(row, 1)}


def paths(t, d, where, limit, ink=TARGET):
    n = len(ink)
    options = [[] for _ in ink]
    for i in range(n):
        for (p, x), pool in t.items():
            for term in pool:
                if ink[i : i + len(term)] == term:
                    options[i].append((p, x, term))
    lower = [{p: n + 1 for p in range(1, 5)} for _ in ink] + [dict.fromkeys(range(1, 5), 0)]
    for i in reversed(range(n)):
        for p, x, w in options[i]:
            end = (p - 1 + d) % 4 + 1
            rest = lower[i + len(w)][end]
            lower[i][p] = min(lower[i][p], rest)
        if i in where:
            other = min(lower[i].values()) + 1
            lower[i] = {p: min(v, other) for p, v in lower[i].items()}
    selections = {}
    path = []

    def visit(i, expected, left):
        if i == n:
            yield tuple(path)
            return
        if expected and lower[i][expected] > left:
            return
        for p, x, w in options[i]:
            reset = int(expected != 0 and expected != p)
            if reset and (i not in where or not left):
                continue
            earlier = selections.get((p, x))
            if earlier is not None and earlier != w:
                continue
            selections[p, x] = w
            path.append((i, p, x, "".join(w), reset))
            yield from visit(i + len(w), 1 + (p - 1 + d) % 4, left - reset)
            path.pop()
            if earlier is None:
                del selections[p, x]

    yield from visit(0, 0, limit)


def replay(t, path, allowed, d):
    code = {i: w[0] for i, w in t.items()}
    for _, p, x, w, _ in path:
        term = tuple(SIGNS.findall(w))
        assert term in t[p, x]
        code[p, x] = term
    out = []
    arm = None
    for i, p, x, w, jump in path:
        assert len(out) == i and (arm is None or jump == int(p != arm))
        assert not jump or i in allowed
        out.extend(code[p, x])
        arm = 1 + (p - 1 + d) % 4
        assert "".join(code[p, x]) == w
        assert [j for j in range(1, 18) if TARGET[i : i + len(code[p, j])] == code[p, j]] == [x]
    assert tuple(out) == TARGET


def describe(path):
    def seq(i, j):
        return " ".join(f"{p}.{x}" for pos, p, x, w, r in path if i <= pos < j)

    begin = {i for i, *_ in path} | {len(TARGET)}
    tri = [seq(i, i + 7) for i in range(10, 31, 7)]
    triple = {10, 17, 24, 31} <= begin and len(set(tri)) == 1
    return {
        "n": len(path),
        "moves": sum(r[-1] for r in path),
        "used": len({(p, x) for i, p, x, w, z in path}),
        "changes": " ".join(str(i) for i, p, x, w, r in path if r),
        "crossings": " ".join(str(j) for j in sorted(WORDS - begin)),
        "slots": " ".join(str(x) for i, p, x, w, r in path),
        "arms": "".join(str(p) for i, p, x, w, r in path),
        "pieces": " ".join(w for i, p, x, w, r in path),
        "repeat": int(triple),
        "repeated": tri[0] if triple else "",
        "whole": seq(0, len(TARGET)),
        "core": seq(10, 48),
        "first": sum(r[0] < 10 for r in path),
    }


def controls():
    table = frozen()
    for p in range(1, 5):
        seq = tuple((1 + (p - 1 + j) % 4, 1 + (j * 7) % 17) for j in range(13))
        data = sum((table[cell][0] for cell in seq), ())
        seen = [tuple((v[1], v[2]) for v in path) for path in paths(table, 1, set(), 0, data)]
        assert seq in seen
    test = {(p, j): ((chr(64 + j),),) for p in range(1, 5) for j in range(1, 18)}
    test[1, 1] = (("a",), ("a", "b"))
    assert not list(paths(test, 1, {1}, 1, tuple("aab")))
    assert list(paths(test, 1, {2}, 1, tuple("abab")))


def run(folder):
    controls()
    dom = load_tables(folder)
    answers = []
    all_cases = []
    levels = Counter()
    for (h, d, word, lower), table in [*dom.items(), ((1079, 1, 1, 3), frozen())]:
        mode = "frozen" if table == frozen() else "free"
        for policy, where, budget in (("word", WORDS, 9), ("any", FLEX, 3)):
            if (policy == "word" and not word) or (policy == "any" and lower > 3):
                continue
            counts = Counter()
            for witness in paths(table, d, where, budget):
                replay(table, witness, where, d)
                detail = describe(witness)
                counts[detail["moves"]] += 1
                levels[mode, policy, h, detail["moves"]] += 1
                answers.append(dict(h=h, table=mode, policy=policy, id=len(answers) + 1, **detail))
            all_cases.append(
                {
                    "h": h,
                    "table": mode,
                    "policy": policy,
                    "budget": budget,
                    "n": sum(counts.values()),
                    "stats": " ".join(f"{k}={v}" for k, v in sorted(counts.items())),
                }
            )
            print(all_cases[-1], flush=True)
    assert levels["frozen", "any", 1079, 3] == 6 and levels["frozen", "word", 1079, 3] == 1
    assert {r["h"] for r in answers} == {1079}
    write(folder / "pointer_paths.tsv", answers)
    write(folder / "pointer_counts.tsv", all_cases)
    print("triple", Counter((v["table"], v["policy"], v["repeat"], v["repeated"], v["n"]) for v in answers), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
