"""
All I586 geometries at all allowed lengths. Preserve the active pointer within a word.
"""

import csv
import sys
import argparse
from common import write
from pathlib import Path
from common import PROJECT
from look_two import TABLE
from itertools import product
from functools import lru_cache

ANGLES = "2026-12-17_pointer_cost"
Winner = ("pair", "follow", 2, -1, 175)
DOUBLE = (("qokedy", "qokeedy"), ("qotedy", "qoteedy"), ("chedy", "cheedy"))
PAIRS = ("ykedy", "qokedy")
TWIN = ("qokain", "qokaiin")
ITEMS = tuple(
    dict.fromkeys(
        (
            *PAIRS,
            *TWIN,
            "qoky",
            *(w for a in DOUBLE for w in a),
            "chodal",
            "dal",
            "kedy",
            "keedy",
            "okedy",
            "aiin",
            "daiin",
        )
    )
)
DIGITS = "abcdefghijklmnopq"
Step = tuple[int, int, str]
PathKey = tuple[Step, ...]
Key = tuple[str, str, int, int, int]


def choices(domain) -> tuple[dict[str, int], ...]:
    result = []
    for row in domain:
        r = {"".join(piece): x for x, pool in enumerate(row) for piece in pool}
        assert len(r) == sum(map(len, row))
        result.append(r)
    return tuple(result)


def scan(table: tuple[dict[str, int], ...], direction: int):
    @lru_cache(None)
    def exact(word: str, p: int) -> tuple[PathKey, ...]:
        if not word:
            return ((),)
        result = []
        for n in range(1, min(6, len(word)) + 1):
            t = word[:n]
            if t not in table[p]:
                continue
            for tail in exact(word[n:], (p + direction) % 4):
                result.append(((p, table[p][t], t), *tail))
        return tuple(result)

    def ways(word: str) -> tuple[PathKey, ...]:
        return tuple(t for p in range(4) for t in exact(word, p))

    return ways


def anywhere(table: tuple[dict[str, int], ...], direction: int, text: str) -> bool:
    """The target may begin and end inside an otherwise unconstrained piece."""
    current = set()
    for p, row in enumerate(table):
        for w in row:
            if text in w:
                return True
            for i in range(len(w)):
                if text.startswith(w[i:]):
                    current.add((len(w) - i, (p + direction) % 4))
    done = set()
    while current:
        i, p = current.pop()
        if i >= len(text):
            return True
        done.add((i, p))
        for w in table[p]:
            if w.startswith(text[i:]):
                return True
            k = (i + len(w), (p + direction) % 4)
            if text.startswith(w, i) and k not in done:
                current.add(k)
    return False


def conflicts(path: PathKey) -> set[tuple[int, int]]:
    first = {}
    return {(p, x) for p, x, t in path if first.setdefault((p, x), t) != t}


def shifted(path: PathKey) -> str:
    return "".join(str(p + 1) + DIGITS[x] for p, x, _ in path)


def describe(path: PathKey) -> str:
    return " ".join(f"{p+1}.{x+1}={t}" for p, x, t in path)


def literal(path: PathKey) -> str:
    return "".join(t for _, _, t in path)


def pattern(path: PathKey) -> str:
    names = {}
    return "".join(DIGITS[names.setdefault(x, len(names))] for p, x, t in path)


def common_change(
    first: tuple[PathKey, ...], second: tuple[PathKey, ...], letter: str = "e"
) -> dict[Step, list[tuple[PathKey, PathKey]]]:
    candidates = {}
    for left, right in product(first, second):
        if len(left) != len(right) or left[0][0] != right[0][0]:
            continue
        if [x for p, x, w in left] != [x for p, x, w in right]:
            continue
        changes = [(a, b) for a, b in zip(left, right, strict=True) if a != b]
        if len(changes) != 1:
            continue
        (p, x, u), (q, y, v) = changes[0]
        if (p, x) != (q, y) or (u, v) != (letter, letter * 2) or conflicts(left + right) - {(p, x)}:
            continue
        candidates.setdefault((p, x, u), []).append((left, right))
    return candidates


