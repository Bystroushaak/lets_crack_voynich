"""Check four departures within f108v against a common local code with up to three cuts."""

import numpy as np
from cycle import paths
from common import folio
from common import write
from three import pieces
from common import output
from cycle import triples
from diverge import spell
from diverge import need_after
from functools import lru_cache
from patterns import references

LIMITS = (121, 326, 422)
SIDES = (38, 40, 45, 52)
ZOOM = (1, 2, 4)


def depths(length):
    return 2 * length, 3 * length + 2, 2 * length + (4 if length == 7 else 3), 2 * length


def locations():
    for reading in ("zl", "it", "remotefox"):
        offset = 0
        found = []
        for name, words in folio("f108v", reading).items():
            text = "".join(w.written for w in words)
            j = text.find("qokeedy" * 2)
            if j >= 0:
                i = len(found)
                m = depths(7)[i]
                assert name == f"f108v.{SIDES[i]}"
                assert text[j : j + m] == ("qokeedy" * 4)[:m]
                assert text[j + m] == "ctyc"[i]
                segment = text[j : j + m + 1]
                found.append(offset + j)
                yield {"reading": reading, "line": name, "index": offset + j, "matched": m, "fragment": segment}
            offset += len(text)
        assert tuple(np.diff(found)) == ((121, 326, 422) if reading == "it" else (121, 325, 422))


def make_blocks(length, arcs, head, m):
    left = need_after(length, arcs, head, m)
    right = need_after(length, arcs, head, m + 1)
    if left == right:
        return None
    target, index = right[-1]
    result = []
    pos = 0
    for w, n in left:
        result.append((pos, w, n))
        pos += n
    assert sum(n for _, n in right) == pos + 1
    return tuple(result), pos, (target, index - 1)


def structures(length, arcs):
    return cached_tests(length, tuple(arcs.items()))


@lru_cache(None)
def cached_tests(length, key):
    arcs = dict(key)
    return [{w: make_blocks(length, arcs, w, m) for w in arcs} for m in depths(length)]


def bind(text, idx, pattern, known, blocked):
    """Match prefixes and remember the forbidden continuations of unfinished blocks."""
    if pattern is None:
        return None
    parts, total, (a, j) = pattern
    if idx < 0 or idx + total >= len(text):
        return None
    next_known = known.copy()
    for pos, w, n in parts:
        seen = text[idx + pos : idx + pos + n]
        prior = next_known.get(w, b"")
        if not (prior.startswith(seen) or seen.startswith(prior)):
            return None
        if len(seen) > len(prior):
            next_known[w] = seen
    if len({s[0] for s in next_known.values()}) != len(next_known):
        return None
    forbid = blocked + ((a, j, text[idx + total]),)
    for k, i, c in forbid:
        prev = next_known.get(k, b"")
        if i < len(prev) and prev[i] == c:
            return None
    return next_known, forbid


class Local:
    def __init__(self, text):
        self.text = text
        self.raw = np.frombuffer(text, dtype=np.uint8)
        self.groups = {}
        self.words = {}
        self.twins = {}

    def codes(self, length):
        if length not in self.words:
            data = np.zeros(len(self.text), dtype=np.int64)
            for i in range(length):
                data *= 18
                data[: max(0, len(data) - i)] += self.raw[i:] + 1
            self.words[length] = data
        return self.words[length]

    def nearby(self, width, limit):
        """Every pair of equal leading fragments in the given forward window."""
        forms = self.codes(width)
        positions = np.argsort(forms, kind="stable").astype(np.int32)
        ordered = forms[positions]
        for gap in range(1, len(positions)):
            same = np.flatnonzero((ordered[gap:] == ordered[:-gap]) & (positions[gap:] - positions[:-gap] <= limit))
            if not len(same):
                break
            yield positions[same], positions[same + gap]

    def repeated(self, k):
        if k not in self.twins:
            codes = self.codes(k - 1)
            self.twins[k] = np.flatnonzero(codes[:-k] == codes[k:])
        return self.twins[k]

    def starts(self, lo, hi, pattern, known):
        if pattern is None:
            return
        parts, n, _ = pattern
        lo = max(0, lo)
        hi = min(hi, len(self.text) - n - 1)
        if hi < lo:
            return
        reads = [(known.get(w, b"")[:u], p) for p, w, u in parts]
        needle, offset = max(reads, key=lambda r: len(r[0]))
        if needle:
            j = lo + offset
            stop = hi + offset + len(needle)
            while j < stop:
                j = self.text.find(needle, j, stop)
                if j < 0:
                    break
                yield j - offset
                j += 1
        elif parts[0][1] == parts[1][1]:
            ids = self.repeated(parts[0][1])
            yield from map(int, ids[np.searchsorted(ids, lo) : np.searchsorted(ids, hi + 1)])
        else:
            yield from range(lo, hi + 1)


