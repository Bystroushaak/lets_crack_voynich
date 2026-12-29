"""
Test the TABLE.toml cell `pointer-before-inputs` (inputs 10 or 13 -> pointer 1 across a space)
on clean anchors f66r/f85r1, planted texts from Frame.write, and Currier B (ZL + IT)
against line-shuffle and seam-matched nulls.
"""

from __future__ import annotations

import random
import statistics
from collections import defaultdict
from dataclasses import replace
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(ROOT))

import harness
import table

SEED = 20261227
N_NULL = 200
POINTERS = 4
INPUTS = 17


class FastWordCache:
    """
    Cache all standalone (start_ptr, end_ptr, first_input) decompositions for each word under a Frame's pieces.
    """

    def __init__(self, frame: table.Frame) -> None:
        self.frame = frame
        self._cache: dict[str, tuple[tuple[int, int, int], ...]] = {}

    def modes(self, word: str) -> tuple[tuple[int, int, int], ...]:
        cached = self._cache.get(word)
        if cached is not None:
            return cached

        res: set[tuple[int, int, int]] = set()
        n = len(word)
        f = self.frame

        def dfs(sign: int, last: int, start_p: int, first_n: int) -> None:
            if sign == n:
                res.add((start_p, last, first_n))
                return
            ptrs = [f.after(last)] if sign else range(1, POINTERS + 1)
            for p in ptrs:
                row = f.pieces[p - 1]
                for num in range(1, INPUTS + 1):
                    if (p, num) == f.choosing:
                        cands = set(dict(f.chosen).values()) | {f.otherwise}
                    else:
                        cands = (row[num - 1],)
                    for piece in cands:
                        if not word.startswith(piece, sign):
                            continue
                        nxt = sign + len(piece)
                        if (p, num) == f.choosing and nxt < n:
                            if piece != f.choice(word[nxt]):
                                continue
                        sp = p if sign == 0 else start_p
                        fn = num if sign == 0 else first_n
                        dfs(nxt, p, sp, fn)

        dfs(0, 0, 0, 0)
        out = tuple(sorted(res))
        self._cache[word] = out
        return out

    def pair_ok(self, frame: table.Frame, w1: str, w2: str) -> bool | None:
        m1 = self.modes(w1)
        m2 = self.modes(w2)
        if not m1 or not m2:
            return None
        for _, e1, _ in m1:
            for s2, _, fn2 in m2:
                if s2 == frame.first_pointer(e1, fn2):
                    return True
        return False

    def forbidden_by_fix(self, word: str, fixing: frozenset[int], fixed: int) -> bool:
        """
        True iff `word` is writable alone, and EVERY standalone decomposition starts with an input
        in `fixing` on a pointer != `fixed` (so it can never appear after a space under this rule).
        """
        m = self.modes(word)
        if not m:
            return False
        return all((fn in fixing and sp != fixed) for sp, _, fn in m)


def verify_round_trip(frame: table.Frame, rng: random.Random, n_msg: int = 200) -> tuple[int, int]:
    unique = 0
    for _ in range(n_msg):
        groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in range(3)]
        start = rng.randint(1, POINTERS)
        words = table.text_of(frame.write(start, groups)).split()
        ways, found = frame.read(words)
        assert ways >= 1
        assert table.text_of(frame.write(*found)).split() == words
        if ways == 1:
            assert found == (start, groups)
            unique += 1
    return n_msg, unique


def extract_prose_by_folio(edition: str) -> dict[str, list[list[str]]]:
    data = harness.load_b(edition)
    by_folio: dict[str, list[list[str]]] = defaultdict(list)
    for folio, paragraphs in data.items():
        for para in paragraphs:
            for line in para:
                words = [w for w in line.words if w and w.isalpha()]
                if len(words) >= 2:
                    by_folio[folio].append(words)
    return by_folio


def make_plant(frame: table.Frame, folio_lines: dict[str, list[list[str]]], rng: random.Random) -> dict[str, list[list[str]]]:
    out: dict[str, list[list[str]]] = defaultdict(list)
    for folio, lines in folio_lines.items():
        for words in lines:
            groups = [tuple(rng.randint(1, INPUTS) for _ in range(rng.randint(1, 3))) for _ in words]
            start = rng.randint(1, POINTERS)
            written = table.text_of(frame.write(start, groups)).split()
            out[folio].append(written)
    return out


