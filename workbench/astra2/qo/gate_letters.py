"""
Read f88r.27 with every minimum card. Search one vocabulary at a time for the predicted letter identities.
"""

import numpy as np
from common import write
from pathlib import Path
from common import output
from gate_four import use
from common import sources
from gate_four import NAMES
from word_forms import SEED
from gate_four import starts
from gate_four import SELECTED
from itertools import pairwise
from word_forms import LETTERS
from collections import Counter
from bodies_next import read_tsv
from aqua_source import reduce_word
from collections import defaultdict
from pointer_clear import LANGUAGES

OPEN = (2, 4, 6, 8, 11, 13, 14, 15, 16, 17)
PATTERN = ("XTND", "MND", "ANTND", "MND", "MND", "MLLB", "NO", "A", "NDUGD")
SITES = (16, 12, 4, 11, 1, 10, 2, 13, 17, 7)
SHARED = "TNDMALBOUG"


def cipher(names, first):
    letters = {k: names[x - 1] for k, x in zip(SHARED, SITES, strict=True)}
    letters["X"] = names[first - 1]
    return tuple("".join(letters[c] for c in w) for w in PATTERN)


def indices(words):
    mn = defaultdict(set)
    x = defaultdict(set)
    six = defaultdict(set)
    seven = defaultdict(set)
    nine = defaultdict(set)
    seen = set()
    for w in words:
        if len(w) == 2 and len(set(w)) == 2:
            seven[w[0]].add(w[1])
        if len(w) == 3 and len(set(w)) == 3:
            mn[w[1:]].add(w[0])
        if len(w) == 4:
            if len(set(w[1:])) == 3 and w[0] != w[-2]:
                x[w[1:]].add(w[0])
            if w[1] == w[2] and len(set(w)) == 3:
                six[w[0]].add(w[1] + w[3])
        if len(w) == 5 and len(set(w)) == 4:
            if w[1] == w[3]:
                seen.add(w)
            if w[1] == w[4]:
                nine[w[:2]].add(w[2:4])
    return seen, mn, x, six, seven, nine


def process(words):
    """X can coincide with T,D,M,B,O,U or fall on another free opening."""
    seen, mn, x, six, seven, nine = indices(words)
    for w in sorted(seen):
        a, n, t, _, d = w
        if n + d not in mn:
            continue
        for m in sorted(mn[n + d] - {a, t}):
            small = m + n + d
            stem = t + n + d
            used = set(w + m)
            heads = x.get(stem, set()) - {a}
            if not heads:
                yield (small, w), False, False, False, False
                continue
            more = any7 = any8 = any9 = False
            for lb in sorted(six.get(m, ())):
                if set(lb) & used or not heads - {lb[0]}:
                    continue
                more = True
                for o in sorted(seven.get(n, ())):
                    if o in used or o in lb:
                        continue
                    any7 = True
                    if a not in words:
                        break
                    any8 = True
                    if any(
                        not set(ug) & (used | set(lb + o)) and heads - {lb[0], ug[-1]} for ug in nine.get(n + d, ())
                    ):
                        any9 = True
                        break
                if any9 or (any7 and a not in words):
                    break
            yield (small, w, *(h + stem for h in sorted(heads))), more, any7, any8, any9


def check(folder):
    cards = [tuple(r["actions"].split()) for r in read_tsv(folder / "gate_cards.tsv")]
    rng = np.random.default_rng(SEED + 76)
    for row in cards:
        witnesses = list(starts(SELECTED, commands=row))
        assert {NAMES.index(t[0]) + 1 for i, t, e in witnesses} == set(OPEN)
        for i, t, e in witnesses:
            assert tuple(t.split()) == cipher(NAMES, (i - 1) % 17 + 1)
        for _ in range(10):
            names = "".join(rng.permutation(list(LETTERS)))
            st, _, _ = witnesses[int(rng.integers(len(witnesses)))]
            text = cipher(names, (st - 1) % 17 + 1)
            assert use(" ".join(text), st, False, names, commands=row)[0] == SELECTED
            ok = next(r for r in process(Counter(text)) if r[0][:2] == (text[1], text[2]))
            assert all(ok[1:]) and text[0] in ok[0][2:]
            broken = list(text)
            broken[0] = text[2][0] + text[0][1:]
            assert not any(r[-1] for r in process(Counter(broken)))
    print("All openings and 80 complete and damaged readings checked.", flush=True)


