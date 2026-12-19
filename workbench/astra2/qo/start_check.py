"""
Check the I585 word-start variants and compare all prefix-free first-contact assignments.
"""

import random
from common import WHEEL
from common import folio
from common import write
from common import output
from common import samples
from word_start import ALL
from word_start import ROW
from word_start import Card
from word_start import EACH
from word_start import LINE
from word_start import AFTER
from word_start import TABLE
from word_start import WORDS
from itertools import product
from word_start import prefix
from word_start import opening
from collections import Counter
from functools import lru_cache
from word_start import ALPHABET
from itertools import combinations

ROWS = range(1, 5)
SEED = 10840585
SLOTS = range(1, 18)
OMIT = {"f57v", "f66r", "f108v"}
KNOWN = {17: 4, 1: 2, 15: 3}
WHOLE = {7: 4, **KNOWN}


def fits(choices, required):
    return all(choices[x - 1] == p for x, p in required.items())


def inverse(text, p):
    result = []
    i = 0
    while i < len(text):
        row = TABLE[p - 1]
        k = next((x for x, w in enumerate(row) if text.startswith(w, i)), None)
        if k is None:
            return ()
        result.append(k + 1)
        i += len(row[k])
        p = p % 4 + 1
    return tuple(result)


@lru_cache(None)
def options(word):
    return tuple((p, labels[0]) for p in ROWS if (labels := inverse(word, p)))


def replay(card, text):
    letters = card.apply(text, True)
    assert card.apply(letters) == text
    for i, (w, source) in enumerate(zip(text.split(), letters.split(), strict=True)):
        table = card.first if i == 0 else card.other
        starts = [p for p, x in options(w) if table[x - 1] == p]
        assert len(starts) == 1
        assert tuple(ALPHABET.index(c) + 1 for c in source) == inverse(w, starts[0])
    return letters


def verify(folder):
    rng = random.Random(SEED)
    for k in ("remotefox", "zl", "it"):
        words = folio("f108v", k)["f108v.40"]
        assert [x.written for x in words] == ROW.split()
        assert all(not x.uncertain and len(x.variants) == 1 for x in words)
    trace = []
    message = replay(LINE, ROW)
    assert len(message.replace(" ", "")) == 36
    assert replay(WORDS, ROW) == message
    for i, w in enumerate(ROW.split(), 1):
        ((p, x),) = options(w)
        assert WHOLE[x] == p
        for j, (c, a, y, m) in enumerate(LINE.events(w, i == 1, read=True), 1):
            trace.append(
                {"n": i, "word": w, "step": j, "arm": a, "place": y, "sign": WHEEL.row[y - 1], "copy": m, "label": c}
            )
    write(folder / "start_trace.tsv", trace)
    broken = list(ALL[1])
    broken[6] = 4
    try:
        Card(ALL[3], tuple(broken))
    except ValueError:
        pass
    else:
        raise AssertionError("Should reject two ways of writing da")
    for card in (LINE, WORDS):
        for size in (1, 2):
            for row in product(ALPHABET, repeat=size):
                w = "".join(row)
                for source in (w, "a " + w):
                    assert replay(card, card.apply(source)) == source
        for _ in range(100):
            source = " ".join("".join(rng.choices(ALPHABET, k=rng.randrange(1, 13))) for _ in range(100))
            assert replay(card, card.apply(source)) == source
    print("Both complete reversals and all planted messages verified", message, flush=True)


def variables():
    return tuple((p, x, TABLE[p - 1][x - 1]) for x in SLOTS for p in ROWS)


CONTACTS = variables()
FLAGS = tuple(15 << (4 * k) for k in range(17))
ALL_BITS = (1 << 68) - 1


def excluded():
    for _, x, w in CONTACTS:
        yield sum(1 << j for j, (_, y, v) in enumerate(CONTACTS) if x == y or w.startswith(v) or v.startswith(w))


BLOCK = tuple(excluded())


def restrict(conditions):
    mask = ALL_BITS
    for x, p in conditions.items():
        mask &= ~FLAGS[x - 1] | (1 << (4 * (x - 1) + p - 1))
    return mask


def optimal(score, required):
    """Count all assignments and maximize an additive score over a prefix-free first row."""

    @lru_cache(None)
    def visit(todo, available):
        if not todo:
            return 1, 0, 1, ()
        i = min(todo, key=lambda slot: (available & FLAGS[slot]).bit_count())
        left = tuple(v for v in todo if v != i)
        active = available & FLAGS[i]
        total = ties = 0
        best = float("-inf")
        key = ()
        while active:
            low = active & -active
            active ^= low
            j = low.bit_length() - 1
            count, value, number, suffix = visit(left, available & ~BLOCK[j])
            if not count:
                continue
            total += count
            value += score[j]
            if value > best:
                best, ties, key = value, number, (j, *suffix)
            elif value == best:
                ties += number
        return total, best, ties, key

    try:
        n, top, number, key = visit(tuple(range(17)), restrict(required))
        table = tuple(CONTACTS[j][0] for j in sorted(key))
        assert n and len(table) == 17 and fits(table, required) and prefix(opening(table))
        assert sum(score[j] for j in key) == top
        return n, top, number, table
    finally:
        visit.cache_clear()


