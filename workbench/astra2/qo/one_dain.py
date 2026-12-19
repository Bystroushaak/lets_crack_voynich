"""
Does the current position specify ain or aiin? Grant a free cut at each q.
Check ordinary motions independently of the displayed red command table.
"""

import random
from common import write
from one_home import use
from common import output
from gate_copy import Lift
from gate_copy import SEED
from zero_words import ABC
from gate_copy import model
from one_home import LABELS
from one_spell import sample
from zero_words import split
from one_home import COMMANDS
from read_gate import SPECIAL
from typing import NamedTuple
from collections import Counter
from functools import lru_cache
from gate_joint import physical
from bodies_next import read_tsv
from gate_joint import write_back
from one_bench_check import FIXED
from itertools import combinations
from collections import defaultdict

KEYS = ("f116r.16.9", "f81r.22.5", "f25v.5.9")
EXPECTED = ("qotey dain", "qol ol daiin", "qochol dol cho daiin daiin")
DIRECTIONS = ("decrease", "increase", "short_minus", "short_plus")


class Target(NamedTuple):
    where: str
    tag: str
    text: str
    words: tuple


class Way(NamedTuple):
    cut: str
    top: int
    steps: tuple
    opening: int


def sites(cases):
    for group in cases:
        text = []
        words = []
        for c in group:
            w = c.ink
            tag = ""
            if w.endswith("aiin"):
                tag = "aiin"
            elif w.endswith("ain"):
                w = w[:-3] + "aiin"
                tag = "ain"
            if w.startswith("q"):
                text = []
                words = []
            if split(w.removeprefix("q")) is None or not words and not w.startswith("q"):
                words = []
                text = []
                continue
            words.append(w)
            text.append(c.ink)
            if tag:
                yield Target(c.addr(), tag, " ".join(text), tuple(words))


@lru_cache(None)
def slots(w):
    return tuple(ABC.index(x) for x in split(w))


def follow(key, words, cut):
    if not words[0].startswith(cut):
        return None
    top = key.after
    steps = []
    last = 0
    for i, w in enumerate(words):
        marks = slots(w[len(cut) :] if not i else w)
        if i and (top - key.row[marks[0]]) % 17 == 0:
            return None
        last = top
        for j in marks:
            steps.append(j)
            top = 1 + (top - 1 + key.home - key.row[j]) % 68
        top = 1 + (top - 1 - key.gap) % 68
    assert ABC[steps[-1]] == "aiin"
    before = 1 + (top - 1 + key.gap - key.home + key.row[steps[-1]]) % 68
    return Way(cut, before, tuple(steps[:-1]), last)


def travel(steps, kind):
    displacements = [FIXED.home - FIXED.row[i] for i in steps]
    if kind == "decrease":
        return -sum((-v) % 68 for v in displacements)
    if kind == "increase":
        return sum(v % 68 for v in displacements)
    m = {"short_minus": 34, "short_plus": 33}[kind]
    return sum((v + m) % 68 - m for v in displacements)


def unit(way, kind):
    pos = FIXED.after - 1 + travel(way.steps, kind)
    assert pos % 68 + 1 == way.top
    return pos // 68


def physical_check(target, key, ways):
    seq = (target.words,)
    for cut in SPECIAL:
        code = (cut,) * 68
        s = physical(key, 0, code, seq, 1)
        route = next((x for x in ways if x.cut == cut), None)
        assert bool(s) == bool(route)
        if route:
            assert write_back(key, 0, code, s, 1) == seq
            assert tuple(n for block in s for word in block for n in word)[1:-1] == tuple(
                (key.row[j] - 1) % 17 + 1 for j in route.steps
            )


def records(targets, key, check=False):
    for t in targets:
        paths = tuple(r for cut in SPECIAL if (r := follow(key, t.words, cut)))
        if check:
            physical_check(t, key, paths)
        yield t, paths


def conflict(items):
    found = defaultdict(set)
    for t, paths in items:
        if len(paths) == 1:
            found[paths[0].top].add(t.tag)
    return sorted(p for p, values in found.items() if len(values) > 1)


def changes(items):
    fixed = {}
    for t, paths in items:
        if len(paths) == 1:
            fixed.setdefault(paths[0].top, []).append((t, paths[0]))
    for p, s in fixed.items():
        for (u, a), (v, b) in combinations(s, 2):
            if u.tag == v.tag:
                continue
            yield p, u, a, v, b


def counts(items):
    clashes = conflict(items)
    missing = sum(not ways for _, ways in items)
    same = sum(t.words[-1] == s.words[-1] for p, t, a, s, b in changes(items))
    feasible = 0
    if not (missing or clashes):
        clauses = {sum(1 << (4 * (p - 1) + int(t.tag == "aiin")) for p in {a.top for a in ways}) for t, ways in items}
        result = model(tuple(sorted(clauses)), 68)
        feasible = int(bool(result))
        if result:
            assert all(c & result for c in clauses)
    return {
        "n": len(items),
        "missing": missing,
        "one": sum(len(ways) == 1 for _, ways in items),
        "clash": len(clashes),
        "same_word": same,
        "possible": feasible,
        "positions": " ".join(map(str, clashes)),
    }


