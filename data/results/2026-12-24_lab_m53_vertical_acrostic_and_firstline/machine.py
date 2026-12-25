"""
M53: (1) Vertical line-level steganography / acrostic test (1 plaintext letter
per line in w0[0], P1 peeled char, w_{-1}[-1], E(w_{-1}), first gallows) with
100%-RT M53AcrosticLineWheel calibrated against pure 1-step avoidance;
(2) Forensic dissection of the separate FIRST_LINE paragraph layer (M39/M50):
does p/f replacement/deletion explain the 2.8% vs 4.7% vocabulary gap?
"""

from collections import Counter, defaultdict
import math
from pathlib import Path
import random
import re
import sys

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
PERIOD_DIR = REPO / "data" / "period"
FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}
MARGIN_ALPHA8 = ["o", "s", "d", "y", "q", "t", "c", "p"]


def load_latin_chars(max_chars=5000):
    txt = (PERIOD_DIR / "latin_herbarium_egerton747.txt").read_text(encoding="utf-8", errors="ignore").lower()
    chars = [FOLD17_MAP[c] for c in txt if c in FOLD17_MAP]
    return chars[:max_chars]


def parse_voynich_col(w, pf_mode="keep"):
    """
    Collapse Voynich word to [COL] body, with configurable handling of p/f:
      'keep' -> p/f -> P (standard M33/M39)
      'to_K' -> p/f -> K (test P32a: ornamental substitute for k/t)
      'drop' -> p/f -> '' (test P32b: ornamental insertion)
    """
    rest = w
    for pref in ("qok", "qot", "qol", "qo", "ok", "ot", "ol", "or", "al", "ar", "y", "d", "s", "l", "o"):
        if rest.startswith(pref) and len(rest) > len(pref):
            if pref in ("qok", "qot"):
                rest = rest[2:]
            elif pref in ("ok", "ot"):
                rest = rest[1:]
            else:
                rest = rest[len(pref) :]
            break
    if pf_mode == "drop":
        rest = rest.replace("cph", "ch").replace("cfh", "ch")
        rest = rest.replace("p", "").replace("f", "")
    elif pf_mode == "to_K":
        rest = rest.replace("cph", "ckh").replace("cfh", "ckh")
        rest = rest.replace("p", "k").replace("f", "k")
    s = re.sub(r"c[ktpf]h", "CH", rest)
    s = s.replace("sh", "CH").replace("ch", "CH")
    s = s.replace("t", "K").replace("k", "K")
    s = s.replace("f", "P").replace("p", "P")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    s = s.replace("ol", "AL").replace("al", "AL").replace("or", "AR").replace("ar", "AR")
    return s


def extract_end(w):
    for suf in ("eedy", "edy", "eey", "aiin", "aiir", "ain", "air", "dy", "ey", "ol", "al", "or", "ar", "am", "in", "y", "n", "r", "l", "m"):
        if w.endswith(suf) and len(w) > len(suf):
            return suf
    return w[-1] if w else ""


def first_gallows(line):
    for w in line:
        for ch in w:
            if ch in "ktpf":
                return ch
    return "_"


class M53AcrosticLineWheel:
    """
    Reversible 1-letter-per-line vertical acrostic encoder/decoder.

    Encodes folded17 Latin letters into the vertical sequence of line-start
    markers (exact 17-letter alphabet or folded 8-symbol margin alphabet)
    while preserving exact folio/paragraph structure of Currier B.
    """

    def __init__(self, alphabet_size=17):
        self.alphabet_size = alphabet_size
        self.syms = [f"L{i:02d}" for i in range(alphabet_size)]
        self.sym_to_i = {s: i for i, s in enumerate(self.syms)}

    def write_stream(self, char_ids):
        return [self.syms[c % self.alphabet_size] for c in char_ids]

    def read_stream(self, syms):
        return [self.sym_to_i[s] for s in syms]

    def build_and_verify(self, char_ids, folio_para_line_counts):
        total = sum(sum(p) for _, p in folio_para_line_counts)
        used = [char_ids[i % len(char_ids)] % self.alphabet_size for i in range(total)]
        coded = self.write_stream(used)
        decoded = self.read_stream(coded)
        assert decoded == used, "M53AcrosticLineWheel RT failed!"
        out = []
        pos = 0
        for fid, p_counts in folio_para_line_counts:
            paras = []
            for n_lines in p_counts:
                paras.append(coded[pos : pos + n_lines])
                pos += n_lines
            out.append((fid, paras))
        return out, total


