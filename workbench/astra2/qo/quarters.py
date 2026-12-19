"""Check all temporary homes for a short q and a single class of qo arrivals."""

import random
from common import write
from common import output
from common import samples
from common import sources
from common import capacity
from half_memory import EVA
from half_memory import NAMES
from half_memory import START
from half_memory import cycle
from half_visible import OMIT
from itertools import product
from half_memory import TARGET
from collections import Counter
from functools import lru_cache
from half_memory import actions
from half_memory import inverse
from bodies_next import read_tsv
from collections import defaultdict

HOMES = (2, 19, 36, 53)
KEYS = tuple(product(HOMES, HOMES, range(1, 18)))
ALL = (1 << len(KEYS)) - 1
BASE = (2, 2, 1)
FIRST = (2, 36, 14)
CURRENT = (53, 36, 14)
SEED = 1084217
STARTS = tuple((s, 2) for s in range(1, 69))
INITIAL = tuple((s, ALL) for s in range(1, 69))


def apply(s, h, p, w, key):
    short, long, which = key
    if w == "q":
        after = short
    elif w == "qo" and (p - 1) % 17 + 1 == which:
        after = long
    else:
        after = 2
    return cycle(s + p - h), after


def write_message(state, data, key=CURRENT):
    text = ""
    for c in data:
        p, _r, w = actions(*state)[c]
        text += w
        state = apply(*state, p, w, key)
    return text, state


def read_message(state, text, key=CURRENT):
    data = ""
    at = 0
    while at < len(text):
        for w, p, r, c in inverse(*state):
            if text.startswith(w, at):
                data += c
                state = apply(*state, p, w, key)
                at += len(w)
                break
        else:
            return None
    return data, state


def trail(state, data, key=CURRENT):
    for i, c in enumerate(data):
        s, h = state
        p, r, w = actions(*state)[c]
        state = apply(s, h, p, w, key)
        assert not w.startswith("q") or state[0] == 53
        yield {
            "number": i + 1,
            "before": s,
            "home": h,
            "letter": c,
            "spoke": p,
            "ring": r,
            "mark": w,
            "after": state[0],
            "reset": state[1],
        }


def resolve(s, h, seq, key):
    output = []
    state = s, h
    for w in seq:
        v = read_message(state, w, key)
        if v is None:
            return None
        text, state = v
        output.append(text)
    assert write_message((s, h), "".join(output), key) == ("".join(seq), state)
    return output, state


def check():
    rng = random.Random(SEED)
    for s, h in product(range(1, 69), HOMES):
        assert actions(s, h) == actions(cycle(s + 2 - h), 2)
        for a, b in product(NAMES, repeat=2):
            written, stop = write_message((s, h), a + b)
            assert read_message((s, h), written) == (a + b, stop)
        trial = "".join(rng.choices(NAMES, k=600))
        for key in (CURRENT, rng.choice(KEYS)):
            written, stop = write_message((s, h), trial, key)
            assert read_message((s, h), written, key) == (trial, stop)
    print("All 272 physical starts with 17 contacts, 78608 pairs, 544 long checks", flush=True)


def rotate(s, p, new_home):
    # Represent each relative alignment by setting h to 2 and adjusting s.
    return cycle(s + p - new_home)


@lru_cache(None)
def branches(p, w):
    if not w.startswith("q"):
        return ((2, ALL),)
    result = defaultdict(int)
    for i, (f, g, slot) in enumerate(KEYS):
        h = f if w == "q" else g if (p - 1) % 17 + 1 == slot else 2
        result[h] |= 1 << i
    assert sum(result.values()) == ALL
    return tuple(result.items())


@lru_cache(350000)
def transitions(s, text, menu=inverse):
    if not text:
        return ((s, ALL),)
    for w, p, r, c in menu(s, 2):
        if text.startswith(w):
            out = defaultdict(int)
            tail = text[len(w) :]
            for h, valid in branches(p, w):
                for target, sub in transitions(rotate(s, p, h), tail, menu):
                    if valid & sub:
                        out[target] |= valid & sub
            return tuple(out.items())
    return ()


@lru_cache(80000)
def step(live, word, menu=inverse):
    out = defaultdict(int)
    for s, valid in live:
        for j, support in transitions(s, word, menu):
            both = support & valid
            if both:
                out[j] |= both
    active = 0
    for group in out.values():
        active |= group
    return tuple(sorted(out.items())), active


def support(words, menu=inverse):
    states = INITIAL
    for word in words:
        states, mask = step(states, word, menu)
    return mask


def allows(key, mask):
    return int(bool(mask & BITS[key]))


BITS = {key: 1 << i for i, key in enumerate(KEYS)}


def prove():
    for words in (
        ("qolchdy", "qol"),
        ("qkeeey",),
        ("qokeey", "otey"),
        ("qokeey", "qokeey", "otey"),
        ("qokeedy",) * 3 + ("qotey",),
        ("f", "qokees"),
        ("qy", "qokeeey"),
        ("aiin", "chey", "qokeedy", "qokeeey"),
    ):
        mask = support(words)
        for key in KEYS:
            witness = any(resolve(s, h, words, key) for s, h in STARTS)
            assert witness == allows(key, mask), (words, key)
    pair = support(("qolchdy", "qol"))
    one = support(("qkeeey",))
    for f, g, k in KEYS:
        assert allows((f, g, k), pair) == (f in (36, 53))
        assert allows((f, g, k), one) == (f in (2, 53))
    print("2176 direct comparisons, both possible quarter sets checked", flush=True)


