"""
Compare the two finished f108v.40 keys at all quarter phases on complete q intervals.
"""

from line40 import KEYS
from line40 import LINE
from common import write
from line40 import cycle
from common import output
from common import samples
from scot_key import after
from common import capacity
from half_visible import OMIT
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from collections import defaultdict

MODES = (*range(68), "near", "fixed")
ALL = (1 << len(MODES)) - 1
ONE = range(1, 69)


def direct(key, mode, words, state):
    """
    Decode one trial at a time with the separate physical lift implementation.
    """
    result = ""
    for block in words:
        at = 0
        while at < len(block):
            match = [(c, p, w) for c, (p, r, w) in key.choices(state).items() if block.startswith(w, at)]
            if not match:
                return None
            assert len(match) == 1
            c, p, w = match[0]
            s, h = state
            state = cycle(s + p - h), after(p, w, key.home, mode)[0]
            result += c
            at += len(w)
    return result, state


def moves(key):
    start = tuple(((s, key.home), ALL) for s in ONE)

    @lru_cache(None)
    def actions(state):
        s, h = state
        edges = []
        for p, r, w in key.choices(state).values():
            j = cycle(s + p - h)
            if w[0] != "q":
                edges.append((w, (j, key.home), ALL))
                continue
            assert j == 53
            masks = defaultdict(int)
            for i, mode in enumerate(MODES):
                if mode == "fixed":
                    z = key.home
                elif mode == "near":
                    z = min(key.homes, key=lambda v: min((p - v) % 68, (v - p) % 68))
                else:
                    z = key.homes[(p - 1 + mode) % 68 // 17]
                masks[z] |= 1 << i
            edges.extend((w, (j, v), mask) for v, mask in sorted(masks.items()))
        return edges

    @lru_cache(120000)
    def through(state, word):
        if not word:
            return ((state, ALL),)
        out = defaultdict(int)
        for w, next_state, m in actions(state):
            if word.startswith(w):
                for target, n in through(next_state, word[len(w) :]):
                    if m & n:
                        out[target] |= m & n
        assert sum(v.bit_count() for v in out.values()) <= len(MODES)
        return tuple(sorted(out.items()))

    @lru_cache(52000)
    def step(states, word):
        out = defaultdict(int)
        for state, mask in states:
            for dest, val in through(state, word):
                if val & mask:
                    out[dest] |= val & mask
        active = 0
        for mask in out.values():
            active |= mask
        return tuple(sorted(out.items())), active

    return start, step


def controls(key, initial, step):
    tests = [
        tuple(LINE.split()),
        ("qokeedy",),
        ("qokedy",),
        ("qokeedy", "qokeedy"),
        ("qotey", "qokeey"),
        ("qokeeody", "qokeody"),
        ("q",),
        ("qor",),
        ("qol", "chedy"),
        ("qokain",),
        ("qq",),
    ]
    for words in tests:
        states = initial
        for w in words:
            states, passed = step(states, w)
        for i, mode in enumerate(MODES):
            actual = {t for t, m in states if (m >> i) & 1}
            expected = set()
            for st, _ in initial:
                result = direct(key, mode, words, st)
                if mode == 0:
                    assert result == key.decode(" ".join(words), st)
                if result:
                    expected.add(result[1])
            assert actual == expected and bool(actual) == bool(passed & (1 << i))
    assert direct(key, 0, ("qokain",), key.start) is None
    print(key.name, len(tests) * len(MODES) * 68, "literal start comparisons verified", flush=True)


def intervals(book, initial, step):
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT or not any("q" in w["word"] for w in line):
            continue
        for i, first in enumerate(line):
            states = initial
            seen = False
            for j in range(i, len(line)):
                word = line[j]["word"]
                seen = seen or ("q" in word)
                states, mask = step(states, word) if states else ((), 0)
                if seen:
                    yield first, j - i + 1, mask, line[i : j + 1]


def analyze(folder, key, book, summary, best):
    initial, step = moves(key)
    controls(key, initial, step)
    count = Counter()
    sample = []
    for first, size, mask, span in intervals(book, initial, step):
        count[min(3, size), mask] += 1
        if size <= 2:
            sample.append((first["locus"], str(first["position"]), " ".join(x["word"] for x in span)))
        if mask & 1 and size >= 3:
            words = [x["word"] for x in span]
            results = [(st, ans) for st, _ in initial if (ans := direct(key, 0, words, st))]
            assert results
            st, (letters, end) = results[0]
            assert key.decode("".join(words), st) == (letters, end)
            assert key.encode(letters, st) == ("".join(words), end)
            best.append(
                {
                    "key": key.name,
                    "locus": first["locus"],
                    "position": first["position"],
                    "n": size,
                    "text": " ".join(words),
                    "starts": len(results),
                    "outer": st[0],
                    "source": letters,
                }
            )
    sample_expected = [(t["locus"], t["start"], t["text"]) for t in read_tsv(folder / "dy_sites.tsv")]
    assert sample == sample_expected
    assert sum(count.values()) == 37616
    expected = key.decode(LINE)
    for i, mode in enumerate(MODES):
        score = Counter()
        for (size, mask), n in count.items():
            success = int(bool(mask & (1 << i)))
            observed = mask & 1
            for k in (0, size):
                score[k, "total"] += n
                score[k, "ok"] += success * n
                score[k, "extra"] += (success > observed) * n
                score[k, "lost"] += (success < observed) * n
        fitted = direct(key, mode, LINE.split(), key.start)
        same = int(fitted is not None and fitted[0] == expected[0])
        assert fitted == direct(key, mode, ["".join(LINE.split())], key.start)
        summary.append(
            dict(
                key=key.name,
                phase=mode,
                same_source=same,
                same_end=int(fitted == expected),
                **{
                    label + "_" + v: score[k, v]
                    for k, label in enumerate(("all", "single", "pair", "long"))
                    for v in ("total", "ok", "extra", "lost")
                },
            )
        )
    rows = [r for r in summary if r["key"] == key.name]
    near = (9 - key.homes[0]) % 68
    assert {k: v for k, v in rows[near].items() if k != "phase"} == {k: v for k, v in rows[-2].items() if k != "phase"}
    assert rows[0]["same_source"]
    for row in (rows[0], rows[-2], rows[-1]):
        print(row, flush=True)
    scores = [r["all_ok"] for r in rows[:68]]
    print(
        key.name,
        "retain",
        sum(r["same_source"] for r in rows[:68]),
        "equal/better than 0",
        sum(t >= scores[0] for t in scores),
        "range",
        min(scores),
        max(scores),
        "longest",
        max((t["n"] for t in best if t["key"] == key.name), default=2),
        flush=True,
    )


def run(folder):
    book = next(b for n, b in samples() if n == "agreement")
    summary = []
    best = []
    for key in KEYS.values():
        analyze(folder, key, book, summary, best)
    write(folder / "line_transfer.tsv", summary)
    if best:
        write(folder / "line_spans.tsv", best)


if __name__ == "__main__":
    run(output(__doc__))
