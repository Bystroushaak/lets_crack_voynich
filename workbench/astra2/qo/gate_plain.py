"""
Six ordinary words over f66r.54–55 assume a common substitution regardless of the wheel.
Use book vocabularies, true adjacent tokens and strings without supplied spaces.
"""

import numpy as np
from common import write
from common import output
from common import sources
from word_forms import SEED
from gate_transfer import IT
from gate_transfer import RF
from zero_words import split
from gate_transfer import LINE
from itertools import pairwise
from functools import lru_cache
from gate_transfer import verify
from aqua_source import reduce_word
from collections import defaultdict
from pointer_clear import LANGUAGES


def forms():
    for name, right in (("rf", RF), ("it", IT)):
        for mode in ("full", "single", "end", "both"):
            sequence = []
            for w in LINE[-2:] + right[:4]:
                text = w.removesuffix("y") if mode in ("end", "both") else w
                text = text.replace("ee", "e") if mode in ("single", "both") else text
                sequence.append(split(text))
            yield name, mode, tuple(sequence)


def canon(w):
    seen = {}
    return tuple(seen.setdefault(x, len(seen)) for x in w)


def bindings(w, t):
    return dict(zip(w, t, strict=True))


def together(a, b):
    if any(x in a and a[x] != v for x, v in b.items()):
        return False
    c = a | b
    return len(set(c.values())) == len(c)


class Index:
    def __init__(self, vocab, patterns):
        self.by = defaultdict(list)
        for t in sorted(vocab):
            k = canon(t)
            if k in patterns:
                self.by[k].append(t)

    def candidates(self, w):
        return self.by[canon(w)]

    def match(self, x, y):
        common = sorted(set(x) & set(y))
        if not common:
            raise ValueError("This test uses shared letters.")
        left = [x.index(i) for i in common]
        right = [y.index(i) for i in common]
        groups = defaultdict(list)
        for a in self.candidates(x):
            groups[tuple(a[i] for i in left)].append(a)
        for b in self.candidates(y):
            for a in groups.get(tuple(b[i] for i in right), ()):
                if together(bindings(x, a), bindings(y, b)):
                    return a, b
        return ()

    def extend(self, rem, known=None):
        if not rem:
            return ()
        if known is None:
            known = {}
        w = min(rem, key=lambda t: (len(self.candidates(t)), -len(set(t) & set(known))))
        for word in self.candidates(w):
            mapping = bindings(w, word)
            if together(known, mapping):
                tail = self.extend(tuple(t for t in rem if t != w), known | mapping)
                if tail is not None:
                    return ((w, word),) + tail
        return None


def occurrences(data, pattern):
    size = len(data) - len(pattern) + 1
    if size <= 0:
        return np.array([], dtype=int)
    keep = np.ones(size, dtype=bool)
    seen = {}
    for i, x in enumerate(pattern):
        if x in seen:
            j = seen[x]
            keep &= data[i : i + size] == data[j : j + size]
        else:
            seen[x] = i
    points = np.flatnonzero(keep)
    for i in seen.values():
        for j in seen.values():
            if j >= i or not len(points):
                break
            points = points[data[points + i] != data[points + j]]
    return points


def boundaries(points, ends, left, total):
    if not len(points):
        return []
    # A token can fold to the empty word. Use the start of the actual
    # nonempty token. A zero-length token between the two blocks a pair.
    k = np.searchsorted(ends, points, side="right") - 1
    sel = (k + 2 < len(ends)) & (ends[k] == points)
    k = k[sel]
    points = points[sel]
    return k[(ends[k + 1] == points + left) & (ends[k + 2] == points + total)].tolist()


def controls():
    rng = np.random.default_rng(SEED + 1111)
    for _, _, words in forms():
        seq = sorted({a for w in words for a in w})
        alphabet = dict(zip(seq, rng.permutation(list("abcdefghilmnorstu"))[: len(seq)], strict=True))
        planted = ["".join(alphabet[a] for a in w) for w in words]
        ix = Index(planted, set(map(canon, words)))
        assert ix.extend(words)
        for a, b in pairwise(words):
            assert ix.match(a, b)
            u = "".join(alphabet[x] for x in a)
            v = "".join(alphabet[x] for x in b)
            text = "abc" + u + v + "aa"
            points = occurrences(np.frombuffer(text.encode(), np.uint8), a + b)
            assert points.tolist() == [i for i in range(len(text)) if canon(text[i : i + len(a + b)]) == canon(a + b)]
            assert 3 in points
            assert 1 in boundaries(points, np.cumsum([0, 3, len(a), len(b), 2]), len(a), len(a + b))
            assert 2 in boundaries(points, np.cumsum([0, 3, 0, len(a), len(b), 2]), len(a), len(a + b))
            assert 1 not in boundaries(points, np.cumsum([0, 3, len(a), 0, len(b), 2]), len(a), len(a + b))
            assert 1 not in boundaries(points, np.cumsum([0, 3, len(a) + 1, len(b) - 1, 2]), len(a), len(a + b))
    assert not together({"k": "a"}, {"e": "a"})
    assert not together({"k": "a"}, {"k": "b"})


