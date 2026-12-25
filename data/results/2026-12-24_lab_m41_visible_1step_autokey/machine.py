"""
M41: Visible-key 1-step wheel / autokey machines w_t = Enc(p_t, s_{t-1})
(zero cumulative state past lag 1, 100% reversible from visible parchment).

Tests whether 1-step visible-key switching can suppress natural-language
F5_typ to 0 while remaining detectable via 3-gram decryption synergy
I(s_{t-1}; M_{t+1} | folio, M_t, E_t), I(s_{t-1}; E_{t+1} | folio, M_t, E_t),
and same-key bigram enrichment on Currier B (ZL + IT).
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
VOY_M17 = [
    "k", "t", "ch", "sh", "ke", "te", "che", "she",
    "kee", "tee", "d", "l", "r", "s", "ckh", "cth", "p",
]
VOY_E17 = [
    "edy", "dy", "aiin", "ol", "ar", "al", "or", "y",
    "ain", "eey", "am", "in", "o", "s", "l", "r", "n",
]
M17_IDX = {v: i for i, v in enumerate(VOY_M17)}
E17_IDX = {v: i for i, v in enumerate(VOY_E17)}

FOLD17_MAP = {
    "a": 0, "b": 1, "c": 2, "q": 2, "k": 2, "d": 3, "e": 4, "f": 5, "v": 16,
    "g": 6, "h": 6, "i": 7, "j": 7, "y": 7, "l": 8, "m": 9, "n": 10,
    "o": 11, "p": 12, "r": 13, "s": 14, "x": 14, "z": 14, "t": 15, "u": 16, "w": 16,
}
FOLD17_ALPHA = "abcdefgilmnoprstu"


def load_latin_words(max_words=24000):
    words = []
    for name in (
        "latin_herbarium_egerton747.txt",
        "latin_trotula.txt",
        "latin_viterbo_de_balneis.txt",
    ):
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        for w in re.findall(r"[a-z]+", txt):
            words.append(w)
            if len(words) >= max_words:
                return words
    return words


def split_latin_syllables(words, max_syls=24000):
    """
    Deterministic reversible syllabification of Latin words into (onset, rhyme).
    """
    vowels = set("aeiouy")
    syls = []
    for w in words:
        w = w.replace("v", "u").replace("j", "i")
        i = 0
        n = len(w)
        while i < n:
            start = i
            while i < n and w[i] not in vowels:
                i += 1
            v_start = i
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
            syl = w[start:i]
            if syl:
                syls.append(syl)
                if len(syls) >= max_syls:
                    return syls
    return syls


def make_folios(seq, line_len=9, lines_per_folio=105):
    folios = []
    per_f = line_len * lines_per_folio
    for fi in range(0, len(seq), per_f):
        chunk = seq[fi : fi + per_f]
        if len(chunk) < line_len * 10:
            break
        lines = [
            chunk[i : i + line_len]
            for i in range(0, len(chunk) - line_len + 1, line_len)
        ]
        folios.append((f"F{len(folios):02d}", lines))
    return folios


def seam_p_from_e(e_tok):
    if e_tok in ("edy", "dy", "y", "eey"):
        return "qo"
    if e_tok in ("ar", "al", "or", "ol", "r", "l"):
        return "o"
    if e_tok in ("aiin", "ain", "in", "am"):
        return "d"
    return ""


class AK1Char2Wheel:
    """
    1-step visible-key 17-slot Alberti wheel encoding 2 folded17 Latin letters
    per word: M_t = (c1 + idx(E_{t-1})) mod 17, E_t = (c2 + idx(E_{t-1})) mod 17.
    Zero cumulative state past lag 1; 100% reversible from visible parchment.
    """

    def __init__(self, key_mod=8):
        self.key_mod = key_mod

    def _key(self, prev_e_idx):
        return (prev_e_idx % self.key_mod) * 2

    def write_line(self, pairs):
        out = []
        prev_e_idx = 0
        for c1, c2 in pairs:
            shift = self._key(prev_e_idx)
            m_i = (c1 + shift) % 17
            e_i = (c2 + shift) % 17
            p = seam_p_from_e(VOY_E17[prev_e_idx]) if out else ""
            out.append((p + VOY_M17[m_i] + VOY_E17[e_i], p, VOY_M17[m_i], VOY_E17[e_i]))
            prev_e_idx = e_i
        return out

    def read_line(self, coded):
        out = []
        prev_e_idx = 0
        for _, _, m_tok, e_tok in coded:
            shift = self._key(prev_e_idx)
            m_i = M17_IDX[m_tok]
            e_i = E17_IDX[e_tok]
            c1 = (m_i - shift) % 17
            c2 = (e_i - shift) % 17
            out.append((c1, c2))
            prev_e_idx = e_i
        return out


class AK2PermTableWheel:
    """
    1-step visible-key K-table permutation wheel for syllables or whole words.

    Maps each plaintext token into a (M_id, E_id) pair, then applies a
    reversible permutation of M_id (and optionally E_id) selected SOLELY by
    the visible previous word's E_{t-1} bucket (0..K-1).
    """

    def __init__(self, vocab_m, vocab_e, k_keys=6, permute_e=False, seed=42):
        self.vocab_m = list(vocab_m)
        self.vocab_e = list(vocab_e)
        self.m_to_i = {m: i for i, m in enumerate(self.vocab_m)}
        self.e_to_i = {e: i for i, e in enumerate(self.vocab_e)}
        self.k_keys = k_keys
        self.permute_e = permute_e
        rng = random.Random(seed)
        self.m_perms = []
        self.m_inv = []
        self.e_perms = []
        self.e_inv = []
        for _ in range(k_keys):
            pm = list(range(len(self.vocab_m)))
            rng.shuffle(pm)
            im = [0] * len(pm)
            for idx, v in enumerate(pm):
                im[v] = idx
            self.m_perms.append(pm)
            self.m_inv.append(im)

            pe = list(range(len(self.vocab_e)))
            if permute_e:
                rng.shuffle(pe)
            ie = [0] * len(pe)
            for idx, v in enumerate(pe):
                ie[v] = idx
            self.e_perms.append(pe)
            self.e_inv.append(ie)

    def _key_from_e(self, e_idx):
        return e_idx % self.k_keys

    def write_line(self, me_pairs):
        out = []
        prev_e_idx = 0
        for m_plain, e_plain in me_pairs:
            k = self._key_from_e(prev_e_idx)
            mi = self.m_perms[k][self.m_to_i[m_plain]]
            ei = self.e_perms[k][self.e_to_i[e_plain]]
            m_tok = self.vocab_m[mi]
            e_tok = self.vocab_e[ei]
            p_tok = seam_p_from_e(VOY_E17[prev_e_idx % 17]) if out else ""
            out.append((f"{p_tok}{m_tok}{e_tok}", p_tok, m_tok, e_tok))
            prev_e_idx = ei
        return out

    def read_line(self, coded):
        out = []
        prev_e_idx = 0
        for _, _, m_tok, e_tok in coded:
            k = self._key_from_e(prev_e_idx)
            mi_c = self.m_to_i[m_tok]
            ei_c = self.e_to_i[e_tok]
            m_plain = self.vocab_m[self.m_inv[k][mi_c]]
            e_plain = self.vocab_e[self.e_inv[k][ei_c]]
            out.append((m_plain, e_plain))
            prev_e_idx = ei_c
        return out


def parse_voynich_pme(w):
    p = ""
    rest = w
    for pref in ("qok", "qot", "qol", "qo", "ok", "ot", "ol", "or", "al", "ar", "y", "d", "s", "l", "o"):
        if rest.startswith(pref) and len(rest) > len(pref):
            if pref in ("qok", "qot"):
                p, rest = "qo", rest[2:]
            elif pref in ("ok", "ot"):
                p, rest = "o", rest[1:]
            else:
                p, rest = pref, rest[len(pref) :]
            break
    e = ""
    for suf in ("eedy", "edy", "eey", "aiin", "aiir", "ain", "air", "dy", "ey", "ol", "al", "or", "ar", "am", "in", "y", "n", "r", "l", "m"):
        if rest.endswith(suf) and len(rest) > len(suf):
            e, rest = suf, rest[: -len(suf)]
            break
    if not e and rest:
        e = rest[-1]
        rest = rest[:-1]
    return p, rest, e


def bench_class(w):
    if re.search(r"c[ktpf]h", w):
        return "CXH"
    if "sh" in w:
        return "SH"
    if "ch" in w:
        return "CH"
    return "NONE"


def voynich_folios(reading):
    pages = harness.load_b(reading)
    out = []
    for fid, paras in pages.items():
        lines = []
        for para in paras:
            for pl in para:
                row = []
                for w in pl.words:
                    p, m, e = parse_voynich_pme(w)
                    row.append((w, p, m, e))
                if row:
                    lines.append(row)
        out.append((fid, lines))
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


def cmi_excess(triples, n_shuf=40, seed=17):
    """
    Excess I(X; Y | Z) above within-Z shuffled Y in millibits, plus p-count.
    """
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


def same_key_pair_enrichment(quads_fid_k_ab, n_shuf=40, seed=29):
    """
    Given (fid, key_{t-1}, pair=(w_t, w_{t+1})), measure how much more often two
    occurrences of the SAME pair (w_t, w_{t+1}) share the SAME key_{t-1}
    compared to shuffling key_{t-1} WITHIN EACH FOLIO (eliminates H5 page weather).
    """
    k_map = {}
    ks = []
    by_folio = defaultdict(list)
    by_pair = defaultdict(list)
    for idx, (fid, k, pair) in enumerate(quads_fid_k_ab):
        ki = k_map.get(k)
        if ki is None:
            ki = len(k_map)
            k_map[k] = ki
        ks.append(ki)
        by_folio[fid].append(idx)
        by_pair[pair].append(idx)
    rep_groups = [idxs for idxs in by_pair.values() if len(idxs) >= 2]
    tot = sum(len(g) * (len(g) - 1) // 2 for g in rep_groups)
    if tot == 0:
        return 0.0, 0.0, n_shuf

    def rate(arr):
        same = 0
        for g in rep_groups:
            if len(g) == 2:
                if arr[g[0]] == arr[g[1]]:
                    same += 1
            else:
                c = Counter(arr[i] for i in g)
                for v in c.values():
                    if v >= 2:
                        same += v * (v - 1) // 2
        return same / tot * 100.0

    obs = rate(ks)
    rng = random.Random(seed)
    folio_lists = list(by_folio.values())
    nulls = []
    for _ in range(n_shuf):
        arr = list(ks)
        for idxs in folio_lists:
            vals = [ks[i] for i in idxs]
            rng.shuffle(vals)
            for i, v in zip(idxs, vals):
                arr[i] = v
        nulls.append(rate(arr))
    mean_null = sum(nulls) / len(nulls)
    ge = sum(1 for v in nulls if v >= obs)
    return obs, obs - mean_null, ge


def f5_surface_excess(folios, win=5000, n_shuf=20, seed=41):
    seq = [f"{m}|{e}" for _, lines in folios for ln in lines for _, _, m, e in ln][:win]

    def stats(arr):
        bgs = [(arr[i], arr[i + 1]) for i in range(len(arr) - 1)]
        c = Counter(bgs)
        ftok = sum(v for v in c.values() if v >= 2) / len(bgs) * 100.0
        ftyp = sum(1 for v in c.values() if v >= 2) / len(c) * 100.0
        return ftok, ftyp

    obs = stats(seq)
    rng = random.Random(seed)
    arr = list(seq)
    nulls = []
    for _ in range(n_shuf):
        rng.shuffle(arr)
        nulls.append(stats(arr))
    mtok = sum(x[0] for x in nulls) / n_shuf
    mtyp = sum(x[1] for x in nulls) / n_shuf
    return obs[0] - mtok, obs[1] - mtyp


def evaluate_1step_autokey(name, folios, key_mode="E", n_shuf=40):
    """
    Evaluate strictly within-folio 3-gram decryption synergy for visible key s_{t-1}.
    """
    all_m = [m for _, lines in folios for ln in lines for _, _, m, _ in ln]
    all_e = [e for _, lines in folios for ln in lines for _, _, _, e in ln]
    top_m = {w for w, _ in Counter(all_m).most_common(8)}
    top_e = {w for w, _ in Counter(all_e).most_common(8)}

    def bm(x):
        return x if x in top_m else "_O"

    def be(x):
        return x if x in top_e else "_O"

    def get_key(item):
        w, p, m, e = item
        if key_mode == "E":
            return be(e)
        if key_mode == "LAST":
            return w[-1] if w else ""
        if key_mode == "BENCH":
            return bench_class(w)
        if key_mode == "P":
            return p if p else "_BARE"
        if key_mode == "E+BENCH":
            return f"{be(e)}:{bench_class(w)}"
        if key_mode == "M":
            return bm(m)
        raise ValueError(key_mode)

    syn_m_triples = []
    syn_e_triples = []
    syn_me_triples = []
    pair_key_quads = []
    mm_base = []
    mm_with_key = []

    for fid, lines in folios:
        for ln in lines:
            L = len(ln)
            for i in range(1, L - 1):
                k_prev = get_key(ln[i - 1])
                _, p_t, m_t, e_t = ln[i]
                _, p_n, m_n, e_n = ln[i + 1]
                mt, et = bm(m_t), be(e_t)
                mn, en = bm(m_n), be(e_n)
                # Strictly within-folio conditioning eliminates H5 page weather
                syn_m_triples.append((k_prev, mn, (fid, mt, et)))
                syn_e_triples.append((k_prev, en, (fid, mt, et)))
                syn_me_triples.append((k_prev, f"{mn}|{en}", (fid, mt, et)))
                pair_key_quads.append((fid, k_prev, (f"{m_t}|{e_t}", f"{m_n}|{e_n}")))
                mm_base.append((mt, mn, (fid, et)))
                mm_with_key.append((mt, mn, (fid, et, k_prev)))

    sm, sm_p = cmi_excess(syn_m_triples, n_shuf=n_shuf, seed=11)
    se, se_p = cmi_excess(syn_e_triples, n_shuf=n_shuf, seed=12)
    sme, sme_p = cmi_excess(syn_me_triples, n_shuf=n_shuf, seed=13)
    mm0, _ = cmi_excess(mm_base, n_shuf=30, seed=14)
    mmk, _ = cmi_excess(mm_with_key, n_shuf=30, seed=15)
    sk_obs, sk_exc, sk_p = same_key_pair_enrichment(pair_key_quads, n_shuf=n_shuf, seed=16)

    return {
        "name": name,
        "key": key_mode,
        "N3": len(syn_m_triples),
        "syn_m": sm, "syn_m_p": sm_p,
        "syn_e": se, "syn_e_p": se_p,
        "syn_me": sme, "syn_me_p": sme_p,
        "mm_base": mm0, "mm_cond_k": mmk, "mm_unmask": mmk - mm0,
        "sk_obs": sk_obs, "sk_exc": sk_exc, "sk_p": sk_p,
    }


def main():
    print("=== M41: Visible-key 1-step wheel (w_t = Enc(p_t, s_{t-1})) vs Currier B ===")
    lat_words = load_latin_words(24000)

    # Plant 1: AK1_CHAR2 (2 folded17 Latin chars/word, 8-key visible Alberti wheel)
    flat_chars = [FOLD17_MAP[c] for w in lat_words for c in w if c in FOLD17_MAP]
    char_pairs = [(flat_chars[i], flat_chars[i + 1]) for i in range(0, min(len(flat_chars) - 1, 46000), 2)]
    ak1_raw = make_folios(char_pairs)
    ak1_wheel = AK1Char2Wheel(key_mod=8)
    ak1_folios = []
    n_ak1 = 0
    for fid, lines in ak1_raw:
        cl = []
        for ln in lines:
            coded = ak1_wheel.write_line(ln)
            assert ak1_wheel.read_line(coded) == ln
            cl.append(coded)
            n_ak1 += 1
        ak1_folios.append((fid, cl))

    # Plant 2: AK2_SYL_6KEY (Latin syllables -> 6-key visible permutation wheel on M and E)
    lat_syls = split_latin_syllables(lat_words, max_syls=24000)
    vowels = set("aeiouy")
    syl_pairs = []
    for s in lat_syls:
        i = 0
        while i < len(s) and s[i] not in vowels:
            i += 1
        onset = s[:i] if i > 0 else "_"
        rhyme = s[i:] if i < len(s) else "_"
        syl_pairs.append((onset, rhyme))
    ak2_raw = make_folios(syl_pairs)
    ak2_wheel = AK2PermTableWheel(
        sorted({m for m, _ in syl_pairs}),
        sorted({e for _, e in syl_pairs}),
        k_keys=6, permute_e=True, seed=201,
    )
    ak2_folios = []
    n_ak2 = 0
    for fid, lines in ak2_raw:
        cl = []
        for ln in lines:
            coded = ak2_wheel.write_line(ln)
            assert ak2_wheel.read_line(coded) == ln
            cl.append(coded)
            n_ak2 += 1
        ak2_folios.append((fid, cl))

    # Plant 3: AK3_WORD_6KEY (Whole Latin words stem|suf -> 6-key visible permutation on M)
    sufs = sorted(["orum", "arum", "ibus", "tur", "us", "um", "is", "ae", "am", "em", "et", "it", "es", "a", "e", "o"], key=len, reverse=True)
    word_pairs = []
    for w in lat_words[:23000]:
        w = w.replace("v", "u").replace("j", "i")
        sf = "_"
        st = w
        for s in sufs:
            if len(w) > len(s) and w.endswith(s):
                st, sf = w[: -len(s)], s
                break
        word_pairs.append((st, sf))
    ak3_raw = make_folios(word_pairs)
    ak3_wheel = AK2PermTableWheel(
        sorted({m for m, _ in word_pairs}),
        sorted({e for _, e in word_pairs}),
        k_keys=6, permute_e=True, seed=301,
    )
    ak3_folios = []
    n_ak3 = 0
    for fid, lines in ak3_raw:
        cl = []
        for ln in lines:
            coded = ak3_wheel.write_line(ln)
            assert ak3_wheel.read_line(coded) == ln
            cl.append(coded)
            n_ak3 += 1
        ak3_folios.append((fid, cl))

    print(f"Round-trip 100% PASS: AK1_CHAR2={n_ak1} lines, AK2_SYL_6K={n_ak2} lines, AK3_WORD_6K={n_ak3} lines")

    zl_f = voynich_folios("zl")
    it_f = voynich_folios("it")

    # Matched within-folio shuffle nulls (AK2 and Currier B ZL)
    def shuffle_within_folio(folios, seed):
        rng_s = random.Random(seed)
        out = []
        for fid, lines in folios:
            flat = [x for ln in lines for x in ln]
            rng_s.shuffle(flat)
            pos = 0
            sl = []
            for ln in lines:
                sl.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            out.append((fid, sl))
        return out

    shuf_ak2 = shuffle_within_folio(ak2_folios, 999)
    shuf_b_zl = shuffle_within_folio(zl_f, 998)

    print("\n--- TABLE 1: Does 1-step visible-key switching crush surface dF5_tok / dF5_typ? ---")
    for lbl, fl in [
        ("CURRIER_B_ZL", zl_f),
        ("CURRIER_B_IT", it_f),
        ("AK1_CHAR2_8K", ak1_folios),
        ("AK2_SYL_6K", ak2_folios),
        ("AK3_WORD_6K", ak3_folios),
        ("SHUF_B_ZL", shuf_b_zl),
    ]:
        dtok, dtyp = f5_surface_excess(fl)
        print(f"  {lbl:<15} dF5_tok={dtok:+6.2f}pp   dF5_typ={dtyp:+6.2f}pp")

    print("\n--- TABLE 2: Calibration on PLANTs & NULLs (strictly within-folio, key = E_{t-1}, 40x shuffle) ---")
    print(f"{'Dataset':<15} {'Key':<7} {'SYN_M':>7} {'p':>5} {'SYN_E':>7} {'p':>5} {'SYN_ME':>8} {'p':>5} {'MM_base':>8} {'MM|key':>8} {'SameKeyPair':>12} {'p':>5}")
    for lbl, fl in [
        ("AK1_CHAR2_8K", ak1_folios),
        ("AK2_SYL_6K", ak2_folios),
        ("AK3_WORD_6K", ak3_folios),
        ("SHUF_AK2_NULL", shuf_ak2),
        ("SHUF_B_ZL", shuf_b_zl),
    ]:
        r = evaluate_1step_autokey(lbl, fl, key_mode="E", n_shuf=40)
        print(
            f"{r['name']:<15} {r['key']:<7} {r['syn_m']:>+7.1f} {r['syn_m_p']:>2}/40 "
            f"{r['syn_e']:>+7.1f} {r['syn_e_p']:>2}/40 {r['syn_me']:>+8.1f} {r['syn_me_p']:>2}/40 "
            f"{r['mm_base']:>+8.1f} {r['mm_cond_k']:>+8.1f} {r['sk_exc']:>+10.2f}pp {r['sk_p']:>2}/40"
        )

    print("\n--- TABLE 3: Currier B (ZL & IT) across 6 candidate visible keys s_{t-1} ---")
    print(f"{'Dataset':<15} {'Key':<7} {'SYN_M':>7} {'p':>5} {'SYN_E':>7} {'p':>5} {'SYN_ME':>8} {'p':>5} {'MM_base':>8} {'MM|key':>8} {'SameKeyPair':>12} {'p':>5}")
    for key_mode in ("E", "LAST", "BENCH", "P", "E+BENCH", "M"):
        for lbl, fl in (("CURRIER_B_ZL", zl_f), ("CURRIER_B_IT", it_f)):
            r = evaluate_1step_autokey(lbl, fl, key_mode=key_mode, n_shuf=40)
            print(
                f"{r['name']:<15} {r['key']:<7} {r['syn_m']:>+7.1f} {r['syn_m_p']:>2}/40 "
                f"{r['syn_e']:>+7.1f} {r['syn_e_p']:>2}/40 {r['syn_me']:>+8.1f} {r['syn_me_p']:>2}/40 "
                f"{r['mm_base']:>+8.1f} {r['mm_cond_k']:>+8.1f} {r['sk_exc']:>+10.2f}pp {r['sk_p']:>2}/40"
            )


if __name__ == "__main__":
    main()