def forbidden_stats(cache: FastWordCache, lines: list[list[str]], fixing: frozenset[int], fixed: int) -> tuple[int, int, int, int]:
    c0_forb = c0_tot = ci_forb = ci_tot = 0
    for words in lines:
        for idx, w in enumerate(words):
            if not cache.modes(w):
                continue
            forb = cache.forbidden_by_fix(w, fixing, fixed)
            if idx == 0:
                c0_tot += 1
                if forb:
                    c0_forb += 1
            else:
                ci_tot += 1
                if forb:
                    ci_forb += 1
    return c0_forb, c0_tot, ci_forb, ci_tot


def pair_pass_rate(cache: FastWordCache, frame: table.Frame, lines: list[list[str]]) -> tuple[int, int]:
    ok = tot = 0
    for words in lines:
        for i in range(len(words) - 1):
            res = cache.pair_ok(frame, words[i], words[i + 1])
            if res is not None:
                tot += 1
                if res:
                    ok += 1
    return ok, tot


def seam_matched_null(
    cache: FastWordCache, frame: table.Frame, folio_lines: dict[str, list[list[str]]], rng: random.Random, n_null: int
) -> list[float]:
    buckets: dict[tuple[str, str], list[tuple[str, str]]] = defaultdict(list)
    for folio, lines in folio_lines.items():
        for words in lines:
            for i in range(len(words) - 1):
                w1, w2 = words[i], words[i + 1]
                if cache.modes(w1) and cache.modes(w2):
                    buckets[(folio, w1[-1])].append((w1, w2))

    w1_lists = {k: [p[0] for p in v] for k, v in buckets.items()}
    w2_lists = {k: [p[1] for p in v] for k, v in buckets.items()}
    tot = sum(len(v) for v in buckets.values())

    rates = []
    for _ in range(n_null):
        ok = 0
        for k, w1s in w1_lists.items():
            w2s = list(w2_lists[k])
            rng.shuffle(w2s)
            for a, b in zip(w1s, w2s):
                if cache.pair_ok(frame, a, b):
                    ok += 1
        rates.append(ok / tot if tot else 0.0)
    return rates


def summarize(obs: float, nulls: list[float]) -> str:
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) if len(nulls) > 1 else 0.0
    z = (obs - mu) / sd if sd > 0 else float("inf")
    ge = sum(r >= obs for r in nulls)
    return f"obs={100*obs:.2f}% null={100*mu:.2f}%±{100*sd:.2f}% z={z:+.2f} p={ge}/{len(nulls)}"