def build_avoid_only_plant(real_vertical, seed=77):
    """
    Pure 1-step self-avoidance null (E12): draws each line's marker from the
    folio's empirical distribution, rejecting exact repeat c_r == c_{r-1} with
    probability 0.70 (zero plaintext, zero off-diagonal order).
    """
    rng = random.Random(seed)
    out = []
    for fid, paras in real_vertical:
        pool = [c for p in paras for c in p]
        new_paras = []
        for p in paras:
            seq = []
            for _ in p:
                c = rng.choice(pool)
                if seq and c == seq[-1] and rng.random() < 0.70:
                    for _try in range(8):
                        c2 = rng.choice(pool)
                        if c2 != seq[-1]:
                            c = c2
                            break
                seq.append(c)
            new_paras.append(seq)
        out.append((fid, new_paras))
    return out


def mi_bits_int(xs, ys, ky):
    n = len(xs)
    if n < 2:
        return 0.0
    cx = Counter(xs)
    cy = Counter(ys)
    cxy = Counter(x * ky + y for x, y in zip(xs, ys))
    logn = math.log2(n)
    mi = 0.0
    for code, c in cxy.items():
        x, y = divmod(code, ky)
        mi += c * (math.log2(c) + logn - math.log2(cx[x]) - math.log2(cy[y]))
    return mi / n


def cmi_excess(triples, n_shuf=150, seed=17):
    n = len(triples)
    if n == 0:
        return 0.0, n_shuf
    xm = {}
    ym = {}
    by_z = defaultdict(list)
    for x, y, z in triples:
        xi = xm.get(x)
        if xi is None:
            xi = len(xm)
            xm[x] = xi
        yi = ym.get(y)
        if yi is None:
            yi = len(ym)
            ym[y] = yi
        by_z[z].append((xi, yi))
    ky = max(len(ym), 1)
    groups = [([a for a, _ in ps], [b for _, b in ps]) for ps in by_z.values() if len(ps) >= 2]
    obs = sum((len(xs) / n) * mi_bits_int(xs, ys, ky) for xs, ys in groups)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        tot = 0.0
        for xs, ys in groups:
            ys_s = list(ys)
            rng.shuffle(ys_s)
            tot += (len(xs) / n) * mi_bits_int(xs, ys_s, ky)
        nulls.append(tot)
    mean_null = sum(nulls) / len(nulls)
    ge = sum(1 for v in nulls if v >= obs)
    return (obs - mean_null) * 1000.0, ge