def compact(table):
    return "".join(map(str, table))


def neighbours(base, n):
    choices = [p for p in ROWS if p != base]
    for slots in combinations(range(17), n):
        for subset in product(choices, repeat=n):
            table = list(ALL[base - 1])
            for i, k in zip(slots, subset, strict=True):
                table[i] = k
            if prefix(opening(table)):
                yield tuple(table)


def cost(folder):
    summary = []
    for base in ROWS:
        keys = list(neighbours(base, 2))
        assert len(keys) == len(set(keys))
        score = tuple(int(base == p) for p, x, w in CONTACTS)
        for tag, required in (("after", KNOWN), ("each", WHOLE), ("free", {})):
            n, gain, ties, table = optimal(score, required)
            summary.append(
                {
                    "base": base,
                    "goal": tag,
                    "count": n,
                    "changes": 17 - gain,
                    "ties": ties,
                    "first": compact(table),
                    "two": len(keys),
                    "two_fit": sum(fits(t, required) for t in keys),
                }
            )
            if tag == "free":
                assert gain == 17 and ties == 1
            if 17 - gain <= 4:
                candidates = [t for t in neighbours(base, 17 - gain) if fits(t, required)]
                assert len(candidates) == ties and table in candidates
    write(folder / "start_cost.tsv", summary)
    print(summary, flush=True)


def clean(book):
    for line in book.values():
        if not line or line[0]["page"] in OMIT:
            continue
        for j, t in enumerate(line):
            if t["clean"] and (not j or t["space"]) and (j + 1 == len(line) or line[j + 1]["space"]):
                yield t


def weights(counts):
    return tuple(sum(n for w, n in counts.items() if (p, x) in options(w)) for p, x, _ in CONTACTS)


def score(table, weight):
    return sum(weight[4 * k + p - 1] for k, p in enumerate(table))


def check_counts(full, table, weight):
    result = sum(n for w, n in full.items() if any(table[x - 1] == p for p, x in options(w)))
    assert result == score(table, weight)
    return result


def compare(folder):
    twos = list(neighbours(2, 2))
    assert AFTER in twos
    alternatives = []
    results = []
    changes = []
    for sample, book in samples():
        seen = list(clean(book))
        for group in ("first", "other", "any"):
            counts = Counter(
                r["word"] for r in seen if group == "any" or (group == "first") == bool(r["position"] == 1)
            )
            for unit, full in (("word", counts), ("type", Counter(counts.keys()))):
                weight = weights(full)
                target = AFTER if group == "other" else ALL[3] if group == "first" else EACH
                got = check_counts(full, target, weight)
                hits = [score(t, weight) for t in twos]
                freely = sum(n for w, n in full.items() if options(w))
                required = KNOWN if group == "other" else {7: 4} if group == "first" else WHOLE
                n, maximum, _, best = optimal(weight, required)
                _, ceiling, _, oracle = optimal(weight, {})
                assert check_counts(full, best, weight) == maximum and check_counts(full, oracle, weight) == ceiling
                assert got <= maximum <= ceiling <= freely
                rows = dict(
                    sample=sample,
                    group=group,
                    unit=unit,
                    n=full.total(),
                    picked=got,
                    choices=n,
                    fitted=maximum,
                    best=compact(best),
                    any_table=ceiling,
                    upper=freely,
                    **{f"fixed{p}": score(ALL[p - 1], weight) for p in ROWS},
                )
                if group == "other":
                    rows.update(ties=sum(h >= got for h in hits) - 1, alternatives=len(twos) - 1)
                    for key, h in zip(twos, hits, strict=True):
                        alternatives.append(
                            {
                                "sample": sample,
                                "unit": unit,
                                "key": compact(key),
                                "score": h,
                                "trial": int(key == target),
                            }
                        )
                else:
                    rows.update(ties="", alternatives="")
                results.append(rows)
                if sample == "agreement" and group == "other" and unit == "word":
                    for word, nword in full.most_common():
                        old = any(p == 2 for p, x in options(word))
                        new = any(target[x - 1] == p for p, x in options(word))
                        if old != new:
                            changes.append({"word": word, "count": nword, "before": int(old), "after": int(new)})
        if sample == "agreement":
            print(results[-6:], flush=True)
    write(folder / "start_scores.tsv", results)
    write(folder / "start_controls.tsv", alternatives)
    write(folder / "start_changes.tsv", changes)


def run(folder):
    verify(folder)
    cost(folder)
    compare(folder)


if __name__ == "__main__":
    run(output(__doc__))
