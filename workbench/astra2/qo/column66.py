"""Try the completed f78r card on f66r with no choice of new key."""

import numpy as np
from common import WHEEL
from common import folio
from common import write
from common import output
from common import sources
from audit_card import Card
from functools import lru_cache

ALL = tuple(range(1, 69))
ALIASES = {"@195;": "@172;", "@169;": "@169;v"}
BLANK = (-1, 0, 0)


def column():
    text = iter(sources.f66r.lines("remotefox"))
    signs = iter(s for s in sources.f66r.column() if s.kind == "sign")
    j = 0
    current = ""
    for entry in sources.f66r.paper_rows():
        if entry.word:
            current = sources.f66r.paper_eva(entry.word)
        sign = next(signs)
        assert current and entry.sign
        if entry.text:
            j += 1
            yield next(text)[0].locus, current, sign.word.written, sign.order
    assert j == 32 and next(text, None) is None and next(signs, None) is None


def starts(sign, alias):
    target = ALIASES.get(sign, sign) if alias else sign
    return tuple(i + 1 for i, c in enumerate(WHEEL.row) if c == target)


@lru_cache(None)
def after(card, positions, labels):
    reached = set()
    for s in positions:
        for label in labels:
            hit = card.decode(s, label)
            if hit is None:
                break
            s = hit[1]
        else:
            reached.add(s)
    return tuple(sorted(reached))


def usable(words):
    for w in words:
        if w.uncertain or len(w.variants) != 1 or "?" in w.written:
            return
        yield w.written


@lru_cache(None)
def length(card, s, words):
    done = 0
    for word in words:
        hit = card.decode(s, word)
        if hit is None:
            break
        assert card.encode(s, hit[0]) == (word, hit[1])
        done += 1
        s = hit[1]
    return done


def score(card, positions, words):
    return max((length(card, s, words) for s in positions), default=-1)


def pack(points):
    return " ".join(map(str, points))


def examine(card, reading):
    data = folio("f66r", reading)
    for locus, word, sign, i in column():
        line = data[locus]
        pieces = tuple(usable(line))
        best = score(card, ALL, pieces)
        match = [s for s in ALL if best and length(card, s, pieces) == best]
        first = pieces[:best]
        begin = match[0] if match else 0
        received = card.decode(begin, "".join(first)) if first else None
        row = {
            "sample": reading,
            "locus": locus,
            "order": i,
            "left": word,
            "sign": sign,
            "words": len(line),
            "usable": len(pieces),
            "free": best,
            "at": pack(match),
            "read": " ".join(first),
            "input": received[0] if received else "",
            "end": received[1] if received else "",
            "next": pieces[best] if len(pieces) > best else "",
        }
        for alias in (False, True):
            rule = starts(sign, alias)
            title = "alias" if alias else "direct"
            row[title + "_initial"] = pack(rule)
            row[title] = score(card, rule, pieces)
            row[title + "_word"] = score(card, after(card, rule, (word,)), pieces)
        for label, take in (
            ("word", (word,)),
            ("sign_only", (sign,)),
            ("both", (word, sign)),
            ("reverse", (sign, word)),
        ):
            dest = after(card, ALL, take)
            row[label + "_initial"] = pack(dest)
            row[label] = score(card, dest, pieces)
        yield row


def measured(card, entry, mark, word):
    where = starts(mark, True)
    if word:
        where = after(card, where, (entry[1],))
    return max(0, score(card, where, entry[2]))


def compare(card, groups, title):
    rng = np.random.default_rng(660078)
    eligible = [e for e in groups if starts(e[0], True) and e[2]]
    for read_first in (0, 1):
        for j in range(1000):
            ids = range(len(eligible)) if j == 0 else rng.permutation(len(eligible))
            values = [measured(card, e, eligible[i][0], read_first) for e, i in zip(eligible, ids, strict=True)]
            yield {
                "panel": title,
                "word": read_first,
                "draw": j,
                "lines": len(eligible),
                "tokens": sum(values),
                "one": sum(v >= 1 for v in values),
                "two": sum(v >= 2 for v in values),
                "four": sum(v >= 4 for v in values),
            }


def run(directory):
    card = Card.load(directory)
    table = [r for name in ("remotefox", "paper", "zl", "it") for r in examine(card, name)]
    assert len(table) == 128
    write(directory / "f66_card.tsv", table)
    s = [r for r in table if r["sample"] == "remotefox"]
    scores = []
    for name in ("remotefox", "paper", "zl", "it"):
        active = [r for r in table if r["sample"] == name]
        for rule in ("free", "direct", "alias", "word", "sign_only", "direct_word", "alias_word", "both", "reverse"):
            legal = [r for r in active if r[rule] >= 0 and r["usable"]]
            scores.append(
                {
                    "sample": name,
                    "rule": rule,
                    "usable": len(legal),
                    "words": sum(r[rule] for r in legal),
                    "one": sum(r[rule] >= 1 for r in legal),
                    "two": sum(r[rule] >= 2 for r in legal),
                    "four": sum(r[rule] >= 4 for r in legal),
                    "full": sum(r[rule] == r["words"] for r in legal),
                }
            )
    write(directory / "f66_scores.tsv", scores)
    for r in s:
        if r["locus"] == "f66r.54":
            assert r["at"] == "12 29 46 63" and r["free"] == 4 and not r["direct"]
            assert r["left"] == "qor" and r["sign"] == "y" and r["word_initial"] == "13 67"
            assert all(WHEEL.row[j - 1] == "s" for j in map(int, r["at"].split()))
            assert card.decode(r["end"], r["next"]) is None
            print("line 54", r, flush=True)
    data = folio("f66r", "remotefox")
    actual = [(sign, word, tuple(usable(data[locus]))) for locus, word, sign, i in column()]
    planted = [("s", "qor", ("qokeeody", "qokeody", "qokeody", "qokar"))] * 3 + [("y", "qor", ("qokar",))] * 3
    assert measured(card, planted[0], "s", False) == 4 and measured(card, planted[0], "y", False) == 0
    results = [*compare(card, planted, "planted"), *compare(card, actual, "real")]
    write(directory / "f66_deals.tsv", results)
    for sample, word in (("planted", 0), ("real", 0), ("real", 1)):
        sub = [r["tokens"] for r in results if r["panel"] == sample and r["word"] == word]
        print(sample, word, sub[0], np.median(sub[1:]), sum(t >= sub[0] for t in sub[1:]))


if __name__ == "__main__":
    run(output(__doc__))
