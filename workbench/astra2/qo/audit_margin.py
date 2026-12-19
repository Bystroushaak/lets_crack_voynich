"""Check both ends of each fit and the cost of connecting the two book passages."""

from common import folio
from common import write
from audit78 import LINES
from common import output
from audit78 import allowed
from audit78 import missing
from audit78 import original
from audit78 import positions
from audit78 import positives
from audit78 import solutions
from collections import Counter
from return_reader import NAMES
from anchor_spokes import PIECES
from anchor_spokes import splits
from itertools import permutations

ENDS = {7: ("s", "kam"), 15: ("or", "okeed", "olkain")}


def gap_words():
    """Only IT reads the k with confidence. The q count does not depend on it."""
    all_gaps = []
    for reading in ("zl", "it", "remotefox"):
        data = folio("f78r", reading)
        gap = []
        for n in range(7, 16):
            line = data[f"f78r.{n}"]
            line = line[7:] if n == 7 else line[:1] if n == 15 else line
            gap.extend(w.written for w in line)
        all_gaps.append(tuple(gap))
    assert all_gaps[0] == all_gaps[2]
    assert all_gaps[0][:2] == ("s", "?am")
    assert all_gaps[1][:2] == ("s", "kam")
    assert all_gaps[0][2:] == all_gaps[1][2:]
    return all_gaps[1]


def lower(word, mask):
    """Minimum contacts for a word. Delete exceptional spellings at no cost."""
    limit = 10**6
    cost = [0] + [limit] * len(word)
    for i in range(len(word)):
        for u in PIECES:
            if (
                word.startswith(u, i)
                and (not u.startswith("q") or u in ("q", "qo"))
                and (not u.startswith("k") or (1, 17) in PIECES[u])
            ):
                cost[i + len(u)] = min(cost[i + len(u)], cost[i] + 1)
        if mask:
            for u in ("ckh", "ain", "an", "iin", "?"):
                if word.startswith(u, i):
                    cost[i + len(u)] = min(cost[i + len(u)], cost[i])
    return cost[-1]


def path(seq, h, key, s):
    for c in seq:
        s = (s + key[c] - h) % 17
        yield s


def gaps(row, home, key, required, least):
    seq = original(row["book"])
    start, end = positions(row, 7)
    next_start, _next_end = positions(row, 15)
    x, y = int(row["x"]), int(row["y"])
    gap = end, next_start
    free = sorted(set(NAMES) - set(key))
    counted = Counter()
    for digits in permutations(missing(key)):
        perm = {**key, **dict(zip(free, digits, strict=True))}
        assert len(perm) == len(set(perm.values())) == 17
        counted["total"] += 1
        visit = list(path(seq[start + 1 : y], home, perm, 1))
        assert visit[x - start - 2] == 1
        between = visit[end - start - 1 : next_start - start - 1]
        assert len(between) == next_start - end
        assert (visit[-1] == 1) == (visit[next_start - start - 1] == 1)
        if visit[-1] != 1:
            continue
        assert sum(perm[c] - home for c in seq[x:y]) % 17 == 0
        counted["arrive"] += 1
        q = between.count(1)
        counted["max_q"] = max(counted["max_q"], q)
        if q < required:
            continue
        counted["enough_q"] += 1
        # A visible q is followed by o and a gallows. A q contact takes at most qo.
        # Distinct q visits need at least one intervening input before the next q.
        indices = [i for i, v in enumerate(between) if v == 1]
        selected = []
        for i in indices:
            if not selected or i >= selected[-1] + 2:
                selected.append(i)
        counted["max_separate"] = max(counted["max_separate"], len(selected))
        if len(selected) < required:
            continue
        counted["separate"] += 1
        if next_start - end >= least:
            counted["minimum"] += 1
    return dict(
        letters=gap[1] - gap[0],
        required=required,
        least=least,
        **{
            field: counted[field]
            for field in ("total", "arrive", "max_q", "enough_q", "max_separate", "separate", "minimum")
        },
    )