def process(book, sample, vocab, rows, cases, text=None, lengths=None):
    if text is not None:
        data = np.frombuffer(text.encode(), np.uint8)
        ends = np.cumsum([0, *lengths])
        assert ends[-1] == len(data)
    ix = Index(vocab, {canon(w) for _, _, t in forms() for w in t})

    @lru_cache(None)
    def pair(x, y):
        found = ix.match(x, y)
        neighbors = stream = None
        if text is not None:
            pos = occurrences(data, x + y)
            adjacent = boundaries(pos, ends, len(x), len(x) + len(y))
            stream = len(pos)
            neighbors = len(adjacent)
            assert not neighbors or found
            if stream:
                p = int(pos[0])
                assert canon(text[p : p + len(x + y)]) == canon(x + y)
                cases.append(
                    {
                        "book": book,
                        "sample": sample,
                        "x": "".join(x),
                        "y": "".join(y),
                        "start": p,
                        "match": text[p : p + len(x)] + " " + text[p + len(x) : p + len(x + y)],
                        "adjacent": len(adjacent),
                    }
                )
        return {
            "left": len(ix.candidates(x)),
            "right": len(ix.candidates(y)),
            "vocab": int(bool(found)),
            "example": " ".join(found),
            "neighbors": neighbors,
            "stream": stream,
        }

    for read, mode, words in forms():
        pairs = [pair(a, b) for a, b in pairwise(words)]
        six = int(bool(ix.extend(words))) if all(r["vocab"] for r in pairs) else 0
        for i, (r, (a, b)) in enumerate(zip(pairs, pairwise(words), strict=True)):
            rows.append(
                {
                    "book": book,
                    "sample": sample,
                    "reading": read,
                    "rule": mode,
                    "step": i + 1,
                    "a": "".join(a),
                    "b": "".join(b),
                    "six": six,
                    **r,
                }
            )
    pair.cache_clear()


def run(folder):
    controls()
    verify()
    rng = np.random.default_rng(SEED)
    rows = []
    cases = []
    pooled = defaultdict(set)
    totals = [0, 0, 0]
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row]
            v = {w: reduce_word(w) for w in set(raw)}
            sequence = [v[t] for t in raw]
            text = "".join(sequence)
            totals[0] += len(sequence)
            totals[1] += len(text)
            lengths = list(map(len, sequence))
            totals[2] += lengths.count(0)
            scrambled = rng.permutation(np.frombuffer(text.encode("ascii"), dtype=np.uint8)).tobytes().decode("ascii")
            for sample, s in (("ordered", text), ("shuffled", scrambled)):
                vocab = set()
                pos = 0
                for n in lengths:
                    if 3 <= n <= 7:
                        vocab.add(s[pos : pos + n])
                    pos += n
                pooled[sample].update(vocab)
                process(b.name, sample, vocab, rows, cases, s, lengths)
        print(lang, len(rows) // 80, totals, flush=True)
    for label, vocab in pooled.items():
        process("pooled", label, vocab, rows, cases)
    write(folder / "gate_plain.tsv", rows)
    if cases:
        write(folder / "gate_plain_examples.tsv", cases)
    for read, mode, _ in forms():
        a = [r for r in rows if r["reading"] == read and r["rule"] == mode and r["sample"] == "ordered"]
        print(
            read,
            mode,
            [
                (
                    sum(r["vocab"] for r in a if r["step"] == k and r["book"] != "pooled"),
                    sum(r["neighbors"] or 0 for r in a if r["step"] == k),
                    sum(r["stream"] or 0 for r in a if r["step"] == k),
                    next(r["vocab"] for r in a if r["step"] == k and r["book"] == "pooled"),
                )
                for k in range(1, 6)
            ],
            sum(r["six"] for r in a) // 5,
        )


if __name__ == "__main__":
    run(output(__doc__))