def eval_vertical_stream(name, vertical_folios, n_shuf=150):
    """
    Evaluate vertical acrostic / stego signature across lines within paragraphs:
      - same_ratio: P(c_r == c_{r+1}) / expected within-folio
      - G1_all: I(c_r; c_{r+1} | folio) excess (mbit)
      - G1_off: I(c_r; c_{r+1} | folio) restricted to c_r != c_{r+1} (kills pure avoidance!)
      - G2_vert: I(c_{r-1}; c_{r+1} | folio, c_r) excess (mbit)
      - blind ODD->EVEN bigram gain over unigram (mbit/line)
    """
    # Restrict to top-12 symbols to keep cardinality comparable
    all_c = [c for _, ps in vertical_folios for p in ps for c in p]
    top12 = {c for c, _ in Counter(all_c).most_common(12)}

    def bc(c):
        return c if c in top12 else "_O"

    t_g1 = []
    t_off = []
    t_g2 = []
    same_obs = 0
    tot_pairs = 0
    same_exp = 0.0

    # ODD -> EVEN holdout
    odd_uni = Counter()
    odd_bi = Counter()
    odd_tri = Counter()
    even_pairs = []
    even_tris = []

    for fi, (fid, paras) in enumerate(vertical_folios):
        flat_f = [bc(c) for p in paras for c in p]
        cf = Counter(flat_f)
        nf = len(flat_f)
        p_same_f = sum((v / nf) ** 2 for v in cf.values()) if nf else 0.0
        for p in paras:
            seq = [bc(c) for c in p]
            for i in range(len(seq) - 1):
                a, b = seq[i], seq[i + 1]
                t_g1.append((a, b, fid))
                tot_pairs += 1
                same_exp += p_same_f
                if a == b:
                    same_obs += 1
                else:
                    t_off.append((a, b, fid))
                if fi % 2 == 0:
                    odd_uni[b] += 1
                    odd_bi[(a, b)] += 1
                else:
                    even_pairs.append((a, b))
            for i in range(1, len(seq) - 1):
                a, b, c = seq[i - 1], seq[i], seq[i + 1]
                t_g2.append((a, c, (fid, b)))
                if fi % 2 == 0:
                    odd_tri[(a, b, c)] += 1
                else:
                    even_tris.append((a, b, c))

    same_ratio = (same_obs / same_exp) if same_exp > 0 else 1.0
    g1, g1_p = cmi_excess(t_g1, n_shuf=n_shuf, seed=11)
    goff, goff_p = cmi_excess(t_off, n_shuf=n_shuf, seed=12)
    g2, g2_p = cmi_excess(t_g2, n_shuf=n_shuf, seed=13)

    # Smoothed ODD -> EVEN bigram gain over unigram (mbit/transition)
    V = len(set(odd_uni.keys()) | {b for _, b in even_pairs})
    tot_u = sum(odd_uni.values())
    row_bi = Counter()
    for (a, b), v in odd_bi.items():
        row_bi[a] += v
    ce_u = 0.0
    ce_b = 0.0
    alpha = 0.5
    for a, b in even_pairs:
        pu = (odd_uni[b] + alpha) / (tot_u + alpha * V)
        pb = (odd_bi[(a, b)] + alpha) / (row_bi[a] + alpha * V)
        ce_u -= math.log2(pu)
        ce_b -= math.log2(pb)
    blind_g1 = (ce_u - ce_b) / len(even_pairs) * 1000.0 if even_pairs else 0.0

    # Also blind G1 restricted strictly to off-diagonal transitions (a != b)
    ce_u_off = 0.0
    ce_b_off = 0.0
    n_off_ev = 0
    row_bi_off = Counter()
    for (a, b), v in odd_bi.items():
        if a != b:
            row_bi_off[a] += v
    for a, b in even_pairs:
        if a == b:
            continue
        n_off_ev += 1
        pu = (odd_uni[b] + alpha) / (tot_u - odd_uni[a] + alpha * max(V - 1, 1))
        pb = (odd_bi[(a, b)] + alpha) / (row_bi_off[a] + alpha * max(V - 1, 1))
        ce_u_off -= math.log2(pu)
        ce_b_off -= math.log2(pb)
    blind_off = (ce_u_off - ce_b_off) / n_off_ev * 1000.0 if n_off_ev else 0.0

    return {
        "name": name, "N": tot_pairs, "same_r": same_ratio,
        "g1": g1, "g1_p": g1_p, "goff": goff, "goff_p": goff_p,
        "g2": g2, "g2_p": g2_p, "blind_g1": blind_g1, "blind_off": blind_off,
    }


def extract_voynich_verticals(reading):
    pages = harness.load_b(reading)
    all_words = Counter(
        w for paras in pages.values() for para in paras for pl in para for w in pl.words
    )
    streams = {
        "W0_FIRST": [],
        "W0_FIRST_BODY": [],
        "W0_P1": [],
        "WLAST_CHAR": [],
        "WLAST_E": [],
        "FIRST_GAL": [],
    }
    counts = []
    for fid, paras in pages.items():
        p_counts = []
        per_s = {k: [] for k in streams}
        for para in paras:
            lines = [list(pl.words) for pl in para if pl.words]
            if not lines:
                continue
            p_counts.append(len(lines))
            per_s["W0_FIRST"].append([ln[0][0] for ln in lines])
            if len(lines) >= 4:
                per_s["W0_FIRST_BODY"].append([ln[0][0] for ln in lines[2:]])
            p1_seq = []
            for ln in lines:
                w0 = ln[0]
                if len(w0) >= 3 and all_words[w0[1:]] >= 2:
                    p1_seq.append(w0[0])
                else:
                    p1_seq.append("_NO")
            per_s["W0_P1"].append(p1_seq)
            per_s["WLAST_CHAR"].append([ln[-1][-1] for ln in lines])
            per_s["WLAST_E"].append([extract_end(ln[-1]) for ln in lines])
            per_s["FIRST_GAL"].append([first_gallows(ln) for ln in lines])
        if p_counts:
            counts.append((fid, p_counts))
            for k in streams:
                streams[k].append((fid, per_s[k]))
    return streams, counts


