"""
M38: Whole-word compositional, proclitic, and abjad codecs (1 plaintext word
or proclitic+word -> 1 Voynich word P|M|E) over medieval Latin herbal/balneo,
15th-c. Italian herbal/balneo, and Hebrew astronomy vs Currier B (ZL + IT).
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

VOY_E16 = [
    "edy", "dy", "aiin", "ol", "ar", "al", "or", "y",
    "ain", "eey", "am", "in", "o", "s", "l", "r",
]
LAT_SUF16 = [
    "orum", "arum", "ibus", "tur", "ius", "us", "um", "is",
    "ae", "am", "em", "et", "it", "es", "a", "e",
]
ITA_SUF16 = [
    "mente", "zione", "anno", "endo", "ando", "are", "ere", "ire",
    "ato", "ata", "ati", "ate", "ono", "ino", "a", "e",
]
HEB_SUF16 = [
    "ותיהם", "יהם", "ותי", "יים", "ים", "ות", "יה", "יו",
    "תי", "נו", "הם", "הן", "ת", "ה", "י", "ו",
]

LAT_PROCLITICS = [
    "et", "in", "de", "ad", "cum", "non", "ut", "ex",
    "per", "vel", "si", "est", "que", "quod", "aut",
]
ITA_PROCLITICS = [
    "e", "et", "di", "de", "in", "a", "la", "il",
    "che", "per", "con", "da", "si", "non", "un",
]
HEB_PROCLITIC_CHARS = list("והבלכמש")

PROCLITIC_P = [
    "qo", "o", "d", "s", "y", "ch", "sh", "l",
    "ot", "ok", "ol", "or", "al", "so", "do",
]

STEM_ALPHA_LAT = "abcdefghijklmnopqrstuvwxyz"
STEM_CODE_LAT = [
    "ka", "ke", "ki", "ko", "ta", "te", "ti", "to",
    "cha", "che", "chi", "cho", "sha", "she", "shi", "sho",
    "da", "de", "di", "do", "la", "le", "li", "lo", "ra", "re",
]
LAT_CHAR_TO_TOK = dict(zip(STEM_ALPHA_LAT, STEM_CODE_LAT))
LAT_TOK_TO_CHAR = dict(zip(STEM_CODE_LAT, STEM_ALPHA_LAT))

HEB_FINAL_MAP = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
HEB_ALPHA = list("אבגדהוזחטיכלמנסעפצקרשת")
HEB_TOK = STEM_CODE_LAT[: len(HEB_ALPHA)]
HEB_CHAR_TO_TOK = dict(zip(HEB_ALPHA, HEB_TOK))
HEB_TOK_TO_CHAR = dict(zip(HEB_TOK, HEB_ALPHA))

QUAD_MAP = [
    {"k": "k", "t": "t", "ch": "ch", "sh": "sh"},
    {"k": "t", "t": "k", "ch": "ch", "sh": "sh"},
    {"k": "k", "t": "t", "ch": "sh", "sh": "ch"},
    {"k": "t", "t": "k", "ch": "sh", "sh": "ch"},
]
QUAD_TAG_E = ["", "e", "ee", "eee"]


def load_latin_words(paths, max_words=23000):
    """
    Load lowercase ASCII alphabetic words from medieval Latin or Italian files.
    """
    words = []
    for name in paths:
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore")
        txt = txt.lower().replace("v", "u").replace("j", "i")
        for w in re.findall(r"[a-z]+", txt):
            if len(w) >= 1:
                words.append(w)
                if len(words) >= max_words:
                    return words
    return words


def load_hebrew_words(name, max_words=23000):
    """
    Load pure consonantal Hebrew words, normalizing final letters.
    """
    txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore")
    words = []
    for raw in re.findall(r"[\u05d0-\u05ea]+", txt):
        norm = "".join(HEB_FINAL_MAP.get(c, c) for c in raw)
        if norm:
            words.append(norm)
            if len(words) >= max_words:
                return words
    return words


def chunk_to_folios(words, line_len=9, lines_per_folio=105):
    """
    Split a flat word stream into folio -> list of lines matching Currier B size.
    """
    folios = []
    per_f = line_len * lines_per_folio
    for fi in range(0, len(words), per_f):
        chunk = words[fi : fi + per_f]
        if len(chunk) < line_len * 10:
            break
        lines = [
            chunk[i : i + line_len]
            for i in range(0, len(chunk) - line_len + 1, line_len)
        ]
        folios.append((f"F{len(folios):02d}", lines))
    return folios


class WholeWordMorphCodec:
    """
    Reversible 1-word-to-1-word morphological/proclitic/homophonic codec.

    Encodes each plaintext word (or proclitic + content word) into a Voynich-like
    surface form with explicit unambiguous boundary markers so read(write(x)) == x
    on 100% of inputs, while exposing (P, M, E) structure to the shared analyzer.
    """

    def __init__(
        self,
        suffixes,
        proclitics,
        char_to_tok,
        tok_to_char,
        use_proclitics=False,
        use_quad_homo=False,
        seam_prefix=True,
        hebrew_prefix_chars=False,
        seed=42,
    ):
        self.suffixes = sorted(suffixes, key=len, reverse=True)
        self.suf_to_e = {s: VOY_E16[i] for i, s in enumerate(suffixes)}
        self.e_to_suf = {VOY_E16[i]: s for i, s in enumerate(suffixes)}
        self.proclitics = list(proclitics)
        self.proc_to_p = {w: PROCLITIC_P[i] for i, w in enumerate(proclitics)}
        self.p_to_proc = {PROCLITIC_P[i]: w for i, w in enumerate(proclitics)}
        self.char_to_tok = char_to_tok
        self.tok_to_char = tok_to_char
        self.use_proclitics = use_proclitics
        self.use_quad_homo = use_quad_homo
        self.seam_prefix = seam_prefix
        self.hebrew_prefix_chars = hebrew_prefix_chars
        self.seed = seed

    def _split_stem_suf(self, w):
        for s in self.suffixes:
            if len(w) > len(s) and w.endswith(s):
                return w[: -len(s)], s
        return w, ""

    def _encode_stem(self, stem, q):
        qm = QUAD_MAP[q] if self.use_quad_homo else QUAD_MAP[0]
        parts = []
        for ch in stem:
            tok = self.char_to_tok[ch]
            if tok.startswith("ch") or tok.startswith("sh"):
                head, tail = tok[:2], tok[2:]
                parts.append(qm[head] + tail)
            elif tok[0] in ("k", "t"):
                parts.append(qm[tok[0]] + tok[1:])
            else:
                parts.append(tok)
        return "".join(parts)

    def _decode_stem(self, m_str, q):
        qm = QUAD_MAP[q] if self.use_quad_homo else QUAD_MAP[0]
        inv_qm = {v: k for k, v in qm.items()}
        out = []
        i = 0
        n = len(m_str)
        while i < n:
            if m_str[i : i + 2] in ("ch", "sh"):
                head = inv_qm[m_str[i : i + 2]]
                tok = head + m_str[i + 2]
                i += 3
            elif m_str[i] in ("k", "t"):
                head = inv_qm[m_str[i]]
                tok = head + m_str[i + 1]
                i += 2
            else:
                tok = m_str[i : i + 2]
                i += 2
            out.append(self.tok_to_char[tok])
        return "".join(out)

    def _seam_p(self, prev_e):
        if prev_e in ("edy", "dy", "y", "eey"):
            return "qo"
        if prev_e in ("ar", "al", "or", "ol", "r", "l"):
            return "o"
        if prev_e in ("aiin", "ain", "in", "am"):
            return "d"
        return ""

    def write_line(self, words, rng):
        out = []
        i = 0
        n = len(words)
        prev_e = ""
        q = rng.randrange(4) if self.use_quad_homo else 0

        while i < n:
            if self.use_quad_homo and rng.random() > 0.65:
                q = rng.randrange(4)

            p_parts = []
            if self.use_proclitics and not self.hebrew_prefix_chars:
                while i < n - 1 and words[i] in self.proc_to_p and len(p_parts) < 2:
                    p_parts.append(self.proc_to_p[words[i]])
                    i += 1
            w = words[i]
            i += 1

            if self.hebrew_prefix_chars and self.use_proclitics:
                while len(w) > 2 and w[0] in self.proc_to_p and len(p_parts) < 2:
                    p_parts.append(self.proc_to_p[w[0]])
                    w = w[1:]

            stem, suf = self._split_stem_suf(w)
            e_tok = self.suf_to_e[suf] if suf else "n"
            m_tok = self._encode_stem(stem, q)

            if p_parts:
                p_tok = ".".join(p_parts)
            elif self.seam_prefix:
                p_tok = self._seam_p(prev_e)
            else:
                p_tok = ""

            q_tag = str(q) if self.use_quad_homo else ""
            out.append(f"{p_tok}|{m_tok}|{e_tok}|{q_tag}")
            prev_e = e_tok
        return out

    def read_line(self, coded_tokens):
        words = []
        for tok in coded_tokens:
            p_tok, m_tok, e_tok, q_tag = tok.split("|")
            q = int(q_tag) if q_tag else 0
            stem = self._decode_stem(m_tok, q)
            suf = "" if e_tok == "n" else self.e_to_suf[e_tok]
            content = stem + suf
            if self.use_proclitics and p_tok:
                if self.hebrew_prefix_chars:
                    if "." in p_tok or p_tok in self.p_to_proc:
                        # Check whether p_tok came from proclitic or seam fallback
                        if p_tok in self.p_to_proc or "." in p_tok:
                            pcs = [self.p_to_proc[x] for x in p_tok.split(".")]
                            content = "".join(pcs) + content
                else:
                    if "." in p_tok or p_tok in self.p_to_proc:
                        for x in p_tok.split("."):
                            words.append(self.p_to_proc[x])
            words.append(content)
        return words

    def write_surface_and_pme(self, folios):
        """
        Encode all folios, verify 100% round-trip, and return surface words + PME tuples.
        """
        rng = random.Random(self.seed)
        encoded_folios = []
        total_lines = 0
        for fid, lines in folios:
            el = []
            for line in lines:
                coded = self.write_line(line, rng)
                decoded = self.read_line(coded)
                assert decoded == line, f"RT mismatch: {line} -> {coded} -> {decoded}"
                total_lines += 1
                el.append(coded)
            encoded_folios.append((fid, el))
        return encoded_folios, total_lines


def parse_voynich_pme(w):
    """
    Consistent P|M|E parser identical in spirit to M31/M33 for Currier B words.
    """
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


def collapse_voy_me(m, e):
    """
    Collapse known B1/e/i/ol-al/ar-or variants on (M, E) exactly as in M33.
    """
    def norm_str(s):
        s = re.sub(r"c[ktpf]h", "CH", s)
        s = s.replace("sh", "CH").replace("ch", "CH")
        s = s.replace("t", "K").replace("k", "K")
        s = s.replace("f", "P").replace("p", "P")
        s = re.sub(r"e+", "e", s)
        s = re.sub(r"i+", "i", s)
        return s

    mc = norm_str(m)
    ec = norm_str(e)
    ec = ec.replace("ol", "AL").replace("al", "AL").replace("or", "AR").replace("ar", "AR")
    return mc, ec


def mi_bits(pairs):
    n = len(pairs)
    if n == 0:
        return 0.0
    cxy = Counter(pairs)
    cx = Counter(x for x, _ in pairs)
    cy = Counter(y for _, y in pairs)
    mi = 0.0
    for (x, y), c in cxy.items():
        mi += (c / n) * math.log2((c * n) / (cx[x] * cy[y]))
    return mi


def cmi_bits(triples):
    """
    Compute I(X; Y | Z) in bits for (x, y, z) triples.
    """
    n = len(triples)
    if n == 0:
        return 0.0
    by_z = defaultdict(list)
    for x, y, z in triples:
        by_z[z].append((x, y))
    total = 0.0
    for z, pairs in by_z.items():
        total += (len(pairs) / n) * mi_bits(pairs)
    return total


def cmi_shuffle_excess(triples, n_shuf=40, seed=17):
    """
    Excess I(X; Y | Z) above within-Z shuffled Y in millibits, plus p-count.
    """
    obs = cmi_bits(triples)
    by_z = defaultdict(list)
    for x, y, z in triples:
        by_z[z].append((x, y))
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        tot = 0.0
        n = len(triples)
        for z, pairs in by_z.items():
            xs = [p[0] for p in pairs]
            ys = [p[1] for p in pairs]
            rng.shuffle(ys)
            tot += (len(pairs) / n) * mi_bits(list(zip(xs, ys)))
        nulls.append(tot)
    mean_null = sum(nulls) / len(nulls)
    ge = sum(1 for v in nulls if v >= obs)
    return (obs - mean_null) * 1000.0, obs * 1000.0, ge


def top_k_bucket(items, k=12):
    top = {w for w, _ in Counter(items).most_common(k)}
    return [w if w in top else "_OTHER_" for w in items]


def measure_window_f5_aa(seq, win=5000, n_shuf=20, seed=23):
    """
    Measure F5 repeated bigrams (token & type), AA, ABA on a 5000-word window vs SHUF.
    """
    s = seq[:win]
    n = len(s)

    def stats(arr):
        bgs = [(arr[i], arr[i + 1]) for i in range(len(arr) - 1)]
        c = Counter(bgs)
        f5_tok = sum(v for v in c.values() if v >= 2) / len(bgs) * 100.0
        f5_typ = sum(1 for v in c.values() if v >= 2) / len(c) * 100.0
        aa = sum(1 for i in range(len(arr) - 1) if arr[i] == arr[i + 1]) / (len(arr) - 1) * 100.0
        aba = sum(1 for i in range(len(arr) - 2) if arr[i] == arr[i + 2] and arr[i] != arr[i + 1]) / (len(arr) - 2) * 100.0
        return f5_tok, f5_typ, aa, aba

    obs = stats(s)
    rng = random.Random(seed)
    nulls = []
    arr = list(s)
    for _ in range(n_shuf):
        rng.shuffle(arr)
        nulls.append(stats(arr))
    means = [sum(row[j] for row in nulls) / n_shuf for j in range(4)]
    return {
        "f5_tok": obs[0], "df5_tok": obs[0] - means[0],
        "f5_typ": obs[1], "df5_typ": obs[1] - means[1],
        "aa": obs[2], "daa": obs[2] - means[2],
        "aba": obs[3], "daba": obs[3] - means[3],
    }


def measure_lag_profile(folios_me, n_shuf=40, seed=31):
    """
    Within-line lag 1..4 exact ME match excess above within-folio shuffle (pp).
    """
    def lag_rates(fl):
        hits = [0] * 4
        tots = [0] * 4
        for _, lines in fl:
            for ln in lines:
                L = len(ln)
                for lag in range(1, 5):
                    for i in range(L - lag):
                        tots[lag - 1] += 1
                        if ln[i] == ln[i + lag]:
                            hits[lag - 1] += 1
        return [hits[j] / tots[j] * 100.0 if tots[j] else 0.0 for j in range(4)]

    obs = lag_rates(folios_me)
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        sfl = []
        for fid, lines in folios_me:
            flat = [x for ln in lines for x in ln]
            rng.shuffle(flat)
            pos = 0
            slines = []
            for ln in lines:
                slines.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            sfl.append((fid, slines))
        nulls.append(lag_rates(sfl))
    means = [sum(r[j] for r in nulls) / n_shuf for j in range(4)]
    return [obs[j] - means[j] for j in range(4)]


def pearson_r(xs, ys):
    n = len(xs)
    if n < 3:
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    dy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def evaluate_corpus(name, folios_pme_surf):
    """
    Compute the unified M31/M33/M36/C5 fingerprint for any corpus of
    (folio_id, list_of_lines_of_(surf, P, M, E)).
    """
    all_surf = []
    all_m_raw = []
    all_e_raw = []
    all_me_col = []
    folios_me_col = []

    em_p_triples = []
    mm_e_triples = []
    mm_e_col_triples = []
    me_pairs_raw = []

    for fid, lines in folios_pme_surf:
        fl_col = []
        for ln in lines:
            row_col = []
            for idx, (surf, p, m, e) in enumerate(ln):
                all_surf.append(surf)
                all_m_raw.append(m)
                all_e_raw.append(e)
                mc, ec = collapse_voy_me(m, e)
                me_c = f"{mc}|{ec}"
                all_me_col.append(me_c)
                row_col.append(me_c)
                me_pairs_raw.append((m, e))
                if idx + 1 < len(ln):
                    _, p2, m2, e2 = ln[idx + 1]
                    mc2, ec2 = collapse_voy_me(m2, e2)
                    em_p_triples.append((e, m2, (fid, p2)))
                    mm_e_triples.append((m, m2, (fid, e)))
                    mm_e_col_triples.append((mc, mc2, (fid, ec)))
            fl_col.append(row_col)
        folios_me_col.append((fid, fl_col))

    # Bucket top-12 M and E so MI/CMI comparisons stay on identical cardinality as M31/M33
    top_m = {w for w, _ in Counter(all_m_raw).most_common(12)}
    top_e = {w for w, _ in Counter(all_e_raw).most_common(12)}
    top_mc = {w for w, _ in Counter(x.split("|")[0] for x in all_me_col).most_common(12)}
    top_ec = {w for w, _ in Counter(x.split("|")[1] for x in all_me_col).most_common(12)}
    top_p = {w for w, _ in Counter(p for _, lines in folios_pme_surf for ln in lines for _, p, _, _ in ln).most_common(12)}

    def bm(x):
        return x if x in top_m else "_O"

    def be(x):
        return x if x in top_e else "_O"

    def bp(x):
        return x if x in top_p else "_O"

    def bmc(x):
        return x if x in top_mc else "_O"

    def bec(x):
        return x if x in top_ec else "_O"

    ime_12 = mi_bits([(bm(m), be(e)) for m, e in me_pairs_raw])
    em_tri_b = [(be(e), bm(m2), (fid, bp(p2))) for e, m2, (fid, p2) in em_p_triples]
    mm_tri_b = [(bm(m), bm(m2), (fid, be(e))) for m, m2, (fid, e) in mm_e_triples]
    mmc_tri_b = [(bmc(mc), bmc(mc2), (fid, bec(ec))) for mc, mc2, (fid, ec) in mm_e_col_triples]

    em_exc, _, em_p = cmi_shuffle_excess(em_tri_b, n_shuf=40, seed=11)
    mm_exc, _, mm_p = cmi_shuffle_excess(mm_tri_b, n_shuf=40, seed=12)
    mmc_exc, _, _ = cmi_shuffle_excess(mmc_tri_b, n_shuf=40, seed=13)
    ratio = (em_exc / 1000.0) / ime_12 if ime_12 > 1e-6 else 0.0

    # Surface stats
    ttr_chunks = [
        len(set(all_surf[i : i + 1000])) / 1000.0
        for i in range(0, min(len(all_surf), 15000) - 999, 1000)
    ]
    ttr1k = sum(ttr_chunks) / len(ttr_chunks) if ttr_chunks else 0.0
    c_surf = Counter(all_surf)
    top10_cov = sum(v for _, v in c_surf.most_common(10)) / len(all_surf) * 100.0
    h_w = -sum((v / len(all_surf)) * math.log2(v / len(all_surf)) for v in c_surf.values())

    # C5: correlation of log(freq) with word length (types freq >= 2)
    surf_types = [(math.log(v), len(w)) for w, v in c_surf.items() if v >= 2]
    r_c5_word = pearson_r([x[0] for x in surf_types], [x[1] for x in surf_types])
    c_m = Counter(all_m_raw)
    m_types = [(math.log(v), len(w)) for w, v in c_m.items() if v >= 2 and len(w) > 0]
    r_c5_core = pearson_r([x[0] for x in m_types], [x[1] for x in m_types])

    lens = [len(w) for w in all_surf]
    mean_len = sum(lens) / len(lens)
    std_len = math.sqrt(sum((x - mean_len) ** 2 for x in lens) / len(lens))

    win_surf = measure_window_f5_aa(all_surf, win=5000, n_shuf=20, seed=21)
    win_col = measure_window_f5_aa(all_me_col, win=5000, n_shuf=20, seed=22)
    lags = measure_lag_profile(folios_me_col, n_shuf=30, seed=23)

    return {
        "name": name,
        "N": len(all_surf),
        "ttr1k": ttr1k,
        "top10": top10_cov,
        "H_w": h_w,
        "len": mean_len,
        "len_sd": std_len,
        "c5_w": r_c5_word,
        "c5_m": r_c5_core,
        "ime12": ime_12,
        "em_fp": em_exc,
        "em_p": em_p,
        "ratio": ratio,
        "mm_fe": mm_exc,
        "mm_col": mmc_exc,
        "unmask": mmc_exc - mm_exc,
        "surf_df5_tok": win_surf["df5_tok"],
        "surf_df5_typ": win_surf["df5_typ"],
        "surf_aa": win_surf["aa"],
        "surf_aba": win_surf["aba"],
        "col_f5_typ": win_col["f5_typ"],
        "col_df5_typ": win_col["df5_typ"],
        "col_df5_tok": win_col["df5_tok"],
        "col_aa": win_col["aa"],
        "col_daa": win_col["daa"],
        "col_daba": win_col["daba"],
        "lags": lags,
    }


def voynich_to_pme_folios(reading):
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


def coded_to_pme_folios(coded_folios):
    out = []
    for fid, lines in coded_folios:
        el = []
        for ln in lines:
            row = []
            for tok in ln:
                p, m, e, _ = tok.split("|")
                p_clean = p.replace(".", "")
                surf = p_clean + m + e
                row.append((surf, p_clean, m, e))
            el.append(row)
        out.append((fid, el))
    return out


def raw_words_to_pme_folios(folios, suffixes, hebrew=False):
    out = []
    sufs = sorted(suffixes, key=len, reverse=True)
    for fid, lines in folios:
        el = []
        for ln in lines:
            row = []
            for w in ln:
                p = ""
                core = w
                if hebrew and len(core) > 2 and core[0] in HEB_PROCLITIC_CHARS:
                    p, core = core[0], core[1:]
                e = ""
                for s in sufs:
                    if len(core) > len(s) and core.endswith(s):
                        e, core = s, core[: -len(s)]
                        break
                row.append((w, p, core, e))
            el.append(row)
        out.append((fid, el))
    return out


def main():
    print("=== M38: Whole-word compositional, proclitic & abjad codecs vs Currier B ===")

    # 1. Load authentic medieval corpora matching Voynich Currier B genres
    lat_words = load_latin_words(
        [
            "latin_herbarium_egerton747.txt",
            "latin_trotula.txt",
            "latin_viterbo_de_balneis.txt",
        ],
        max_words=24000,
    )
    ita_words = load_latin_words(
        [
            "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",
            "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",
        ],
        max_words=24000,
    )
    heb_words = load_hebrew_words(
        "hebrew_maimonides_mishneh_torah_madda_astronomy.txt",
        max_words=24000,
    )
    lat_f = chunk_to_folios(lat_words)
    ita_f = chunk_to_folios(ita_words)
    heb_f = chunk_to_folios(heb_words)
    print(f"Loaded corpora: LAT={len(lat_words)}w ({len(lat_f)}f), ITA={len(ita_words)}w ({len(ita_f)}f), HEB={len(heb_words)}w ({len(heb_f)}f)")

    # 2. Build & verify 100% round-trip on 4 whole-word codecs
    w1_codec = WholeWordMorphCodec(
        LAT_SUF16, LAT_PROCLITICS, LAT_CHAR_TO_TOK, LAT_TOK_TO_CHAR,
        use_proclitics=False, use_quad_homo=False, seam_prefix=True, seed=101,
    )
    w1_coded, w1_n = w1_codec.write_surface_and_pme(lat_f)

    w2_codec = WholeWordMorphCodec(
        LAT_SUF16, LAT_PROCLITICS, LAT_CHAR_TO_TOK, LAT_TOK_TO_CHAR,
        use_proclitics=True, use_quad_homo=True, seam_prefix=False, seed=102,
    )
    w2_coded, w2_n = w2_codec.write_surface_and_pme(lat_f)

    w3_codec = WholeWordMorphCodec(
        HEB_SUF16, HEB_PROCLITIC_CHARS, HEB_CHAR_TO_TOK, HEB_TOK_TO_CHAR,
        use_proclitics=True, use_quad_homo=True, seam_prefix=False,
        hebrew_prefix_chars=True, seed=103,
    )
    w3_coded, w3_n = w3_codec.write_surface_and_pme(heb_f)

    w4_codec = WholeWordMorphCodec(
        ITA_SUF16, ITA_PROCLITICS, LAT_CHAR_TO_TOK, LAT_TOK_TO_CHAR,
        use_proclitics=True, use_quad_homo=True, seam_prefix=False, seed=104,
    )
    w4_coded, w4_n = w4_codec.write_surface_and_pme(ita_f)

    print(
        f"Round-trip 100% PASS: W1_LAT_MORPH={w1_n} lines, "
        f"W2_LAT_PROC_4Q={w2_n} lines, W3_HEB_ABJAD_4Q={w3_n} lines, "
        f"W4_ITA_PROC_4Q={w4_n} lines"
    )

    # 3. Also test clean anchor pages f66r and f85r1 (token-level stats)
    for anc in ("f66r", "f85r1"):
        a_lines = harness.load_clean(anc)
        a_words = [w for ln in a_lines for w in ln.words]
        a_col = [f"{collapse_voy_me(*parse_voynich_pme(w)[1:])[0]}|{collapse_voy_me(*parse_voynich_pme(w)[1:])[1]}" for w in a_words]
        ws = measure_window_f5_aa(a_col, win=len(a_col), n_shuf=50, seed=99)
        print(
            f"Anchor {anc} ({len(a_words)}w) [COL]: "
            f"F5_typ={ws['f5_typ']:.1f}% (d={ws['df5_typ']:+.1f}pp), "
            f"AA={ws['aa']:.2f}% (d={ws['daa']:+.2f}pp), "
            f"ABA={ws['aba']:.2f}% (d={ws['daba']:+.2f}pp)"
        )

    # 4. Unified evaluation table
    datasets = [
        ("CURRIER_B_ZL", voynich_to_pme_folios("zl")),
        ("CURRIER_B_IT", voynich_to_pme_folios("it")),
        ("RAW_LAT_MED", raw_words_to_pme_folios(lat_f, LAT_SUF16)),
        ("RAW_ITA_MED", raw_words_to_pme_folios(ita_f, ITA_SUF16)),
        ("RAW_HEB_AST", raw_words_to_pme_folios(heb_f, HEB_SUF16, hebrew=True)),
        ("W1_LAT_MORPH", coded_to_pme_folios(w1_coded)),
        ("W2_LAT_PROC_4Q", coded_to_pme_folios(w2_coded)),
        ("W3_HEB_ABJAD_4Q", coded_to_pme_folios(w3_coded)),
        ("W4_ITA_PROC_4Q", coded_to_pme_folios(w4_coded)),
    ]

    results = [evaluate_corpus(name, data) for name, data in datasets]

    print("\n--- TABLE 1: Surface vocabulary, length & C5 Zipf-length ---")
    print(f"{'Corpus':<16} {'N':>6} {'TTR1k':>6} {'Top10':>6} {'H(W)':>5} {'Len':>5} {'SD':>4} {'C5_w':>6} {'C5_m':>6} {'AA%':>5} {'ABA%':>5}")
    for r in results:
        print(
            f"{r['name']:<16} {r['N']:>6} {r['ttr1k']:>6.3f} {r['top10']:>5.1f}% "
            f"{r['H_w']:>5.2f} {r['len']:>5.2f} {r['len_sd']:>4.2f} "
            f"{r['c5_w']:>+6.2f} {r['c5_m']:>+6.2f} {r['surf_aa']:>5.2f} {r['surf_aba']:>5.2f}"
        )

    print("\n--- TABLE 2: Within-word I(M;E) vs Cross-word E->M|(f,P), M->M|(f,E) & unmasking ---")
    print(f"{'Corpus':<16} {'I(M;E)':>6} {'E->M|fP':>8} {'p':>4} {'ratio':>6} {'M->M|fE':>8} {'[COL]':>7} {'unmask':>7}")
    for r in results:
        print(
            f"{r['name']:<16} {r['ime12']:>6.3f} {r['em_fp']:>+8.1f} {r['em_p']:>2}/40 "
            f"{r['ratio']:>6.3f} {r['mm_fe']:>+8.1f} {r['mm_col']:>+7.1f} {r['unmask']:>+7.1f}"
        )

    print("\n--- TABLE 3: [COL] 5000w window vs SHUF (F5_typ, F5_tok, AA, ABA) & within-line lag 1..4 excess (pp) ---")
    print(f"{'Corpus':<16} {'dF5_tok':>8} {'F5_typ':>7} {'dF5_typ':>8} {'AA_c':>6} {'dAA_c':>7} {'dABA_c':>7} | {'L1':>6} {'L2':>6} {'L3':>6} {'L4':>6}")
    for r in results:
        l1, l2, l3, l4 = r["lags"]
        print(
            f"{r['name']:<16} {r['col_df5_tok']:>+7.2f}p {r['col_f5_typ']:>6.1f}% {r['col_df5_typ']:>+7.2f}p "
            f"{r['col_aa']:>5.2f}% {r['col_daa']:>+6.2f}p {r['col_daba']:>+6.2f}p | "
            f"{l1:>+6.2f} {l2:>+6.2f} {l3:>+6.2f} {l4:>+6.2f}"
        )

    # 5. Positive control: verify W2_LAT_PROC_4Q unmasking and F5 detection vs matched folio shuffle
    print("\n--- TABLE 4: Calibration check (PLANT W2_LAT_PROC_4Q vs within-folio shuffle) ---")
    rng = random.Random(777)
    w2_pme = coded_to_pme_folios(w2_coded)
    shuf_w2 = []
    for fid, lines in w2_pme:
        flat = [x for ln in lines for x in ln]
        rng.shuffle(flat)
        pos = 0
        sl = []
        for ln in lines:
            sl.append(flat[pos : pos + len(ln)])
            pos += len(ln)
        shuf_w2.append((fid, sl))
    r_shuf = evaluate_corpus("SHUF_W2_NULL", shuf_w2)
    print(
        f"SHUF_W2_NULL: E->M|fP={r_shuf['em_fp']:+.1f} ({r_shuf['em_p']}/40), "
        f"M->M|fE={r_shuf['mm_fe']:+.1f}, [COL]={r_shuf['mm_col']:+.1f}, "
        f"dF5_typ={r_shuf['col_df5_typ']:+.2f}p, dAA_c={r_shuf['col_daa']:+.2f}p, "
        f"lags={[round(x, 2) for x in r_shuf['lags']]}"
    )


if __name__ == "__main__":
    main()
