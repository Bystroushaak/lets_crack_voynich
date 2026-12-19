"""
Can the fixed arm reader find all six and both i words in one vocabulary?
Search injective labels on used slots only. Keep real source neighbours.
"""

import numpy as np
from hold import FREZZI
from hold import KEMPIS
from hold import decode
from common import write
from common import output
from common import latin17
from common import sources
from word_forms import SEED
from aqua_check import FORMS
from look_angles import TWIN
from itertools import pairwise
from look_source import corpus
from word_forms import LETTERS
from collections import Counter
from bodies_next import read_tsv
from itertools import permutations
from collections import defaultdict
from pointer_clear import LANGUAGES

TABLES = ("letter", "marker")
OTHER = ("aiin", "daiin", "raiin", "dy", "ykedy")
PLANT = {
    False: (
        "italian_frezzi_quadriregio",
        FREZZI,
        ("vole", "volle", "vile", "ville", "ale", "alle"),
        (7, 24, 14, 1, 5, 64),
    ),
    True: (
        "latin_kempis_imitatio_christi",
        KEMPIS,
        ("sum", "suum", "tum", "tuum", "cum", "quum"),
        (80, 15, 2, 91, 226, 1),
    ),
}
EXAMPLE = (1, 1, 0, 0, 1)


def labels(key, marker):
    x = "" if marker else key[0]
    k, t, c, l, e = key[len(x) : len(x) + 5]
    return tuple(head + l * n + e for head in (x + k, x + t, c) for n in (1, 2))


def additions(kx, letters, alternative=False):
    a = letters[0]
    n = a if alternative else letters[1]
    return kx + a + n + letters[-1], kx + a + n * 2 + letters[-1]


def six(words, marker):
    """X K L E / X K L L E, X T L E / X T L L E and C L E / C L L E. X optional."""
    double = defaultdict(set)
    single = defaultdict(set)
    n = 3 if marker else 4
    for w in words:
        if len(w) not in (3, n) or len(set(w)) != len(w) or w[:-1] + w[-2:] not in words:
            continue
        if len(w) == 3:
            single[w[-2:]].add(w[0])
        if len(w) == n:
            double[w[:-3], w[-2:]].add(w[-3])
    for (x, le), heads in sorted(double.items()):
        if len(heads) < 2 or le not in single:
            continue
        for k, t in permutations(sorted(heads), 2):
            for c in sorted(single[le] - set(x + k + t)):
                yield x + k + t + c + le


def indices(words, marker, alternative=False):
    """Index all suffixes with one repeated letter and their four possible presence masks."""
    n = 4 + int(not marker)
    bag = defaultdict(set)
    for w in words:
        if len(w) not in (n, n + 1):
            continue
        head = w[: n - 3]
        a, r, b = w[n - 3], w[n - 2], w[-1]
        if (a == r) != alternative:
            continue
        letters = a + b if alternative else a + r + b
        if len(set(head + letters)) != len(head + letters):
            continue
        short, long = additions(head, letters, alternative)
        if w in (short, long):
            bag[head].add(letters)
    result = defaultdict(list)
    for h in sorted(bag):
        all_end = sorted(bag[h])
        yes = {}
        for c in LETTERS:
            yes[c] = 0
        left = right = 0
        for j, s in enumerate(all_end):
            for c in LETTERS:
                if c not in s:
                    yes[c] |= 1 << j
            a, b = additions(h, s, alternative)
            if a in words:
                left |= 1 << j
            if b in words:
                right |= 1 << j
        result[h] = (yes, left, right, all_end)
    return result


def filtered(key, marker, data):
    head = key[: 1 if marker else 2]
    if head not in data:
        return 0, 0, []
    yes, left, right, all_end = data[head]
    for ch in key[len(head) :]:
        left &= yes[ch]
        right &= yes[ch]
    return left, right, all_end


def members(mask, choices):
    while mask:
        value = mask & -mask
        mask -= value
        yield choices[value.bit_length() - 1]