def profile(book, group, words, near, repeat, all_five, keys):
    total = Counter()
    for forms, a, b, c, d in process(words):
        m, w, *choices = forms
        total["middle"] += 1
        total["first_five"] += len(choices)
        total["six"] += a
        total["seven"] += b
        total["eight"] += c
        total["nine"] += d
        if not choices:
            continue
        total["two"] += (m, m) in near
        total["at_middle"] += (m, w) in near
        total["back"] += (w, m) in near
        if group == "ordered" and book != "pooled":
            for initial in choices:
                sequence = (initial, m, w, m, m)
                keys.append(
                    {
                        "book": book,
                        "input": " ".join(sequence),
                        "counts": " ".join(str(words[t]) for t in (initial, m, w)),
                        "near": " ".join(str(near[u, v]) for u, v in pairwise(sequence)),
                        "repeat": near[m, m],
                        "six_some_start": int(a),
                        "nine_some_start": int(d),
                    }
                )
    return {
        "book": book,
        "sample": group,
        **{k: total[k] for k in ("middle", "first_five", "six", "seven", "eight", "nine")},
        **{k: total[k] if book != "pooled" else "" for k in ("two", "at_middle", "back")},
        "repeated_three": sum(repeat.values()) if book != "pooled" else "",
        "full_five": all_five if book != "pooled" else "",
    }


def tokens(book, group, words, samples):
    near = Counter()
    repeat = Counter()
    full = 0
    for i, w in enumerate(words):
        if len(w) != 3 or len(set(w)) != 3:
            continue
        if i and len(words[i - 1]) in (4, 5):
            near[words[i - 1], w] += 1
        if i + 1 == len(words):
            continue
        if len(words[i + 1]) == 5:
            near[w, words[i + 1]] += 1
        if words[i + 1] != w:
            continue
        near[w, w] += 1
        repeat[w] += 1
        if group == "ordered":
            samples.append({"book": book, "index": i, "word": w, "near": " ".join(words[max(0, i - 3) : i + 5])})
        if i >= 3 and words[i - 2] == w:
            lead, _, long = words[i - 3 : i]
            if (
                len(long) == 5
                and long[1] == long[3]
                and long[3:] == w[1:]
                and len(set(long + w)) == 5
                and len(lead) == 4
                and lead[1:] == long[2:]
                and lead[0] not in long[:2]
            ):
                full += 1
    return near, repeat, full


def run(folder: Path):
    check(folder)
    rng = np.random.default_rng(SEED)
    pooled = defaultdict(Counter)
    data = []
    keys = []
    samples = []
    for lang in LANGUAGES:
        for b in sources.corpora.texts(lang):
            raw = [w for row in sources.corpora.words(lang, tokenizer="model", only=b.name) for w in row]
            v = {w: reduce_word(w) for w in set(raw)}
            sequence = [v[t] for t in raw]
            text = "".join(sequence)
            scrambled = rng.permutation(np.frombuffer(text.encode("ascii"), dtype=np.uint8)).tobytes().decode("ascii")
            assert Counter(text) == Counter(scrambled)
            shuffled = []
            j = 0
            for word in sequence:
                shuffled.append(scrambled[j : j + len(word)])
                j += len(word)
            assert j == len(text)
            for group, line in (("ordered", sequence), ("shuffled", shuffled)):
                vocab = Counter(w for w in line if 1 <= len(w) <= 5)
                pooled[group].update(vocab)
                near, repeat, full = tokens(b.name, group, line, samples)
                data.append(profile(b.name, group, vocab, near, repeat, full, keys))
        print(lang, len(data) // 2, flush=True)
    for g, words in pooled.items():
        data.append(profile("pooled", g, words, Counter(), Counter(), 0, keys))
        here = [s for s in data if s["sample"] == g and s["book"] != "pooled"]
        for k in (
            "middle",
            "first_five",
            "six",
            "seven",
            "eight",
            "nine",
            "two",
            "at_middle",
            "back",
            "repeated_three",
            "full_five",
        ):
            print(g, k, sum(r[k] > 0 for r in here), sum(r[k] for r in here), data[-1][k], flush=True)
    write(folder / "gate_letters.tsv", data)
    write(folder / "gate_repeats.tsv", samples)
    if keys:
        write(folder / "gate_first.tsv", keys)


if __name__ == "__main__":
    run(output(__doc__))
