"""
Change the interpretation of one strictly internal bench on f66r.55.
Check both directions and compare the net turn of f66r.56 with exact relabelings.
"""

import random
from common import folio
from common import write
from one_home import RIM
from one_home import use
from common import output
from one_bench import pen
from gate_copy import Lift
from gate_copy import SEED
from one_home import SIGNS
from zero_words import ABC
from one_home import LABELS
from one_bench import ORDERS
from one_bench import SAMPLE
from one_bench import expand
from zero_words import split
from itertools import product
from collections import Counter
from functools import lru_cache
from gate_joint import physical
from one_bench import ALTERNATE
from bodies_next import read_tsv
from one_bench import transcribe
from gate_joint import write_back
from itertools import combinations

LAST = ("dsheol", "okaiin", "sheodaiin")
FIXED = Lift(tuple(RIM[SIGNS.index(t)] for t in ABC), 11, 11, 0)
ALL = tuple(range(1, 69))


def plant():
    total = 0
    rng = random.Random(SEED + 430)
    for k in (False, True):
        for order in ORDERS:
            for n in range(1, 7):
                for w in product(("ch", "sh", "k", "t", "o"), repeat=n):
                    raw = "".join(w)
                    assert expand(pen(raw, order, k), order, k) == raw
                    total += 1
            shape = order.replace("t", "k" if k else "t")
            marked = "ckh" if k else "cth"
            assert pen("ch" + shape, order, k) == "ch" + marked
            assert pen("o" + shape, order, k) == "o" + shape
            assert pen("ch / " + shape, order, k) == "ch / " + shape
            assert pen("sh " + shape, order, k) == "sh " + shape
            for false in ("o" + marked, "sh" + shape, "ch " + marked):
                try:
                    expand(false, order, k)
                except ValueError:
                    pass
                else:
                    raise AssertionError(false)
            for i in ALL:
                msg = " / ".join(
                    " ".join("".join(rng.choices(LABELS, k=rng.randint(1, 12))) for _ in range(3)) for _ in range(2)
                )
                ink, end = transcribe(msg, i, False, order, k)
                assert transcribe(ink, i, True, order, k) == (msg, end)
    print("Ordinary round trips", total, "plus all starts and mutations", flush=True)


def from_ink(text, order):
    return tuple(tuple(b.split()) for b in expand(text, order).split(" / "))


@lru_cache(None)
def terms(w):
    marks = split(w)
    assert marks is not None
    return tuple(ABC.index(x) for x in marks)


def offset(w, key):
    return len(terms(w)) * key.home - sum(key.row[x] for x in terms(w)) - key.gap


def run_words(states, words, key, marks):
    for w in words:
        if w.startswith("q"):
            stops = {}
            for cut in set(marks):
                if w.startswith(cut):
                    stops[cut] = 1 + (key.after - 1 + offset(w[len(cut) :], key)) % 68
            states = {s: stops[marks[p - 1]] for s, p in states.items() if marks[p - 1] in stops}
        else:
            d = offset(w, key)
            blocked = key.row[terms(w)[0]]
            states = {s: 1 + (v - 1 + d) % 68 for s, v in states.items() if (blocked - v) % 17}
        if not states:
            break
    return states


def full(seq, key, step, marks):
    active = dict(zip(ALL, ALL, strict=True))
    for j, row in enumerate(seq):
        if j:
            active = {s: 1 + (v - 1 + step) % 68 for s, v in active.items()}
        active = run_words(active, row, key, marks)
    if active:
        s = min(active)
        slots = physical(key, step, marks, seq, s)
        assert slots and write_back(key, step, marks, slots, s) == seq
    return active


