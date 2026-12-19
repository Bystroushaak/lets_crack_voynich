"""
Reversible held ending and the word patterns that it forces.
Use the same 61 model-token streams as gate_plain, before and after
a single seeded permutation of whole tokens within each book.
"""

import random
import numpy as np
from common import folio
from common import write
from one_home import use
from common import output
from one_echo import read
from common import sources
from gate_copy import SEED
from one_echo import CASES
from one_echo import paths
from one_echo import encode
from one_home import LABELS
from gate_plain import canon
from one_spell import sample
from itertools import product
from one_home import COMMANDS
from itertools import pairwise
from collections import Counter
from one_bench_check import ALL
from aqua_source import reduce_word
from collections import defaultdict
from pointer_clear import LANGUAGES

DOUBLE = ("same", "long", "short")
PREFIXES = {
    "f81_q": ("?ts", "ts"),
    "f25_q": ("?tmts", "uts", "mt"),
    "f25_qo": ("?mts", "uts", "mt"),
    "f25_tail": ("uts", "mt"),
}


def patterns(mode):
    a = "uoo" if mode == "short" else "uo"
    b = "uoo" if mode == "long" else "uo"
    return {
        "first": ("?trla", a),
        "right": ("?trla", a, "trgn"),
        "second": ("?ts", "ts", b),
        "next_one": ("?ts", "ts", b, "t*"),
        "next_two": ("?ts", "ts", b, "ts*"),
        "repeat": (b, b),
        "previous": ("mt", b, b),
        "third": ("?tmts", "uts", "mt", b, b),
    }


def sites(words, lengths, pattern):
    n = len(words) - len(pattern) + 1
    if n <= 0:
        return
    ok = np.ones(n, dtype=bool)
    for j, wanted in enumerate(pattern):
        k = lengths[j : j + n]
        ok &= k >= len(wanted) - 1 if wanted.endswith("*") else k == len(wanted)
    key = "".join(pattern).replace("*", "")
    part = key.startswith("?")
    expected = canon(key[int(part) :])
    for i in np.flatnonzero(ok):
        string = "".join(words[i + j][: len(w.rstrip("*"))] for j, w in enumerate(pattern))[int(part) :]
        if canon(string) == expected:
            table = dict(zip(key[int(part) :], string, strict=True))
            yield int(i), table.get("u", "") + table.get("o", "")


def left_edge():
    line = "qotal chedy qol ol daiin ol chedar ol oly"
    for src in ("zl", "it"):
        row = folio("f81r", src)["f81r.22"]
        assert " ".join(c.written for c in row) == line
    for reverse in (False, True):
        for text in (line, line.replace("ol chedar", "olchedar")):
            matches = list(paths(text, reverse))
            assert len(matches) == 26 and {p for _, _, p in matches} == {46}
            assert all(w.split()[2] == "lts" for _, w, _ in matches)
            assert all(encode(w, i, reverse) == (text, p) for i, w, p in matches)
    # First ordinary mark after the opening cannot trigger another q.
    assert use("otal chedy", 11, True, LABELS) == ("trgs mlua", 60)
    assert use("tal chedy", 11, True, LABELS) == ("rgs mlua", 10)
    assert [COMMANDS[i - 1] for i in (60, 10)] == ["qo", "q"]
    assert {LABELS[(i - 1) % 17] for i in (60, 10)} == {"i", "l"}
    assert use("l ol", 11, True, LABELS)[1] == 51
    assert use("ol ol", 11, True, LABELS)[1] == 33
    assert LABELS[(51 - 1) % 17] == "u"


def neighbours(name, seq):
    for i in range(len(seq) - 2):
        a, b, c = seq[i : i + 3]
        if len(a) != 3 or a[1:] != b or len(c) != 2 or len(set(b + c)) != 4:
            continue
        required = b[0]
        after = seq[i + 3] if i + 3 < len(seq) else ""
        table = dict(zip("tsuo", b + c, strict=True))
        if a[0] not in table.values():
            table["l"] = a[0]
        free = sorted(set(LABELS) - set(table))
        table.update(zip(free, sorted(set(LABELS) - set(table.values())), strict=True))
        names = "".join(table[x] for x in LABELS)
        if a == "aut" and b == "ut" and c == "ad":
            names = "esbcofghilmundrta"
            assert after == "alienigenas"
        starts = [p for p, cmd in enumerate(COMMANDS, 1) if cmd == "q" and names[(p - 1) % 17] == a[0]]
        text = f"{a} {b} {c}"
        for p in starts:
            assert use(text, p, False, names) == ("qol ol daiin", 41)
            assert use("qol ol daiin", p, True, names) == (text, 41)
            coded = text.translate(str.maketrans(names, LABELS))
            assert encode(coded, p, True) == ("qol ol daiin", 41)
            assert read("qol ol daiin", p, True) == (coded, 41)
        assert starts and names[11] == required
        if after:
            assert use(after, 41, False, names)[0].startswith("o") == (after[0] == required)
        if name == "latin_oresme_de_monetis":
            assert starts == [34] and names[16] == "a"
            assert use(after, 41, False, names)[0].startswith("d")
        yield {
            "book": name,
            "index": i,
            "text": text,
            "names": names,
            "starts": " ".join(map(str, starts)),
            "after": after,
            "required": required,
            "actual": after[:1],
            "left10": int(10 in starts),
        }


