"""Stress the k to q edge forced by the folded letter e in the fitted example."""

import numpy as np
from ink171 import INK
from common import UNIT
from ink171 import CUTS
from common import write
from common import output
from audit78 import replay
from common import samples
from audit78 import missing
from audit_card import Card
from audit_card import HOME
from common import capacity
from audit78 import original
from audit_card import NAMES
from audit78 import positions
from audit78 import positives
from audit_card import repeated
from patterns import references
from third_cut import Extension
from anchor_spokes import PIECES
from itertools import permutations

A = "latin_kempis_imitatio_christi"
K = tuple(v for v in PIECES if (1, 17) in PIECES[v] and v.startswith("k"))
Q = tuple(v for v in PIECES if (1, 52) in PIECES[v] and v.startswith("q"))
SEED = 780753
TARGET = 3578
PHASES = np.arange(17)


def incomplete(x, choices):
    return not x or any(len(x) < len(v) and v.endswith(x) for v in choices)


def manuscripts():
    assert set(K) == {"k", "ke", "ked", "kedam"} and set(Q) == {"q", "qo", "qok", "qokar"}
    for sample, book in samples():
        for group in capacity.runs(book):
            line = group[0]["locus"]
            entire = len(group) == len(book[line])
            text = "".join(m["word"] for m in group)
            for i, c in enumerate(text):
                if c != "q":
                    continue
                left = text[:i]
                yield {
                    "sample": sample,
                    "locus": line,
                    "first": group[0]["position"],
                    "offset": i + 1,
                    "whole": int(entire),
                    "context": left[-12:] + "|" + text[i : i + 7],
                    "k": int(left.endswith(("k", "ke", "ked"))),
                    "any_k": int(left.endswith(K)),
                    "q": int(left.endswith(("q", "qo", "qok"))),
                    "any_q": int(left.endswith(Q)),
                    "maybe_k": int(incomplete(left, K)),
                    "maybe_q": int(incomplete(left, Q)),
                }


def observed(items):
    for sample in ("zl", "agreement", "it"):
        for subset in ("all", "whole"):
            rows = [r for r in items if r["sample"] == sample and (subset == "all" or r["whole"])]
            left = [r for r in rows if r["offset"] > 1]
            yield {
                "sample": sample,
                "kind": subset,
                "q": len(rows),
                "left": len(left),
                "first": len(rows) - len(left),
                "kq": sum(m["k"] for m in left),
                "k_any": sum(m["any_k"] for m in left),
                "qq": sum(m["q"] for m in left),
                "q_any": sum(m["any_q"] for m in left),
                "credit_k": sum(m["any_k"] or m["maybe_k"] for m in rows),
                "credit_both": sum(m["any_k"] or m["maybe_k"] or m["any_q"] or m["maybe_q"] for m in rows),
            }


def keys(record):
    known = {c: i for c, i in zip(NAMES, map(int, record["input"].split()), strict=True) if i}
    assert len(known) == 11 and known["e"] == 7 and known["u"] == 5 and int(record["home"]) == 6
    unknown = [c for c in NAMES if c not in known]
    for v in permutations(missing(known)):
        yield {**known, **dict(zip(unknown, v, strict=True))}


def alphabet(key):
    return np.array([key[c] - HOME for c in NAMES], dtype=np.int32)


def plain(data):
    return np.frombuffer(data, dtype=np.uint8)


def sequence(text):
    return np.array([NAMES.index(c) for c in text], dtype=np.uint8)


def walk(data, shifts):
    return np.cumsum(shifts[data], dtype=np.int32) % 17


