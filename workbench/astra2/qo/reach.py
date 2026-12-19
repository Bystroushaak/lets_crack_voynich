"""
A continuous upper bound on what the moving input quarter can reach.
Use the geometry of I586 without requiring a legal table or following any pointer order.
"""

import sys
import argparse
import numpy as np
from common import write
from pathlib import Path
from common import PROJECT
from common import sources
from look_angles import scan
from look_angles import ANGLES
from collections import Counter
from look_angles import choices
from look_angles import anywhere
from look_angles import describe


def centre(first, last):
    return (first + (last - first) % 360 / 2) % 360


def measured(pointer, gaps):
    outer = []
    for item, segments in zip(sources.wheel.glyphs(1), pointer.R.signs, strict=True):
        assert item.text == "".join(segments)
        k = 0
        for sign in segments:
            n = len(sign)
            piece = item.glyphs[k : k + n]
            assert "".join(w.text for w in piece) == sign
            outer.append(centre(piece[0].start, piece[-1].end))
            k += n
        assert k == len(item.glyphs)
    inner = np.array([centre(t.glyphs[0].start, t.glyphs[-1].end) for t in sources.wheel.glyphs(2)]).reshape(4, 17)
    assert len(outer) == len(pointer.MID) == 157
    print(
        "Rounding error",
        np.max(abs((np.array(outer) - pointer.MID / 10 + 180) % 360 - 180)),
        np.max(abs((inner - gaps.M / 10 + 180) % 360 - 180)),
    )
    assert np.all(abs((np.array(outer) - pointer.MID / 10 + 180) % 360 - 180) < 0.101)
    assert np.all(abs((inner - gaps.M / 10 + 180) % 360 - 180) < 0.101)
    return np.array(outer), inner


def span(angles):
    a = sorted(float(x) % 360 for x in angles)
    return 360 - max((y - x for x, y in zip(a, a[1:] + [a[0] + 360], strict=True)))


def projected(inner, off, fixed):
    return np.array([inner[p, 4] - inner[off if fixed else (p + off) % 4, :] for p in range(4)]).ravel()


def arcs(mid, signs, w, radius):
    n = len(mid)
    a = [t for t in range(n) if signs[t] in w]
    assert a
    return [
        (
            centre(mid[(k - radius - 1) % n], mid[(k - radius) % n]),
            centre(mid[(k + radius) % n], mid[(k + radius + 1) % n]),
        )
        for k in a
    ]


def interval_gap(a, b):
    s, e = a
    x, y = b
    if (s - x) % 360 <= (y - x) % 360 or (x - s) % 360 <= (e - s) % 360:
        return 0
    return min((x - e) % 360, (s - y) % 360)


def check():
    assert centre(358, 2) == 0 and centre(351, 355) == 353
    assert span([354, 0, 12, 22]) == 28 and span([170, 190]) == 20
    assert interval_gap((350, 10), (0, 60)) == 0
    assert interval_gap((350, 10), (75, 90)) == 65
    assert interval_gap((130, 205), (210, 60)) == 5
    assert span([12, 240]) == 132
    assert interval_gap((130, 205), (205, 215)) == 0


def physical(folder, pointer, gaps):
    raw = measured(pointer, gaps)
    exact = (pointer.MID / 10, gaps.M / 10)
    assert np.array_equal(gaps.M[:, 4], pointer.PINK)
    rows = []
    for name, (mid, inner) in (("tenth", exact), ("raw", raw)):
        width = max(span(projected(inner, o, False)) for o in range(4))
        for r in range(11):
            a = arcs(mid, pointer.SIGNS, {"q"}, r)
            for pair in ("f", "p", "fp"):
                b = arcs(mid, pointer.SIGNS, set(pair), r)
                gap, x, y = min((interval_gap(x, y), x, y) for x in a for y in b)
                rows.append(
                    {
                        "mode": name,
                        "distance": r,
                        "other": pair,
                        "q_start": round(x[0], 4),
                        "q_end": round(x[1], 4),
                        "other_start": round(y[0], 4),
                        "other_end": round(y[1], 4),
                        "gap": round(gap, 4),
                        "span": round(width, 4),
                        "missing": round(gap - width, 4),
                    }
                )
                if r == 3 and pair != "fp":
                    print(rows[-1], flush=True)
                    assert (gap > width) == (pair == "f")
    write(folder / "reach_angles.tsv", rows)
    grid = []
    for g in ("follow", "fixed"):
        for o in range(4):
            a = projected(exact[1], o, g == "fixed")
            raw_a = projected(raw[1], o, g == "fixed")
            width = span(a)
            lookup = np.concatenate([gaps.details(0, g, o, p) for p in range(4)])
            assert np.allclose((lookup - a * 10 + 1800) % 3600 - 1800, 0)
            for rule in ("pair", "clip"):
                start, _ = gaps.raw_cells((lookup[None, :] + np.arange(3600)[:, None]) % 3600, rule)
                reachable = {
                    t: np.isin(
                        start, [(j - k) % 157 for j, c in enumerate(gaps.SIGNS) if c == t for k in range(3)]
                    ).any(axis=1)
                    for t in ("q", "f", "p", "sh", "ch", "t")
                }
                q = reachable["q"]
                fq = int(np.sum(q & reachable["f"]))
                assert (fq == 0) == (g == "follow")
                grid.append(
                    {
                        "kind": g,
                        "offset": o,
                        "rule": rule,
                        "width": round(width, 4),
                        "raw": round(span(raw_a), 4),
                        "q": int(q.sum()),
                        "qf": fq,
                        "qp": int(np.sum(q & reachable["p"])),
                        "q_ch_sh": int(np.sum(q & reachable["ch"] & reachable["sh"])),
                    }
                )
    write(folder / "reach_grid.tsv", grid)
    print(
        "grid",
        [(r["kind"], r["offset"], r["width"], r["raw"], r["qf"], r["qp"]) for r in grid if r["rule"] == "pair"],
        flush=True,
    )


