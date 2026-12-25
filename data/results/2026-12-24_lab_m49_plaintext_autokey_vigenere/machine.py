"""
M49: Plaintext-Autokey with line reset (w_t = Enc(p_t, h(p_{t-1}))) and
Periodic Vigenere/Alberti with line reset (P = 2..8) vs Currier B (ZL + IT).

Closes the last two unmeasured 15th-century polyalphabetic cipher families:
1. Plaintext-Autokey: escapes M41 (ciphertext-autokey) on line interior,
   but MUST leave a sharp line-start lock at (w0, w1, w2) because K_0 is fixed.
2. Periodic Vigenere/Alberti (P = 2..8): escapes M35 marginal col->E tests when
   each column permutes the same vocabulary, but MUST leave a phase-locked
   SamePhasePair(P) peak on pure line interiors (w1..w_{-2}).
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


def load_latin_words(max_words=32000):
    words = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        txt = txt.replace("v", "u").replace("j", "i")
        for w in re.findall(r"[a-z]+", txt):
            words.append(w)
            if len(words) >= max_words:
                return words
    return words


def split_latin_syllables(words, max_syls=32000):
    vowels = set("aeiouy")
    syls = []
    for w in words:
        i = 0
        n = len(w)
        while i < n:
            start = i
            while i < n and w[i] not in vowels:
                i += 1
            while i < n and w[i] in vowels:
                i += 1
            if i < n:
                c_start = i
                while i < n and w[i] not in vowels:
                    i += 1
                if i < n and i - c_start >= 2:
                    i = c_start + 1
                elif i < n:
                    i = c_start
            s = w[start:i]
            if s:
                syls.append(s)
                if len(syls) >= max_syls:
                    return syls
    return syls


def parse_voynich_col(w):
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
    s = re.sub(r"c[ktpf]h", "CH", rest)
    s = s.replace("sh", "CH").replace("ch", "CH")
    s = s.replace("t", "K").replace("k", "K")
    s = s.replace("f", "P").replace("p", "P")
    s = re.sub(r"e+", "e", s)
    s = re.sub(r"i+", "i", s)
    s = s.replace("ol", "AL").replace("al", "AL").replace("or", "AR").replace("ar", "AR")
    return s


def load_voynich_folios(reading):
    pages = harness.load_b(reading)
    f_surf = []
    f_col = []
    shape = []
    for fid, paras in pages.items():
        l_surf = []
        l_col = []
        l_lens = []
        for para in paras:
            for pl in para:
                if pl.words:
                    l_surf.append(list(pl.words))
                    l_col.append([parse_voynich_col(w) for w in pl.words])
                    l_lens.append(len(pl.words))
        if l_surf:
            f_surf.append((fid, l_surf))
            f_col.append((fid, l_col))
            shape.append((fid, l_lens))
    return f_surf, f_col, shape


def pack_to_lines(tokens, shape):
    out = []
    pos = 0
    n = len(tokens)
    for fid, lens in shape:
        lines = []
        for L in lens:
            if pos + L > n:
                pos = 0
            lines.append(tokens[pos : pos + L])
            pos += L
        out.append((fid, lines))
    return out


class PlaintextAutokeyWheel:
    """
    Reversible Plaintext-Autokey wheel with line reset:
      w_0 = Enc(p_0, K_0 = 0)
      w_t = Enc(p_t, key = h(p_{t-1}) mod K)
    100% reversible from line start without any hidden state across lines.
    """

    def __init__(self, vocab, k_keys=6, seed=42):
        self.vocab = sorted(set(vocab))
        self.w_to_i = {w: i for i, w in enumerate(self.vocab)}
        self.k_keys = k_keys
        rng = random.Random(seed)
        self.perms = []
        self.invs = []
        for _ in range(k_keys):
            p = list(range(len(self.vocab)))
            rng.shuffle(p)
            inv = [0] * len(p)
            for i, v in enumerate(p):
                inv[v] = i
            self.perms.append(p)
            self.invs.append(inv)
        # Fixed key selector h(p_idx) in 0..K-1
        self.key_of = [rng.randrange(k_keys) for _ in range(len(self.vocab))]

    def write_line(self, words):
        out = []
        k = 0
        for w in words:
            pi = self.w_to_i[w]
            ci = self.perms[k][pi]
            out.append(self.vocab[ci])
            k = self.key_of[pi]
        return out

    def read_line(self, coded):
        out = []
        k = 0
        for c in coded:
            ci = self.w_to_i[c]
            pi = self.invs[k][ci]
            out.append(self.vocab[pi])
            k = self.key_of[pi]
        return out

    def encode_folios(self, folios):
        out = []
        n_lines = 0
        for fid, lines in folios:
            el = []
            for ln in lines:
                c = self.write_line(ln)
                assert self.read_line(c) == ln
                el.append(c)
                n_lines += 1
            out.append((fid, el))
        return out, n_lines


class PeriodicVigenereWheel:
    """
    Reversible Periodic Vigenere/Alberti wheel with period P and line reset:
      w_t = Enc(p_t, key = t mod P)
    Each column permutes the exact same vocabulary (escapes simple marginal tests).
    """

    def __init__(self, vocab, period=5, seed=42):
        self.vocab = sorted(set(vocab))
        self.w_to_i = {w: i for i, w in enumerate(self.vocab)}
        self.period = period
        rng = random.Random(seed)
        self.perms = []
        self.invs = []
        for _ in range(period):
            p = list(range(len(self.vocab)))
            rng.shuffle(p)
            inv = [0] * len(p)
            for i, v in enumerate(p):
                inv[v] = i
            self.perms.append(p)
            self.invs.append(inv)

    def write_line(self, words):
        out = []
        for idx, w in enumerate(words):
            k = idx % self.period
            out.append(self.vocab[self.perms[k][self.w_to_i[w]]])
        return out

    def read_line(self, coded):
        out = []
        for idx, c in enumerate(coded):
            k = idx % self.period
            out.append(self.vocab[self.invs[k][self.w_to_i[c]]])
        return out

    def encode_folios(self, folios):
        out = []
        n_lines = 0
        for fid, lines in folios:
            el = []
            for ln in lines:
                c = self.write_line(ln)
                assert self.read_line(c) == ln
                el.append(c)
                n_lines += 1
            out.append((fid, el))
        return out, n_lines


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


def cmi_excess(triples, n_shuf=40, seed=17):
    n = len(triples)
    if n == 0:
        return 0.0, n_shuf
    x_map = {}
    y_map = {}
    by_z = defaultdict(list)
    for x, y, z in triples:
        xi = x_map.get(x)
        if xi is None:
            xi = len(x_map)
            x_map[x] = xi
        yi = y_map.get(y)
        if yi is None:
            yi = len(y_map)
            y_map[y] = yi
        by_z[z].append((xi, yi))
    ky = max(len(y_map), 1)
    groups = [
        ([a for a, _ in ps], [b for _, b in ps])
        for ps in by_z.values()
        if len(ps) >= 2
    ]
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


def pos_pair_f5_excess(folios, pos_idx, n_shuf=40, seed=31):
    """
    F5_distinct (A!=B) token% for pairs (ln[pos_idx], ln[pos_idx+1]) across lines,
    compared against within-folio shuffling of ln[pos_idx+1] across lines.
    """
    by_folio = defaultdict(list)
    for fid, lines in folios:
        for ln in lines:
            if len(ln) >= pos_idx + 3:
                by_folio[fid].append((ln[pos_idx], ln[pos_idx + 1]))

    def rate(pairs):
        bgs = [(a, b) for a, b in pairs if a != b]
        if not bgs:
            return 0.0
        c = Counter(bgs)
        return sum(v for v in c.values() if v >= 2) / len(bgs) * 100.0

    all_pairs = [p for ps in by_folio.values() for p in ps]
    obs = rate(all_pairs)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        shuf_pairs = []
        for ps in by_folio.values():
            xs = [a for a, _ in ps]
            ys = [b for _, b in ps]
            rng.shuffle(ys)
            shuf_pairs.extend(zip(xs, ys))
        nulls.append(rate(shuf_pairs))
    mean_null = sum(nulls) / len(nulls)
    ge = sum(1 for v in nulls if v >= obs)
    return obs, obs - mean_null, ge


def test_plaintext_autokey_lock(name, folios, n_shuf=40):
    """
    Line-start lock test: compare (w0->w1) vs interior (w3->w4) on:
      - F5_distinct excess at pos 0 vs pos 3
      - CMI I(w0; w1 | folio) vs I(w3; w4 | folio) (top-20 buckets)
      - 3-gram synergy SYN_start = I(w0; w2 | folio, w1) vs SYN_mid = I(w2; w4 | folio, w3)
    """
    all_w = [w for _, lines in folios for ln in lines for w in ln]
    top20 = {w for w, _ in Counter(all_w).most_common(20)}

    def b20(w):
        return w if w in top20 else "_O"

    f5_0_obs, f5_0_exc, f5_0_p = pos_pair_f5_excess(folios, 0, n_shuf=n_shuf, seed=11)
    f5_3_obs, f5_3_exc, f5_3_p = pos_pair_f5_excess(folios, 3, n_shuf=n_shuf, seed=12)

    mi0_tri = []
    mi3_tri = []
    syn0_tri = []
    syn2_tri = []
    for fid, lines in folios:
        for ln in lines:
            if len(ln) >= 6:
                mi0_tri.append((b20(ln[0]), b20(ln[1]), fid))
                mi3_tri.append((b20(ln[3]), b20(ln[4]), fid))
                syn0_tri.append((b20(ln[0]), b20(ln[2]), (fid, b20(ln[1]))))
                syn2_tri.append((b20(ln[2]), b20(ln[4]), (fid, b20(ln[3]))))

    mi0, mi0_p = cmi_excess(mi0_tri, n_shuf=n_shuf, seed=13)
    mi3, mi3_p = cmi_excess(mi3_tri, n_shuf=n_shuf, seed=14)
    syn0, syn0_p = cmi_excess(syn0_tri, n_shuf=n_shuf, seed=15)
    syn2, syn2_p = cmi_excess(syn2_tri, n_shuf=n_shuf, seed=16)

    return {
        "name": name,
        "f5_0": f5_0_exc, "f5_0_p": f5_0_p,
        "f5_3": f5_3_exc, "f5_3_p": f5_3_p,
        "mi0": mi0, "mi0_p": mi0_p,
        "mi3": mi3, "mi3_p": mi3_p,
        "syn0": syn0, "syn0_p": syn0_p,
        "syn2": syn2, "syn2_p": syn2_p,
    }


def test_periodic_vigenere_phases(name, folios, periods=(2, 3, 4, 5, 6, 7, 8), n_shuf=40):
    """
    Phase-locked SamePhasePair(P) test strictly on pure line interiors
    (1 <= idx <= L - 3, excluding w0 and w_{-1} margin artifacts!).
    Measures how much more often two occurrences of the same distinct bigram
    (w_t, w_{t+1}) share the same (idx mod P) compared to shuffling line offsets.
    """
    # Collect (line_id, idx, pair) for interior distinct bigrams
    entries = []
    line_id = 0
    for _, lines in folios:
        for ln in lines:
            L = len(ln)
            for idx in range(1, L - 2):
                a, b = ln[idx], ln[idx + 1]
                if a != b:
                    entries.append((line_id, idx, (a, b)))
            line_id += 1

    by_pair = defaultdict(list)
    for e_idx, (_, _, pair) in enumerate(entries):
        by_pair[pair].append(e_idx)
    rep_groups = [g for g in by_pair.values() if len(g) >= 2]
    tot = sum(len(g) * (len(g) - 1) // 2 for g in rep_groups)
    n_lines = line_id

    results = {}
    for P in periods:
        if tot == 0:
            results[P] = (0.0, n_shuf)
            continue

        def rate(line_shifts):
            same = 0
            for g in rep_groups:
                if len(g) == 2:
                    l1, i1, _ = entries[g[0]]
                    l2, i2, _ = entries[g[1]]
                    if (i1 + line_shifts[l1]) % P == (i2 + line_shifts[l2]) % P:
                        same += 1
                else:
                    c = Counter((entries[k][1] + line_shifts[entries[k][0]]) % P for k in g)
                    for v in c.values():
                        if v >= 2:
                            same += v * (v - 1) // 2
            return same / tot * 100.0

        zero_shifts = [0] * n_lines
        obs = rate(zero_shifts)
        rng = random.Random(100 + P)
        nulls = []
        for _ in range(n_shuf):
            sh = [rng.randrange(P) for _ in range(n_lines)]
            nulls.append(rate(sh))
        mean_null = sum(nulls) / len(nulls)
        ge = sum(1 for v in nulls if v >= obs)
        results[P] = (obs - mean_null, ge)
    return results


def main():
    print("=== M49: Plaintext-Autokey & Periodic Vigenere/Alberti (P=2..8) with line reset ===")
    zl_surf, zl_col, shape = load_voynich_folios("zl")
    it_surf, it_col, _ = load_voynich_folios("it")

    lat_words = load_latin_words(30000)
    lat_syls = split_latin_syllables(lat_words, max_syls=30000)
    flat_c = [FOLD17_MAP[c] for w in lat_words for c in w if c in FOLD17_MAP]
    lat_char2 = [f"{flat_c[i]:02d}_{flat_c[i + 1]:02d}" for i in range(0, min(len(flat_c) - 1, 56000), 2)]

    f_char2 = pack_to_lines(lat_char2, shape)
    f_syl = pack_to_lines(lat_syls, shape)
    f_word = pack_to_lines(lat_words, shape)

    pa1_c2, n1 = PlaintextAutokeyWheel(lat_char2, k_keys=6, seed=101).encode_folios(f_char2)
    pa2_syl, n2 = PlaintextAutokeyWheel(lat_syls, k_keys=6, seed=102).encode_folios(f_syl)
    pa3_word, n3 = PlaintextAutokeyWheel(lat_words, k_keys=6, seed=103).encode_folios(f_word)
    vig3_syl, n4 = PeriodicVigenereWheel(lat_syls, period=3, seed=201).encode_folios(f_syl)
    vig4_c2, n5 = PeriodicVigenereWheel(lat_char2, period=4, seed=202).encode_folios(f_char2)
    vig5_word, n6 = PeriodicVigenereWheel(lat_words, period=5, seed=203).encode_folios(f_word)
    print(f"Round-trip 100% PASS: PA1={n1}, PA2={n2}, PA3={n3}, VIG3={n4}, VIG4={n5}, VIG5={n6} lines")

    # Within-folio line-position-preserving null of Currier B ZL
    rng = random.Random(777)
    shuf_b = []
    for fid, lines in zl_col:
        flat = [w for ln in lines for w in ln]
        rng.shuffle(flat)
        pos = 0
        sl = []
        for ln in lines:
            sl.append(flat[pos : pos + len(ln)])
            pos += len(ln)
        shuf_b.append((fid, sl))

    print("\n--- TABLE 1: Plaintext-Autokey Line-Start Lock (pos 0->1 vs interior pos 3->4, 40x within-folio shuffle) ---")
    print(f"{'Dataset':<17} | {'dF5(0->1)':>9} {'p':>5} {'dF5(3->4)':>9} {'p':>5} | {'MI(0->1)':>8} {'MI(3->4)':>8} | {'SYN(0;2|1)':>10} {'SYN(2;4|3)':>10}")
    for lbl, data in [
        ("PA1_CHAR2_6K", pa1_c2),
        ("PA2_SYL_6K", pa2_syl),
        ("PA3_WORD_6K", pa3_word),
        ("SHUF_B_NULL", shuf_b),
        ("CURRIER_B_ZL_SURF", zl_surf),
        ("CURRIER_B_IT_SURF", it_surf),
        ("CURRIER_B_ZL_COL", zl_col),
        ("CURRIER_B_IT_COL", it_col),
    ]:
        r = test_plaintext_autokey_lock(lbl, data, n_shuf=40)
        print(
            f"{r['name']:<17} | {r['f5_0']:>+8.2f}p {r['f5_0_p']:>2}/40 {r['f5_3']:>+8.2f}p {r['f5_3_p']:>2}/40 | "
            f"{r['mi0']:>+8.1f} {r['mi3']:>+8.1f} | {r['syn0']:>+7.1f}({r['syn0_p']:>2}) {r['syn2']:>+7.1f}({r['syn2_p']:>2})"
        )

    print("\n--- TABLE 2: Periodic Vigenere/Alberti Phase-Locked SamePhasePair(P=2..8) on pure line interiors (w1..w_{-2}) ---")
    periods = (2, 3, 4, 5, 6, 7, 8)
    hdr = " ".join(f"{'P=' + str(p):>11}" for p in periods)
    print(f"{'Dataset':<17} | {hdr}")
    for lbl, data in [
        ("VIG3_SYL", vig3_syl),
        ("VIG4_CHAR2", vig4_c2),
        ("VIG5_WORD", vig5_word),
        ("SHUF_B_NULL", shuf_b),
        ("CURRIER_B_ZL_SURF", zl_surf),
        ("CURRIER_B_IT_SURF", it_surf),
        ("CURRIER_B_ZL_COL", zl_col),
        ("CURRIER_B_IT_COL", it_col),
    ]:
        res = test_periodic_vigenere_phases(lbl, data, periods=periods, n_shuf=40)
        cols = " ".join(f"{res[p][0]:>+6.2f}({res[p][1]:>2})" for p in periods)
        print(f"{lbl:<17} | {cols}")


if __name__ == "__main__":
    main()
