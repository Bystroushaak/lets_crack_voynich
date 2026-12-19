"""Test deterministic insertion before identical literal words in identical local contexts."""

import random
from common import folio
from common import write
from common import output
from common import samples
from common import capacity
from itertools import product
from statistics import median
from dataclasses import dataclass
from collections import defaultdict


@dataclass(frozen=True)
class Place:
    locus: str
    page: str
    pos: int
    mark: int
    word: str
    left: tuple
    right: tuple
    anchor: tuple
    interior: bool
    separate: bool

    @property
    def where(self):
        return f"{self.locus}.{self.pos}"


def places(book, piece):
    for line in capacity.runs(book):
        raw = tuple(t["word"] for t in line)
        last = -1
        used = -1
        for i in range(1, len(raw)):
            if raw[i - 1].startswith("qo"):
                last = i - 1
            prev = raw[:i]
            post = raw[i + 1 :]
            current = raw[i]
            w = current.removeprefix(piece)
            if not (w.startswith("o") if piece == "q" else w.startswith(("k", "t"))):
                continue
            t = line[i]
            chosen = used < i - 1
            if chosen:
                used = i
            yield Place(
                t["locus"],
                t["page"],
                t["position"],
                int(w != current),
                w,
                prev,
                post,
                raw[last:i] if last >= 0 else (),
                i >= 2 and bool(post),
                chosen,
            )


def groupkey(site, scope, condition):
    prefix = {"book": "", "side": site.page, "line": site.locus}[scope]
    if condition == "previous":
        label = site.left[-1:]
    elif condition == "both":
        if not site.right:
            return None
        label = (site.left[-1], site.right[0])
    elif condition == "previous2":
        if len(site.left) < 2:
            return None
        label = site.left[-2:]
    elif condition == "anchor":
        if not site.anchor:
            return None
        label = site.anchor
    elif condition == "start":
        if site.pos - len(site.left) != 1:
            return None
        label = site.left
    elif condition == "internal":
        if not site.interior:
            return None
        label = site.left[-1:]
    elif condition == "slot":
        label = (site.pos, site.left[-1])
    else:
        raise KeyError(condition)
    return prefix, label, site.word


def group(items, scope, condition):
    data = defaultdict(list)
    for i, site in enumerate(items):
        key = groupkey(site, scope, condition)
        if key is not None:
            data[key].append(i)
    return list(data.values())


def record(groups, labels):
    conflicting = minority = pairs = possible = covered = 0
    for ids in groups:
        a = sum(labels[i] for i in ids)
        b = len(ids) - a
        if a * b:
            conflicting += 1
            minority += min(a, b)
            pairs += a * b
        if len(ids) > 1:
            covered += len(ids)
            possible += len(ids) * (len(ids) - 1) // 2
    return {
        "sites": sum(map(len, groups)),
        "groups": len(groups),
        "repeated": covered,
        "mixed": conflicting,
        "minimum": minority,
        "opposite_pairs": pairs,
        "all_pairs": possible,
    }


def overlap(a, b):
    return next((i for i, (l, r) in enumerate(zip(a, b)) if l != r), min(len(a), len(b)))


def examples(sites):
    for ids in group(sites, "book", "previous"):
        zero = [sites[i] for i in ids if not sites[i].mark]
        one = [sites[i] for i in ids if sites[i].mark]
        for a, b in product(zero, one):
            n = overlap(a.left[::-1], b.left[::-1])
            k = overlap(a.right, b.right)
            anchor = a.anchor == b.anchor and bool(a.anchor)
            yield {
                "short": a.where,
                "long": b.where,
                "same_page": int(a.page == b.page),
                "same_line": int(a.locus == b.locus),
                "interior": int(a.interior and b.interior),
                "same_slot": int(a.pos == b.pos),
                "anchor": int(anchor),
                "anchor_n": len(a.anchor) if anchor else 0,
                "before": n,
                "after": k,
                "previous": " ".join(a.left[-n:]),
                "body": a.word,
                "following": " ".join(a.right[:k]),
            }