def extensions(key, marker, words):
    """A B N O have slots 2, 13, 11, 10. D F G have slots 3, 7, 9."""
    assert len(key) == 9 - int(marker)
    a, n, o = key[-3:]
    aiin = [b for b in LETTERS if b not in key and b + n + n + o in words]
    daiin = [(b, d) for b in aiin for d in LETTERS if d not in key + b and d + b + n + n + o in words]
    dy = [(b, d, f) for b, d in daiin for f in LETTERS if f not in key + b + d and d + f in words]
    ykedy = [
        (b, d, f, g) for b, d, f in dy for g in LETTERS if g not in key + b + d + f and f + g + key[-5] + d + f in words
    ]
    raiin = a + a + n + n + o in words
    return {
        "aiin": len(aiin),
        "daiin": len(daiin),
        "raiin": len(daiin) * raiin,
        "dy": len(dy),
        "ykedy": len(ykedy),
        "all": len(ykedy) * raiin,
    }


def neighbours(raw):
    norm = {w: "".join(LETTERS[x] for x in latin17.fold(w)) for w in set(raw)}
    full = [norm[w] for w in raw]
    near = Counter((a, b) for a, b in pairwise(full) if len(a) in (3, 4, 5) and len(b) in (3, 4, 5))
    runs = Counter()
    for j in range(len(full) - 4):
        b = full[j]
        if len(b) not in (4, 5) or b != full[j + 1] or b != full[j + 4]:
            continue
        a = b[:-2] + b[-1]
        if b[-3] == b[-2] and full[j + 2] == full[j + 3] == a:
            runs[a, b] += 1
    return near, runs


def controls():
    rng = np.random.default_rng(SEED + 31)
    for marker in (False, True):
        for _ in range(25):
            names = "".join(rng.permutation(list(LETTERS)))
            base = "".join(names[x - 1] for x in (() if marker else (1,)) + (5, 15, 14, 4, 8))
            extra = "".join(names[x - 1] for x in (2, 11, 10))
            head = base[: 1 if marker else 2]
            text = tuple("".join(names[x - 1] for x in decode(w, marker)) for w in FORMS + TWIN + OTHER)
            assert text[:6] == labels(base, marker) and text[6:8] == additions(head, extra)
            for alt in (False, True):
                tail = extra[1:] if alt else extra
                pair = additions(head, tail, alt)
                words = Counter(text[:6] + pair)
                assert base in set(six(words, marker))
                for i in range(6):
                    assert base not in set(six(Counter(t for t in words if t != text[i]), marker))
                for cut in ("", *pair):
                    data = indices(Counter(t for t in words if t != cut), marker, alt)
                    left, right, values = filtered(base, marker, data)
                    assert (tail in set(members(left, values))) == (cut != pair[0])
                    assert (tail in set(members(right, values))) == (cut != pair[1])
            assert extensions(base + extra, marker, Counter(text))["all"]
    near, five = neighbours(["alle", "alle", "ale", "ale", "alle"])
    assert five["ale", "alle"] == 1 and len(near) == 4
    assert not neighbours(["alle", "alle", "ale", "ele", "alle"])[1]
    print("Both readers, source labels, suffix joins, damaged controls and five consecutive words passed.", flush=True)


def profile(book, group, words, origins, marker, near, runs, sites, records, hits, example):
    tables = [indices(words, marker, alt) for alt in (False, True)]
    numbers = Counter()
    best = (0, 0, "")
    best_pairs = 0
    five = 0
    for key in six(words, marker):
        numbers["six"] += 1
        head = key[: 1 if marker else 2]
        for j, table in enumerate(tables):
            left, right, ends = filtered(key, marker, table)
            prefix = "other_" if j else ""
            for name, mask in zip(("short", "long", "eight"), (left, right, left & right), strict=True):
                numbers[prefix + name] += mask.bit_count()
            if group == "ordered":
                for tail in members(left & right, ends):
                    family = labels(key, marker) + additions(head, tail, bool(j))
                    assert all(t in words for t in family)
                    extension = extensions(key + tail, marker, words) if not j else {}
                    numbers.update(extension)
                    if book != "pooled":
                        hits.append(
                            {
                                "book": book,
                                "mode": TABLES[marker],
                                "tenths": 2009 if j else 2023,
                                "key": key + tail,
                                "forms": " ".join(family),
                                "source": " ".join(origins[t].most_common(1)[0][0] for t in family),
                                "counts": " ".join(str(words[t]) for t in family),
                                **{k: extension.get(k, "") for k in ("aiin", "daiin", "raiin", "dy", "ykedy", "all")},
                            }
                        )
        if group != "ordered":
            continue
        forms = labels(key, marker)
        assert len(set(key)) == len(key) and all(t in words for t in forms)
        freq = [words[t] for t in forms]
        best = max(best, (min(freq), sum(freq), key))
        if book == "pooled":
            continue
        pairs = [(i, j) for i in range(6) for j in range(6) if (forms[i], forms[j]) in near]
        best_pairs = max(best_pairs, len(set(pairs) & sites.keys()))
        five += runs[forms[:2]]
        row = {
            "book": book,
            "mode": TABLES[marker],
            "key": key,
            "forms": " ".join(forms),
            "source": " ".join(origins[t].most_common(1)[0][0] for t in forms),
            "counts": " ".join(map(str, freq)),
            "min": min(freq),
            "pairs": len(pairs),
            "same_types": len(set(pairs) & sites.keys()),
            "same_tokens": sum(sites[t] for t in pairs),
            "five": runs[forms[:2]],
            "source_pairs": " ".join(forms[i] + "+" + forms[j] for i, j in pairs),
        }
        example.append(row)
    records.append(
        {
            "book": book,
            "mode": TABLES[marker],
            "sample": group,
            **{
                k: numbers[k]
                for k in (
                    "six",
                    "short",
                    "long",
                    "eight",
                    "other_short",
                    "other_long",
                    "other_eight",
                    "aiin",
                    "daiin",
                    "raiin",
                    "dy",
                    "ykedy",
                    "all",
                )
            },
            "rarest": best[0],
            "best_types": best_pairs,
            "five": five,
        }
    )


