"""Condition q on the same side, the same following o word and an identical previous tail."""

import re
import numpy as np
from math import comb
from same import places
from common import write
from common import output
from common import samples
from common import sources
from itertools import product
from collections import Counter
from functools import lru_cache
from itertools import combinations
from collections import defaultdict

HEAD = re.compile(r"^(?:(ch|sh)|(?:qo|o|y)?([ktpf]))([^ktpf]+)$")


def distribution(n, a, k):
    total = comb(n, k)
    lo = max(0, k - n + a)
    hi = min(k, a)
    return lo, np.array([comb(a, i) * comb(n - a, k - i) / total for i in range(lo, hi + 1)])


def table(n, a, k, c):
    return int(c), int(a - c), int(k - c), int(n - a - k + c)


def compare(blocks, details=None):
    measure = np.ones(1)
    start = 0
    sides = defaultdict(float)
    obs = 0
    mu = 0
    t = np.zeros(4, dtype=np.int64)
    groups = 0
    plus = minus = 0
    for (page, *key), items in blocks.items():
        n = len(items)
        a = sum(h for h, s in items)
        k = sum(s.mark for h, s in items)
        if a == 0 or a == n or k == 0 or k == n:
            continue
        groups += 1
        c = sum(s.mark for h, s in items if h)
        z = table(n, a, k, c)
        t += z
        up, down = z[0] * z[3], z[1] * z[2]
        plus += up
        minus += down
        lo, d = distribution(n, a, k)
        start += lo
        measure = np.convolve(measure, d)
        obs += c
        mu += a * k / n
        sides[page] += c - a * k / n
        if details is not None:
            details.append(
                {
                    "page": page,
                    "word": key[0],
                    "tail": key[1],
                    "plus": up,
                    "minus": down,
                    "sites": " ".join(f"{s.where}={s.left[-1]}+{'q'*s.mark}{s.word}" for h, s in items),
                }
            )
    support = np.arange(len(measure)) + start
    assert np.isclose(measure.sum(), 1) and np.isclose(support @ measure, mu)
    p = measure[abs(support - mu) >= abs(obs - mu) - 1e-8].sum()
    top = max(sides.values(), default=0)
    return {
        "blocks": groups,
        "pages": len(sides),
        "positive": sum(v > 1e-8 for v in sides.values()),
        "negative": sum(v < -1e-8 for v in sides.values()),
        "sites": int(t.sum()),
        "q_ch": t[0],
        "o_ch": t[1],
        "q_rest": t[2],
        "o_rest": t[3],
        "plus": plus,
        "minus": minus,
        "excess": round(obs - mu, 4),
        "largest": round(top, 4),
        "exact": round(p, 8),
    }


@lru_cache(None)
def cue(word, kind):
    if kind.isdigit():
        return int(word.startswith(("ch", "sh"))), word[-int(kind) :]
    m = HEAD.match(word)
    if not m:
        return None
    h, _g, r = m.groups()
    if kind == "plain" and word.startswith("q"):
        return None
    if kind == "just_o" and not h and not word.startswith("o"):
        return None
    if kind == "q" and not h and not word.startswith("q"):
        return None
    return int(bool(h)), r


def blocks(sites, ends, kind, part):
    result = defaultdict(list)
    for s in sites:
        if part == "lag" and len(s.left) < 2:
            continue
        index = -2 if part == "lag" else -1
        w = s.left[index]
        z = cue(w, kind)
        if part not in ("greedy", "even", "odd"):
            # q at an eligible right word may change without changing its next contrast.
            bare = w.removeprefix("q")
            if bare.startswith("o"):
                other = bare if w != bare else "q" + bare
                if kind in ("2", "3"):
                    # For suffixes longer than the bare word, use the bare token in both spellings.
                    z = cue(bare, kind)
                else:
                    assert cue(other, kind) == z
        if z is None:
            continue
        h, r = z
        if part == "greedy" and not s.separate:
            continue
        if part in ("even", "odd") and s.pos % 2 != int(part == "odd"):
            continue
        if part == "no_echo" and s.word == w.removeprefix("q"):
            continue
        if part == "lag":
            extra = s.left[-1][-1]
        elif part == "line":
            extra = (s.pos == 2, s.pos == ends[s.locus])
        elif part == "section":
            extra = (int(s.locus.split(".")[-1]) - 1) // 10
        else:
            extra = ""
        result[s.page, s.word, r, extra].append((h, s))
    return result


def checks():
    for n in range(2, 10):
        for a, k in product(range(1, n), repeat=2):
            lo, d = distribution(n, a, k)
            counts = Counter(sum(j < a for j in c) for c in combinations(range(n), k))
            assert all(np.isclose(v, counts[lo + j] / comb(n, k)) for j, v in enumerate(d))
    assert cue("shedy", "full") == cue("chedy", "full") == (1, "edy")
    assert cue("qokedy", "full") == cue("okedy", "full") == (0, "edy")
    assert cue("cheky", "full") is None
    from types import SimpleNamespace

    toy = {(i, "okar", "edy"): [(1, SimpleNamespace(mark=1)), (0, SimpleNamespace(mark=0))] for i in range(8)}
    r = compare(toy)
    assert r["plus"] == 8 and r["minus"] == 0 and np.isclose(r["exact"], 2 / 2**8)
    print("checked every small split and an eight-side planted contrast", flush=True)


def run(directory):
    checks()
    hand = {p.name: str(p.hand) for p in sources.pages("zl")}
    rows = []
    detail = []
    for name, book in samples():
        raw = list(places(book, "q"))
        ends = {loc: len(row) for loc, row in book.items()}
        for kind in ("full", "1", "2", "3", "plain", "just_o", "q"):
            parts = ("all", "even", "odd", "no_echo", "lag", "line", "section", "greedy")
            if kind in ("plain", "just_o", "q"):
                parts = ("greedy", "even", "odd")
            for part in parts:
                groups = blocks(raw, ends, kind, part)
                main = name == "agreement" and part == "all" and kind == "full"
                result = compare(groups, detail if main else None)
                meta = {"sample": name, "part": part, "kind": kind}
                rows.append(dict(**meta, hand="all", **result))
                if part == "all":
                    print(name, kind, result, flush=True)
                    for h in ("1", "2", "3"):
                        chosen = {key: v for key, v in groups.items() if hand[key[0]] == h}
                        rows.append(dict(**meta, hand=h, **compare(chosen)))
    write(directory / "head.tsv", rows)
    write(directory / "head_details.tsv", detail)


if __name__ == "__main__":
    run(output(__doc__))
