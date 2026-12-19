"""Distinguish two reversible spellings of qo and exhibit the collision of their union."""

import numpy as np
from loops import GALL
from common import UNIT
from ink171 import CUTS
from ink171 import FIVE
from common import write
from ink171 import TESTS
from common import output
from common import samples
from audit_card import Card
from common import capacity
from audit_card import NAMES
from itertools import product
from collections import Counter
from third_cut import Extension
from collections import defaultdict

X = tuple(GALL)
SEED = 8310718
DEALS = 999
MODES = ("literal", "drop", "loop", "mixed")
FEATURES = ("word", "side", "line_start", "last_unit", "previous", "previous_next", "both_words")
DEMO = (FIVE, TESTS[0][-1], TESTS[2][-1], "shedy qekaiin chedy", "okchdy qokam")


def spelled(tail, mode):
    """Options for an expected qo in front of the given standard suffix."""
    yield "qo"
    if mode in ("loop", "mixed") and tail.startswith(X):
        yield "qe"
    if (
        mode == "drop"
        and not tail.startswith("o")
        or mode == "loop"
        and tail.startswith(X)
        or mode == "mixed"
        and not tail.startswith("o")
        and not (tail.startswith("e") and tail[1:].startswith(X))
    ):
        yield "q"


def consume(tail, mode):
    """How many visible characters correspond to the expected qo?"""
    if tail.startswith("qo"):
        return 2
    if mode in ("loop", "mixed") and tail.startswith("qe") and tail[2:].startswith(X):
        return 2
    if mode in ("drop", "mixed") or mode == "loop" and tail[1:].startswith(X):
        return 1
    return None


def read(card, start, text, mode):
    state = start
    at = 0
    clear = []
    while at < len(text):
        if text[at] == "a":
            first = next((v for v in ("aiin", "al", "am", "ar") if text.startswith(v, at)), None)
        elif text.startswith(("ch", "sh"), at):
            first = text[at : at + 2]
        else:
            first = text[at]
        v = card.inverse.get((state, first))
        if not v:
            return None
        c, w, state = v
        if w == "qo":
            n = consume(text[at:], mode)
            if not n:
                return None
        else:
            if not text.startswith(w, at):
                return None
            n = len(w)
        clear.append(c)
        at += n
    return "".join(clear), state


def writes(card, start, plain, mode, rng=None):
    state = start
    parts = []
    for c in plain:
        _, state, _, w = card.move(state, c)
        parts.append(w)
    menu = [list(spelled("".join(parts[i + 1 : i + 3]), mode)) if w == "qo" else [w] for i, w in enumerate(parts)]
    if rng is not None:
        yield "".join(a[rng.integers(len(a))] for a in menu), state
    else:
        for combination in product(*menu):
            yield "".join(combination), state


def check(card):
    assert {w for _, _, _, w in card.rows.values() if w.startswith("q")} <= {"q", "qo", "qok"}
    assert not any("q" in w[1:] for _, _, _, w in card.rows.values())
    assert card.encode(58, "au") == ("qok", 18)
    assert card.encode(58, "ahd") == ("qoek", 18)
    assert read(card, 58, "qek", "loop") == ("au", 18)
    assert read(card, 58, "qek", "drop") == ("ahd", 18)
    assert read(card, 58, "qek", "mixed") == ("au", 18)
    assert card.encode(58, "ai")[0] == "qoo"
    rng = np.random.default_rng(SEED)
    for mode in MODES:
        tested = Counter()
        for start, a, b in product(range(1, 69), NAMES, NAMES):
            for form, end in writes(card, start, a + b, mode):
                assert read(card, start, form, mode) == (a + b, end)
                tested["pairs"] += 1
        for start in range(1, 69):
            a = card.inverse[start, "q"][0]
            for b, c in product(NAMES, repeat=2):
                for form, end in writes(card, start, a + b + c, mode):
                    assert read(card, start, form, mode) == (a + b + c, end)
                    tested["triples"] += 1
            for n in (33, 255):
                msg = "".join(NAMES[c] for c in rng.integers(17, size=n))
                form, end = next(writes(card, start, msg, mode, rng))
                assert read(card, start, form, mode) == (msg, end)
                tested["long"] += 1
        print(mode, dict(tested), flush=True)
        for text in DEMO:
            hits = []
            for start in range(1, 69):
                v = read(card, start, text.replace(" ", ""), mode)
                if v:
                    plain, end = v
                    assert (text.replace(" ", ""), end) in writes(card, start, plain, mode)
                    hits.append((start, plain, end))
            if hits:
                s, c, j = hits[0]
            else:
                s = c = j = ""
            yield dict(mode=mode, text=text, starts=len(hits), first=s, input=c, end=j, **tested)


def normalize(word, mode):
    assert word.startswith("q")
    n = consume(word, mode)
    if n is None:
        return None
    std = "qo" + word[n:]
    assert word in [u + std[2:] for u in spelled(std[2:], mode)]
    return std


def observations(book, mode):
    for group in capacity.runs(book):
        for i, t in enumerate(group):
            w = t["word"]
            if not w.startswith("q"):
                continue
            fixed = normalize(w, mode)
            if not fixed:
                continue
            if mode == "loop" and not fixed[2:].startswith(X):
                continue
            if i:
                prev = group[i - 1]["word"]
            elif t["position"] == 1:
                prev = "^"
            else:
                prev = ""
            nxt = group[i + 1]["word"] if i + 1 < len(group) else ""
            yield {
                "place": f'{t["locus"]}.{t["position"]}',
                "side": t["page"],
                "word": w,
                "normal": fixed,
                "variant": int(w != fixed),
                "beg": int(t["position"] == 1),
                "prev": prev,
                "following": nxt,
                "left": UNIT.findall(prev)[-1] if prev and prev != "^" else prev,
                "right": UNIT.findall(nxt)[0] if nxt else "",
            }