def main() -> None:
    rng = random.Random(SEED)
    tbl = table.loaded_table()
    f_base = table.Frame.from_table(tbl)
    cache = FastWordCache(f_base)

    variants = {
        "fix[10,13] across=1": replace(f_base, fixing=frozenset({10, 13}), fixed=1, across=1),
        "fix[10]    across=1": replace(f_base, fixing=frozenset({10}), fixed=1, across=1),
        "fix[13]    across=1": replace(f_base, fixing=frozenset({13}), fixed=1, across=1),
        "no-fix     across=1": replace(f_base, fixing=frozenset(), fixed=1, across=1),
        "fix[10,13] across=0": replace(f_base, fixing=frozenset({10, 13}), fixed=1, across=0),
        "no-fix     across=0": replace(f_base, fixing=frozenset(), fixed=1, across=0),
    }

    print("=== 1. ROUND-TRIP VERIFICATION ===")
    for label, fr in variants.items():
        n_msg, uniq = verify_round_trip(fr, rng, 200)
        print(f"  {label:<22}: {n_msg}/{n_msg} round-trip OK ({uniq} unique)")

    print("\n=== 2. CLEAN PAGES (f66r + f85r1): FORBIDDEN MID-LINE WORDS UNDER [10,13]->P1 ===")
    clean_lines: list[tuple[str, list[str]]] = []
    for page in ("f66r", "f85r1"):
        for line in harness.load_clean(page):
            if len(line.words) < 3:
                continue
            clean_lines.append((line.locus, table.readings_of(line.raw_text)[0]))

    for inp_set, name in [(frozenset({10}), "input 10 -> P1"), (frozenset({13}), "input 13 -> P1"), (frozenset({10, 13}), "inputs [10,13] -> P1")]:
        hits = []
        for locus, ws in clean_lines:
            for idx in range(1, len(ws)):
                if cache.forbidden_by_fix(ws[idx], inp_set, 1):
                    hits.append((locus, ws[idx - 1], ws[idx]))
        c0_f, c0_t, ci_f, ci_t = forbidden_stats(cache, [ws for _, ws in clean_lines], inp_set, 1)
        print(f"  {name:<22}: col=0 {c0_f}/{c0_t} ({100*c0_f/c0_t:.1f}%), mid-line col>=1 {ci_f}/{ci_t} ({100*ci_f/ci_t:.1f}%) -> {len(hits)} forbidden tokens")
        for loc, w1, w2 in hits[:12]:
            print(f"    {loc:<9} {w1} -> {w2}")

    # Verify exact reading of f66r.68 fragment `ol daiin daiin` with vs without fixing
    frag = ["ol", "daiin", "daiin"]
    print(f"  f66r.68 `ol daiin daiin`: with fix[10,13] ways={variants['fix[10,13] across=1'].read(frag)[0]}, without fix ways={variants['no-fix     across=1'].read(frag)[0]}")

    print("\n=== 3. PLANT CALIBRATION (PLANT_FIX[10,13] from Frame.write) ===")
    zl_by_folio = extract_prose_by_folio("zl")
    sample_folios = dict(list(zl_by_folio.items())[:8])
    f_fix = variants["fix[10,13] across=1"]
    plant_fix = make_plant(f_fix, sample_folios, rng)
    plant_lines = [line for lines in plant_fix.values() for line in lines]
    c0_f, c0_t, ci_f, ci_t = forbidden_stats(cache, plant_lines, frozenset({10, 13}), 1)
    print(f"  PLANT_FIX forbidden [10,13]: col=0 {c0_f}/{c0_t} ({100*c0_f/c0_t:.2f}%), mid-line col>=1 {ci_f}/{ci_t} ({100*ci_f/ci_t:.2f}%)")
    p_ok, p_tot = pair_pass_rate(cache, f_fix, plant_lines)
    p_sn = seam_matched_null(cache, f_fix, plant_fix, rng, N_NULL)
    print(f"  PLANT_FIX pair_pass vs seam_matched: {summarize(p_ok/p_tot, p_sn)} (pairs={p_tot})")

    print("\n=== 4. CURRIER B (ZL & IT, PROSE P*): FORBIDDEN MID-LINE TOKENS & SEAM-MATCHED NULL ===")
    for edition in ("zl", "it"):
        by_folio = extract_prose_by_folio(edition)
        all_lines = [line for lines in by_folio.values() for line in lines]
        print(f"  --- Currier B ({edition.upper()}), {len(by_folio)} folios, {len(all_lines)} prose lines ---")
        for inp_set, name in [(frozenset({10}), "input 10 -> P1"), (frozenset({13}), "input 13 -> P1"), (frozenset({10, 13}), "inputs [10,13] -> P1")]:
            c0_f, c0_t, ci_f, ci_t = forbidden_stats(cache, all_lines, inp_set, 1)
            print(f"    forbidden {name:<20}: col=0 {c0_f}/{c0_t} ({100*c0_f/c0_t:.2f}%), mid-line col>=1 {ci_f}/{ci_t} ({100*ci_f/ci_t:.2f}%)")
        for label, fr in variants.items():
            ok, tot = pair_pass_rate(cache, fr, all_lines)
            sn = seam_matched_null(cache, fr, by_folio, rng, N_NULL)
            print(f"    {label:<22} (n={tot}): seam_matched {summarize(ok/tot, sn)}")


if __name__ == "__main__":
    main()
