"""
Find an explicit certificate of the ordinary units used in the premature-return check.
"""

import re
import random
import itertools
from common import folio
from common import write
from inner54 import cuts
from common import output
from inner54 import inner
from common import samples
from common import capacity
from qor_words import forced
from inner54 import collision
from inner54 import footprint
from inner54 import map_sites
from inner54 import restricted
from anchor_spokes import PIECES
from qor_words import vocabularies

CORE = ("a", "aiin", "ch", "d", "e", "k", "l", "m", "o", "r", "s", "sh", "t", "y")
ADDITIONAL = ("f", "x", "v")
ABC = CORE + ADDITIONAL
MARKS = tuple(sorted(w for w in PIECES if w.startswith("q") or inner(w)))
COMMANDS = tuple(w for w in MARKS if w.startswith("q"))
COVER = re.compile("|".join(sorted(ABC, key=lambda x: (-len(x), x))))
CHAPTER = range(35, 54)
SEED = 175314


def split(text):
    seq = tuple(COVER.findall(text))
    if "".join(seq) == text:
        return seq
    return None


def bridge(before, after, open_ends=True):
    """Allow an unknown continuation immediately outside the supplied run."""
    for term in MARKS:
        for i in range(1, len(term)):
            a, b = term[:i], term[i:]
            left = before.endswith(a) or (open_ends and a.endswith(before))
            right = after.startswith(b) or (open_ends and b.startswith(after))
            if left and right:
                return True
    return False


def safe_words(rows, open_ends):
    for i, w in enumerate(rows):
        if not cuts(w):
            continue
        left, right = "".join(rows[:i]), "".join(rows[i + 1 :])
        if not bridge(left, w + right, open_ends) and not bridge(left + w, right, open_ends):
            yield i, w


def consensus():
    return next(b for name, b in samples() if name == "agreement")


def gather(book):
    page = {r: folio("f108v", r) for r in ("remotefox", "it", "zl")}
    clean = {}
    all_words = {}
    interior = {}
    for run in capacity.runs(book):
        t = tuple(s["word"] for s in run)
        hit = [r["locus"] + "." + str(r["position"]) for r in run]
        chapter = run[0]["page"] == "f108v" and int(run[0]["locus"].split(".")[1]) in CHAPTER
        for i, w in safe_words(t, True):
            all_words.setdefault(w, []).append(hit[i])
            if chapter:
                interior.setdefault(w, []).append(hit[i])
        if not chapter:
            continue
        verified = None
        for data in page.values():
            lines = data[run[0]["locus"]]
            words = tuple(r.written for r in lines)
            stable = {
                (i + 1, w)
                for i, w in safe_words(words, False)
                if not lines[i].uncertain and len(lines[i].variants) == 1
            }
            verified = stable if verified is None else verified & stable
        for i, s in enumerate(run):
            if (s["position"], s["word"]) in verified:
                clean.setdefault(s["word"], []).append(hit[i])
    return clean, interior, all_words


def required(words):
    v = vocabularies(tuple(sorted(words)))
    assert v
    return sorted(forced(v))


def reduce_set(words, goal):
    """A small inclusion-minimal certificate. Global minimality is unnecessary."""
    if len(words) > 120:
        pool = set()
        targets = set(goal)
        pieces = {w: footprint(cuts(w)[0]) for w in words if len(cuts(w)) == 1}
        while targets:
            w = min(pieces, key=lambda w: (-len(targets & pieces[w]), -len(words[w]), len(w), w))
            if not targets & pieces[w]:
                break
            pool.add(w)
            targets -= pieces[w]
        if targets:
            for w in sorted(words, key=lambda w: (len(cuts(w)), len(w), w)):
                pool.add(w)
                if set(goal) <= set(required(pool)):
                    break
        words = pool
    best = tuple(sorted(words))
    rng = random.Random(SEED)
    for iteration in range(24):
        seq = sorted(words)
        if iteration == 0:
            seq.reverse()
        elif iteration > 1:
            rng.shuffle(seq)
        pool = set(seq)
        for word in seq:
            if set(goal) <= set(required(pool - {word})):
                pool.remove(word)
        now = tuple(sorted(pool))
        if (len(now), now) < (len(best), best):
            best = now
    assert set(goal) <= set(required(best))
    return best


