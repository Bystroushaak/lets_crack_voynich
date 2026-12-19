"""Conditional cues for q before a literal o word on the same side and after the same ending."""

import numpy as np
from same import group
from same import places
from common import write
from common import output
from common import samples
from common import sources
from itertools import combinations
from collections import defaultdict

DRAWS = 1999
NAMES = [
    "previous_q",
    "previous_ch_sh",
    "previous_o",
    "gallows",
    "same_gallows",
    "echo",
    "dy",
    "edy",
    "eedy",
    "ey",
    "ly",
    "length",
    "first_pair",
    "last_pair",
]


def features(site, end):
    left = site.left[-1]
    core = left.removeprefix("q")
    return [
        left.startswith("q"),
        left.startswith(("ch", "sh")),
        left.startswith("o"),
        bool(set(left) & set("ktpf")),
        bool(set(left) & set(site.word) & set("ktpf")),
        site.word == core,
        left.endswith("dy"),
        left.endswith("edy"),
        left.endswith("eedy"),
        left.endswith("ey"),
        left.endswith("ly"),
        len(left),
        site.pos == 2,
        site.pos == end,
    ]


def partitions(items, suffix, extra=None):
    rows = defaultdict(list)
    for i, site in enumerate(items):
        key = site.page, site.word, site.left[-1][-suffix:], extra[i] if extra is not None else ""
        rows[key].append(i)
    return [ids for ids in rows.values() if len({items[i].mark for i in ids}) > 1]


def moments(x, k):
    n = len(x)
    mean = x.mean(axis=0)
    return mean * k, k * (n - k) / (n * (n - 1)) * ((x - mean) ** 2).sum(axis=0)


def shuffle(labels, groups, n, seed):
    rng = np.random.default_rng(seed)
    alt = np.tile(labels, (n, 1))
    for ids in groups:
        alt[:, ids] = rng.permuted(alt[:, ids], axis=1)
    return alt


def stats(items, x, groups, alt, by_page=None):
    zeros = np.zeros(x.shape[1])
    mu = zeros.copy()
    var = zeros.copy()
    obs = zeros.copy()
    margins = zeros.copy()
    sites = zeros.copy()
    wins = zeros.copy()
    loss = zeros.copy()
    raw = np.array([p.mark for p in items])
    sides = defaultdict(lambda: zeros.copy())
    for ids in groups:
        mat = x[ids]
        y = raw[ids]
        k = int(y.sum())
        m, v = moments(mat, k)
        mu += m
        var += v
        here = y @ mat
        obs += here
        a = np.ptp(mat, axis=0) > 0
        margins += a
        sites += a * len(ids)
        sides[items[ids[0]].page] += here - m
    for vals in sides.values():
        wins += vals > 1e-8
        loss += vals < -1e-8
    sd = np.sqrt(var)
    sd[var < 1e-8] = np.inf
    z = (obs - mu) / sd
    if len(alt):
        rows = np.concatenate(groups)
        draws = (alt[:, rows].astype(np.float64) @ x[rows] - mu) / sd
        maximum = np.abs(draws).max(axis=1)
    result = []
    for j, cue in enumerate(NAMES):
        threshold = abs(z[j]) - 1e-8
        common = {
            "cue": cue,
            "groups": int(margins[j]),
            "sites": int(sites[j]),
            "excess": round(obs[j] - mu[j], 3),
            "z": round(z[j], 4),
            "positive": int(wins[j]),
            "negative": int(loss[j]),
            "ge": int((np.abs(draws[:, j]) >= threshold).sum()) if len(alt) else "-",
            "ge_any": int((maximum >= threshold).sum()) if len(alt) else "-",
            "deals": len(alt),
        }
        result.append(common)
        if by_page is not None:
            for page, vals in sides.items():
                if abs(vals[j]) > 1e-8:
                    by_page.append({"page": page, "cue": cue, "excess": round(vals[j], 5)})
    return result


def error_counts(sites, groups, alt):
    labels = np.array([p.mark for p in sites])
    all_values = np.vstack([labels, alt])
    out = []
    for scope in ("book", "side"):
        cost = np.zeros(len(all_values), dtype=int)
        for ids in group(sites, scope, "previous"):
            if len(ids) > 1:
                a = all_values[:, ids].sum(axis=1)
                cost += np.minimum(a, len(ids) - a)
        out.append(
            {
                "scope": scope,
                "movable": sum(map(len, groups)),
                "observed": cost[0],
                "null_median": np.median(cost[1:]),
                "le": int((cost[1:] <= cost[0]).sum()),
                "deals": len(alt),
            }
        )
    return out


def checks():
    for n in range(2, 9):
        x = np.column_stack([np.arange(n), np.arange(n) % 2, np.ones(n)])
        for k in range(1, n):
            brute = np.asarray([x[list(part)].sum(axis=0) for part in combinations(range(n), k)])
            m, v = moments(x, k)
            assert np.allclose(m, brute.mean(axis=0)) and np.allclose(v, brute.var(axis=0))
    labels = np.repeat([0, 1], 4)
    arr = shuffle(labels, [[0, 4], [1, 2, 5, 6]], 128, 67)
    assert np.all(arr[:, [0, 4]].sum(axis=1) == 1) and np.all(arr[:, 3] == 0) and np.all(arr[:, 7] == 1)
    assert 32 < np.sum(arr[:, 0]) < 96
    print("exact moments checked against all divisions of small groups, label totals preserved", flush=True)


def run(directory):
    checks()
    main = []
    controls = []
    sides = []
    hand = {page.name: page.hand for page in sources.pages("zl")}
    for name, book in samples():
        raw = list(places(book, "q"))
        cases = {
            "greedy": [s for s in raw if s.separate],
            "even": [s for s in raw if s.pos % 2 == 0],
            "odd": [s for s in raw if s.pos % 2],
            "all": raw,
        }
        if name == "agreement":
            for k in ("1", "2", "3"):
                cases["hand" + k] = [s for s in cases["greedy"] if hand[s.page] == k]
            cases["y"] = [s for s in cases["greedy"] if s.left[-1].endswith("y")]
        for case, sites in cases.items():
            x = np.array([features(s, len(book[s.locus])) for s in sites], dtype=float)
            y = np.array([s.mark for s in sites], dtype=np.int8)
            for suffix in ((1, 2, 3) if case in ("greedy", "y") else (1,)):
                groups = partitions(sites, suffix)
                alt = [] if case == "all" or not groups else shuffle(y, groups, DRAWS, 781140 + suffix)
                primary = name == "agreement" and case == "greedy" and suffix == 1
                result = stats(sites, x, groups, alt, sides if primary else None)
                main.extend(dict(sample=name, subset=case, suffix=suffix, **r) for r in result)
                if primary:
                    top = max(result, key=lambda r: abs(r["z"]))["cue"]
                    print(top, sorted(result, key=lambda r: -abs(r["z"]))[:3], flush=True)
                    for k, selected in (
                        ("base", None),
                        (top, x[:, NAMES.index(top)]),
                        ("last2", None),
                        ("last3", None),
                    ):
                        bins = partitions(sites, int(k[-1]) if k in ("last2", "last3") else 1, selected)
                        sim = shuffle(y, bins, DRAWS, 114078)
                        controls.extend(dict(added=k, **r) for r in error_counts(sites, bins, sim))
    write(directory / "left.tsv", main)
    write(directory / "left_pages.tsv", sides)
    write(directory / "left_controls.tsv", controls)


if __name__ == "__main__":
    run(output(__doc__))
