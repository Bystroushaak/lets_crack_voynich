"""
Check the invariant 24 contacts of I585 in Latin and both Italian collections.
"""

import numpy as np
from common import write
from repeats import fold
from common import output
from common import sources
from word_start import ROW
from bodies_next import show
from local54 import spelling
from collections import Counter
from start_check import inverse
from bodies_next import read_tsv

SEED = 585417
LANGUAGES = ("latin", "italian", "italianmed")
SLOTS = (1, 4, 1, 8) * 3 + (1, 15, 1, 15) + (1, 4, 1, 15) * 2
CORE = tuple((1 + (1 + i) % 4, x) for i, x in enumerate(SLOTS))


def contact_ids(raw):
    return tuple(tuple(map(int, x.split("."))) for x in raw.split())


def audit(folder):
    paths = [v for v in read_tsv(folder / "pointer_paths.tsv") if v["policy"] == "any" and v["table"] == "free"]
    assert len(paths) == 11
    for v in paths:
        pos = int(v["first"])
        assert contact_ids(v["core"]) == contact_ids(v["whole"])[pos : pos + 24] == CORE
        assert not v["crossings"]
        assert "".join(v["pieces"].split()[pos : pos + 24]) == "".join(ROW.split()[2:8])
    assert tuple(x for word in ROW.split()[2:8] for x in inverse(word, 2)) == SLOTS
    print("All eleven paths share the six words, with the same contacts.", flush=True)


def books():
    for lang in LANGUAGES:
        for book in sources.corpora.texts(lang):
            yield lang, book.name, bytes(fold(book, lang))


def positions(raw):
    """Require the same block of four, three times in a row. Do not elide overlaps."""
    if len(raw) < 12:
        return np.empty(0, dtype=int)
    u = np.frombuffer(raw, np.uint8)
    ok = u[4:] == u[:-4]
    hits = ok[7:].copy()
    for j in range(7):
        hits &= ok[j : j + len(hits)]
    return np.flatnonzero(hits)


def literal(raw):
    return [j for j in range(len(raw) - 11) if raw[j : j + 4] * 3 == raw[j : j + 12]]


def accepted(raw, arms):
    names = {}
    decode = {}
    for i, ((p, x), letter) in enumerate(zip(CORE, raw, strict=False)):
        a = p if arms else 0
        if names.setdefault((a, x), letter) != letter:
            return i
        if decode.setdefault((a, letter), x) != x:
            return i
    return min(len(CORE), len(raw))


def checks():
    rng = np.random.default_rng(SEED)
    for k in (1, 2, 3, 7, 17):
        for _ in range(20):
            text = rng.integers(k, size=97, dtype=np.uint8).tobytes()
            sample = text[:31] + text[31:35] * 3 + text[35:]
            assert 31 in positions(sample)
            assert literal(sample) == positions(sample).tolist()
    assert positions(b"oooo").size == 0
    assert positions(b"q" * 14).tolist() == [0, 1, 2]
    for arms, base in ((True, 4), (False, 1)):
        for _ in range(100):
            key = [rng.permutation(17) for _ in range(base)]
            sample = bytes(int(key[(p - 1) % base][x - 1]) for p, x in CORE)
            assert 0 in positions(sample) and accepted(sample, arms) == 24
            assert accepted(sample[:14] + bytes([(sample[14] + 1) % 17]) + sample[15:], arms) == 14
            assert all(sample == sample[:k] + sample[k:] for k in (4, 8, 12))
    assert accepted(bytes(SLOTS), False) == 24


def scan(raw, name, group, test):
    hits = list(map(int, positions(raw)))
    if test == "ordered":
        assert literal(raw) == hits
    cases = []
    total = Counter()
    for j in hits:
        section = raw[j : j + 24]
        n = accepted(section, False)
        m = accepted(section, True)
        assert m >= 12
        cases.append(
            {
                "book": name,
                "at": j,
                "sample": test,
                "text": show(section),
                "before": show(raw[max(0, j - 8) : j]),
                "single": n,
                "separate": m,
                "actual": show(section[m : m + 1]),
                "needs": show(section[2:3]) if m == 14 else "",
            }
        )
        for k in (12, 13, 14, 15, 16, 20, 24):
            total["single" + str(k)] += int(n >= k)
            total["separate" + str(k)] += int(m >= k)
    result = {"language": group, "book": name, "sample": test, "letters": len(raw), "twelve": len(hits)}
    result.update(
        {kind + str(k): total[kind + str(k)] for kind in ("single", "separate") for k in (12, 13, 14, 15, 16, 20, 24)}
    )
    return result, cases


def run(folder):
    checks()
    audit(folder)
    rng = np.random.default_rng(SEED)
    results = []
    examples = []
    for group, name, raw in books():
        for test, data in (("ordered", raw), ("shuffled", rng.permutation(np.frombuffer(raw, np.uint8)).tobytes())):
            r, segments = scan(data, name, group, test)
            results.append(r)
            examples.extend(segments)
    sources_seen = []
    for item in examples:
        if item["sample"] == "ordered":
            sources_seen += list(spelling(item["book"], item["at"]))
    assert sum(r["letters"] for r in results if r["sample"] == "ordered" and r["language"] != "italianmed") == 8909036
    write(folder / "pointer_books.tsv", results)
    write(folder / "pointer_matches.tsv", examples)
    write(folder / "pointer_spellings.tsv", sources_seen)
    for group in LANGUAGES:
        rows = [r for r in results if r["sample"] == "ordered" and r["language"] == group]
        print(
            group,
            len(rows),
            {k: sum(r[k] for r in rows) for k in results[0] if isinstance(results[0][k], int)},
            flush=True,
        )
    for v in examples:
        print(v, flush=True)


if __name__ == "__main__":
    run(output(__doc__))