def run(folder):
    controls()
    sites = Counter(
        (FORMS.index(r["first"]), FORMS.index(r["second"]))
        for r in read_tsv(folder / "aqua_neighbours.tsv")
        if int(r["test"])
    )
    print("Observed sets", len(sites), sum(sites.values()), flush=True)
    records = []
    hits = []
    pools = defaultdict(Counter)
    examples = []
    raw_checks = []
    rng = np.random.default_rng(SEED)
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row]
            near, runs = neighbours(raw)
            for group, words, origins, _length, _n in corpus(lang, b.name, rng):
                pools[group].update(words)
                for marker in (False, True):
                    book, names, plain, counts = PLANT[marker]
                    if b.name == book and group == "ordered":
                        assert tuple(Counter(raw)[w] for w in plain) == counts
                        for i, c in enumerate(FORMS + TWIN + OTHER):
                            v = "".join(names[x - 1] for x in decode(c, marker))
                            if i < 6:
                                assert origins[v][plain[i]] == counts[i]
                            raw_checks.append(
                                {
                                    "book": book,
                                    "word": c,
                                    "input": v,
                                    "n": words[v],
                                    "original": " ".join(f"{w}={n}" for w, n in origins[v].most_common()),
                                }
                            )
                    profile(b.name, group, words, origins, marker, near, runs, sites, records, hits, examples)
            if (len(records) // 4) % 10 == 0:
                print("books", len(records) // 4, flush=True)
    assert len(records) == 244 and len(raw_checks) == 26
    for group, words in pools.items():
        for marker in (False, True):
            profile("pooled", group, words, {}, marker, {}, Counter(), sites, records, hits, examples)
    for field in ("six", "short", "long", "eight", "other_eight", "aiin", "daiin", "raiin", "dy", "ykedy"):
        for mode in TABLES:
            result = []
            for sample in ("ordered", "shuffled"):
                chosen = [r for r in records if r["mode"] == mode and r["sample"] == sample]
                result.append(
                    (sum(r[field] > 0 for r in chosen[:-1]), sum(r[field] for r in chosen[:-1]), chosen[-1][field])
                )
            print(field, mode, *result)
    assert len(hits) == sum(
        r["eight"] + r["other_eight"] for r in records if r["book"] != "pooled" and r["sample"] == "ordered"
    )
    for r in records:
        if r["sample"] == "shuffled":
            for k in ("aiin", "daiin", "raiin", "dy", "ykedy", "all", "rarest", "best_types", "five"):
                r[k] = ""
        if r["book"] == "pooled":
            r["best_types"] = r["five"] = ""
    write(folder / "hold_books.tsv", records)
    write(folder / "hold_six.tsv", examples)
    write(folder / "hold_raw.tsv", raw_checks)
    if hits:
        write(folder / "hold_eight.tsv", hits)
    print(
        "Best pair overlap",
        max(r["same_types"] for r in examples),
        "five",
        sum(r["five"] for r in examples),
        flush=True,
    )


if __name__ == "__main__":
    run(output(__doc__))