def pooled(data, shifts):
    """Report each of 17 actual phases, excluding the virtual transition at the beginning."""
    assert sorted(shifts % 17) == list(range(17))
    plus = int(np.flatnonzero(shifts % 17 == 1)[0])
    stay = int(np.flatnonzero(shifts % 17 == 0)[0])
    minus = int(np.flatnonzero(shifts % 17 == 16)[0])
    state = walk(data, shifts)[1:]

    def count(offset, mask=None):
        values = state if mask is None else state[mask]
        return np.bincount(values, minlength=17)[(offset - PHASES) % 17]

    q = count(2)
    k = count(1)
    kq = count(2, data[1:] == plus)
    qq = count(2, data[1:] == stay)
    qk = count(1, data[1:] == minus)
    kk = count(1, data[1:] == stay)
    assert int(kq.sum()) == int((data[1:] == plus).sum())
    assert int(qq.sum()) == int((data[1:] == stay).sum())
    for i in range(17):
        yield {
            "start": i or 17,
            "n": len(data),
            "plus": NAMES[plus],
            "stay": NAMES[stay],
            "minus": NAMES[minus],
            "q": int(q[i]),
            "k": int(k[i]),
            "kq": int(kq[i]),
            "qq": int(qq[i]),
            "qk": int(qk[i]),
            "kk": int(kk[i]),
            "kq_rate": round(100 * kq[i] / q[i], 6),
            "both_rate": round(100 * (kq[i] + qq[i]) / q[i], 6),
        }


def best_window(data, shifts, width):
    """The cumulative target residue before shifting selects the actual phase."""
    state = walk(data, shifts)[1:]
    packed = state * 2 + (data[1:] == NAMES.index("e"))
    assert shifts[NAMES.index("e")] == 1
    best = None
    for target in range(17):
        ids = np.flatnonzero(state == target)
        if len(ids) < width:
            continue
        sums = np.empty(len(ids) + 1, dtype=np.int32)
        sums[0] = 0
        np.cumsum(packed[ids] & 1, out=sums[1:])
        values = sums[width:] - sums[:-width]
        i = int(np.argmin(values))
        row = int(values[i]), (2 - target) % 17 or 17, int(ids[i]) + 1, int(ids[i + width - 1]) + 1
        if best is None or row < best:
            best = row
    return best


def parts(book):
    for g in capacity.runs(book):
        yield sum(len(UNIT.findall(m["word"])) for m in g)


def blocks(data, shifts, units):
    """Use a unit as a proxy for an unknown letter only in this sensitivity check."""
    offset = 0
    q = np.zeros(17, dtype=int)
    kq = np.zeros(17, dtype=int)
    free_q = free_kq = 0
    for n in units:
        word = data[offset : offset + n]
        offset += n
        state = walk(word, shifts)[1:]
        counts = np.bincount(state, minlength=17)
        hits = np.bincount(state[word[1:] == NAMES.index("e")], minlength=17)
        q += counts
        kq += hits
        # First minimize hits, then maximize q support in ties.
        top = np.argmax(counts - (n + 1) * hits)
        free_q += int(counts[top])
        free_kq += int(hits[top])
    assert offset <= len(data)
    for i in range(17):
        j = (2 - i) % 17
        yield {"length": offset, "start": i or 17, "kq": int(kq[j]), "q": int(q[j])}
    yield {"length": offset, "start": "fresh", "kq": free_kq, "q": free_q}


def physical(card, s, data):
    q = k = qq = kq = qk = kk = 0
    moves = alphabet(card.key)
    last = ""
    for j, d in enumerate(data):
        c = NAMES[d]
        p, t, _, v = card.rows[s, c]
        assert repeated(t) == repeated(s + int(moves[d])) and repeated(p) == card.key[c]
        assert (v in K) == (t == 18) == (repeated(t) == 1)
        assert (v in Q) == (t == 53) == (repeated(t) == 2)
        if j:
            q += v in Q
            k += v in K
            kq += last in K and v in Q
            qq += last in Q and v in Q
            qk += last in Q and v in K
            kk += last in K and v in K
            assert (last in K and v in Q) == (v in Q and c == "e")
        s = t
        last = v
    return {"q": q, "k": k, "kq": kq, "qq": qq, "qk": qk, "kk": kk}