def supported(w, t):
    return not w.uncertain and len(w.variants) == 1 and ((t,),) in w.units


def manuscript(folder):
    observed = {}
    report = []
    authored = set(sources.read_pages())
    for src in ("zl", "it", "remotefox"):
        data = {}
        for row in sources.lines(src, kind="P"):
            if src == "remotefox" and row[0].page not in authored:
                continue
            for t in row:
                if supported(t, "q") and supported(t, "f"):
                    data[t.locus, t.index, t.written] = t.page
        observed[src] = data
        print(src, len(data), flush=True)
    for line, index, word in sorted(set.union(*(set(v) for v in observed.values()))):
        r = {"line": line, "position": index + 1, "text": word}
        for src, info in observed.items():
            r[src] = (
                "" if src == "remotefox" and line.split(".")[0] not in authored else int((line, index, word) in info)
            )
        report.append(r)
    pair = [t for t in report if t["zl"] and t["it"]]
    assert "f66r" in authored and "f9v" not in authored
    print(
        "ZL and IT at the same position",
        len(pair),
        len({w["line"].split(".")[0] for w in pair}),
        Counter(w["text"] for w in pair).most_common(8),
        flush=True,
    )
    assert any(r["text"] == "qofol" and r["line"] == "f9v.1" and r["position"] == 7 for r in pair)
    write(folder / "reach_words.tsv", report)
    side = []
    for src in ("zl", "it", "remotefox", "paper"):
        page = sources.f66r.lines("paper") if src == "paper" else sources.page("f66r", reading=src).lines()
        for row in page:
            if row[0].locus not in ("f66r.60", "f66r.63", "f66r.67"):
                continue
            if row[0].locus == "f66r.63":
                assert row[0].written == "pchof" and row[2].written == "qotar"
            side.append({"source": src, "line": row[0].locus, "words": " ".join(w.written for w in row)})
    assert len(side) == 12
    write(folder / "reach_f66.tsv", side)


def paths(folder, cost):
    rows = []
    totals = Counter()
    witnesses = []
    words = ("qofol", "qopol", "qopchypcho", "qopchy", "qofchedy", "qopchedy", "qopchypchoqopol", "qopchypchoqofol")
    for k, g, o, d, h in cost.geometries():
        domain = cost.domain(k, g, o, h)
        table = choices(domain)
        opts = set().union(*(set(w) for row in table for w in row))
        q, f, p = ("q" in opts, "f" in opts, "p" in opts)
        r = {"rule": k, "kind": g, "offset": o, "d": d, "tenths": h, "qf": int(q and f), "qp": int(q and p)}
        if g == "follow":
            assert not (q and f)
        for t in ("qof", "qop", "qofol", "qopol", "qopchy", "qofchy"):
            r[t] = int(q and (p if "p" in t else f) and anywhere(table, d, t))
        probe = scan(table, d)
        for word in words:
            allowed = q and ("f" not in word or f) and ("p" not in word or p)
            ways = probe(word) if allowed else ()
            r[word + "_exact"] = int(bool(ways))
            if word in r:
                assert not ways or r[word]
            if ways:
                witnesses.append(
                    {
                        "rule": k,
                        "kind": g,
                        "offset": o,
                        "d": d,
                        "tenths": h,
                        "word": word,
                        "possible": len(ways),
                        "trace": describe(ways[0]),
                    }
                )
            if len(word) >= 9:
                r[word + "_part"] = int(allowed and anywhere(table, d, word))
        r["f9v_fixed"] = r["qopchypcho_exact"] * r["qofol_exact"]
        r["f9v_spelling"] = r["qopchypcho_exact"] * r["qopol_exact"]
        rows.append(r)
        totals[g, "all"] += 1
        for name in tuple(r)[5:]:
            totals[g, name] += r[name]
    write(folder / "reach_examples.tsv", witnesses)
    write(folder / "reach_settings.tsv", rows)
    print(totals, flush=True)


def main(folder, src):
    check()
    root = src / "data" / "results" / ANGLES
    sys.path.insert(0, str(root))
    import cost
    import gaps
    import pointer

    assert cost.HERE == root
    physical(folder, pointer, gaps)
    manuscript(folder)
    paths(folder, cost)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=PROJECT)
    a = parser.parse_args()
    main(a.out, a.source.resolve())
