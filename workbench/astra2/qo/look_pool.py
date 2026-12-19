"""
Check the pooled cleartext candidates independently, down to unchanged source tokens.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from common import latin17
from common import sources
from common import capacity
from look_source import SLOTS
from look_check import options
from collections import Counter
from look_source import LETTERS
from look_source import TARGETS
from bodies_next import read_tsv
from look_source import assemble
from zero_words import consensus
from look_source import LANGUAGES
from itertools import permutations
from collections import defaultdict

FAMILY = ("qokedy", "qokeedy", "kedy", "okeedy", "okedy", "dy", "qoky", "or")
NAMES = (1, 10, 16, 6, 2)
WITNESS = "liraeoug"


def independent(words: Counter[str]) -> set[str]:
    """Start at a long word and attach a short, rather than starting with long common endings."""
    joined = defaultdict(list)
    for w in words:
        if len(w) != 6 or w[0] != w[3] or len(set(w)) != 5:
            continue
        a, g, h, _, b, f = w
        if a + f in words and b + f in words and a + f + a + b + f in words:
            joined[a + b].append(f + g + h)
    keys = set()
    for w in words:
        if len(w) != 4 or w[:2] not in joined or len(set(w)) != 4:
            continue
        a, b, c, d = w
        for e in LETTERS:
            if a + e + c + d not in words or b + e + c + d not in words or e + c + d not in words:
                continue
            for suffix in joined[w[:2]]:
                key = w + e + suffix
                if len(set(key)) == 8:
                    keys.add(key)
    return keys


def book_data() -> tuple[Counter[str], dict[str, dict[str, Counter[str]]]]:
    origins = defaultdict(lambda: defaultdict(Counter))
    pooled = Counter()
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = Counter(w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row)
            for w, n in raw.items():
                stem = "".join(LETTERS[i] for i in latin17.fold(w))
                pooled[stem] += n
                origins[stem][b.name][w] += n
    assert sum(len(t) * n for t, n in pooled.items()) == 9757203
    return pooled, origins


def evidence(folder: Path, origins: dict[str, dict[str, Counter[str]]], keys: set[str]) -> None:
    rows = []
    for key in sorted(keys):
        forms = assemble(key, "eight")
        assert not set.intersection(*(set(origins[w]) for w in forms))
        for i, w in enumerate(forms):
            for book, raw in sorted(origins[w].items()):
                for word, n in sorted(raw.items()):
                    rows.append({"key": key, "target": TARGETS[i], "form": w, "book": book, "raw": word, "n": n})
    write(folder / "look_raw.tsv", rows)
    doubles = []
    for c in LETTERS:
        for book, raw in sorted(origins[c + c].items()):
            for w, n in sorted(raw.items()):
                doubles.append({"form": c + c, "book": book, "raw": w, "n": n})
    write(folder / "look_double.tsv", doubles)
    print("Forms for or", Counter({c + c: sum(sum(u.values()) for u in origins[c + c].values()) for c in LETTERS}))
    print(
        "Raw",
        Counter({t: sum(r["n"] for r in doubles if r["raw"] == t) for t in {r["raw"] for r in doubles}}).most_common(
            10
        ),
    )


def physical() -> dict[tuple[int, str], Counter[str]]:
    record = defaultdict(Counter)
    for run in capacity.runs(consensus()):
        for i, s in enumerate(run):
            for strict in range(1 + int(0 < i < len(run) - 1)):
                for name in (s["page"], "all"):
                    record[strict, name][s["word"]] += 1
    return record


def extra(folder: Path, keys: set[str], pooled: Counter[str], pages: dict) -> None:
    details = []
    rows = []
    for w, n in pages[0, "all"].most_common():
        ways = options(w, "free")
        if w in TARGETS or len(ways) != 1 or not set(ways[0][1]) <= set(SLOTS):
            continue
        start, path = ways[0]
        saved = []
        for key in sorted(keys):
            form = "".join(key[SLOTS.index(x)] for x in path)
            if form in pooled:
                saved.append(key)
            details.append({"key": key, "additional": w, "form": form, "count": pooled[form]})
        local = {}
        for strict in (0, 1):
            local[strict] = [
                p
                for (s, p), words in sorted(pages.items())
                if s == strict and p != "all" and all(words[t] for t in (*TARGETS, w))
            ]
        rows.append(
            {
                "word": w,
                "n": n,
                "strict": pages[1, "all"][w],
                "start": start,
                "path": " ".join(map(str, path)),
                "pattern": "".join("ABCDEFGH"[SLOTS.index(x)] for x in path),
                "keys": len(saved),
                "example": " ".join(saved),
                "pages": " ".join(local[0]),
                "strict_pages": " ".join(local[1]),
            }
        )
    write(folder / "look_extensions.tsv", rows)
    write(folder / "look_more.tsv", details)
    print("Additional forced forms", len(rows), "kill all", sum(not t["keys"] for t in rows))
    for t in rows[:12]:
        print(t["word"], t["n"], t["pattern"], t["keys"], t["strict_pages"])


def render(key: str, w: str) -> str:
    path = options(w, "free")[0][1]
    return "".join(key[NAMES.index(x)] for x in path)


def masks(words: Counter[str]) -> tuple[np.ndarray, np.ndarray]:
    """Complete 17P5 search, retaining the hits of each assignment as an eight-bit mask."""
    digits = np.fromiter((i for row in permutations(range(17), 5) for i in row), dtype=np.int32).reshape((-1, 5))
    assert len(digits) == 742560
    result = np.zeros(len(digits), dtype=np.uint8)
    for j, w in enumerate(FAMILY):
        ((_, path),) = options(w, "free")
        assert set(path) <= set(NAMES)
        order = [NAMES.index(x) for x in path]
        examples = {t for t in words if len(t) == len(order)}
        # Index a materialized dictionary at the base-17 integer for the input slots.
        available = np.zeros(17 ** len(order), dtype=np.uint8)
        for t in examples:
            code = 0
            for c in t:
                code = 17 * code + LETTERS.index(c)
            available[code] = 1
        ids = np.zeros(len(digits), dtype=np.int32)
        for k in order:
            ids = 17 * ids + digits[:, k]
        result |= available[ids] << j
    return digits, result


def smallest(folder: Path, pooled: Counter[str], pages: dict) -> None:
    planted = "l i o u g".replace(" ", "")
    positive = Counter(render(planted, w) for w in FAMILY)
    digits, tried = masks(positive)
    assert 255 in tried
    assert all(tuple(LETTERS[x] for x in row) == tuple(planted) for row in digits[tried == 255])
    digits, test = masks(pooled)
    hist = np.bincount(test, minlength=256)
    sums = {m: sum(int(n) for v, n in enumerate(hist) if v & m == m) for m in range(256)}
    assert sums[0] == 742560
    rows = []
    certificates = []
    for m in sorted(range(1, 256), key=lambda x: (x.bit_count(), x)):
        subset = tuple(w for j, w in enumerate(FAMILY) if m & (1 << j))
        minimal = not sums[m] and all(sums[m ^ (1 << j)] for j in range(8) if m & (1 << j))
        info = {
            "mask": m,
            "subset": " ".join(subset),
            "n": len(subset),
            "assignments": sums[m],
            "minimal": int(minimal),
        }
        for strict in (0, 1):
            fits = [
                (min(c[w] for w in subset), p)
                for (s, p), c in pages.items()
                if s == strict and p != "all" and all(c[w] for w in subset)
            ]
            info[f"sides{strict}"] = len(fits)
            info[f"best{strict}"] = max(fits, default=(0, "-"))[1]
        rows.append(info)
        if minimal:
            print("minimal", info)
            for j, w in enumerate(FAMILY):
                if w not in subset:
                    continue
                trimmed = m ^ (1 << j)
                pos = int(np.flatnonzero((test & trimmed) == trimmed)[0])
                key = "".join(LETTERS[x] for x in digits[pos])
                forms = [render(key, z) for z in subset]
                assert all((form in pooled) == (z != w) for form, z in zip(forms, subset, strict=True))
                certificates.append(
                    {
                        "mask": m,
                        "subset": info["subset"],
                        "remove": w,
                        "key": key,
                        "forms": " ".join(forms),
                        "counts": " ".join(str(pooled[f]) for f in forms),
                    }
                )
    write(folder / "look_subsets.tsv", rows)
    if certificates:
        write(folder / "look_delete.tsv", certificates)


def run(folder: Path) -> None:
    synthetic = Counter(assemble(WITNESS, "eight"))
    assert independent(synthetic) == {WITNESS}
    for t in synthetic:
        assert not independent(Counter({w: 1 for w in synthetic if w != t}))
    pooled, origins = book_data()
    keys = independent(pooled)
    assert keys == {
        r["key"] for r in read_tsv(folder / "look_origins.tsv") if r["kind"] == "eight" and r["language"] == "all"
    }
    assert len(keys) == 17
    evidence(folder, origins, keys)
    pages = physical()
    extra(folder, keys, pooled, pages)
    smallest(folder, pooled, pages)


if __name__ == "__main__":
    run(output(__doc__))
