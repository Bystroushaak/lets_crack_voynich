"""
Forget all word order. Can one labelling use words from the same
vocabulary in the three examples? Count four or five ordinary
letters once even if they can be completed in several ways.
"""

import random
from common import write
from common import output
from one_echo import read
from gate_copy import SEED
from one_echo import CASES
from one_echo import encode
from one_home import LABELS
from one_home import COMMANDS
from one_echo_check import corpus
from itertools import permutations
from collections import defaultdict

BASE = "utsmo"
REST = "rlagn"
PARTS = ("tail", "q", "qo", "ol", "uo", "both", "first", "right", "first_both", "right_both")
START = {LABELS[j % 17]: j + 1 for j, c in enumerate(COMMANDS) if c == "q"}


def shuffle(vocab, rng):
    tables = {n: str.maketrans(LABELS, "".join(rng.sample(LABELS, 17))) for n in range(3, 6)}
    return {w if len(w) == 2 else w.translate(tables[len(w)]) for w in vocab}


def replay(key, rest, first, third, double):
    # The existing uts can also supply ?ts at the separate q start.
    names = BASE + REST
    fields = key + rest
    assert len(set(fields)) == len(fields) == len(names)
    revert = dict(zip(fields, names, strict=True))
    for f, c in zip(sorted(set(LABELS) - set(fields)), sorted(set(LABELS) - set(names)), strict=True):
        revert[f] = c
    u, t, s, m, o = key
    r, _, _, g, n = rest
    once = u + o
    twice = once + o
    for reverse in (False, True):
        short, long = (twice, once) if reverse else (once, twice)
        if not double:
            short = long = once
        original = (
            [first, short, t + r + g + n],
            [u + t + s, t + s, long, t + s],
            [third, u + t + s, m + t, long, long],
        )
        for (_, ink), words, extra in zip(CASES, original, (" otar", " ol", ""), strict=True):
            target = ink + extra
            if not double:
                target = target.replace("dain", "daiin") if reverse else target.replace("daiin", "dain")
            src = " ".join(words).translate(str.maketrans(revert))
            start = START[src[0]]
            made, end = encode(src, start, reverse)
            assert made == target and read(made, start, reverse) == (src, end)
    return f"{key} {rest} {first} {third}"


def profiles(vocab, verify=True):
    counts = dict.fromkeys(PARTS, 0)
    endings = defaultdict(list)
    right = defaultdict(list)
    begins = defaultdict(list)
    suffix = {}
    for w in sorted(vocab):
        if len(w) == 2:
            endings[w[1]].append(w[0])
        if len(w) == 4 and len(set(w)) == 4:
            right[w[:2]].append(w[2:])
        if len(w) in (4, 5):
            part = w[1:]
            if part not in suffix and len(w) == 5 and len(set(part)) == 4:
                begins[part[0]].append(part[1:])
            suffix.setdefault(part, w)
    examples = {"equal_example": "", "double_example": ""}
    for word in sorted(vocab):
        if len(word) != 3 or len(set(word)) != 3:
            continue
        u, t, s = word
        for m in endings[t]:
            if m in word:
                continue
            counts["tail"] += 1
            counts["qo"] += int(m + t + s in suffix)
            third = suffix.get(t + m + t + s)
            if third is None:
                continue
            counts["q"] += 1
            if t + s not in vocab:
                continue
            counts["ol"] += 1
            for o in LABELS:
                key = word + m + o
                if len(set(key)) != 5 or u + o not in vocab:
                    continue
                double = u + o + o in vocab
                counts["uo"] += 1
                counts["both"] += int(double)
                first_seen = False
                for rla in begins[t]:
                    if any(c in key for c in rla):
                        continue
                    if not first_seen:
                        first_seen = True
                        counts["first"] += 1
                        counts["first_both"] += int(double)
                    start = t + rla[0]
                    gn = next((x for x in right[start] if not any(c in key + rla for c in x)), None)
                    if gn is not None:
                        counts["right"] += 1
                        counts["right_both"] += int(double)
                        if verify:
                            first = suffix[t + rla]
                            for required in (False, True) if double else (False,):
                                field = "double_example" if required else "equal_example"
                                if not examples[field]:
                                    examples[field] = replay(key, rla + gn, first, third, required)
                        break
    return counts | examples


def checks():
    assert set(START) == set(LABELS)
    planted = {"atmts", "uts", "mt", "ts", "uoo", "uo", "atrla", "trgn"}
    assert profiles(planted)["right_both"] > 0
    assert not profiles(planted - {"uoo"})["both"]
    assert not profiles(planted - {"atmts"})["q"]
    assert not profiles(planted - {"trgn"})["right_both"]
    rng = random.Random(SEED + 540)
    for _ in range(10):
        sub = str.maketrans(LABELS, "".join(rng.sample(LABELS, 17)))
        bag = {w.translate(sub) for w in planted}
        assert profiles(bag)["right_both"] > 0
        abc = "utsmoa"
        data = {"atmts", "uts", "mt", "ts", "uo", "uoo", "amts"}
        data.update("".join(rng.choices(abc, k=rng.randint(2, 5))) for _ in range(180))
        got = profiles(data)
        for group, parts in {
            "q": ("?tmts", "uts", "mt"),
            "qo": ("?mts", "uts", "mt"),
            "both": ("?tmts", "uts", "mt", "ts", "uo", "uoo"),
        }.items():
            key = BASE if group == "both" else BASE[:4]
            n = 0
            for names in permutations(abc, len(key)):
                table = str.maketrans(key, "".join(names))
                if all(t.translate(table) in data for t in parts[1:]) and any(
                    (x + parts[0][1:].translate(table)) in data for x in abc
                ):
                    n += 1
            assert got[group] == n


def run(folder):
    checks()
    rng = random.Random(SEED + 541)
    results = []
    pool = set()
    for lang, name, words in corpus():
        data = {w for w in words if 2 <= len(w) <= 5}
        assert set("".join(data)) <= set(LABELS)
        pool |= data
        results.append({"name": name, "draw": 0, "size": len(data), **profiles(data)})
    assert len(results) == 61
    print("books passing", {k: sum(r[k] > 0 for r in results) for k in PARTS}, flush=True)
    for j in range(200):
        data = shuffle(pool, rng) if j else pool
        assert len(data) == len(pool)
        row = {"name": "pooled", "draw": j, "size": len(data), **profiles(data, not j)}
        if not j:
            print(row, flush=True)
        results.append(row)
    real = results[61]
    print("at least pooled", {k: sum(r[k] >= real[k] for r in results[62:]) for k in PARTS}, flush=True)
    write(folder / "dain_vocab.tsv", results)


if __name__ == "__main__":
    run(output(__doc__))