def dissect_first_line(reading):
    """
    Dissect the FIRST_LINE vs BODY vocabulary gap from M39/M50 under 4 views:
      1. raw [COL] (keep p/f as P)
      2. pf -> K (P32a: ornamental substitute for k/t)
      3. pf -> '' (P32b: ornamental insertion)
      4. exclude all p/f-bearing words from BOTH FIRST and BODY
    """
    pages = harness.load_b(reading)
    all_c = Counter(w for paras in pages.values() for para in paras for pl in para for w in pl.words)

    def pair_match(a_list, b_list):
        if not a_list or not b_list:
            return 0.0
        ca = Counter(a_list)
        cb = Counter(b_list)
        na = len(a_list)
        nb = len(b_list)
        return sum(ca[k] * cb[k] for k in ca.keys() & cb.keys()) / (na * nb) * 100.0

    def same_set_match(arr):
        n = len(arr)
        if n < 2:
            return 0.0
        c = Counter(arr)
        return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) * 100.0

    # Collect per-paragraph interior words (w1..w_{-2}) for multi-line paragraphs (>=3 lines)
    pf_first = 0
    tot_first = 0
    pf_body = 0
    tot_body = 0
    hap_first = 0
    hap_first_nopf = 0
    tot_first_nopf = 0
    hap_body = 0
    hap_body_nopf = 0
    tot_body_nopf = 0

    # Structural comparisons on FIRST_NO_PF vs BODY_NO_PF
    lens_f = []
    lens_b = []
    bench_f = 0
    bench_b = 0
    end_y_f = 0
    end_y_b = 0
    end_aiin_f = 0
    end_aiin_b = 0

    mode_res = {}
    for mode in ("keep", "to_K", "drop", "no_pf"):
        fb_same = []
        bb_same = []
        bb_diff = []
        for fid, paras in pages.items():
            folio_bodies = []
            for para in paras:
                lines = [list(pl.words) for pl in para if pl.words]
                if len(lines) < 3:
                    continue
                f_words = lines[0][1:-1] if len(lines[0]) >= 3 else []
                b_words = [w for ln in lines[1:] for w in (ln[1:-1] if len(ln) >= 3 else [])]
                if mode == "keep":
                    for w in f_words:
                        tot_first += 1
                        has_pf = ("p" in w or "f" in w)
                        if has_pf:
                            pf_first += 1
                        else:
                            tot_first_nopf += 1
                            lens_f.append(len(w))
                            if "ch" in w or "sh" in w:
                                bench_f += 1
                            if w.endswith("y"):
                                end_y_f += 1
                            if w.endswith("aiin") or w.endswith("ain"):
                                end_aiin_f += 1
                            if all_c[w] == 1:
                                hap_first_nopf += 1
                        if all_c[w] == 1:
                            hap_first += 1
                    for w in b_words:
                        tot_body += 1
                        has_pf = ("p" in w or "f" in w)
                        if has_pf:
                            pf_body += 1
                        else:
                            tot_body_nopf += 1
                            lens_b.append(len(w))
                            if "ch" in w or "sh" in w:
                                bench_b += 1
                            if w.endswith("y"):
                                end_y_b += 1
                            if w.endswith("aiin") or w.endswith("ain"):
                                end_aiin_b += 1
                            if all_c[w] == 1:
                                hap_body_nopf += 1
                        if all_c[w] == 1:
                            hap_body += 1

                if mode == "no_pf":
                    fc = [parse_voynich_col(w, "keep") for w in f_words if "p" not in w and "f" not in w]
                    bc = [parse_voynich_col(w, "keep") for w in b_words if "p" not in w and "f" not in w]
                else:
                    fc = [parse_voynich_col(w, mode) for w in f_words]
                    bc = [parse_voynich_col(w, mode) for w in b_words]

                if len(fc) >= 2 and len(bc) >= 5:
                    fb_same.append(pair_match(fc, bc))
                    bb_same.append(same_set_match(bc))
                    folio_bodies.append(bc)
            for i in range(len(folio_bodies)):
                for j in range(i + 1, len(folio_bodies)):
                    bb_diff.append(pair_match(folio_bodies[i], folio_bodies[j]))
        mode_res[mode] = (
            sum(fb_same) / len(fb_same),
            sum(bb_diff) / len(bb_diff),
            sum(bb_same) / len(bb_same),
        )

    return {
        "pf_first": pf_first / tot_first * 100.0,
        "pf_body": pf_body / tot_body * 100.0,
        "hap_first": hap_first / tot_first * 100.0,
        "hap_first_nopf": hap_first_nopf / tot_first_nopf * 100.0,
        "hap_body": hap_body / tot_body * 100.0,
        "hap_body_nopf": hap_body_nopf / tot_body_nopf * 100.0,
        "len_f": sum(lens_f) / len(lens_f),
        "len_b": sum(lens_b) / len(lens_b),
        "bench_f": bench_f / tot_first_nopf * 100.0,
        "bench_b": bench_b / tot_body_nopf * 100.0,
        "y_f": end_y_f / tot_first_nopf * 100.0,
        "y_b": end_y_b / tot_body_nopf * 100.0,
        "aiin_f": end_aiin_f / tot_first_nopf * 100.0,
        "aiin_b": end_aiin_b / tot_body_nopf * 100.0,
        "modes": mode_res,
    }