def verify(folder):
    from one_home import COMMANDS

    examples = []
    for src in ("remotefox", "zl", "it", "paper"):
        page = folio("f66r", src)
        ink = " / ".join(" ".join(w.written for w in page["f66r." + str(i)]) for i in (54, 55, 56))
        assert ink == (ALTERNATE if src == "it" else SAMPLE)
    for reading, text in (("rf", SAMPLE), ("it", ALTERNATE)):
        for mode in ORDERS:
            seq = from_ink(text, mode)
            assert seq[-1] == LAST
            expected = full(seq, FIXED, 50, COMMANDS)
            assert tuple(expected) == ALL
            for s in ALL:
                value, end = transcribe(text, s, True, mode)
                assert transcribe(value, s, False, mode) == (text, end)
                assert transcribe(value, s, False, mode, True) == (text, end)
                assert expected[s] == end
                first, second, third = value.split(" / ")
                _, u = use(first, s, False, LABELS)
                assert u == 34
                second = second.split()
                _, before = use(" ".join(second[:6]), 16, False, LABELS)
                _, after = use(second[6], before, False, LABELS)
                _, finish = use(second[7], after, False, LABELS)
                assert (finish - 19) % 68 + 1 == end and use(third, end, False, LABELS) == (" ".join(LAST), end)
                examples.append(
                    {
                        "reading": reading,
                        "order": mode,
                        "start": s,
                        "source": value,
                        "before": before,
                        "word": second[6],
                        "after": after,
                        "finish": finish,
                        "final": end,
                    }
                )
    write(folder / "bench_three.tsv", examples)
    for r in examples[::68]:
        print(r, flush=True)


def compare(folder):
    records = []
    previous = list(read_tsv(folder / "gate_transfer.tsv"))
    for number, r in enumerate(t for t in read_tsv(folder / "gate_joint.tsv") if int(t["passes"])):
        key = Lift(tuple(map(int, r["rim"].split())), int(r["home"]), int(r["after"]), int(r["gap"]))
        marks = tuple(r["actions"].split())
        step = int(r["step"])
        assert all(r[k] == previous[number][k] for k in ("rim", "step", "home", "after", "gap"))
        result = {"id": number + 1, "row": r["row"], "shift": sum(offset(w, key) for w in LAST) % 68}
        for reading, text in (("rf", SAMPLE), ("it", ALTERNATE)):
            first, mid, _ = from_ink(text, "tch")
            a = full((first, mid[:6]), key, step, marks)
            assert int(bool(a)) == int(previous[number]["fixed_" + reading])
            result[reading + "_prefix"] = len(a)
            checks = {}
            for order in ORDERS:
                seq = from_ink(text, order)
                now = full(seq, key, step, marks)
                assert set(now) <= set(a)
                result[reading + "_" + order] = len(now)
                checks[order] = now
            assert checks["tch"] == checks["cht"]
        records.append(result)
    assert len(records) == 245
    write(folder / "bench_transfer.tsv", records)
    print("Return on .56", sum(r["shift"] == 0 for r in records))
    for tag in ("prefix", "tch", "cht", "t"):
        print(tag, Counter((bool(r["rf_" + tag]), bool(r["it_" + tag])) for r in records), flush=True)


def labels(folder):
    count = Counter(x for w in LAST for x in split(w))
    assert sorted(count.values()) == [1, 1, 2, 2, 2, 2, 3]
    assert [offset(w, FIXED) for w in LAST] == [-140, -45, -155]
    moves = tuple((11 - p) % 68 for p in RIM)
    answers = [0] * 68
    for a in moves:
        unused = set(moves) - {a}
        for twice in combinations(sorted(unused), 4):
            seed = 3 * a + 2 * sum(twice)
            for b, c in combinations(sorted(unused.difference(twice)), 2):
                answers[(seed + b + c) % 68] += 1
    assert sum(answers) == 2042040
    assert all(sum(answers[k::17]) == sum(answers) // 17 for k in range(17))
    write(folder / "bench_returns.tsv", [{"shift": i, "total": v} for i, v in enumerate(answers)])
    print("Same top under relabeling", answers[0], sum(answers), min(answers), max(answers), flush=True)


if __name__ == "__main__":
    target = output(__doc__)
    plant()
    labels(target)
    verify(target)
    compare(target)
