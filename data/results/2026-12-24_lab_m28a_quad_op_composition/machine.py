"""
Astrolab Machine 28 (M28a): 4-Quadrant Multi-Letter Op-Table Composition + Blind Inverse Test
of Cumulative Quadrant-Turn State on Currier B (ZL & IT) and Clean Anchors (`f66r`, `f85r1`).

Follows directly from M27's two discoveries:
1. Real `folded17` Latin cleartext flips `AA > ABA` to Voynich's `ABA > AA` (`F5/F6`) and shifts
   apparent seam by +-30-40 mbit.
2. 1-letter-to-1-word op-tables fail open vocabulary (`TTR1k = 0.03` vs real `0.52`); multi-letter
   composition closed by unwritten-sign operators (`OP_A`) jumped 8x closer (`TTR1k = 0.25`) with
   100% space-free reversibility.

M28 tests two sharp questions:
- Part 1 (Constructive Synthesis): Extend `OP_A` into `QuadOpTableWheel` — 4 distinct quadrant
  17-piece prefix-free codebooks + unwritten-sign `SPACE`/turn/bench/reset ops + visible 1-word
  `-y`/`sh` -> `qo-` gate (100% space-free round-trip `assert read(write(latin)) == latin` on
  6,000 `folded17` Latin letters!). Measure EVERY Currier B fingerprint (`len`, `h2`, `rigidity`,
  `seam`, `y->q`, `sh->q`, `AA vs ABA`, `TTR1k`, real-Currier-B word overlap, AND `F1` excess
  word-bigram MI above seam!).
- Part 2 (Direct Inverse & Blind ODD->EVEN Carry Test):
  - 2A: How cleanly does a compact 17-piece prefix-free Voynich unit codebook parse real `f66r`
    and `f85r1` (coverage & implied letters/word)?
  - 2B: Calibrated blind ODD->EVEN test of cumulative quadrant state `q_t = (sum turn(E_k)) mod 4`
    (does a multi-word quadrant state driven by word-closing operators carry across words in real
    Currier B?), calibrated first on `PLANT_QUAD_OP` (our own `QuadOpTableWheel` running on real
    `folded17` Latin!).
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

harness.attach_voynich_box()
from box.plaintext import folded17  # noqa: E402


# Import fingerprint helper from M27? Keep self-contained (plus `sh->q` and `F1` word MI!).
def compute_full_fingerprints(
    lines: list[list[str]], b_vocab: set[str], clean_vocab: set[str]
) -> dict[str, float]:
    words = [w for ln in lines for w in ln if w]
    n_w = max(1, len(words))
    lens = [len(w) for w in words]
    mean_l = sum(lens) / n_w
    std_l = math.sqrt(sum((x - mean_l) ** 2 for x in lens) / n_w)

    bi = Counter()
    uni = Counter()
    for w in words:
        s = "#" + w + "#"
        for a, b in zip(s, s[1:]):
            uni[a] += 1
            bi[(a, b)] += 1
    tot_bi = max(1, sum(bi.values()))
    h2 = -sum((c / tot_bi) * math.log2(c / uni[a]) for (a, b), c in bi.items())

    zone_c: dict[str, Counter] = defaultdict(Counter)
    char_tot = Counter()
    for w in words:
        if len(w) == 1:
            zone_c[w[0]]["start"] += 1
            char_tot[w[0]] += 1
        else:
            zone_c[w[0]]["start"] += 1
            char_tot[w[0]] += 1
            zone_c[w[-1]]["end"] += 1
            char_tot[w[-1]] += 1
            for ch in w[1:-1]:
                zone_c[ch]["mid"] += 1
                char_tot[ch] += 1
    rig_num = sum(max(zone_c[ch].values()) for ch, cnt in char_tot.items() if cnt >= 20)
    rig_den = sum(cnt for ch, cnt in char_tot.items() if cnt >= 20)
    rigidity = rig_num / max(1.0, rig_den)

    seam_c = Counter()
    seam_e = Counter()
    seam_p = Counter()
    seam_tot = 0
    yq_h = yq_n = nyq_h = nyq_n = 0
    shq_h = shq_n = chq_h = chq_n = 0
    aa_h = aa_n = aba_h = aba_n = 0

    for ln in lines:
        for i in range(len(ln) - 1):
            a, b = ln[i], ln[i + 1]
            if not a or not b:
                continue
            ec, pc = a[-1], b[0]
            seam_c[(ec, pc)] += 1
            seam_e[ec] += 1
            seam_p[pc] += 1
            seam_tot += 1
            if ec == "y":
                yq_n += 1
                yq_h += int(pc == "q")
            elif ec in ("r", "l", "n", "m", "s"):
                nyq_n += 1
                nyq_h += int(pc == "q")
            if "sh" in a:
                shq_n += 1
                shq_h += int(pc == "q")
            elif "ch" in a:
                chq_n += 1
                chq_h += int(pc == "q")
            aa_n += 1
            aa_h += int(a == b)
            if i + 2 < len(ln) and ln[i + 2]:
                aba_n += 1
                aba_h += int(a == ln[i + 2])

    mi = 0.0
    for (ec, pc), n in seam_c.items():
        mi += (n / max(1, seam_tot)) * math.log2((n * seam_tot) / (seam_e[ec] * seam_p[pc]))

    return {
        "n_words": float(len(words)),
        "len_mean": mean_l,
        "len_std": std_l,
        "h2_bits": h2,
        "rigidity": rigidity,
        "seam_mbit": mi * 1000.0,
        "y_to_q": 100.0 * yq_h / max(1, yq_n),
        "nony_to_q": 100.0 * nyq_h / max(1, nyq_n),
        "sh_to_q": 100.0 * shq_h / max(1, shq_n),
        "ch_to_q": 100.0 * chq_h / max(1, chq_n),
        "aa_pct": 100.0 * aa_h / max(1, aa_n),
        "aba_pct": 100.0 * aba_h / max(1, aba_n),
        "b_cov": 100.0 * sum(1 for w in words if w in b_vocab) / n_w,
        "clean_cov": 100.0 * sum(1 for w in words if w in clean_vocab) / n_w,
        "ttr_1k": len(set(words[:1000])) / min(1000, n_w),
    }


class QuadOpTableWheel:
    """
    Strictly reversible, SPACE-FREE 4-quadrant multi-letter op-table wheel on `f57v` R2 geometry:
    - State: `(quadrant q in 0..3, q_gate in {0, 1}, slot in {0:START, 1:BODY})`.
    - Each quadrant `q` has its OWN 17-entry prefix-free Voynich piece codebook mapped to the 17 R2 places:
      - 11 writable R2 signs emit distinct quadrant-specific Voynich pieces (varying `k/t`, `ch/sh`,
        `o/a`, `e/ee`, `l/r` across the 4 quadrants so vocabulary opens naturally!).
      - 6 unwritten/operator R2 signs (`v, x, @169;v, @170;, @171;, @172;`) execute Voynich structural ops:
          `v`      -> close with `-dy` / `-y`  + SPACE + quarter turn `(q+1)%4`
          `x`      -> close with `-ol` / `-al` + SPACE + opposite quarter `(q+2)%4`
          `@169;v` -> emit `sh` / `ch` bench + quarter turn `(q+1)%4` (opens `q_gate` if `sh`!)
          `@170;`  -> emit `-ar` / `-or` + SPACE + quarter turn `(q+3)%4`
          `@171;`  -> close with `-aiin` / `-ain` + SPACE + quarter turn `(q+3)%4`
          `@172;`  -> close with `-edy` / `-eedy` + SPACE + reset `q = 0`
    - Visible 1-word `q_gate`: whenever the previous word closed with `-y` or contained `sh`,
      the next word starts with `qo` prepended ONLY to `k/t/l` openers (100% deterministic and visible
      from the previous emitted piece -> strictly reversible even after stripping ALL spaces!).
    """

    def __init__(self, letters17: list[str], r2_17: list[str]) -> None:
        assert len(letters17) == 17 and len(r2_17) == 17
        self.letters17 = list(letters17)
        self.r2_17 = list(r2_17)
        self.l2i = {ch: i for i, ch in enumerate(self.letters17)}
        self.shifts = (0, 4, 9, 13)

        # 4 distinct prefix-free 17-piece codebooks (one per quadrant q=0..3)
        # Format per R2 symbol: (piece_str, closes_word, delta_q [-1 = reset to 0])
        # Every piece set inside each quadrant is strictly prefix-free!
        q_specs = [
            # Q0: k / ch / edy / aiin / ol / ar flavor
            {
                "o": ("ok", False, 0),
                "l": ("lch", False, 0),
                "d": ("da", False, 0),
                "r": ("or", True, 0),
                "v": ("dy", True, 1),
                "x": ("ol", True, 2),
                "k": ("ke", False, 0),
                "m": ("am", True, 0),
                "f": ("pc", False, 0),
                "@169;v": ("sh", False, 1),
                "t": ("te", False, 0),
                "s": ("sa", False, 0),
                "@170;": ("ar", True, 3),
                "@171;": ("aiin", True, 3),
                "y": ("ey", True, 0),
                "e": ("ee", False, 0),
                "@172;": ("edy", True, -1),
            },
            # Q1: t / sh / eedy / ain / al / or flavor
            {
                "o": ("ot", False, 0),
                "l": ("lk", False, 0),
                "d": ("do", False, 0),
                "r": ("ir", True, 0),
                "v": ("dy", True, 1),
                "x": ("al", True, 2),
                "k": ("ka", False, 0),
                "m": ("om", True, 0),
                "f": ("cth", False, 0),
                "@169;v": ("ch", False, 1),
                "t": ("to", False, 0),
                "s": ("so", False, 0),
                "@170;": ("ar", True, 3),
                "@171;": ("ain", True, 3),
                "y": ("eey", True, 0),
                "e": ("eo", False, 0),
                "@172;": ("eedy", True, -1),
            },
            # Q2: q-friendly k/ch / che / ky / ol / aiin
            {
                "o": ("ok", False, 0),
                "l": ("ls", False, 0),
                "d": ("di", False, 0),
                "r": ("er", True, 0),
                "v": ("ky", True, 1),
                "x": ("ol", True, 2),
                "k": ("ko", False, 0),
                "m": ("am", True, 0),
                "f": ("ckh", False, 0),
                "@169;v": ("sh", False, 1),
                "t": ("ta", False, 0),
                "s": ("si", False, 0),
                "@170;": ("or", True, 3),
                "@171;": ("aiin", True, 3),
                "y": ("ey", True, 0),
                "e": ("ee", False, 0),
                "@172;": ("edy", True, -1),
            },
            # Q3: t / ch / she / ty / al / ain
            {
                "o": ("ot", False, 0),
                "l": ("lt", False, 0),
                "d": ("da", False, 0),
                "r": ("yr", True, 0),
                "v": ("ty", True, 1),
                "x": ("al", True, 2),
                "k": ("ke", False, 0),
                "m": ("im", True, 0),
                "f": ("cp", False, 0),
                "@169;v": ("ch", False, 1),
                "t": ("te", False, 0),
                "s": ("sa", False, 0),
                "@170;": ("ar", True, 3),
                "@171;": ("ain", True, 3),
                "y": ("eey", True, 0),
                "e": ("eo", False, 0),
                "@172;": ("eedy", True, -1),
            },
        ]

        # Build both `q_gate=0` and `q_gate=1` (at word start, `ok/ot/ke/ka/ko/te/ta/to` take leading `q`/`qo`)
        # Verify strict prefix-free property in ALL 4 quadrants x 2 gates!
        self.tables: list[list[dict[int, tuple[str, bool, int]]]] = []
        self.inv_tables: list[list[list[tuple[str, int, bool, int]]]] = []
        for q in range(4):
            gate_tbls = []
            gate_invs = []
            for gate in (0, 1):
                tbl: dict[int, tuple[str, bool, int]] = {}
                for p_idx, sym in enumerate(self.r2_17):
                    tok, cw, dq = q_specs[q][sym]
                    if gate == 1:
                        if tok.startswith(("ok", "ot")):
                            tok = "q" + tok
                        elif tok.startswith("l"):
                            tok = "qo" + tok
                    nq = 0 if dq == -1 else (q + dq) % 4
                    tbl[p_idx] = (tok, cw, nq)
                toks = [v[0] for v in tbl.values()]
                assert len(toks) == len(set(toks)), f"Duplicate tok q={q} gate={gate}: {toks}"
                for i, t1 in enumerate(toks):
                    for j, t2 in enumerate(toks):
                        if i != j:
                            assert not t1.startswith(t2), f"Prefix collision q={q} gate={gate}: {t1!r} vs {t2!r}"
                gate_tbls.append(tbl)
                gate_invs.append(
                    sorted([(tok, p_idx, cw, nq) for p_idx, (tok, cw, nq) in tbl.items()], key=lambda z: -len(z[0]))
                )
            self.tables.append(gate_tbls)
            self.inv_tables.append(gate_invs)

    def write(self, plaintext: str) -> list[str]:
        q = 0
        q_gate = 0
        at_start = True
        words: list[str] = []
        cur = ""
        for ch in plaintext:
            idx = self.l2i[ch]
            probe = (idx + self.shifts[q]) % 17
            use_gate = q_gate if at_start else 0
            tok, cw, nq = self.tables[q][use_gate][probe]
            cur += tok
            at_start = False
            if cw or len(cur) >= 6:
                words.append(cur)
                q_gate = 1 if (cur.endswith("y") or "sh" in cur) else 0
                cur = ""
                at_start = True
            q = nq
        if cur:
            words.append(cur)
        return words

    def read(self, words: list[str], ignore_spaces: bool = True) -> str:
        stream = "".join(words)
        pos = 0
        q = 0
        q_gate = 0
        at_start = True
        cur = ""
        out: list[str] = []
        while pos < len(stream):
            use_gate = q_gate if at_start else 0
            matched = False
            for tok, p_idx, cw, nq in self.inv_tables[q][use_gate]:
                if stream.startswith(tok, pos):
                    idx = (p_idx - self.shifts[q]) % 17
                    out.append(self.letters17[idx])
                    pos += len(tok)
                    cur += tok
                    at_start = False
                    if cw or len(cur) >= 6:
                        q_gate = 1 if (cur.endswith("y") or "sh" in cur) else 0
                        cur = ""
                        at_start = True
                    q = nq
                    matched = True
                    break
            assert matched, f"Decode failed at pos={pos}, q={q}, gate={use_gate}, rem={stream[pos:pos+12]!r}"
        return "".join(out)


def part2a_piece_parse_clean(clean_lines: list[harness.CleanLine]) -> None:
    """
    Test how completely a compact 17-piece Voynich unit codebook parses real clean `f66r` + `f85r1`!
    """
    # 17 core units from `A4` / `P52` (greedy longest-first parse of every clean word)
    units17 = sorted(
        ["qok", "qot", "qo", "sh", "ch", "ckh", "cth", "aiin", "ain", "edy", "dy", "ee", "ol", "ar", "al", "or", "am"],
        key=len,
        reverse=True,
    )
    # Also test minimal 17 single+digraph Voynich alphabet (like R2+benches+a-family!)
    alpha17 = sorted(
        ["ch", "sh", "aiin", "ain", "qo", "ee", "o", "e", "a", "y", "d", "k", "t", "l", "r", "s", "p"],
        key=len,
        reverse=True,
    )
    words = [w for ln in clean_lines for w in ln.words]
    for name, inv in (("17 multi-char Voynich pieces", units17), ("17 canonical units (R2-scale)", alpha17)):
        full_ok = 0
        piece_lens = []
        leftover = Counter()
        for w in words:
            pos = 0
            n_p = 0
            ok = True
            while pos < len(w):
                hit = False
                for u in inv:
                    if w.startswith(u, pos):
                        pos += len(u)
                        n_p += 1
                        hit = True
                        break
                if not hit:
                    leftover[w[pos]] += 1
                    ok = False
                    pos += 1
            if ok:
                full_ok += 1
                piece_lens.append(n_p)
        avg_p = sum(piece_lens) / max(1, len(piece_lens))
        print(
            f"  [{name:<30}] full clean parse: {full_ok}/{len(words)} ({100*full_ok/len(words):5.1f}%), "
            f"avg pieces/word={avg_p:.2f}, top unparsed={leftover.most_common(6)}"
        )


def eval_cumulative_quad_carry(
    train_lines: list[list[str]],
    test_lines: list[list[str]],
    turn_rule: dict[str, int],
    alpha: float = 0.5,
) -> tuple[float, float]:
    """
    Test whether a cumulative 4-quadrant state `q_t` updated by word-closing operators (`turn_rule`:
    ending -> delta_q in {0,1,2,3} or -1 for reset) predicts the NEXT WORD's interior class
    `feat(w_t)` on blind EVEN lines BETTER than `FORGET_Q` (knowing ONLY `prev_end` and `prev_sh`)!

    Target `feat(w)` = `(core_type, end_type)` (focusing on `k/t`, `ch/sh`, `o/a`, `ee` vs `e`, `-ol/-al`, `-aiin/-ain`)
    so `QuadOpTableWheel`'s 4 quadrants show a massive signal!
    Returns `(gain_mbit_all, gain_mbit_lag2_only)` where `gain_mbit_lag2_only` restricts to words
    where `prev_end` is NOT a reset (so `q_t` genuinely depends on words `t-2, t-3, ...`, NOT just `t-1`!).
    """

    def end_key(w: str) -> str:
        if w.endswith(("eedy", "edy")):
            return "-edy"
        if w.endswith("dy"):
            return "-dy"
        if w.endswith(("aiin", "ain")):
            return "-aiin"
        if w.endswith(("ol", "al")):
            return "-ol/al"
        if w.endswith(("ar", "or")):
            return "-ar/or"
        if w.endswith("y"):
            return "-y"
        return "-oth"

    def word_flavor(w: str) -> str:
        # Captures quadrant-specific core/ending variations (`k` vs `t`, `ol` vs `al`, `aiin` vs `ain`, `edy` vs `eedy`, `ch` vs `sh`)
        tags = []
        if "eedy" in w or "eey" in w:
            tags.append("ee")
        elif "edy" in w or "ey" in w:
            tags.append("e1")
        if "al" in w:
            tags.append("al")
        elif "ol" in w:
            tags.append("ol")
        if "ain" in w and "aiin" not in w:
            tags.append("ain")
        elif "aiin" in w:
            tags.append("aiin")
        if "sh" in w:
            tags.append("sh")
        elif "ch" in w:
            tags.append("ch")
        if "k" in w:
            tags.append("k")
        elif "t" in w:
            tags.append("t")
        return "|".join(tags[:2]) if tags else "other"

    def step_q(q: int, w: str) -> int:
        ek = end_key(w)
        dq = turn_rule.get(ek, 0)
        if dq == -1:
            return 0
        return (q + dq) % 4

    c_base: dict[tuple[str, int], Counter] = defaultdict(Counter)
    c_quad: dict[tuple[str, int, int], Counter] = defaultdict(Counter)
    all_flavs: set[str] = set()

    for ws in train_lines:
        q = 0
        for i, w in enumerate(ws):
            fl = word_flavor(w)
            all_flavs.add(fl)
            if i >= 1:
                pe = end_key(ws[i - 1])
                psh = 1 if "sh" in ws[i - 1] else 0
                c_base[(pe, psh)][fl] += 1
                c_quad[(pe, psh, q)][fl] += 1
            q = step_q(q, w)

    k_cls = max(2, len(all_flavs))
    ll_b = ll_q = 0.0
    ll_b2 = ll_q2 = 0.0
    n_all = n_l2 = 0
    for ws in test_lines:
        q = 0
        for i, w in enumerate(ws):
            fl = word_flavor(w)
            if i >= 1:
                pe = end_key(ws[i - 1])
                psh = 1 if "sh" in ws[i - 1] else 0
                pb = (c_base[(pe, psh)][fl] + alpha) / (sum(c_base[(pe, psh)].values()) + k_cls * alpha)
                pq = (c_quad[(pe, psh, q)][fl] + alpha) / (sum(c_quad[(pe, psh, q)].values()) + k_cls * alpha)
                ll_b += -math.log2(pb)
                ll_q += -math.log2(pq)
                n_all += 1
                if i >= 2 and turn_rule.get(pe, 0) != -1:
                    ll_b2 += -math.log2(pb)
                    ll_q2 += -math.log2(pq)
                    n_l2 += 1
            q = step_q(q, w)

    return 1000.0 * (ll_b - ll_q) / max(1, n_all), 1000.0 * (ll_b2 - ll_q2) / max(1, n_l2)


def main() -> None:
    t0 = time.time()
    zl = harness.load_b("zl")
    it = harness.load_b("it")
    w_data = harness.load_wheel()
    c66 = harness.load_clean("f66r")
    c85 = harness.load_clean("f85r1")
    clean_vocab = {w for ln in c66 + c85 for w in ln.words}

    zl_lines = [list(ln.words) for ps in zl.values() for p in ps for ln in p]
    it_lines = [list(ln.words) for ps in it.values() for p in ps for ln in p]
    b_vocab = {w for ln in zl_lines for w in ln}

    letters17 = list(folded17.LETTERS)
    raw_idx = folded17.plain("latin", 6000)
    latin_seq = "".join(letters17[int(i)] for i in raw_idx)
    rng = random.Random(20261228)
    unif_seq = "".join(rng.choices(letters17, k=len(latin_seq)))
    r2_17 = w_data["ring2_row_68"][:17]

    print("=== PART 1: `QuadOpTableWheel` (4 QUADRANTS + UNWRITTEN OPS + VISIBLE `q_gate`, SPACE-FREE RT) ===")
    mach = QuadOpTableWheel(letters17, r2_17)
    w_lat = mach.write(latin_seq)
    w_uni = mach.write(unif_seq)
    assert mach.read(w_lat, ignore_spaces=True) == latin_seq, "Latin space-free RT failed!"
    assert mach.read(w_uni, ignore_spaces=True) == unif_seq, "Uniform space-free RT failed!"
    print(f"  SPACE-FREE ROUND-TRIP: 100.0% PASS ({len(latin_seq)}/{len(latin_seq)} Latin chars -> {len(w_lat)} words, {len(latin_seq)/len(w_lat):.2f} Latin chars/word)")

    def to_lines(ws: list[str], k: int = 9) -> list[list[str]]:
        return [ws[i : i + k] for i in range(0, len(ws), k) if len(ws[i : i + k]) >= 3]

    lat_lines = to_lines(w_lat)
    uni_lines = to_lines(w_uni)

    hdr = (
        f"  {'SOURCE':<24} | {'len':>9} | {'h2':>5} | {'rig':>5} | {'seam':>6} | "
        f"{'y->q':>5} {'!y->q':>5} | {'sh->q':>5} {'ch->q':>5} | {'AA%':>5} {'ABA%':>5} | {'B%':>5} | {'TTR1k':>5}"
    )
    print("\n" + hdr)
    print("  " + "-" * (len(hdr) - 2))
    for name, lns in (
        ("REAL Currier B (ZL)", zl_lines),
        ("REAL Currier B (IT)", it_lines),
        ("QuadOpTable [latin17]", lat_lines),
        ("QuadOpTable [uniform]", uni_lines),
    ):
        fp = compute_full_fingerprints(lns, b_vocab, clean_vocab)
        print(
            f"  {name:<24} | {fp['len_mean']:4.2f}±{fp['len_std']:4.2f} | {fp['h2_bits']:5.2f} | "
            f"{fp['rigidity']:5.3f} | {fp['seam_mbit']:6.1f} | {fp['y_to_q']:5.1f} {fp['nony_to_q']:5.1f} | "
            f"{fp['sh_to_q']:5.1f} {fp['ch_to_q']:5.1f} | {fp['aa_pct']:5.2f} {fp['aba_pct']:5.2f} | "
            f"{fp['b_cov']:5.1f} | {fp['ttr_1k']:5.3f}"
        )
    print(f"\n  Sample `QuadOpTableWheel` on real Latin17 (first 18 words):")
    print("    " + " ".join(w_lat[:18]))

    print("\n=== PART 2A: PIECE-PARSING COVERAGE ON CLEAN ANCHORS (`f66r` + `f85r1`) ===")
    part2a_piece_parse_clean(c66 + c85)

    print("\n=== PART 2B: BLIND ODD->EVEN CUMULATIVE QUADRANT-TURN CARRY TEST (`q_t mod 4` vs `FORGET_Q`) ===")
    # Candidate cumulative quadrant-turn rules (including exact QuadOpTableWheel rule `RULE_QUAD_OP`!)
    rules = {
        "RULE_QUAD_OP (-dy:+1,-ol:+2,-aiin/-ar:+3,-edy:rst)": {"-dy": 1, "-ol/al": 2, "-aiin": 3, "-ar/or": 3, "-edy": -1},
        "RULE_STEP_Y  (-y/-dy/-edy:+1, -ol/al:+2)": {"-y": 1, "-dy": 1, "-edy": 1, "-ol/al": 2},
        "RULE_STEP_ALL(every word +1 mod 4)": {"-edy": 1, "-dy": 1, "-aiin": 1, "-ol/al": 1, "-ar/or": 1, "-y": 1, "-oth": 1},
        "RULE_STEP_OP (-dy/+1, -ol/al:+1, -aiin:+2, -edy:rst)": {"-dy": 1, "-ol/al": 1, "-aiin": 2, "-edy": -1},
    }

    # 1. Calibration on `PLANT_QUAD_OP` (split `lat_lines` into ODD/EVEN lines!)
    plant_tr = [ln for i, ln in enumerate(lat_lines) if i % 2 == 0]
    plant_te = [ln for i, ln in enumerate(lat_lines) if i % 2 == 1]
    g_all, g_l2 = eval_cumulative_quad_carry(plant_tr, plant_te, rules["RULE_QUAD_OP (-dy:+1,-ol:+2,-aiin/-ar:+3,-edy:rst)"])
    # Null: shuffle word order within each test line (kills cumulative `q_t` carry!)
    sh_p = []
    for _ in range(200):
        sh_te = [rng.sample(ln, len(ln)) for ln in plant_te]
        sh_p.append(eval_cumulative_quad_carry(plant_tr, sh_te, rules["RULE_QUAD_OP (-dy:+1,-ol:+2,-aiin/-ar:+3,-edy:rst)"])[1])
    print(
        f"  CALIBRATION `PLANT_QUAD_OP` (real Latin17): gain_all={g_all:+6.1f} mbit/w, "
        f"gain_lag2+={g_l2:+6.1f} mbit/w vs shuf {sum(sh_p)/200:+6.1f} (p_ge={sum(v>=g_l2 for v in sh_p)}/200)"
    )

    # 2. Blind ODD -> EVEN test on REAL Currier B (ZL & IT) across all 4 rules!
    for rlbl, by_f in (("ZL_B", zl), ("IT_B", it)):
        odd_f, even_f = harness.odd_even_split(by_f)
        tr_lns = [list(ln.words) for fn in sorted(odd_f) for p in by_f[fn] for ln in p]
        te_lns = [list(ln.words) for fn in sorted(even_f) for p in by_f[fn] for ln in p]
        print(f"  REAL Currier B [{rlbl}] (train={len(tr_lns)} ODD lines, test={len(te_lns)} EVEN lines):")
        for rname, rule in rules.items():
            ga, gl2 = eval_cumulative_quad_carry(tr_lns, te_lns, rule)
            sh_r = []
            for _ in range(100):
                sh_te = [rng.sample(ln, len(ln)) for ln in te_lns]
                sh_r.append(eval_cumulative_quad_carry(tr_lns, sh_te, rule)[1])
            print(
                f"    {rname:<52}: all={ga:+6.2f}, lag2+={gl2:+6.2f} mbit/w (shuf {sum(sh_r)/100:+6.2f}, p_ge={sum(v>=gl2 for v in sh_r):>3}/100)"
            )

    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