def anchor_pairs(book, length, reach):
    """For a triple visiting every width, the earlier pair starts with one of those blocks."""
    widths = tuple(range(length - 2, length + 1))
    jumps = [(key, arcs) for key, arcs in paths(length, (1, 2, 3), (1, 2)) if len(set(key)) == 3]
    for i, j in book.nearby(widths[0], reach + 2 * length):
        for first in widths:
            codes = book.codes(first)
            ix = np.flatnonzero(codes[i] == codes[j])
            if not len(ix):
                continue
            before, near = i[ix], j[ix]
            for ordered, arcs in jumps:
                a, b, c = ordered
                offset = {a: 0, b: a, c: a + b}
                second = arcs[first]
                t = near - offset[first]
                end = t + a + b + c
                outgoing = arcs[c]
                delta = int(outgoing == length)
                gap = t - before
                ok = np.flatnonzero((gap <= reach) & (gap >= first + second) & (end + delta < len(codes)))
                if not len(ok):
                    continue
                r = before[ok]
                s = t[ok]
                other = s + offset[second]
                left = r + first
                prefix = book.codes(second - 1)
                full = book.codes(second)
                eq = (prefix[left] == prefix[other]) & (full[left] != full[other])
                eq &= (book.raw[s] != book.raw[s + a]) & (book.raw[s] != book.raw[s + a + b])
                eq &= book.raw[s + a] != book.raw[s + a + b]
                if delta:
                    eq &= book.raw[end[ok]] == book.raw[s + offset[outgoing]]
                eq &= book.raw[end[ok] + delta] != book.raw[s + offset[outgoing] + delta]
                for x, y in zip(r[eq], s[eq]):
                    yield int(x), int(y), first, ordered, arcs


def witnesses(book, length, reach, distinct):
    """Enumerate possible placements of rows 38 and 40, using either one, two or three widths on 40."""
    if distinct == 3:
        yield from anchor_pairs(book, length, reach)
        return
    for path, arcs in paths(length, (1, 2, 3), (1, 2)):
        if len(set(path)) != distinct:
            continue
        tests = structures(length, arcs)
        for t, known in triples(book.text, path):
            result = bind(book.text, t, tests[1][path[0]], known, ())
            if not result:
                continue
            for first, rule in tests[0].items():
                for x in book.starts(t - reach, t - rule[1] - 1, rule, known):
                    if bind(book.text, x, rule, *result):
                        yield x, t, first, path, arcs