def compatible(u, v, paths, switches, which):
    if not which or not all(paths[w] for w in TWIN):
        return None
    for pos in sorted(which):
        for (start, extended), pair2, pair3, a, b in product(*(s[pos] for s in switches), *(paths[w] for w in TWIN)):
            if start != v:
                continue
            joined = u + v + extended + sum(pair2, ()) + sum(pair3, ()) + a + b
            clashes = conflicts(joined) - {pos[:2]}
            if len(clashes) > 1:
                continue
            if any(w not in ("q", "qo", "qok") for p, x, w in joined if (p, x) in clashes):
                continue
            if any(w not in ("e", "ee") for p, x, w in joined if (p, x) == pos[:2]):
                continue
            return [u, v, extended, *pair2, *pair3, a, b]
    return None


def angle_row(
    geom: Key, table, store_paths: dict, anchor: list[dict], mapping: list[dict], examples: list[dict]
) -> dict:
    kind, schedule, offset, d, h = geom
    probe = scan(table, d)
    paths = {w: probe(w) for w in ITEMS}
    links = list(product(*(paths[w] for w in PAIRS)))
    targets = all(paths[w] for w in TWIN)
    switches = [common_change(paths[l], paths[r]) for l, r in DOUBLE]
    which = set.intersection(*(set(t) for t in switches))
    base = {"start": kind, "schedule": schedule, "offset": offset, "direction": d, "tenths": h}
    fixed = False
    simultaneous = False
    for u, v in links:
        frozen = not conflicts(u + v)
        fixed |= frozen
        sig = (shifted(u), shifted(v))
        assets = store_paths.setdefault(
            sig,
            {
                **base,
                "left": describe(u),
                "right": describe(v),
                "labels": pattern(u + v),
                "keys": 0,
                "fixed": 0,
                "targets": 0,
                "fits_fixed_targets": 0,
            },
        )
        assets["keys"] += 1
        assets["targets"] += int(targets)
        assets["fixed"] += int(frozen)
        doable = targets and frozen and any(not conflicts(u + v + a + b) for a, b in product(*(paths[w] for w in TWIN)))
        assets["fits_fixed_targets"] += int(doable)
        joint = compatible(u, v, paths, switches, which)
        simultaneous |= bool(joint)
        record = {
            **base,
            "first": sig[0],
            "second": sig[1],
            "carry": int((u[-1][0] + d) % 4 == v[0][0]),
            "fixed": int(frozen),
            "targets": int(targets),
            "fixed_targets": int(doable),
            "same_e": int(bool(which)),
            "joined_e": int(bool(joint)),
        }
        mapping.append(record)
        if joint:
            for path in joint:
                examples.append({**record, "word": literal(path), "walk": describe(path)})
    yfree = bool(probe("ykedyqokedy"))
    sfree = bool(probe("qokedyqokedy"))
    edge = anywhere(table, d, "ykedyqokedy")
    short = anywhere(table, d, "edyq")
    double = anywhere(table, d, "qokedyqokedy")
    assert not yfree or edge
    assert not sfree or double
    assert not edge or short
    assert not double or short
    if geom == Winner:
        assert all(table[p][t] == x for p, row in enumerate(TABLE) for x, t in enumerate(row))
        assert not short
        assert which == {(3, 0, "e")}
        assert len(links) == 1
        for w, ways in paths.items():
            for path in ways:
                assert literal(path) == w
                anchor.append(
                    {
                        "ink": w,
                        "first": path[0][0] + 1,
                        "slots": " ".join(str(x + 1) for p, x, t in path),
                        "trace": describe(path),
                        "fixed": int(not conflicts(path)),
                    }
                )
    return {
        **base,
        "Y": len(paths["ykedy"]),
        "S": len(paths["qokedy"]),
        "YS": int(bool(links)),
        "YS_fixed": int(fixed),
        "targets": int(targets),
        "YS_targets": int(bool(links) and targets),
        "YS_pass": int(yfree),
        "SS_pass": int(sfree),
        "YS_part": int(edge),
        "SS_part": int(double),
        "edyq": int(short),
        "k": int(bool(switches[0])),
        "t": int(bool(switches[1])),
        "ch": int(bool(switches[2])),
        "same_e": int(bool(which)),
        "all": int(bool(links) and targets and bool(which)),
        "joint": int(simultaneous),
        "e_contacts": " ".join(f"{p+1}.{x+1}" for p, x, w in sorted(which)),
    }


