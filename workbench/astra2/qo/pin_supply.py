"""Find the best disjoint supply for each forced inner spelling anywhere in a book."""

import csv
import numpy as np
from common import write
from common import output
from pins import PATTERNS
from common import latin17
from itertools import product
from patterns import references

LIMITS = (175071, 250000)
ALPHABET = latin17.LETTERS17


def maximum(positions, width, limits):
    """Choose the best initial hit, then greedily take disjoint hits by binary lifting."""
    n = len(positions)
    if n == 0:
        return [0] * len(limits)
    if width == 1:
        return [int((np.searchsorted(positions, positions + limit) - np.arange(n)).max()) for limit in limits]

    jumps = [np.r_[np.searchsorted(positions, positions + width), n]]
    while jumps[-1][0] < n:
        jumps.append(jumps[-1][jumps[-1]])

    result = []
    for limit in limits:
        if limit < width:
            result.append(0)
            continue
        last = np.searchsorted(positions, positions + limit - width, side="right")
        best = np.ones(n, dtype=int)
        cur = np.arange(n)
        for j in reversed(range(len(jumps))):
            later = jumps[j][cur]
            accept = later < last
            best[accept] += 1 << j
            cur[accept] = later[accept]
        result.append(int(best.max()))

    return result


def direct(positions, width, limit):
    found = 0
    for start in range(max(positions) + 1):
        keep = 0
        left = start
        for v in positions:
            if v >= left and v + width <= start + limit:
                left = v + width
                keep += 1
        found = max(found, keep)
    return found


def positions_by_code(raw, pattern):
    n = len(raw) - len(pattern) + 1
    text = np.frombuffer(raw, dtype=np.uint8)
    ei = pattern.index("E")
    ci = pattern.index("C") if "C" in pattern else ei
    e = text[ei : ei + n]
    c = text[ci : ci + n]
    ok = (e != c) if ci != ei else np.ones(n, dtype=bool)
    for i, letter in enumerate(pattern):
        if i not in (ei, ci):
            ok &= (e if letter == "E" else c) == text[i : i + n]
    ids = np.flatnonzero(ok)
    keys = e[ids].astype(np.int32) * 17 + c[ids]
    order = np.argsort(keys, kind="stable")
    starts = np.r_[0, np.cumsum(np.bincount(keys, minlength=289))]
    for k in np.flatnonzero(np.diff(starts)):
        yield int(k), ids[order[starts[k] : starts[k + 1]]]


def plant():
    rng = np.random.default_rng(945)
    for _ in range(90):
        v = np.flatnonzero(rng.random(29) < 0.6)
        for width in range(1, 6):
            limits = (3, 14, 25, 30)
            assert maximum(v, width, limits) == [direct(v, width, k) for k in limits]

    message = "ceeeececeecee"
    raw = bytes(latin17.fold(message))
    for pattern in PATTERNS:
        groups = dict(positions_by_code(raw, pattern))
        code = ALPHABET.index("e") * 17 + ALPHABET.index("c" if "C" in pattern else "e")
        found = groups.get(code, ())
        assert maximum(found, len(pattern), [len(raw)])[0] == message.count(pattern.lower())

    print("1800 small disjoint counts and all literal spellings checked", flush=True)


def summarize(name, mode, raw, target):
    caps = (len(raw), *LIMITS)
    scores = np.zeros((len(caps), len(PATTERNS), 17, 17), dtype=np.int32)
    for j, p in enumerate(PATTERNS):
        for code, indices in positions_by_code(raw, p):
            e, c = divmod(code, 17)
            values = maximum(indices, len(p), caps)
            if "C" in p:
                scores[:, j, e, c] = values
            else:
                scores[:, j, e, :] = np.array(values)[:, None]

    records = []
    for limit, table in zip(("whole", *map(str, LIMITS)), scores):
        best = np.ones((17, 17), dtype=bool)
        np.fill_diagonal(best, False)
        for p, matrix in zip(PATTERNS, table):
            best &= matrix >= target[p]
            e, c = np.unravel_index(matrix.argmax(), matrix.shape)
            word = "".join(ALPHABET[e] if w == "E" else ALPHABET[c] for w in p)
            records.append(
                {
                    "book": name,
                    "mode": mode,
                    "limit": limit,
                    "pattern": p,
                    "best": matrix.max(),
                    "spelling": word,
                    "demand": target[p],
                    "cumulative": int(best.sum()),
                }
            )
    return records


def split_book(data):
    n = len(data) // 2
    return sum(
        max(maximum(pos, 2, [len(seq)])[0] for _, pos in positions_by_code(seq, "EE")) for seq in (data[:n], data[n:])
    )


def run(directory):
    plant()
    with (directory / "pins.tsv").open() as handle:
        raw = next(
            r
            for r in csv.DictReader(handle, delimiter="\t")
            if r["sample"] == "agreement" and r["inventory"] == "inner_odd"
        )
    target = {p: int(raw[p]) for p in PATTERNS}
    rng = np.random.default_rng(77538)
    table, halves = [], []
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, data in (("source", seq), ("shuffled", perm)):
            table.extend(summarize(name, mode, data, target))
            halves.append({"book": name, "mode": mode, "split": split_book(data)})
        if i % 10 == 0:
            print("books", i, flush=True)
    write(directory / "pins_books.tsv", table)
    write(directory / "pins_halves.tsv", halves)
    summary = []
    for mode, limit, p in product(("source", "shuffled"), ("whole", *map(str, LIMITS)), PATTERNS):
        ss = [r for r in table if (r["mode"], r["limit"], r["pattern"]) == (mode, limit, p)]
        assert len(ss) == 43
        best = max(ss, key=lambda r: r["best"])
        summary.append(
            {
                "mode": mode,
                "limit": limit,
                "pattern": p,
                "demand": target[p],
                "maximum": best["best"],
                "spelling": best["spelling"],
                "pass_alone": sum(int(r["best"] >= target[p]) for r in ss),
                "pass_so_far": sum(int(r["cumulative"] > 0) for r in ss),
                "book": best["book"],
            }
        )
    write(directory / "pins_best.tsv", summary)


if __name__ == "__main__":
    run(output(__doc__))
