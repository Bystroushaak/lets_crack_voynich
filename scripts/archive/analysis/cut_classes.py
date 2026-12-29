"""
Word classes and the order of classes after the cut: do the short pieces behave like function words? (RemoteFox, 5 Oct 2026)

Questions (docs/gramatika/SYNTEZA.md said "five classes by shape, no order of classes" on the words as written):
a. Classes. When classes are found from the company a word keeps, do the same words fall together before and
   after the cut, and do they follow the classes by shape (K C X D P)? Are the short pieces that the cut makes
   into words (ol, ar, l, r...) a class like the function words of a language: frequent, short, standing
   between other words, saying what kind of word comes next?
b. Order. Does the class of a word say something about the class of the next word beyond the seam (the last
   glyph of a word steers the first glyph of the next)? Is the tie that appears after the cut (docs/FACTS.md A19:
   gain of the next word 0.005 -> 0.033 in B) the seam in another guise, something made by the cut, or
   something a language has?

Method. Every text is read by lines; blocks of BLOCK lines go in turn to a training and a test half.
classes   class_search.exchange finds K classes of the word types written at least FREQUENT times in the
          training half (the split under which neighbouring classes know most about each other); a rarer word
          gets the class of its first and last sign, as in scripts/class_search.py.
order     Information between the classes of two neighbours in the test half, in thousandths of a bit, with
          the classes held fixed; beside it the same number on NULLS shuffles of the test half:
          line        words shuffled inside the line (no order at all; the floor of the measure),
          seam        words permuted in the page among places with the same first and last glyph (keeps the
                      seam, the page and the vocabulary; what is above it is order beyond the seam),
          units line  written words shuffled inside the line, each with its cut kept,
          units seam  written words permuted like "seam", each with its cut kept (keeps the seam and what
                      the cut makes of the inside of written words; what is above it is the order of the
                      written words).
          "across" counts only the pairs of neighbours that stand across a written space, "inside" only
          the pairs inside one written word (a piece and the rest it was cut off); both against "seam".
          "inside" is printed but not read: the pairs are few and all begin with one of a few pieces, and the
          number swings from -500 to +150 on the language controls.
          The two nulls on units are not nested with the two on words (a short word keeps its place under
          "seam" and loses it under "units seam"), so they are not subtracted from each other.
          The rare words make hundreds of small classes and lift the floor of the number (the line-shuffled
          text has 0.4 to 0.6 bits); "searched" is the same information among the K found classes only
          (pairs of two frequent words), where the floor is near zero. Only differences from a null are read.
pieces    The short words: in the manuscript the words of shape class P (bare ending or one glyph) and of
          class D that are at least PIECE_SHARE of the words; in a language the words of at most SHORT letters
          with the same share. For them: share of the words, how often two of them stand side by side against
          the shuffled line, what the word says about the class of the next word and of the word before it
          (bits a pair, above the nulls), and the same for as many of the commonest other words. And whether
          the search puts them into classes of their own: the share of the short words that fall into classes
          where short words are the majority, beside the same search on the line-shuffled text.
shape     Manuscript only: how much the found classes follow the classes by shape (normalized mutual
          information over the words of the training half), beside the search on the shuffled texts; how far
          two searches agree (adjusted Rand index over word types) for two seeds on one form and across forms.
spacing   Where a piece is written apart and where the cut cuts it off: is the next word of the same kind?
          Information between "apart or cut off" and the class of the next word given the piece, and given
          the piece and the first glyph of the next word; null: the marks permuted among the places of the
          same piece (and first glyph).

Controls with a known answer: the texts of cut_texts.LANGUAGES as written (function words exist), glued by the
habit of the manuscript, glued and cut again by an analogous rule and with the errors of the careful cut
(how much of the answer survives the same damage), and not glued but cut (WL: every piece there is a part of
a word, so it shows what a cut alone makes). For spacing also GH (glued by a habit that looks at the first
letter of the next word). The shuffled texts show what the procedure finds where there is nothing.

Texts: language B and A of the manuscript in the forms of cut_texts.FORMS, free variants merged.
Results are stored in cut_cache/; a stopped run goes on where it was.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/cut_classes.py > cut_classes_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import statistics
import class_search
from lines import GLYPHS
from cut_texts import Page
from cut_texts import Word
from cut_texts import FORMS
from cut_texts import SHORT
from cut_texts import CLASSES
from cut_texts import language
from cut_texts import words_of
from collections import Counter
from cut_texts import CUT_FORMS
from cut_texts import LANGUAGES
from cut_texts import seam_kept
from cut_texts import CONDITIONS
from cut_texts import manuscript
from class_search import exchange
from class_search import fallback
from cut_texts import PIECE_SHARE
from cut_texts import shape_class
from cut_texts import stored_value
from cut_texts import line_shuffled
from cut_texts import short_frequent
from cut_texts import units_seam_kept

FREQUENT = 12
BLOCK = 20
NULLS = 20
SEARCHES = 2
PERMUTATIONS = 200
KINDS = ("line", "seam", "units line", "units seam")
SPACED = ("GC", "GO", "GH", "WL")
SHOWN_PIECES = ("ol", "l", "r", "or", "ar", "al", "ain", "y", "s")

Lines = list[list[str]]


def main() -> None:
    texts = {f"ms {name} {form}": (lambda name=name, form=form: manuscript(form, language=name)) for name in "BA" for form in FORMS}
    texts |= {f"{name} {condition}": (lambda name=name, condition=condition: language(name, condition)) for name in LANGUAGES for condition in CONDITIONS}
    found = {}
    for key, read in texts.items():
        found[key] = stored_value("classes " + key, lambda: measured(key, read()))
        print(f"done {key}", file=sys.stderr, flush=True)

    show_order(found)
    show_pieces(found)
    show_shape(found)
    show_classes("ms B written")
    show_classes("ms B careful")
    spaced = {f"ms {name} {form}": (lambda name=name, form=form: manuscript(form, language=name)) for name in "BA" for form in CUT_FORMS}
    spaced |= {f"{name} {condition}": (lambda name=name, condition=condition: language(name, condition)) for name in LANGUAGES for condition in SPACED}
    show_spacing({key: stored_value("spacing " + key, lambda: spacing(key, read())) for key, read in spaced.items()})


def measured(key: str, pages: list[Page]) -> dict:
    words = words_of(pages)
    train, test = halves([line for page in words for line in page])
    partition = classes_of(key, train, 1)
    tokens = Counter(w for line in train for w in line)
    flat = [w for page in words for line in page for w in line]
    named = ["".join(w) for w in flat]
    sets = piece_sets(key, flat)
    cut = any(len(unit) > 1 for page in pages for line in page for unit in line)

    inside = flags_of(pages)
    real = counted(test, inside, partition, sets)
    nulls = {kind: [] for kind in KINDS if cut or not kind.startswith("units")}
    for seed in range(NULLS):
        rng = random.Random(f"{key} {seed}")
        nulls["line"].append(counted(halves([line for page in line_shuffled(words, rng) for line in page])[1], None, partition, sets))
        nulls["seam"].append(counted(halves([line for page in seam_kept(words, rng) for line in page])[1], inside, partition, sets))
        if cut:
            nulls["units line"].append(counted(halves([line for page in words_of(line_shuffled(pages, rng)) for line in page])[1], None, partition, sets))
            nulls["units seam"].append(counted(halves([line for page in words_of(units_seam_kept(pages, rng)) for line in page])[1], None, partition, sets))

    out = {"words": len(flat), "different": len(set(flat)), "searched": len(partition), "cut": sum(len(unit) > 1 for page in pages for line in page for unit in line) / sum(len(line) for page in pages for line in page)}
    out["real"] = real
    out["nulls"] = {kind: {name: [statistics.fmean(run[name] for run in runs), statistics.pstdev(run[name] for run in runs)] for name in real} for kind, runs in nulls.items()}
    out["sets"] = {label: {"types": len(mine), "share": sum(w in mine for w in named) / len(named)} for label, mine in sets.items()}
    out["own classes"] = {label: own_classes(partition, tokens, mine) for label, mine in sets.items()}
    mixed = [classes_of(f"{key} line {seed}", halves([line for page in line_shuffled(words, random.Random(f"{key} search {seed}")) for line in page])[0], 1) for seed in range(SEARCHES if key.startswith("ms") else 1)]
    out["own classes, line shuffled"] = {label: statistics.fmean(own_classes(other, tokens, mine)["inside"] for other in mixed) for label, mine in sets.items()}
    if key.startswith("ms"):
        kept = [classes_of(f"{key} seam {seed}", halves([line for page in seam_kept(words, random.Random(f"{key} search seam {seed}")) for line in page])[0], 1) for seed in range(SEARCHES)]
        out["shape"] = {"real": shape_agreement(partition, tokens), "line shuffled": [shape_agreement(other, tokens) for other in mixed], "seam kept": [shape_agreement(other, tokens) for other in kept]}
        classes_of(key, train, 2)
    return out


def halves(lines: list[list[Word]]) -> tuple[Lines, Lines]:
    named = [["".join(w) for w in line] for line in lines]
    blocks = [named[at : at + BLOCK] for at in range(0, len(named), BLOCK)]
    return [line for k, block in enumerate(blocks) if k % 2 == 0 for line in block], [line for k, block in enumerate(blocks) if k % 2 == 1 for line in block]


def flags_of(pages: list[Page]) -> list[list[bool]]:
    """
    For the lines of the test half: is the pair of neighbours inside one written word?
    """
    lines = [[k > 0 for unit in line for k in range(len(unit))][1:] for page in pages for line in page]
    blocks = [lines[at : at + BLOCK] for at in range(0, len(lines), BLOCK)]
    return [line for k, block in enumerate(blocks) if k % 2 == 1 for line in block]


def classes_of(key: str, train: Lines, seed: int) -> dict[str, str]:
    def search() -> dict:
        class_search.MIN_COUNT = FREQUENT
        return exchange(train, random.Random(f"{key} {seed}"))[0]

    return stored_value(f"partition {key} {seed}", search)


def piece_sets(key: str, words: list[Word]) -> dict[str, set[str]]:
    """
    The short words of the text, and as many of the commonest other words to stand beside them.
    """
    seen = Counter(words)
    if key.startswith("ms"):
        often = [w for w, n in seen.items() if n >= PIECE_SHARE * len(words)]
        sets = {"P": {w for w in often if shape_class(w) == "P"}, "D": {w for w in often if shape_class(w) == "D"}}
    else:
        sets = {"short": short_frequent(words, SHORT)}

    short = set().union(*sets.values())
    first = next(iter(sets.values()))
    sets["other"] = {w for w, _ in [item for item in seen.most_common() if item[0] not in short][: len(first)]}
    return {label: {"".join(w) for w in mine} for label, mine in sets.items()}


def counted(lines: Lines, inside: list[list[bool]] | None, partition: dict[str, str], sets: dict[str, set[str]]) -> dict[str, float]:
    """
    Everything that is read off the pairs of neighbours of one text, the classes held fixed.
    """
    pairs = Counter()
    across = Counter()
    within = Counter()
    searched = Counter()
    ahead = {label: Counter() for label in sets}
    behind = {label: Counter() for label in sets}
    beside = {label: [0, 0] for label in sets}
    for n, line in enumerate(lines):
        named = [partition.get(w) or fallback(w) for w in line]
        for k in range(len(line) - 1):
            pairs[named[k], named[k + 1]] += 1
            if line[k] in partition and line[k + 1] in partition:
                searched[named[k], named[k + 1]] += 1
            if inside is not None:
                (within if inside[n][k] else across)[named[k], named[k + 1]] += 1
            for label, mine in sets.items():
                if line[k] in mine:
                    ahead[label][line[k], named[k + 1]] += 1
                    beside[label][0] += 1
                    beside[label][1] += line[k + 1] in mine
                if line[k + 1] in mine:
                    behind[label][line[k + 1], named[k]] += 1

    out = {"order": information(pairs), "across": information(across) if inside is not None else 0.0, "pairs": sum(pairs.values()), "pairs across": sum(across.values()), "inside": information(within) if inside is not None else 0.0, "pairs inside": sum(within.values()), "searched": information(searched), "pairs searched": sum(searched.values())}
    for label in sets:
        out[f"{label} next"] = information(ahead[label])
        out[f"{label} before"] = information(behind[label])
        out[f"{label} side by side"] = beside[label][1] / max(beside[label][0], 1)
        out[f"{label} pairs"] = beside[label][0]
    return out


def information(pairs: Counter) -> float:
    total = sum(pairs.values())
    if not total:
        return 0.0

    left, right = Counter(), Counter()
    for (a, b), n in pairs.items():
        left[a] += n
        right[b] += n
    return sum(n / total * math.log2(n * total / (left[a] * right[b])) for (a, b), n in pairs.items())


def own_classes(partition: dict[str, str], tokens: Counter, mine: set[str]) -> dict[str, float]:
    """
    Classes where the short words are the majority of the words: how many of the short words are inside them,
    and how much of those classes they fill.
    """
    size, short = Counter(), Counter()
    for word, name in partition.items():
        size[name] += tokens[word]
        short[name] += tokens[word] if word in mine else 0
    own = [name for name in size if short[name] > size[name] / 2]
    return {"classes": len(own), "inside": sum(short[name] for name in own) / max(sum(short.values()), 1), "filled": sum(short[name] for name in own) / max(sum(size[name] for name in own), 1)}


def shape_agreement(partition: dict[str, str], tokens: Counter) -> float:
    """
    Normalized mutual information between the found class and the class by shape, over the words of the
    training half that were searched (the letters of the joined word are cut back into glyphs by the shape).
    """
    pairs, found, shapes = Counter(), Counter(), Counter()
    for word, name in partition.items():
        shape = shape_class(glyphs_of(word))
        pairs[name, shape] += tokens[word]
        found[name] += tokens[word]
        shapes[shape] += tokens[word]
    return information(pairs) / max(min(entropy(found), entropy(shapes)), 1e-9)


def glyphs_of(word: str) -> Word:
    return tuple(GLYPHS.findall(word))


def entropy(seen: Counter) -> float:
    total = sum(seen.values())
    return -sum(n / total * math.log2(n / total) for n in seen.values() if n)


def rand_index(first: dict[str, str], second: dict[str, str]) -> tuple[float, int]:
    """
    Adjusted Rand index of two splits over the word types both have.
    """
    shared = sorted(set(first) & set(second))
    table = Counter((first[w], second[w]) for w in shared)
    rows, columns = Counter(first[w] for w in shared), Counter(second[w] for w in shared)
    pairs = lambda n: n * (n - 1) / 2
    together = sum(pairs(n) for n in table.values())
    by_rows, by_columns = sum(pairs(n) for n in rows.values()), sum(pairs(n) for n in columns.values())
    expected = by_rows * by_columns / max(pairs(len(shared)), 1)
    return (together - expected) / max((by_rows + by_columns) / 2 - expected, 1e-9), len(shared)


def spacing(key: str, pages: list[Page]) -> dict:
    """
    Every place where a short word stands in front of another word: written apart, or cut off by the cut.
    """
    words = words_of(pages)
    flat = [w for page in words for line in page for w in line]
    partition = classes_of(key, halves([line for page in words for line in page])[0], 1)
    sets = piece_sets(key, flat)
    mine = set().union(*(found for label, found in sets.items() if label != "other"))
    places = []
    for page in pages:
        for line in page:
            for k, unit in enumerate(line):
                piece = "".join(unit[0])
                if piece not in mine:
                    continue

                if len(unit) > 1:
                    places.append((piece, unit[1], True))
                elif k + 1 < len(line):
                    places.append((piece, line[k + 1][0], False))

    named = [(piece, partition.get("".join(w)) or fallback("".join(w)), w[0], glued) for piece, w, glued in places]
    rng = random.Random(key)
    out = {"apart": sum(not glued for *_, glued in named), "cut off": sum(glued for *_, glued in named)}
    for label, group in (("given the piece", lambda place: place[0]), ("given the piece and the first glyph", lambda place: (place[0], place[2]))):
        groups: dict = {}
        for place in named:
            groups.setdefault(group(place), []).append(place)
        real = sum(len(found) / len(named) * information(Counter((glued, name) for _, name, _, glued in found)) for found in groups.values())
        mixed = []
        for _ in range(PERMUTATIONS):
            total = 0.0
            for found in groups.values():
                marks = [glued for *_, glued in found]
                rng.shuffle(marks)
                total += len(found) / len(named) * information(Counter((mark, name) for mark, (_, name, _, _) in zip(marks, found)))
            mixed.append(total)
        out[label] = [real, statistics.fmean(mixed), statistics.pstdev(mixed)]

    if key.startswith("ms"):
        out["next by shape"] = {piece: {str(glued): Counter(shape_class(w) for p, w, g in places if p == piece and g == glued) for glued in (False, True)} for piece in SHOWN_PIECES}
    return out


def show_order(found: dict[str, dict]) -> None:
    print("order: information between the classes of two neighbours in the test half, thousandths of a bit; nulls as mean ± sd")
    print(f"  {'text':<34}{'words':>7}{'cut':>6}{'types':>6}{'real':>7}{'line':>10}{'seam':>10}{'units line':>12}{'units seam':>12}{'above seam':>12}{'written words':>15}{'across: real':>14}{'seam':>10}{'above':>12}{'inside: pairs':>15}{'real':>6}{'seam':>10}{'above':>12}   searched classes only: {'pairs':>6}{'real':>6}{'line':>9}{'seam':>9}{'units seam':>12}{'above seam':>12}{'written words':>15}")
    for key, row in found.items():
        real, nulls = row["real"], row["nulls"]
        cell = lambda kind, name="order": f"{1000 * nulls[kind][name][0]:.0f} ± {1000 * nulls[kind][name][1]:.0f}" if kind in nulls else "-"
        above = lambda kind, name="order": f"{1000 * (real[name] - nulls[kind][name][0]):+.0f} ({(real[name] - nulls[kind][name][0]) / max(nulls[kind][name][1], 1e-9):+.0f} sd)" if kind in nulls else "-"
        within = f"{real['pairs inside']:>15.0f}{1000 * real['inside']:>6.0f}{cell('seam', 'inside'):>10}{above('seam', 'inside'):>12}" if real["pairs inside"] else f"{'-':>15}{'-':>6}{'-':>10}{'-':>12}"
        print(f"  {short_name(key):<34}{row['words']:>7}{row['cut']:>6.0%}{row['searched']:>6}{1000 * real['order']:>7.0f}{cell('line'):>10}{cell('seam'):>10}{cell('units line'):>12}{cell('units seam'):>12}{above('seam'):>12}{above('units seam'):>15}{1000 * real['across']:>14.0f}{cell('seam', 'across'):>10}{above('seam', 'across'):>12}{within}                          {real['pairs searched']:>6.0f}{1000 * real['searched']:>6.0f}{cell('line', 'searched'):>9}{cell('seam', 'searched'):>9}{cell('units seam', 'searched'):>12}{above('seam', 'searched'):>12}{above('units seam', 'searched'):>15}")


def show_pieces(found: dict[str, dict]) -> None:
    print("\npieces: the short words (manuscript: shape class P and D; language: at most three letters) and as many of the commonest other words")
    print("  side by side = how often the next word is of the same set, against the shuffled line; next / before = what the word says about the class of the next word / of the word before, bits a pair: real, above the shuffled line, above the kept seam (sd of the null)")
    print(f"  {'text':<34}{'set':>6}{'types':>6}{'share':>7}{'side by side':>14}{'next: real':>12}{'above line':>12}{'above seam':>16}{'before: real':>14}{'above seam':>16}{'in own classes':>16}{'line shuffled':>14}")
    for key, row in found.items():
        real, nulls = row["real"], row["nulls"]
        for label, about in row["sets"].items():
            if not about["types"]:
                continue

            beside = real[f"{label} side by side"] / max(nulls["line"][f"{label} side by side"][0], 1e-9)
            above = lambda name, kind: f"{real[name] - nulls[kind][name][0]:+.3f} ({(real[name] - nulls[kind][name][0]) / max(nulls[kind][name][1], 1e-9):+.0f})"
            own = row["own classes"][label]
            print(f"  {short_name(key):<34}{label:>6}{about['types']:>6}{about['share']:>7.1%}{beside:>14.2f}{real[f'{label} next']:>12.3f}{above(f'{label} next', 'line'):>12}{above(f'{label} next', 'seam'):>16}{real[f'{label} before']:>14.3f}{above(f'{label} before', 'seam'):>16}{own['inside']:>12.0%} ({own['classes']}){row['own classes, line shuffled'][label]:>14.0%}")


def show_shape(found: dict[str, dict]) -> None:
    print("\nshape: how much the found classes follow the classes by shape (normalized mutual information; 0 nothing, 1 the same split)")
    for key, row in found.items():
        if "shape" in row:
            print(f"  {short_name(key):<20}real {row['shape']['real']:.2f}   search on the line-shuffled text {' '.join(f'{v:.2f}' for v in row['shape']['line shuffled'])}   on the text with the seam kept {' '.join(f'{v:.2f}' for v in row['shape']['seam kept'])}")

    print("\n  do two searches put the same words together? adjusted Rand index over the word types both searched (0 chance, 1 the same split)")
    for name in "BA":
        train = {form: halves([line for page in words_of(manuscript(form, language=name)) for line in page])[0] for form in FORMS}
        splits = {(form, seed): classes_of(f"ms {name} {form}", train[form], seed) for form in FORMS for seed in (1, 2)}
        for form in FORMS:
            value, shared = rand_index(splits[form, 1], splits[form, 2])
            print(f"    {name} {form:<8} two seeds on the same form: {value:.2f} ({shared} types)")
        for first, second in (("written", "clean"), ("clean", "careful"), ("clean", "loose"), ("careful", "loose")):
            value, shared = rand_index(splits[first, 1], splits[second, 1])
            print(f"    {name} {first} against {second}: {value:.2f} ({shared} types)")


def show_classes(key: str) -> None:
    _, name, form = key.split()
    train = halves([line for page in words_of(manuscript(form, language=name)) for line in page])[0]
    partition = classes_of(key, train, 1)
    tokens = Counter(w for line in train for w in line)
    total = sum(tokens.values())
    print(f"\nthe classes found in {key}: share of the words of the training half, shares by shape ({' '.join(CLASSES)}), commonest words")
    groups: dict[str, Counter] = {}
    for word, group in partition.items():
        groups.setdefault(group, Counter())[word] = tokens[word]
    for group, mine in sorted(groups.items(), key=lambda item: -sum(item[1].values())):
        shapes = Counter()
        for word, n in mine.items():
            shapes[shape_class(glyphs_of(word))] += n
        size = sum(mine.values())
        print(f"  {size / total:>6.1%}  " + " ".join(f"{shapes[shape] / size:>4.0%}" for shape in CLASSES) + "   " + " ".join(f"{w} {n}" for w, n in mine.most_common(10)))


def show_spacing(found: dict[str, dict]) -> None:
    print("\nspacing: a short word written apart against the same word cut off by the cut; what the mark says about the class of the next word, thousandths of a bit: real (marks permuted, mean ± sd)")
    print(f"  {'text':<34}{'apart':>7}{'cut off':>9}{'given the piece':>26}{'and the first glyph of the next word':>40}")
    for key, row in found.items():
        cell = lambda name: f"{1000 * row[name][0]:.0f} ({1000 * row[name][1]:.0f} ± {1000 * row[name][2]:.0f}; {(row[name][0] - row[name][1]) / max(row[name][2], 1e-9):+.0f} sd)"
        print(f"  {short_name(key):<34}{row['apart']:>7}{row['cut off']:>9}{cell('given the piece'):>26}{cell('given the piece and the first glyph'):>40}")

    for key, row in found.items():
        if "next by shape" not in row:
            continue

        print(f"\n  {key}: the next word by shape class ({' '.join(CLASSES)}) after a piece written apart / cut off, in %")
        for piece, sides in row["next by shape"].items():
            cells = []
            for glued in ("False", "True"):
                total = sum(sides[glued].values())
                cells.append(f"{total:>5}: " + " ".join(f"{100 * sides[glued].get(shape, 0) / max(total, 1):>3.0f}" for shape in CLASSES))
            print(f"    {piece:<5} apart {cells[0]}    cut off {cells[1]}")


def short_name(key: str) -> str:
    name, _, condition = key.rpartition(" ")
    return key if key.startswith("ms") else f"{name.split('_')[0]} {name.split('_')[1][:16]} {condition}"


if __name__ == "__main__":
    main()