def sanity() -> None:
    simple = ({"a": 0, "k": 1}, {"q": 0, "ya": 1}, {"e": 1, "ee": 1}, {"b": 2})
    assert anywhere(simple, 1, "kqee") and not anywhere(simple, 1, "kqeek")
    assert anywhere(simple, 1, "ay") and anywhere(simple, 1, "aqeebk")
    assert not anywhere(simple, -1, "kq")
    assert not scan(simple, 1)("ay")
    assert scan(simple, 1)("kqee") == (((0, 1, "k"), (1, 0, "q"), (2, 1, "ee")),)
    assert common_change(scan(simple, 1)("kqe"), scan(simple, 1)("kqee"))
    assert not common_change(scan(simple, 1)("kqe"), scan(simple, 1)("kyaee"))


def run(folder: Path, src: Path) -> None:
    sanity()
    root = src / "data" / "results" / ANGLES
    sys.path.insert(0, str(root))
    import cost
    import contacts

    assert cost.HERE == root
    got = list(cost.geometries())
    assert Path(sys.modules["gaps"].__file__).resolve().parent == root.parent / "2026-12-17_pointer_gap"
    with (root / "scores.tsv").open() as handle:
        saved = list(csv.DictReader(handle, delimiter="\t"))
    assert len(set(got)) == len(got) == len(saved) == 11148
    assert all(tuple(str(x) for x in k) == tuple(r[s] for s in cost.FIELDS) for k, r in zip(got, saved, strict=True))
    for w in ITEMS:
        table = choices(contacts.DOM)
        computed = scan(table, -1)(w)
        assert sorted(describe(a) for a in computed) == sorted(contacts.show(b) for b in contacts.paths(w))
    write(
        folder / "look_domains.tsv",
        [
            {"pointer": p + 1, "slot": x + 1, "options": " ".join("".join(w) for w in pool)}
            for p, row in enumerate(contacts.DOM)
            for x, pool in enumerate(row)
        ],
    )
    rows = []
    pairs = {}
    witness = []
    mapping = []
    examples = []
    memo = {}
    for key, prior in zip(got, saved, strict=True):
        kind, g, o, _d, h = key
        if (kind, g, o, h) not in memo:
            memo[kind, g, o, h] = choices(cost.domain(kind, g, o, h))
        record = angle_row(key, memo[kind, g, o, h], pairs, witness, mapping, examples)
        rows.append({**record, "odd": int(prior["relax_word_odd"]), "even": int(prior["relax_word_even"])})
        if len(rows) % 3000 == 0:
            print("done", len(rows), flush=True)
    links = [{"first": k[0], "second": k[1], **v} for k, v in sorted(pairs.items())]
    write(folder / "look_geometries.tsv", rows)
    write(folder / "look_traces.tsv", links)
    write(folder / "look_full.tsv", witness)
    write(folder / "look_angle_map.tsv", mapping)
    if examples:
        write(folder / "look_angle_join.tsv", examples)
    print("traces", len(pairs), "patterns", len({r["labels"] for r in links}))
    for field in (
        "YS",
        "YS_fixed",
        "targets",
        "YS_targets",
        "YS_pass",
        "SS_pass",
        "YS_part",
        "SS_part",
        "edyq",
        "k",
        "t",
        "ch",
        "same_e",
        "all",
        "joint",
    ):
        keep = [r for r in rows if r[field]]
        print(field, len(keep), min((r["even"] for r in keep), default="-"))
    print("all fixed simultaneously", sum(r["fits_fixed_targets"] for r in links))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    run(args.out, args.source.resolve())