def fixed_controls():
    rng = random.Random(SEED + 567)
    for i in range(1000):
        steps = tuple(rng.choices(range(17), k=rng.randrange(20)))
        t = FIXED.after
        laps = Counter()
        for j in steps:
            for k in DIRECTIONS:
                start = t - 1
                move = travel((j,), k)
                single = start + move
                laps[k] += int(single >= 68) - int(single < 0)
            t = 1 + (t - 1 + FIXED.home - FIXED.row[j]) % 68
        path = Way("q", t, steps, 1)
        assert all(unit(path, k) == laps[k] for k in DIRECTIONS)
    print("Counter controls passed.", flush=True)


def proof(folder, items):
    witness = []
    all_sites = []
    for t, paths in items:
        all_sites.append(
            {
                "where": t.where,
                "ending": t.tag,
                "text": t.text,
                "cuts": " ".join(w.cut for w in paths),
                "positions": " ".join(str(w.top) for w in paths),
            }
        )
        if t.where not in KEYS:
            continue
        assert t.text == EXPECTED[KEYS.index(t.where)]
        assert len(paths) == 1
        w = paths[0]
        assert (w.cut, w.top, w.opening) == ("q", 61, 33)
        message = " ".join(t.words)
        src, end = use(message, 2, True, LABELS)
        assert src.endswith(" uo") and end == 41
        assert use(src, 2, False, LABELS) == (message, end)
        first = " ".join(t.words[:-1])
        assert use(first, 5, True, LABELS)[1] == 51 and COMMANDS[4] == "qo"
        witness.append(
            dict(
                where=t.where,
                ink=t.text,
                input=src,
                cut=w.cut,
                blocked=51,
                start=w.opening,
                before=w.top,
                end=end,
                moves=" ".join(ABC[i] for i in w.steps),
                **{k: travel(w.steps, k) for k in DIRECTIONS},
            )
        )
    witness.sort(key=lambda t: KEYS.index(t["where"]))
    assert len(witness) == 3 and [r["decrease"] for r in witness] == [-154, -86, -290]
    write(folder / "dain_three.tsv", witness)
    write(folder / "dain_sites.tsv", all_sites)
    for r in witness:
        print(r, flush=True)


def collisions(folder, items):
    pairs = []
    for p, t, a, s, b in changes(items):
        pairs.append(
            dict(
                top=p,
                x=t.where,
                y=s.where,
                first=t.tag,
                second=s.tag,
                same=int(t.words[-1] == s.words[-1]),
                **{k: unit(a, k) - unit(b, k) for k in DIRECTIONS},
            )
        )
    write(folder / "dain_clash.tsv", pairs)
    print("Conflicting pairs", len(pairs), flush=True)
    for k in DIRECTIONS:
        print(k, "same parity", sum(p[k] % 2 == 0 for p in pairs), "exact", sum(p[k] == 0 for p in pairs), flush=True)
    # Choose one fixed direction per contact. A reversal adds one full period.
    constraints = []
    for p, t, a, s, b in changes(items):
        mask = 0
        for j in a.steps + b.steps:
            mask ^= 1 << j
        parity = 1 ^ (unit(a, "decrease") - unit(b, "decrease")) % 2
        constraints.append((mask, parity))
    valid = [v for v in range(1 << 17) if all((v & m).bit_count() % 2 == x for m, x in constraints)]
    print("Feasible parity settings", len(valid), "first", valid[:2], flush=True)


def catalogue(folder, targets, base):
    report = []
    for number, r in enumerate(t for t in read_tsv(folder / "gate_joint.tsv") if int(t["passes"])):
        key = Lift(tuple(map(int, r["rim"].split())), int(r["home"]), int(r["after"]), int(r["gap"]))
        checked = counts(list(records(targets, key)))
        if key == FIXED:
            assert checked == base
        report.append(dict(id=number + 1, row=r["row"], step=r["step"], **checked))
    assert len(report) == 245
    print(
        "any unreachable",
        sum(x["missing"] > 0 for x in report),
        "any singleton clash",
        sum(x["clash"] > 0 for x in report),
        "same word",
        sum(x["same_word"] > 0 for x in report),
        "relaxed",
        sum(x["possible"] for x in report),
        flush=True,
    )
    write(folder / "dain_geometries.tsv", report)


def control(folder, items):
    rng = random.Random(SEED + 472)
    all_rows = []
    parts = defaultdict(list)
    for i, (t, paths) in enumerate(items):
        parts[t.words[-1], len(paths)].append(i)
    for n in range(200):
        new = items.copy()
        changed = 0
        if n:
            for group in parts.values():
                for i, j in zip(group, rng.sample(group, len(group)), strict=True):
                    t, paths = items[i]
                    new[i] = t._replace(tag=items[j][0].tag), paths
                    changed += int(t.tag != new[i][0].tag)
        same = sum(t.words[-1] == s.words[-1] for p, t, a, s, b in changes(new))
        all_rows.append({"draw": n, "changed": changed, "clash": len(conflict(new)), "same": same})
    write(folder / "dain_shuffle.tsv", all_rows)
    print(all_rows[0], "tie or higher", sum(r["same"] >= all_rows[0]["same"] for r in all_rows[1:]), flush=True)


def run(folder):
    fixed_controls()
    targets = list(sites(sample()))
    items = list(records(targets, FIXED, True))
    proof(folder, items)
    q = counts(items)
    print(q, flush=True)
    collisions(folder, items)
    control(folder, items)
    catalogue(folder, targets, q)


if __name__ == "__main__":
    run(output(__doc__))
