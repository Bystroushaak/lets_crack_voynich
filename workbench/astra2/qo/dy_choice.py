"""Compare the dy alternatives and the two temporary returns on the same passages."""

from read68 import Card
from read68 import turn
from common import write
from four_homes import X
from four_homes import Y
from read68 import Marks
from read68 import PAPER
from read68 import cycle
from common import output
from four_homes import DY
from quarters import KEYS
from read68 import decode
from read68 import encode
from common import samples
from common import capacity
from half_memory import EVA
from read68 import contacts
from read68 import settings
from four_homes import masks
from half_memory import START
from half_visible import OMIT
from half_memory import TARGET
from itertools import pairwise
from collections import Counter
from functools import lru_cache
from bodies_next import read_tsv
from four_homes import admissible
from itertools import permutations
from collections import defaultdict

BASE = Card(Marks(DY, (5,)), 53, settings({14: 36}))
NO172 = Card(Marks((19, 40), (5, 39)), 53, settings({14: 36}))


def variants():
    for dy in masks():
        for k in ((5,), (5, 39), (5, 22, 39)):
            marks = Marks(dy, k)
            extra = {17: 19} if len(k) == 3 else {}
            yield "dy", len(k), sum(1 << DY.index(x) for x in dy), Card(marks, 53, settings({14: 36, **extra}))
    for h, j in permutations(range(1, 18), 2):
        yield "pair", h, j, Card(PAPER.marks, 53, settings({h: 36, j: 19}))
    for k in ((5,), (5, 39)):
        for i, (f, g, t) in enumerate(KEYS):
            yield "one", len(k), i, Card(Marks((19, 40), k), f, settings({t: g}))


ALL_PROFILES = list(variants())
CARDS = tuple(dict.fromkeys(card for *_, card in ALL_PROFILES))
FULL = (1 << len(CARDS)) - 1
INITIAL = tuple((s, FULL) for s in range(1, 69))
BIT = {c: 1 << i for i, c in enumerate(CARDS)}


@lru_cache(None)
def edges(s):
    allowed = defaultdict(int)
    for i, card in enumerate(CARDS):
        for p, r, w in contacts((s - 2) % 68, card.marks).values():
            j, h = turn(s, 2, p, w, card)
            allowed[w, cycle(j + 2 - h)] |= 1 << i
    return tuple((w, j, allowed[w, j]) for w, j in sorted(allowed, key=lambda row: -len(row[0])))


@lru_cache(350000)
def transitions(s, text):
    if not text:
        return ((s, FULL),)
    out = defaultdict(int)
    busy = 0
    for w, j, mask in edges(s):
        if not text.startswith(w):
            continue
        take = mask & ~busy
        busy |= take
        if take:
            for dest, part in transitions(j, text[len(w) :]):
                if take & part:
                    out[dest] |= take & part
        if busy == FULL:
            break
    return tuple(out.items())


@lru_cache(80000)
def step(live, word):
    out = defaultdict(int)
    for s, valid in live:
        for j, support in transitions(s, word):
            both = support & valid
            if both:
                out[j] |= both
    active = 0
    for group in out.values():
        active |= group
    return tuple(sorted(out.items())), active


def support(words):
    states = INITIAL
    mask = FULL
    for w in words:
        states, mask = step(states, w)
    return mask


def allows(card, mask):
    return int(bool(BIT[card] & mask))


def checks():
    for words in ((X,), (Y, Y), (Y, X, Y), (X, X, Y, Y, X, "ldy"), (Y, "chedy"), ("qolchdy", "qol")):
        mask = support(words)
        for card in CARDS:
            expected = bool(admissible("".join(words), card))
            assert expected == allows(card, mask)
    print("Literal control on", 6 * len(CARDS), "pairs of trial and card", flush=True)


def intervals(book):
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT or not any("q" in w["word"] for w in line):
            continue
        for i in range(len(line)):
            first = INITIAL
            seen = False
            for j in range(i, len(line)):
                word = line[j]["word"]
                seen = seen or ("q" in word)
                first, mask = step(first, word) if first else ((), 0)
                if seen:
                    yield line[i], line[j], j - i + 1, mask


def summarize(directory, book):
    total = Counter()
    missing = Counter()
    records = []
    for a, b, n, mask in intervals(book):
        total[min(n, 3), mask] += 1
        if n == 1 and not allows(PAPER, mask):
            missing[a["word"]] += 1
        if n <= 2:
            text = a["word"] if n == 1 else a["word"] + " " + b["word"]
            records.append(
                {
                    "locus": a["locus"],
                    "start": a["position"],
                    "n": n,
                    "text": text,
                    "base": allows(BASE, mask),
                    "two": allows(NO172, mask),
                    "paper": allows(PAPER, mask),
                }
            )
    assert sum(total.values()) == 37616
    write(directory / "dy_sites.tsv", records)
    write(directory / "dy_missing.tsv", ({"text": w, "n": n} for w, n in missing.most_common()))
    yy = support((Y, Y))
    yxy = support((Y, X, Y))
    five = support((X, X, Y, Y, X))
    cache = {}
    rows = []
    for name, i, j, key in ALL_PROFILES:
        if key not in cache:
            score = Counter()
            for (size, mask), count in total.items():
                ok = allows(key, mask)
                base = allows(BASE, mask)
                for k in (0, size):
                    score["new", k] += count * ok
                    score["win", k] += count * int(ok > base)
                    score["loss", k] += count * int(ok < base)
            cache[key] = dict(
                latin=int(encode(START, TARGET, key)[0] == EVA),
                yy=allows(key, yy),
                yxy=allows(key, yxy),
                five=allows(key, five),
                **{
                    f"{stage}_{stat}": score[stat, k]
                    for k, stage in enumerate(("all", "single", "pair", "long"))
                    for stat in ("new", "win", "loss")
                },
            )
        rows.append(dict(group=name, a=i, b=j, **cache[key]))
    old = next(
        v for v in read_tsv(directory / "bare56.tsv") if (v["short"], v["long"], v["group"]) == ("53", "36", "14")
    )
    for k in ("all_new", "single_new", "pair_new", "long_new"):
        assert int(old[k]) == cache[BASE][k]
    write(directory / "dy_scores.tsv", rows)
    for card in (BASE, NO172, PAPER):
        print(card, cache[card], flush=True)
    paired = [r for r in rows if r["group"] == "pair"]
    print(
        "Among",
        len(paired),
        "paired settings",
        sum(r["all_new"] >= cache[PAPER]["all_new"] for r in paired),
        "tie or better",
        "high",
        max(r["all_new"] for r in paired),
        flush=True,
    )
    print("simultaneously", [(r["a"], r["b"]) for r in paired if r["latin"] and r["yy"] and r["yxy"]], flush=True)


def conflict(directory, book):
    records = []
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT:
            continue
        for a, b in pairwise(line):
            if a["word"] != Y:
                continue
            ch = b["word"].startswith("ch")
            if ch:
                assert not decode((55, 2), b["word"])
            records.append({"locus": a["locus"], "slot": a["position"], "next": b["word"], "conflict": int(ch)})
    assert len(records) == 210 and sum(r["conflict"] for r in records) == 28
    assert {s for _, (_, s) in admissible(Y, PAPER)} == {(55, 2)}
    assert contacts(53, PAPER.marks)["r"] == (68, 1, "qo")
    assert not decode((55, 2), "ch")
    write(directory / "dy_follow.tsv", records)


def run(directory):
    checks()
    book = next(b for n, b in samples() if n == "agreement")
    conflict(directory, book)
    summarize(directory, book)


if __name__ == "__main__":
    run(output(__doc__))