def visit(menu=inverse):
    book = next(b for n, b in samples() if n == "agreement")
    for line in capacity.runs(book):
        if line[0]["page"] in OMIT or not any("q" in w["word"] for w in line):
            continue
        terms = [v["word"] for v in line]
        for i in range(len(terms)):
            active = INITIAL
            seen = False
            for j in range(i, len(terms)):
                seen = seen or ("q" in terms[j])
                if active:
                    active, mask = step(active, terms[j], menu)
                else:
                    mask = 0
                if seen:
                    yield line[i], line[j], terms[i : j + 1], mask


def summarize(directory):
    total = Counter()
    diffs = []
    failures = Counter()
    for start, stop, words, mask in visit():
        size = min(3, len(words))
        total[size, mask] += 1
        if not mask and size == 1:
            failures[words[0]] += 1
        if mask not in (0, ALL):
            diffs.append(
                {
                    "locus": start["locus"],
                    "start": start["position"],
                    "end": stop["position"],
                    "text": " ".join(words),
                    "size": len(words),
                    "ordinary": allows(BASE, mask),
                    "half": allows(FIRST, mask),
                    "aligned": allows(CURRENT, mask),
                    "choices": mask.bit_count(),
                    "mask": hex(mask),
                }
            )
    write(directory / "quarters_diffs.tsv", diffs)
    write(directory / "quarters_missing.tsv", ({"text": w, "n": n} for w, n in failures.most_common()))
    print(
        "q probe totals, at least one, all",
        sum(total.values()),
        sum(n for (k, m), n in total.items() if m),
        sum(n for (k, m), n in total.items() if m == ALL),
        flush=True,
    )

    def number(key=None, size=None, ref=None):
        return sum(
            n
            for (k, m), n in total.items()
            if (not size or k == size) and (key is None or allows(key, m)) and (ref is None or not allows(ref, m))
        )

    controls = read_tsv(directory / "half_trigger.tsv")
    rows = []
    for f, g, t in KEYS:
        key = f, g, t
        words = number(key, 1)
        matched = write_message(START, TARGET, key)[0] == EVA
        row = {
            "short": f,
            "long": g,
            "group": t,
            "trained": int(matched),
            "both": int(f == 53),
            "tested": number(),
            "read": number(key),
            "gain": number(key, ref=BASE),
            "lost": number(BASE, ref=key),
            "singles": number(size=1),
            "words": words,
            "pairs": number(size=2),
            "adjacent": number(key, 2),
        }
        if f == 2 and g == 36 and t != 9:
            assert row["read"] == int(controls[t]["read"])
        if key in (BASE, FIRST, CURRENT):
            print(row, flush=True)
        rows.append(row)
    write(directory / "quarters.tsv", rows)
    print("Trained", sum(r["trained"] for r in rows), "also both", sum(r["trained"] * r["both"] for r in rows))
    print("Best", sorted(rows, key=lambda r: -r["read"])[:2], flush=True)


def evidence(directory):
    for name in ("zl", "it", "remotefox"):
        for locus, i, expected in (
            ("f83v.14", 4, "qolchdy qol"),
            ("f102r2.10", 7, "qkeeey"),
            ("f112r.11", 3, "qokeey otey"),
        ):
            seq = [t.written for t in sources.page(locus.split(".")[0], reading=name).words() if t.locus == locus]
            assert " ".join(seq[i : i + len(expected.split())]) == expected
    words = ("qolchdy", "qol")
    proofs = []
    for key in ((h, 36, 14) for h in HOMES):
        for w in (words, ("qkeeey",)):
            for s, h in STARTS:
                if got := resolve(s, h, w, key):
                    msg, stop = got
                    proofs.append(
                        {"short": key[0], "text": " ".join(w), "outer": s, "source": " ".join(msg), "end": stop[0]}
                    )
    write(directory / "quarters_proof.tsv", proofs)
    assert write_message(START, TARGET) == (EVA, (53, 53))
    assert write_message(START, TARGET + "nt")[0] == EVA + "aiinr"
    assert read_message(START, EVA + "otey")[0] == TARGET + "dleo"
    write(directory / "quarters_trace.tsv", trail(START, TARGET))
    assert verify_before()
    for state, trial_words in (((29, 2), words), ((29, 2), ("qkeeey",)), ((7, 2), ("qokeey", "otey"))):
        got = resolve(*state, trial_words, CURRENT)
        assert got
        print(state, trial_words, got, flush=True)


def verify_before():
    starts = {state for state in STARTS if write_message(state, TARGET)[0] == EVA}
    assert starts == {(s, 2) for s in (10, 27, 44, 61)}
    possible = [v for state in STARTS if (v := read_message(state, "sheeal")) and v[1] in starts]
    assert {v[0] for v in possible} == {"heei"}
    return True


def run(directory):
    check()
    prove()
    evidence(directory)
    summarize(directory)


if __name__ == "__main__":
    run(output(__doc__))