def checks():
    left_edge()
    rng = random.Random(SEED + 863)
    for mode in DOUBLE:
        for pattern in patterns(mode).values():
            text = ["", "a", *pattern, "", "o"]
            text = [w.replace("?", "g").replace("*", "tr") for w in text]
            assert list(sites(text, np.array(list(map(len, text))), pattern)) == [(2, "uo")]
            text[2] += "a"
            assert not list(sites(text, np.array(list(map(len, text))), pattern))
    for pattern in PREFIXES.values():
        text = ["", "a", *pattern, "", "o"]
        text[2] = text[2].replace("?", "t")
        assert [i for i, _ in sites(text, np.array(list(map(len, text))), pattern)] == [2]
        text[2] += "a"
        assert not list(sites(text, np.array(list(map(len, text))), pattern))
    assert read("qochol dol cho", 2)[0] == "atmts uts mt"
    assert read("qochol dol cho", 5)[0] == "dmts uts mt"
    assert read("qol ol", 2)[0] == "ats ts"
    total = 0
    for reverse in (False, True):
        for p in ALL:
            for n in range(1, 6):
                for w in product("ogt", repeat=n):
                    source = "".join(w)
                    ink, end = encode(source, p, reverse)
                    assert read(ink, p, reverse) == (source, end)
                    total += 1
            for _ in range(10):
                src = " / ".join(
                    " ".join("".join(rng.choices(LABELS + "ooooggg", k=rng.randint(1, 15))) for _ in range(4))
                    for _ in range(2)
                )
                ink, end = encode(src, p, reverse)
                assert read(ink, p, reverse) == (src, end)
        for loc, ink in CASES:
            cases = list(paths(ink, reverse))
            assert len(cases) == 37 and all(top == 41 for p, w, top in cases)
            assert all(encode(src, p, reverse) == (ink, end) for p, src, end in cases)
            mode = "short" if reverse else "long"
            pat = patterns(mode)[{"f116r.16": "first", "f81r.22": "second", "f25v.5": "third"}[loc]]
            assert " ".join(pat).replace("?", "a") == read(ink, 2, reverse)[0]
        assert not list(paths("qetain otain ar lkain", reverse))
    print("short inputs", total, "plus planted and random cases", flush=True)


def corpus():
    for lang in LANGUAGES:
        for book in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=book.name) for w in row]
            v = {w: reduce_word(w) for w in set(raw)}
            yield lang, book.name, [v[t] for t in raw]


def run(folder):
    checks()
    groups = list(sample())
    clear = [c.ink for g in groups for c in g]
    print(
        "agreed",
        len(clear),
        *[clear.count(w) for w in ("dain", "daiin")],
        "ordered pairs",
        sum(u.ink == v.ink == "daiin" for g in groups for u, v in pairwise(g)),
        flush=True,
    )
    records = []
    examples = []
    joined = []
    pooled = defaultdict(set)
    rng = np.random.default_rng(SEED + 681)
    for lang, name, original in corpus():
        joined.extend(neighbours(name, original))
        for label in ("ordered", "permuted"):
            seq = original if label == "ordered" else [original[i] for i in rng.permutation(len(original))]
            lengths = np.array(list(map(len, seq)), np.int32)
            hist = Counter(seq)
            pairs = Counter(w for w, x in pairwise(seq) if w == x and len(w) == 3 and w[0] != w[1] == w[2])
            prefixes = {k: sum(1 for _ in sites(seq, lengths, p)) for k, p in PREFIXES.items()}
            cache = {}
            for mode in DOUBLE:
                counts = {}
                present = {}
                for kind, pattern in patterns(mode).items():
                    if pattern not in cache:
                        cache[pattern] = list(sites(seq, lengths, pattern))
                    hits = cache[pattern]
                    present[kind] = {pair for i, pair in hits}
                    pooled[label, mode, kind].update(present[kind])
                    counts[kind] = len(hits)
                    if kind == "repeat" and mode == "long":
                        assert len(hits) == sum(pairs.values())
                    for i, pair in hits[:3]:
                        examples.append(
                            {
                                "book": name,
                                "order": label,
                                "mode": mode,
                                "kind": kind,
                                "index": i,
                                "word": pair,
                                "example": " ".join(seq[i : i + len(pattern)]),
                            }
                        )
                loose = present["first"] & present["second"] & present["repeat"]
                all_three = present["right"] & present["next_two"] & present["third"]
                if mode == "long":
                    choices = [n for t, n in hist.items() if len(t) == 3 and t[0] != t[1] == t[2]]
                else:
                    choices = [n for t, n in hist.items() if len(t) == 2 and t[0] != t[1]]
                records.append(
                    dict(
                        language=lang,
                        book=name,
                        order=label,
                        mode=mode,
                        tokens=len(seq),
                        empty=hist[""],
                        total=sum(choices),
                        maximum=max(choices, default=0),
                        **prefixes,
                        **counts,
                        basic=len(loose),
                        full=len(all_three),
                    )
                )
        if len(records) % 120 == 0:
            print("books", len(records) // 6, flush=True)
    assert len(records) == 61 * 6
    ordered = [r for r in records if r["order"] == "ordered" and r["mode"] == "short"]
    assert len(joined) == sum(r["second"] for r in ordered) == 5
    assert sum(r["actual"] == r["required"] for r in joined) == sum(r["next_one"] for r in ordered) == 0
    write(folder / "dain_joins.tsv", joined)
    write(folder / "dain_books.tsv", records)
    write(folder / "dain_examples.tsv", examples)
    for order, mode in product(("ordered", "permuted"), DOUBLE):
        data = [r for r in records if r["order"] == order and r["mode"] == mode]
        print(
            order,
            mode,
            {s: sum(r[s] for r in data) for s in ("tokens", "empty", *PREFIXES, *patterns(mode), "basic", "full")},
            "pooled",
            len(set.intersection(*(pooled[order, mode, k] for k in ("first", "second", "repeat")))),
            flush=True,
        )


if __name__ == "__main__":
    run(output(__doc__))
