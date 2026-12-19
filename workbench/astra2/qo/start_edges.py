"""
An alternative minimal assignment. Outside the first word take 3 except for the first and last slots.
"""

import random
from common import WHEEL
from common import write
from common import output
from common import samples
from word_start import ALL
from word_start import ROW
from word_start import EACH
from word_start import ENDS
from word_start import LINE
from start_check import SEED
from word_start import AFTER
from word_start import TABLE
from word_start import WORDS
from itertools import product
from start_check import KNOWN
from start_check import clean
from start_check import score
from start_check import replay
from word_start import MARGINS
from word_start import opening
from collections import Counter
from start_check import compact
from start_check import options
from start_check import weights
from word_start import ALPHABET
from start_check import neighbours
from collections import defaultdict
from start_check import check_counts

WITH_Q = (2,) + (3,) * 16
CZECH = "tbcadefighlmnrosu"
SIX = "tati tati tati toto tato tato"


def examples(folder):
    assert replay(MARGINS, ROW) == replay(LINE, ROW) == replay(WORDS, ROW)
    assert WORDS.apply(SIX, labels=CZECH) == " ".join(ROW.split()[2:8])
    assert WORDS.apply(" ".join(ROW.split()[2:8]), True, CZECH) == SIX
    assert ENDS == (2,) + (3,) * 15 + (4,)
    assert all(ENDS[x - 1] == p for x, p in KNOWN.items())
    assert all(WHEEL.row[j] == "o" and WHEEL.row[j + 16] == "@172;" for j in range(0, 68, 17))
    rng = random.Random(SEED + 1)
    for k in (1, 2):
        for part in product(ALPHABET, repeat=k):
            for prefix in ("", "a "):
                text = prefix + "".join(part)
                assert replay(MARGINS, MARGINS.apply(text)) == text
    for _ in range(100):
        text = " ".join("".join(rng.choices(ALPHABET, k=rng.randint(1, 12))) for _ in range(100))
        assert replay(MARGINS, MARGINS.apply(text)) == text
    for word in ("qokeedy", "qotedy", "qokeey", "otedy", "sheeal"):
        print(word, options(word), flush=True)
    records = []
    for j in range(17):
        records.append(
            {
                "slot": j + 1,
                "sign": WHEEL.row[j],
                "first": TABLE[3][j],
                "next_arm": ENDS[j],
                "after": opening(ENDS)[j],
                "other_arm": AFTER[j],
                "other": opening(AFTER)[j],
                "any_arm": EACH[j],
                "any_word": opening(EACH)[j],
                "illustration": CZECH[j],
            }
        )
    write(folder / "start_ends.tsv", records)


def compare(folder):
    choices = list(neighbours(3, 2))
    fixed = [t for t in choices if t[0] == 2]
    assert ENDS in fixed and WITH_Q[0] == 2
    table = []
    changes = []
    rows = []
    for sample, book in samples():
        counts = Counter(r["word"] for r in clean(book) if r["position"] > 1)
        for tag, raw in (("word", counts), ("type", Counter(counts.keys()))):
            weight = weights(raw)
            got = check_counts(raw, ENDS, weight)
            full = [score(t, weight) for t in choices]
            conditional = [score(t, weight) for t in fixed]
            detail = {
                "sample": sample,
                "unit": tag,
                "n": raw.total(),
                "simple": score(ALL[2], weight),
                "q_only": check_counts(raw, WITH_Q, weight),
                "both": got,
                "base_two": score(AFTER, weight),
                "ties": sum(n >= got for n in full) - 1,
                "alternatives": len(full) - 1,
                "q_ties": sum(n >= got for n in conditional) - 1,
                "q_alternatives": len(fixed) - 1,
            }
            rows.append(detail)
            print(detail, flush=True)
            for k, v in zip(choices, full, strict=True):
                table.append(
                    {
                        "sample": sample,
                        "unit": tag,
                        "key": compact(k),
                        "retains_q": int(k[0] == 2),
                        "total": v,
                        "selected": int(k == ENDS),
                    }
                )
        if sample == "agreement":
            for word, n in counts.most_common():
                a = any(WITH_Q[x - 1] == p for p, x in options(word))
                b = any(ENDS[x - 1] == p for p, x in options(word))
                if a != b:
                    changes.append({"word": word, "count": n, "before": int(a), "after": int(b)})
    write(folder / "start_ends_controls.tsv", table)
    write(folder / "start_ends_score.tsv", rows)
    write(folder / "start_ends_changes.tsv", changes)


def lines(folder):
    totals = []
    trials = []
    for sample, book in samples():
        clean_words = defaultdict(list)
        for r in clean(book):
            clean_words[r["locus"]].append(r["word"])
        whole = {k: v for k, v in clean_words.items() if len(v) == len(book[k])}
        for name, card in (("ends", MARGINS), ("second", LINE), ("all", WORDS)):
            count = 0
            longest = 0
            spans = Counter()
            for locus, line in whole.items():
                ok = []
                for i, w in enumerate(line):
                    choices = card.first if i == 0 else card.other
                    ok.append(any(choices[x - 1] == p for p, x in options(w)))
                if all(ok):
                    ink = " ".join(line)
                    text = replay(card, ink)
                    count += 1
                    longest = max(longest, len(line))
                    trials.append(
                        {"sample": sample, "key": name, "line": locus, "n": len(line), "words": ink, "source": text}
                    )
                begin = 0
                for i, yes in enumerate(ok):
                    begin = begin + 1 if yes else 0
                    if begin:
                        spans[begin] += 1
            v = {
                "sample": sample,
                "key": name,
                "total": len(whole),
                "success": count,
                "longest": longest,
                "longest_part": max(spans, default=0),
            }
            print(v, flush=True)
            totals.append(v)
    write(folder / "start_lines.tsv", totals)
    if trials:
        write(folder / "start_passes.tsv", trials)


def run(folder):
    examples(folder)
    compare(folder)
    lines(folder)


if __name__ == "__main__":
    run(output(__doc__))