def feature(m, scale):
    if scale == "word":
        return (m["normal"],)
    k = m["side"], m["normal"]
    if scale == "side":
        return k
    if scale == "line_start":
        return (*k, m["beg"])
    if not m["prev"]:
        return None
    if scale == "last_unit":
        return (*k, m["left"])
    if scale == "previous":
        return (*k, m["prev"])
    if not m["following"]:
        return None
    return (*k, m["prev"], m["right" if scale == "previous_next" else "following"])


def test_rule(data, scale, randomize=False, plant=False):
    cells = defaultdict(list)
    shuffled = defaultdict(list)
    obs = []
    for m in data:
        if (k := feature(m, scale)) is None:
            continue
        i = len(obs)
        cells[k].append(i)
        shuffled[m["side"], m["normal"]].append(i)
        obs.append(m)
    y = np.array([int(m["left"] == "y") if plant else m["variant"] for m in obs])
    rep = [v for v in cells.values() if len(v) > 1]
    err = []
    for g in rep:
        ones = int(y[g].sum())
        if 0 < ones < len(g):
            err.append((min(ones, len(g) - ones), g))
    miss = sum(n for n, _ in err)
    sites = sum(map(len, rep))
    asgood = mean = ""
    if randomize:
        rng = np.random.default_rng(SEED)
        masks = [np.array(g) for g in shuffled.values() if 0 < sum(y[g]) < len(g)]
        deals = np.tile(y, (DEALS, 1))
        for g in masks:
            deals[:, g] = rng.permuted(deals[:, g], axis=1)
        losses = np.zeros(DEALS, dtype=int)
        for g in rep:
            positive = deals[:, g].sum(axis=1)
            losses += np.minimum(positive, len(g) - positive)
        mean = round(losses.mean(), 4)
        asgood = int((losses <= miss).sum())
    r = {
        "feature": scale,
        "plant": int(plant),
        "used": len(obs),
        "variants": int(y.sum()),
        "repeated": len(rep),
        "repeated_slots": sites,
        "conflicts": len(err),
        "errors": miss,
        "shuffles": DEALS if randomize else 0,
        "mean": mean,
        "as_few": asgood,
    }
    witnesses = [
        {
            "feature": scale,
            "errors": n,
            "places": " ".join(obs[i]["place"] for i in v),
            "words": " ".join(obs[i]["word"] for i in v),
            "context": str(feature(obs[v[0]], scale)),
        }
        for n, v in err
    ]
    return r, witnesses


def matching(words, mode):
    total = Counter((t["page"], t["word"]) for t in words)
    book = Counter(t["word"] for t in words)
    for t in words:
        w = t["word"]
        if not w.startswith("q") or w.startswith("qo"):
            continue
        fixed = normalize(w, mode)
        kind = "qeX" if w.startswith("qe") and w[2:].startswith(X) else "qX" if w[1:].startswith(X) else "other"
        yield {
            "place": f'{t["locus"]}.{t["position"]}',
            "word": w,
            "family": kind,
            "normal": fixed or "",
            "side": total[t["page"], fixed],
            "book": book[fixed],
        }


def run(directory):
    base = Card.load(directory)
    table = []
    for name, key in (("primary", base), ("three", Extension(base, CUTS))):
        table.extend(dict(card=name, **m) for m in check(key))
    write(directory / "rewrite_demo.tsv", table)
    groups = []
    rules = []
    concrete = []
    examples = []
    for name, book in samples():
        raw = [t for g in capacity.runs(book) for t in g]
        for mode in ("loop", "drop", "mixed"):
            meta = {"sample": name, "mode": mode}
            data = list(observations(book, mode))
            pairs = list(matching(raw, mode))
            concrete.extend(dict(**meta, **r) for r in pairs)
            for family in ("qX", "qeX", "other", "all"):
                selected = [m for m in pairs if m["family"] == family or family == "all"]
                groups.append(
                    dict(
                        **meta,
                        family=family,
                        sites=len(selected),
                        handled=sum(bool(m["normal"]) for m in selected),
                        on_side=sum(bool(m["side"]) for m in selected),
                        in_book=sum(bool(m["book"]) for m in selected),
                        q=sum(m["word"] == "q" for m in raw),
                        qoo=sum(m["word"].startswith("qoo") for m in raw),
                    )
                )
            if name == "agreement" and mode == "loop":
                seed, _ = test_rule(data, "last_unit", True, True)
                assert seed["errors"] == 0 and seed["as_few"] == 0
                print("planted", seed, flush=True)
                rules.append(dict(**meta, **seed))
            for scale in FEATURES:
                r, cs = test_rule(
                    data, scale, name == "agreement" and scale in ("last_unit", "previous", "previous_next")
                )
                rules.append(dict(**meta, **r))
                examples.extend(dict(**meta, **c) for c in cs)
    write(directory / "rewrite_stats.tsv", groups)
    write(directory / "rewrite_places.tsv", concrete)
    write(directory / "rewrite_rules.tsv", rules)
    write(directory / "rewrite_examples.tsv", examples)


if __name__ == "__main__":
    run(output(__doc__))