def options(raw):
    for q in COMMANDS:
        if raw.startswith(q):
            seq = split(raw[len(q) :])
            if seq is not None:
                yield q, seq


def intervals(book):
    """Both ends are protected by q. Omit a clipped last interval."""
    for run in capacity.runs(book):
        words = [s["word"] for s in run]
        text = "".join(words)
        at = [(s["position"], j) for s in run for j in range(len(s["word"]))]
        starts = [i for i, c in enumerate(text) if c == "q"]
        for a, b in itertools.pairwise(starts):
            raw = text[a:b]
            readings = list(options(raw))
            if not readings:
                continue
            assert not any(w in raw for w in ("f", "v", "x")) or any(set(x) & set(ADDITIONAL) for _, x in readings)
            core = int(all(set(x) <= set(CORE) for _, x in readings))
            t = run[0]
            chapter = t["page"] == "f108v" and int(t["locus"].split(".")[1]) in CHAPTER
            yield {
                "page": t["page"],
                "line": t["locus"],
                "start": at[a][0],
                "offset": at[a][1],
                "stop": at[b][0],
                "end_offset": at[b][1],
                "raw": raw,
                "core": core,
                "chapter": int(chapter),
                "choices": " ".join("|".join((q,) + x) for q, x in readings),
            }


def verification():
    assert COMMANDS == ("q", "qo", "qok", "qokar")
    assert not any("q" in w[1:] for w in MARKS)
    assert not restricted(frozenset(ABC)) and not collision(frozenset(ABC))
    assert bridge("k", "e") and not bridge("d", "q")
    assert bridge("", "e") and not bridge("", "e", False)
    assert split("daiinchedy") == ("d", "aiin", "ch", "e", "d", "y")
    assert split("dain") is None
    blocked = []
    for w in MARKS:
        if not w.isalpha() or w in CORE or w.startswith("q"):
            continue
        x = split(w)
        assert x is not None
        if set(x) <= set(CORE):
            witness = collision(frozenset(CORE + (w,)))
            assert witness and sum(map(len, witness)) <= 8
            cause = "same"
        else:
            assert set(x) & set(ADDITIONAL)
            cause = "extra"
        blocked.append({"mark": w, "slots": " ".join(map(str, inner(w))), "expanded": "|".join(x), "cause": cause})
    assert {r["mark"] for r in blocked if r["cause"] == "extra"} == {
        "f",
        "of",
        "ofch",
        "ofche",
        "ofchey",
        "v",
        "vo",
        "x",
    }
    return blocked


def run(folder):
    write(folder / "zero_units.tsv", verification())
    manuscript = consensus()
    data = gather(manuscript)
    items = []
    for name, pool in zip(("page", "interior", "all"), data, strict=True):
        goal = required(pool)
        print(name, len(pool), len(goal), goal, flush=True)
        selection = reduce_set(pool, goal)
        assert set(required(selection)) == set(goal)
        print(name, selection, flush=True)
        for w in selection:
            rest = set(selection) - {w}
            lost = sorted(set(goal) - set(required(rest)))
            assert lost
            items.append(
                {
                    "sample": name,
                    "word": w,
                    "sites": " ".join(pool[w]),
                    "loss": " ".join(lost),
                    "paths": " ".join("|".join(x) for x in cuts(w)),
                }
            )
    assert required(data[0]) == sorted(CORE)
    write(folder / "zero_certificate.tsv", items)
    rows = list(intervals(manuscript))
    write(folder / "zero_intervals.tsv", rows)
    for family in ("chapter", "core", "all"):
        found = [r for r in rows if family == "all" or (r[family] and r["core"])]
        print(family, len(found), len({r["raw"] for r in found}), flush=True)
    for k in (14, 15, 16, 17):
        print(k, sum(1 for _ in map_sites(ABC[:k])), flush=True)


if __name__ == "__main__":
    run(output(__doc__))