def checks(card):
    rng = np.random.default_rng(SEED)
    for s in range(1, 69):
        data = rng.integers(17, size=433, dtype=np.uint8)
        report = physical(card, s, data)
        got = list(pooled(data, alphabet(card.key)))[s % 17]
        assert all(got[k] == n for k, n in report.items())
    data = sequence("ue" * 21)
    assert physical(card, 53, data)["kq"] == 21
    assert physical(card, 54, data)["kq"] == 0 and physical(card, 54, data)["q"] == 20
    assert best_window(data, alphabet(card.key), 4)[:2] == (0, 3)
    assert best_window(sequence("e" * 103), alphabet(card.key), 4)[0] == 4
    for _ in range(30):
        data = rng.integers(17, size=90, dtype=np.uint8)
        width = int(rng.integers(1, 4))
        shifts = alphabet(card.key)
        best = best_window(data, shifts, width)
        naive = []
        for start in range(1, 18):
            here = start
            where = []
            for j, d in enumerate(data):
                last = here
                here = repeated(here + int(shifts[d]))
                if j and here == 2:
                    where.append((j, int(last == 1)))
            for j in range(len(where) - width + 1):
                group = where[j : j + width]
                naive.append((sum(v for _, v in group), start, group[0][0], group[-1][0]))
        assert best == min(naive)
    print("Physical and planted checks, brute-force minima on 30 small examples passed.", flush=True)


def run(directory):
    card = Extension(Card.load(directory), CUTS, dict.fromkeys(INK, 1))
    checks(card)
    record = positives(directory)[1]
    assert record["book"] == A
    moves = list(replay(record))
    assert all(card.rows[m["before"], m["letter"]] == (m["spoke"], m["after"], m["ring"], m["mark"]) for m in moves)
    data = sequence(original(A))
    measured = list(manuscripts())
    table = list(observed(measured))
    assert table[2]["left"] == TARGET
    write(directory / "kq_anchors.tsv", measured)
    write(directory / "kq_observed.tsv", table)
    for row in table:
        print(row, flush=True)
    broad = []
    for name, b in references():
        if name == A:
            assert np.array_equal(data, plain(b))
        broad.extend(dict(book=name, **r) for r in pooled(plain(b), alphabet(card.key)))
    write(directory / "kq_references.tsv", broad)
    shuffled = np.random.default_rng(SEED).permutation(data)
    sensitivity = []
    for c in NAMES:
        key = card.key.copy()
        key["e"], key[c] = key[c], key["e"]
        sensitivity.extend(dict(swap=c, **r) for r in pooled(data, alphabet(key)))
    write(directory / "kq_exchange.tsv", sensitivity)
    reported = []
    for sample, book in samples():
        reported.extend(dict(sample=sample, **r) for r in blocks(data, alphabet(card.key), list(parts(book))))
    write(directory / "kq_blocks.tsv", reported)
    found = []
    windows = []
    for num, key in enumerate(keys(record), 1):
        order = "".join(c for c in sorted(key, key=key.get))
        shifts = alphabet(key)
        for tag, run in (("plain", data), ("permuted", shuffled)):
            found.extend(dict(id=num, order=order, source=tag, **r) for r in pooled(run, shifts))
        v, s, a, b = best_window(data, shifts, TARGET)
        windows.append({"id": num, "order": order, "start": s, "first": a, "last": b, "q": TARGET, "kq": v})
    assert len(windows) == 720 and len(found) == 2 * 720 * 17
    write(directory / "kq_moves.tsv", found)
    write(directory / "kq_windows.tsv", windows)
    winner = min(windows, key=lambda r: r["kq"])
    key = {c: i + 1 for i, c in enumerate(winner["order"])}
    state = (walk(data, alphabet(key)) + winner["start"]) % 17
    a, b = winner["first"], winner["last"]
    assert sum(state[a : b + 1] == 2) == TARGET and state[a] == state[b] == 2
    assert int(np.sum((state[a - 1 : b] == 1) & (state[a : b + 1] == 2))) == winner["kq"]
    assert winner["kq"] == sum(int(data[i] == NAMES.index("e")) for i in range(a, b + 1) if state[i] == 2)
    print("best continuous q window", winner, flush=True)
    for tag in ("plain", "permuted"):
        group = [r for r in found if r["source"] == tag]
        print(tag, min(group, key=lambda r: r["kq_rate"]), min(group, key=lambda r: r["both_rate"]), flush=True)
    for n in 7, 15:
        a, b = positions(record, n)
        s = next(m["before"] for m in moves if m["line"] == n)
        previous = int((s - sum(int(alphabet(card.key)[x]) for x in data[:a])) % 17)
        assert (previous + walk(data, alphabet(card.key))[a - 1] - s) % 17 == 0
        r = physical(card, previous or 17, data)
        print("phase at book start inferred from line", n, previous or 17, r, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