def controls(sites, piece):
    rng = random.Random(57340)
    selected = [s for s in sites if s.separate]
    labels = [s.mark for s in selected]
    contexts = {
        scope: [g for g in group(selected, scope, "previous") if len(g) >= 2] for scope in ("book", "side", "line")
    }
    ref = {name: record(g, labels) for name, g in contexts.items()}
    for end in (False, True):
        indexes = defaultdict(list)
        for i, s in enumerate(selected):
            indexes[s.page, s.word, s.left[-1][-1] if end else ""].append(i)
        moving = [ids for ids in indexes.values() if len({labels[i] for i in ids}) > 1]
        nulls = defaultdict(list)
        for _ in range(999):
            alt = labels.copy()
            for ids in moving:
                vals = [labels[i] for i in ids]
                rng.shuffle(vals)
                for j, v in zip(ids, vals):
                    alt[j] = v
            for name, g in contexts.items():
                out = record(g, alt)
                for key in ("minimum", "mixed", "opposite_pairs"):
                    nulls[name, key].append(out[key])
        for (name, key), pool in nulls.items():
            n = ref[name][key]
            yield {
                "piece": piece,
                "strata": "side_word_end" if end else "side_word",
                "selected": len(selected),
                "movable": sum(map(len, moving)),
                "scope": name,
                "metric": key,
                "observed": n,
                "null_median": median(pool),
                "le": sum(x <= n for x in pool),
                "ge": sum(x >= n for x in pool),
                "deals": len(pool),
            }


def extra():
    a, b = (folio("f66r", k) for k in ("zl", "it"))
    book = {}
    for loc, words in a.items():
        key = b.get(loc, [])
        row = []
        for i, w in enumerate(words):
            alt = key[i] if i < len(key) else None
            same = alt is not None and not w.uncertain and not alt.uncertain and w.written == alt.written
            row.append(
                {
                    "locus": loc,
                    "page": "f66r",
                    "position": i + 1,
                    "word": w.written,
                    "clean": same and "?" not in w.written,
                    "space": bool(same and w.before == alt.before == " "),
                }
            )
        book[loc] = row
    return book


def check():
    def toy(s):
        return {
            "a": [
                {"word": w, "locus": "a", "page": "a", "position": i + 1, "clean": True, "space": i > 0}
                for i, w in enumerate(s.split())
            ]
        }

    book = toy("qody dy okar shol qody dy qokar shol")
    sites = list(places(book, "q"))
    result = record(group(sites, "line", "anchor"), [s.mark for s in sites])
    assert result["mixed"] == result["minimum"] == result["opposite_pairs"] == 1
    assert next(examples(sites))["following"] == "shol"
    book["a"][6]["space"] = False
    assert not list(examples(list(places(book, "q"))))
    assert not list(examples(list(places(toy("qody okar qody okar"), "q"))))
    assert list(examples(list(places(toy("qody kar qody qokar"), "qo"))))
    print("planted seam, constant response, qo cut and uncertain gap checked", flush=True)


def run(directory):
    check()
    summary = []
    counter = []
    nulls = []
    for name, book in list(samples()) + [("f66r", extra())]:
        for piece in ("q", "qo"):
            sites = list(places(book, piece))
            labels = [s.mark for s in sites]
            for scope in ("book", "side", "line"):
                for condition in ("previous", "internal", "both", "previous2", "anchor", "slot", "start"):
                    counts = record(group(sites, scope, condition), labels)
                    line = dict(sample=name, piece=piece, scope=scope, condition=condition, **counts)
                    summary.append(line)
                    if scope == "line" and condition == "previous":
                        print(name, piece, counts, flush=True)
            if name in ("agreement", "f66r"):
                pairs = list(examples(sites))
                test = record(group(sites, "line", "previous"), labels)
                assert test["opposite_pairs"] == sum(p["same_line"] for p in pairs)
                counter.extend(dict(sample=name, piece=piece, **p) for p in pairs)
            if name == "agreement":
                nulls.extend(controls(sites, piece))
    write(directory / "same.tsv", summary)
    write(directory / "same_examples.tsv", counter)
    write(directory / "same_controls.tsv", nulls)


if __name__ == "__main__":
    run(output(__doc__))
