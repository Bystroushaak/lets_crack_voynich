"""
Resolve physical copies under simple rules for the inner return on f108v.40.
"""

from common import steps
from common import write
from read68 import cycle
from read68 import trace
from common import output
from read68 import LETTERS
from scot_line import START
from scot_line import TARGET
from collections import Counter
from functools import lru_cache
from anchor_spokes import PIECES
from bodies_next import read_tsv


def unpack(row):
    h = int(row["home"])
    key = {s[0]: int(s[1:]) for s in row["key"].split()}
    first = int(row["first"])
    inputs = tuple(zip(row["source"], row["cuts"].split("|"), strict=True))
    return h, key, first, inputs


def start_set(base, first):
    for h in range(base, 69, 17):
        for s in range(first or 17, 69, 17):
            yield s, h


@lru_cache(None)
def options(offset, slot, w):
    out = []
    for p in range(slot, 69, 17):
        j = cycle(offset + p)
        rings = tuple(r for r, k in ((3, p), (4, p), (1, j)) if (r, k - 1) in PIECES[w])
        if rings:
            out.append((p, j, rings[0]))
    return tuple(out)


def common(a, b):
    return a.startswith(b) or b.startswith(a)


def after(p, w, h, mode):
    if not w.startswith("q") or mode == "fixed":
        return (h,)
    if mode == "any":
        return tuple(range(1 + (h - 1) % 17, 69, 17))
    if mode == "near":
        return (cycle(h + 17 * (((p - h + 8) % 68) // 17)),)
    if mode == "same":
        mode = 0
    return (1 + (h - 1) % 17 + 17 * (((p - 1 + mode) % 68) // 17),)


def lifts(row, mode, rule="prefix"):
    base, key, first, inputs = unpack(row)
    requests = [(c, (base + key[c] - 1) % 17 + 1, w) for c, w in inputs]
    table = {}
    path = []

    def visit(i, s, h):
        if i == len(requests):
            yield tuple(path)
            return
        c, slot, w = requests[i]
        offset = (s - h) % 68
        cells = table.setdefault((s, h) if rule == "absolute" else offset, {})
        known = c in cells
        if known:
            if cells[c][0] != w:
                return
        elif rule != "write" and any(
            common(w, t[0]) if rule in ("prefix", "absolute") else w == t[0] for t in cells.values()
        ):
            return
        for p, j, ring in options(offset, slot, w):
            for nxt in after(p, w, normal, mode):
                record = w, p, ring, nxt
                if known and cells[c] != record:
                    continue
                cells[c] = record
                path.append((s, h, c, p, ring, w, j, nxt))
                yield from visit(i + 1, j, nxt)
                path.pop()
                if not known:
                    del cells[c]

    for start, normal in start_set(base, first):
        yield from visit(0, start, normal)


def verify(row, mode, rule, steps_):
    _, key, _, inputs = unpack(row)
    assert len(steps_) == len(inputs)
    normal = steps_[0][1]
    expected = steps_[0][:2]
    assigned = {}
    for (s, h, c, p, ring, u, j, nxt), (letter, w) in zip(steps_, inputs, strict=True):
        assert (s, h) == expected and (c, u) == (letter, w)
        assert j == 1 + steps(h - 1, 0)[0][s - 1][p - 1] and (j - s) % 17 == key[c]
        assert (ring, (j if ring == 1 else p) - 1) in PIECES[w]
        if mode == "same" and w[0] == "q":
            assert (p - 1) // 17 == (nxt - 1) // 17
        if mode == "near" and w[0] == "q":
            assert min((nxt - p) % 68, (p - nxt) % 68) <= 8
        if not w.startswith("q") or mode == "fixed":
            assert nxt == normal
        cells = assigned.setdefault((s, h) if rule == "absolute" else (s - h) % 68, {})
        assert cells.setdefault(c, (p, ring, w, nxt)) == (p, ring, w, nxt)
        if rule != "write":
            assert all(
                a == c or ((not common(w, t[2])) if rule in ("prefix", "absolute") else w != t[2])
                for a, t in cells.items()
            )
        expected = (j, nxt)


def trial(row, mode, rule="prefix"):
    path = next(lifts(row, mode, rule), ())
    if path:
        verify(row, mode, rule, path)
    return path


def plant():
    key = {c: (j - 1) % 17 for j, c in enumerate(LETTERS)}
    cuts = [r["mark"] for r in trace(START, TARGET)]
    row = {
        "home": 2,
        "first": 44 % 17,
        "source": TARGET,
        "cuts": "|".join(cuts),
        "key": " ".join(c + str(d) for c, d in key.items()),
    }
    assert trial(row, "any")
    assert not trial(row, "fixed")
    mini = dict(row, source="mcu", cuts="qo|kee|dy")
    for mode in ("fixed", "same", "near", "any"):
        assert trial(mini, mode)


def records(folder):
    for family, name in (("Scot", "scot_shift_paths"), ("spliced", "scot_spliced")):
        for i, row in enumerate(read_tsv(folder / (name + ".tsv")), 1):
            yield family, i, row


def describe(family, i, steps_):
    for j, (s, h, c, p, r, u, k, nxt) in enumerate(steps_):
        yield {
            "family": family,
            "case": i,
            "turn": j + 1,
            "outer": s,
            "inner": h,
            "letter": c,
            "pos": p,
            "ring": r,
            "mark": u,
            "end": k,
            "reset": nxt,
            "offset": (s - h) % 68,
        }


def run(folder):
    plant()
    detail = []
    results = []
    for family, i, row in records(folder):
        hit = {}
        for rule in ("write", "prefix"):
            for mode in ("fixed", "same", "near", "any"):
                if not hit.get(mode + "_write", 1):
                    hit[mode + "_" + rule] = 0
                    continue
                path = trial(row, mode, rule)
                hit[mode + "_" + rule] = int(bool(path))
                if rule == "prefix" and path:
                    detail.extend(dict(mode=mode, **v) for v in describe(family, i, path))
        if row["word"]:
            print(family, i, row["word"], "".join(str(v) for v in hit.values()), flush=True)
        results.append(
            dict(family=family, case=i, word=row["word"], compulsory=row["compulsory"], home=row["home"], **hit)
        )
    write(folder / "scot_key.tsv", results)
    if detail:
        write(folder / "scot_lifts.tsv", detail)
    for name in ("Scot", "spliced"):
        sample = [r for r in results if r["family"] == name]
        print(name, len(sample), Counter(k for t in sample for k in hit if t[k]), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