def main():
    print("=== M53: Vertical Line-Level Acrostic/Stego & FIRST_LINE Dissection ===")
    zl_streams, counts = extract_voynich_verticals("zl")
    it_streams, _ = extract_voynich_verticals("it")

    lat_chars = load_latin_chars(5000)
    plant_17, n17 = M53AcrosticLineWheel(17).build_and_verify(lat_chars, counts)
    plant_8, n8 = M53AcrosticLineWheel(8).build_and_verify(lat_chars, counts)
    plant_avoid = build_avoid_only_plant(zl_streams["W0_FIRST"], seed=77)
    print(f"Round-trip 100% PASS: PLANT_ACRO_17={n17} lines, PLANT_ACRO_8={n8} lines")

    print("\n--- TABLE 1: Vertical Stego / Acrostic Test (150x within-folio shuffle; off-diag kills pure avoidance) ---")
    print(f"{'Stream':<18} {'N':>5} {'SameR':>6} | {'G1_all':>8} {'p':>6} | {'G1_off':>8} {'p':>6} | {'G2_vert':>8} {'p':>6} | {'BlindG1':>8} {'BlindOff':>8}")
    for lbl, st in [
        ("PLANT_ACRO_17", plant_17),
        ("PLANT_ACRO_8", plant_8),
        ("PLANT_AVOID_ONLY", plant_avoid),
        ("ZL_W0_FIRST", zl_streams["W0_FIRST"]),
        ("IT_W0_FIRST", it_streams["W0_FIRST"]),
        ("ZL_W0_FIRST_BODY", zl_streams["W0_FIRST_BODY"]),
        ("IT_W0_FIRST_BODY", it_streams["W0_FIRST_BODY"]),
        ("ZL_W0_P1", zl_streams["W0_P1"]),
        ("IT_W0_P1", it_streams["W0_P1"]),
        ("ZL_WLAST_CHAR", zl_streams["WLAST_CHAR"]),
        ("IT_WLAST_CHAR", it_streams["WLAST_CHAR"]),
        ("ZL_WLAST_E", zl_streams["WLAST_E"]),
        ("IT_WLAST_E", it_streams["WLAST_E"]),
        ("ZL_FIRST_GAL", zl_streams["FIRST_GAL"]),
        ("IT_FIRST_GAL", it_streams["FIRST_GAL"]),
    ]:
        r = eval_vertical_stream(lbl, st, n_shuf=150)
        print(
            f"{r['name']:<18} {r['N']:>5} {r['same_r']:>6.2f} | "
            f"{r['g1']:>+8.1f} {r['g1_p']:>3}/150 | "
            f"{r['goff']:>+8.1f} {r['goff_p']:>3}/150 | "
            f"{r['g2']:>+8.1f} {r['g2_p']:>3}/150 | "
            f"{r['blind_g1']:>+8.1f} {r['blind_off']:>+8.1f}"
        )

    print("\n--- TABLE 2: Dissection of FIRST_LINE vs BODY interior words (w1..w_{-2}) ---")
    for rd in ("zl", "it"):
        d = dissect_first_line(rd)
        print(
            f"  {rd.upper()}: p/f share FIRST={d['pf_first']:.1f}% vs BODY={d['pf_body']:.1f}% | "
            f"Hapax FIRST={d['hap_first']:.1f}% (no_pf={d['hap_first_nopf']:.1f}%) vs "
            f"BODY={d['hap_body']:.1f}% (no_pf={d['hap_body_nopf']:.1f}%)"
        )
        print(
            f"      no_pf profile: len {d['len_f']:.2f} vs {d['len_b']:.2f}, "
            f"bench {d['bench_f']:.1f}% vs {d['bench_b']:.1f}%, "
            f"-y {d['y_f']:.1f}% vs {d['y_b']:.1f}%, "
            f"-aiin {d['aiin_f']:.1f}% vs {d['aiin_b']:.1f}%"
        )
        for mode, (fb, bd, bs) in d["modes"].items():
            print(f"      mode={mode:<6}: FIRST<->BODY={fb:.2f}% | DIFF_PARA={bd:.2f}% | BODY<->BODY={bs:.2f}% (gap={fb - bs:+.2f}pp)")


if __name__ == "__main__":
    main()