def finish(book, length, left, zoom):
    x, t, first, path, arcs = left
    tests = structures(length, arcs)
    p = tests[1][path[0]]
    hit = bind(book.text, t, p, {}, ())
    assert hit
    hit = bind(book.text, x, tests[0][first], *hit)
    assert hit
    for y, rule in tests[2].items():
        if rule is None:
            continue
        for j in book.starts(t + p[1] + 1, t + zoom * LIMITS[1], rule, hit[0]):
            mid = bind(book.text, j, rule, *hit)
            if not mid:
                continue
            for z, other in tests[3].items():
                for k in book.starts(j + rule[1] + 1, j + zoom * LIMITS[2], other, mid[0]):
                    last = bind(book.text, k, other, *mid)
                    if last:
                        blocks = " ".join(spell(last[0].get(a, b"")) or "?" for a in arcs)
                        yield {
                            "starts": " ".join(map(str, (x, t, j, k))),
                            "heads": "".join(map(str, (first, path[0], y, z))),
                            "arcs": "".join(map(str, arcs.values())),
                            "key": blocks,
                            "factor": max((t - x) / LIMITS[0], (j - t) / LIMITS[1], (k - j) / LIMITS[2]),
                        }


def test_book(book, length, distinct, scale=4):
    record = None
    screened = 0
    for left in witnesses(book, length, LIMITS[0] * scale, distinct):
        screened += 1
        for witness in finish(book, length, left, scale):
            if record is None or witness["factor"] < record["factor"]:
                record = witness
            if record["factor"] <= 1:
                return record, screened
    return record, screened


def planned(text, blocks, arcs, first, length, m):
    steps = need_after(length, arcs, first, m)
    extra = need_after(length, arcs, first, m + 1)
    assert steps != extra
    piece = b"".join(blocks[w][:n] for w, n in steps)
    a, n = extra[-1]
    stop = (blocks[a][n - 1] + 1) % 17
    return text + piece + bytes([stop])


def planted(length, arcs, path):
    heads = (path[0], path[0], path[1], path[2])
    bits = {k: bytes((np.arange(k, dtype=np.uint8) + k) % 17) for k in arcs}
    data = b""
    locations = []
    for head, m in zip(heads, depths(length)):
        locations.append(len(data))
        data = planned(data, bits, arcs, head, length, m) + b"\x00\x01"
    return data, locations


def checks():
    for length in (7, 6):
        for n in (1, 2, 3):
            walk, arcs = next((seq, a) for seq, a in paths(length, (1, 2, 3), (1, 2)) if len(set(seq)) == n)
            data, spots = planted(length, arcs, walk)
            site = Local(data)
            result, _ = test_book(site, length, n, 1)
            assert result
            target = {
                (i, j)
                for i in range(len(data))
                for j in range(i + 1, min(len(data) - 2, i + 12))
                if data[i : i + 3] == data[j : j + 3]
            }
            assert target == {(i, j) for a, b in site.nearby(3, 11) for i, j in zip(a, b)}
            tests = structures(length, arcs)
            p = tests[1][walk[0]]
            end = spots[1] + p[1]
            k, t = p[2]
            key = pieces(data, walk, spots[1])
            broken = data[:end] + key[k][t : t + 1] + data[end + 1 :]
            assert not bind(broken, spots[1], p, key, ())
    print("planted all three orbit sizes in both segmentations and checked exact exits", flush=True)


def run(directory):
    checks()
    write(directory / "near_positions.tsv", locations())
    rng = np.random.default_rng(108384052)
    results = []
    for i, (name, seq) in enumerate(references(), 1):
        perm = rng.permutation(np.frombuffer(seq, dtype=np.uint8)).tobytes()
        for mode, raw in (("source", seq), ("shuffled", perm)):
            for length in (7, 6):
                book = Local(raw)
                for n in (3, 2, 1):
                    result, screened = test_book(book, length, n)
                    if result:
                        print("found", name, mode, length, n, result, flush=True)
                    item = result or {"starts": "", "heads": "", "arcs": "", "key": "", "factor": 0.0}
                    results.append(
                        dict(
                            book=name,
                            mode=mode,
                            length=length,
                            distinct=n,
                            once=int(bool(result) and item["factor"] <= 1),
                            twice=int(bool(result) and item["factor"] <= 2),
                            four=int(bool(result)),
                            **item,
                            checked=screened,
                        )
                    )
        if i % 5 == 0:
            print("books", i, flush=True)
    write(directory / "near_books.tsv", results)


if __name__ == "__main__":
    run(output(__doc__))