def prefixes(text, words, h, start, digits):
    """An upper bound, granting each hit a fresh choice of physical quadrant and move."""
    printed = "".join(words)
    work = [(start, 0, (), digits)]
    while work:
        state, index, moves, key = work.pop()
        if index == len(printed) or len(moves) == len(text):
            yield moves
            continue
        c = text[len(moves)]
        width = 0
        for word in words:
            width += len(word)
            if index < width:
                break
        extended = False
        for u in PIECES:
            if not printed.startswith(u, index) or index + len(u) > width:
                continue
            for n in ([key[c]] if c in key else missing(key)):
                delta = (n - h) % 17
                target = (state + delta) % 17
                if (state, target, delta) not in allowed(u, h - 1):
                    continue
                work.append((target, index + len(u), moves + ((c, n, u, target + 1),), {**key, c: n}))
                extended = True
        if not extended:
            yield moves


def margin(row, h, key, n):
    seq = original(row["book"])
    start, end = positions(row, n)
    state = list(path(seq[start + 1 : end], h, key, 1))[-1]
    incoming = seq[end : end + 15]
    for route in sorted(prefixes(incoming, ENDS[n], h, state, key)):
        a = "".join(c for c, i, u, j in route)
        b = "".join(u for c, i, u, j in route)
        expect = "".join(ENDS[n])
        assert incoming.startswith(a) and expect.startswith(b)
        yield {
            "line": n,
            "outer_class": state + 1,
            "source": incoming,
            "matched": a,
            "printed": b,
            "steps": " ".join(f"{c}{i}/{u}/{j}" for c, i, u, j in route),
            "next_input": incoming[len(a) : len(a) + 1],
            "next_output": expect[len(b) : len(b) + 1],
        }


def plant():
    assert lower("qokedy", True) == 3
    assert lower("ckh", True) == 0
    assert lower("qokain", True) == 2
    assert lower("otedy", False) == 2
    assert lower("qokar", False) == 3
    for pre, post in (("dal", "or"), ("or", "okeed")):
        assert set(splits(pre + post)) == {a + b for a in splits(pre) for b in splits(post)}
        assert any(splits(pre + post))
    # From 53 at home 6 use u → k, u → e and s → dy. This must pass.
    good = list(prefixes("uus", ["kedy"], 6, 1, {"u": 5, "s": 11}))
    assert any("".join(t[2] for t in seq) == "kedy" for seq in good)
    assert list(prefixes("u", ["k"], 6, 1, {"u": 6})) == [()]
    print("planted UUS, damaged spoke and exceptional cut tests passed", flush=True)


def run(directory):
    plant()
    words = gap_words()
    assert len(words) == 62 and len("".join(words)) == 301
    assert all(w.startswith(("qok", "qot")) for w in words if "q" in w)
    assert all("q" not in u[1:] for u in PIECES)
    required = "".join(words).count("q")
    data = []
    for i, w in enumerate(words):
        raw = lower(w, False)
        relaxed = lower(w, True) if i != 1 else 0
        assert relaxed < 10**6, w
        data.append({"word": i + 1, "text": w, "minimum": raw if raw < 10**6 else "-", "relaxed": relaxed})
    least = sum(v["relaxed"] for v in data)
    clean = sum(v["minimum"] for v in data if v["word"] != 2 and v["minimum"] != "-")
    print("minimum", least, "clean whole spellable words only", clean, flush=True)
    links = []
    margins = []
    for case, row in enumerate(positives(directory), 1):
        for j, (home, digits, states) in enumerate(solutions(row, False), 1):
            core = {"case": case, "variant": j, "home": home}
            link = dict(**core, **gaps(row, home, digits, required, least))
            links.append(link)
            print(link, flush=True)
            for n, *_ in LINES:
                paths = list(margin(row, home, digits, n))
                assert paths
                print(n, [(p["matched"], p["printed"]) for p in paths], flush=True)
                margins.extend(dict(**core, **p) for p in paths)
    write(directory / "audit_gap_words.tsv", data)
    write(directory / "audit_links.tsv", links)
    write(directory / "audit_margin.tsv", margins)


if __name__ == "__main__":
    run(output(__doc__))
