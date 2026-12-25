"""
M46: Per-folio and per-paragraph re-keyed wheel machines (the last open escape
hatch for natural-language encoding after M30/M31/M33/M38/M41/M42).

Tests whether changing the cipher table on every folio or every paragraph can
hide natural-language F5 globally while surviving strictly within-folio and
within-paragraph F5_distinct (A != B) tests on exact Currier B geometry.
"""

from collections import Counter
from pathlib import Path
import random
import re
import sys

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402

REPO = Path(__file__).resolve().parents[3]
PERIOD_DIR = REPO / "data" / "period"

LAT_PROCLITICS = {
    "et", "in", "de", "ad", "cum", "non", "ut", "ex",
    "per", "vel", "si", "est", "que", "quod", "aut",
}
ITA_PROCLITICS = {
    "e", "et", "di", "de", "in", "a", "la", "il",
    "che", "per", "con", "da", "si", "non", "un",
}
HEB_FINAL_MAP = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}


def load_alpha_words(files, max_words=35000):
    words = []
    for name in files:
        txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore").lower()
        txt = txt.replace("v", "u").replace("j", "i")
        for w in re.findall(r"[a-z]+", txt):
            words.append(w)
            if len(words) >= max_words:
                return words
    return words


def load_hebrew_words(name, max_words=35000):
    txt = (PERIOD_DIR / name).read_text(encoding="utf-8", errors="ignore")
    words = []
    for raw in re.findall(r"[\u05d0-\u05ea]+", txt):
        norm = "".join(HEB_FINAL_MAP.get(c, c) for c in raw)
        if norm:
            words.append(norm)
            if len(words) >= max_words:
                return words
    return words


def fold_proclitics(words, proc_set):
    """
    Reversibly fold proclitic function words onto the following content word,
    returning (p_tag, content_word) pairs; strip p_tag to inspect [COL] cores.
    """
    out = []
    i = 0
    n = len(words)
    while i < n:
        ps = []
        while i < n - 1 and words[i] in proc_set and len(ps) < 2:
            ps.append(words[i])
            i += 1
        out.append((".".join(ps), words[i]))
        i += 1
    return out


def split_latin_syllables(words, max_syls=35000):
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


def load_voynich_structure(reading):
    """
    Return (folios_surf, folios_col, shape_spec) where each folio is a list of
    paragraphs, each paragraph is a list of lines (word lists).
    """
    pages = harness.load_b(reading)
    f_surf = []
    f_col = []
    shape = []
    for fid, paras in pages.items():
        ps_s = []
        ps_c = []
        sh_p = []
        for para in paras:
            ls_s = [list(pl.words) for pl in para if pl.words]
            ls_c = [[parse_voynich_col(w) for w in ln] for ln in ls_s]
            if ls_s:
                ps_s.append(ls_s)
                ps_c.append(ls_c)
                sh_p.append([len(ln) for ln in ls_s])
        if ps_s:
            f_surf.append((fid, ps_s))
            f_col.append((fid, ps_c))
            shape.append((fid, sh_p))
    return f_surf, f_col, shape


def pack_to_shape(tokens, shape):
    """
    Pack a flat token stream into the EXACT folio/paragraph/line geometry of Currier B.
    """
    out = []
    pos = 0
    n = len(tokens)
    for fid, sh_p in shape:
        paras = []
        for line_lens in sh_p:
            lines = []
            for L in line_lens:
                if pos + L > n:
                    pos = 0
                lines.append(tokens[pos : pos + L])
                pos += L
            paras.append(lines)
        out.append((fid, paras))
    return out


class ReKeyedWheel:
    """
    Reversible re-keyed bijection wheel: changes permutation per folio or per
    paragraph (either unbounded keys or K=4 f57v quadrants).
    """

    def __init__(self, vocab, scope="para", n_keys=0, seed=42):
        self.vocab = sorted(set(vocab))
        self.w_to_i = {w: i for i, w in enumerate(self.vocab)}
        self.scope = scope
        self.n_keys = n_keys
        self.rng = random.Random(seed)
        self.perms = {}
        self.invs = {}

    def _get_perm(self, key_id):
        if self.n_keys > 0:
            key_id = key_id % self.n_keys
        if key_id not in self.perms:
            p = list(range(len(self.vocab)))
            self.rng.shuffle(p)
            inv = [0] * len(p)
            for i, v in enumerate(p):
                inv[v] = i
            self.perms[key_id] = p
            self.invs[key_id] = inv
        return self.perms[key_id], self.invs[key_id]

    def write_and_verify(self, folios):
        out = []
        key_counter = 0
        n_paras = 0
        for fi, (fid, paras) in enumerate(folios):
            new_paras = []
            for pi, para in enumerate(paras):
                kid = fi if self.scope == "folio" else key_counter
                key_counter += 1
                perm, inv = self._get_perm(kid)
                enc_para = [[self.vocab[perm[self.w_to_i[w]]] for w in ln] for ln in para]
                dec_para = [[self.vocab[inv[self.w_to_i[w]]] for w in ln] for ln in enc_para]
                assert dec_para == para, f"RT fail on {fid} p{pi}"
                new_paras.append(enc_para)
                n_paras += 1
            out.append((fid, new_paras))
        return out, n_paras


def distinct_bigram_stats(lines_list):
    """
    Compute F5_distinct (A != B only) token% and type% within a unit (list of lines).
    """
    bgs = []
    for ln in lines_list:
        for i in range(len(ln) - 1):
            if ln[i] != ln[i + 1]:
                bgs.append((ln[i], ln[i + 1]))
    if not bgs:
        return 0, 0, 0, 0
    c = Counter(bgs)
    rep_tok = sum(v for v in c.values() if v >= 2)
    rep_typ = sum(1 for v in c.values() if v >= 2)
    return rep_tok, len(bgs), rep_typ, len(c)


def eval_scope_f5_distinct(folios, scope="para", n_shuf=100, seed=17):
    """
    Strictly within-folio or within-paragraph F5_distinct (A != B) excess above
    100x matched shuffle of tokens within each unit (preserving line lengths).
    """
    units = []
    if scope == "folio":
        for _, paras in folios:
            lines = [ln for para in paras for ln in para]
            units.append(lines)
    elif scope == "para":
        for _, paras in folios:
            for para in paras:
                units.append(para)
    else:
        raise ValueError(scope)

    def aggregate(u_list):
        rt = tt = ry = ty = 0
        for lines in u_list:
            a, b, c, d = distinct_bigram_stats(lines)
            rt += a
            tt += b
            ry += c
            ty += d
        tok_pct = rt / tt * 100.0 if tt else 0.0
        typ_pct = ry / ty * 100.0 if ty else 0.0
        return tok_pct, typ_pct

    obs_tok, obs_typ = aggregate(units)

    # Pre-flatten units for fast shuffling
    flat_units = [([w for ln in u for w in ln], [len(ln) for ln in u]) for u in units]
    rng = random.Random(seed)
    null_tok = []
    null_typ = []
    for _ in range(n_shuf):
        rt = tt = ry = ty = 0
        for flat, lens in flat_units:
            arr = list(flat)
            rng.shuffle(arr)
            pos = 0
            shuf_lines = []
            for L in lens:
                shuf_lines.append(arr[pos : pos + L])
                pos += L
            a, b, c, d = distinct_bigram_stats(shuf_lines)
            rt += a
            tt += b
            ry += c
            ty += d
        null_tok.append(rt / tt * 100.0 if tt else 0.0)
        null_typ.append(ry / ty * 100.0 if ty else 0.0)

    mtok = sum(null_tok) / n_shuf
    mtyp = sum(null_typ) / n_shuf
    ptok = sum(1 for v in null_tok if v >= obs_tok)
    ptyp = sum(1 for v in null_typ if v >= obs_typ)
    return {
        "tok": obs_tok, "dtok": obs_tok - mtok, "ptok": ptok,
        "typ": obs_typ, "dtyp": obs_typ - mtyp, "ptyp": ptyp,
    }


def eval_global_5k(folios, n_shuf=30, seed=41):
    flat = [w for _, paras in folios for para in paras for ln in para for w in ln][:5000]
    a, b, c, d = distinct_bigram_stats([flat])
    obs_tok = a / b * 100.0
    obs_typ = c / d * 100.0
    rng = random.Random(seed)
    arr = list(flat)
    nt = []
    ny = []
    for _ in range(n_shuf):
        rng.shuffle(arr)
        a2, b2, c2, d2 = distinct_bigram_stats([arr])
        nt.append(a2 / b2 * 100.0)
        ny.append(c2 / d2 * 100.0)
    return obs_tok - sum(nt) / n_shuf, obs_typ - sum(ny) / n_shuf


def cross_para_top15_overlap(folios):
    """
    Mean Jaccard/overlap of top-15 frequent types between adjacent paragraphs
    on the same folio (tests whether vocabulary is shared across paragraphs).
    """
    scores = []
    for _, paras in folios:
        p_sets = []
        for para in paras:
            words = [w for ln in para for w in ln]
            if len(words) >= 25:
                p_sets.append({w for w, _ in Counter(words).most_common(15)})
        for i in range(len(p_sets) - 1):
            a, b = p_sets[i], p_sets[i + 1]
            scores.append(len(a & b) / 15.0 * 100.0)
    return sum(scores) / len(scores) if scores else 0.0


def main():
    print("=== M46: Per-folio / per-paragraph re-keyed wheels & strict within-unit F5_distinct (A!=B) ===")
    zl_surf, zl_col, shape = load_voynich_structure("zl")
    it_surf, it_col, _ = load_voynich_structure("it")
    n_folios = len(shape)
    n_paras = sum(len(p) for _, p in shape)
    print(f"Matched exact Currier B ZL geometry: {n_folios} folios, {n_paras} paragraphs")

    # Build within-paragraph shuffled Currier B null
    rng = random.Random(888)
    shuf_b_para = []
    for fid, paras in zl_col:
        sp = []
        for para in paras:
            flat = [w for ln in para for w in ln]
            rng.shuffle(flat)
            pos = 0
            sl = []
            for ln in para:
                sl.append(flat[pos : pos + len(ln)])
                pos += len(ln)
            sp.append(sl)
        shuf_b_para.append((fid, sp))

    # Load medieval corpora and pack to exact Currier B geometry
    lat_w = load_alpha_words(
        ["latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"],
        max_words=35000,
    )
    ita_w = load_alpha_words(
        ["italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt"],
        max_words=35000,
    )
    heb_w = load_hebrew_words(
        "hebrew_maimonides_mishneh_torah_madda_astronomy.txt",
        max_words=35000,
    )
    lat_proc_cores = [w for _, w in fold_proclitics(lat_w, LAT_PROCLITICS)]
    ita_proc_cores = [w for _, w in fold_proclitics(ita_w, ITA_PROCLITICS)]
    lat_syl = split_latin_syllables(lat_w, max_syls=35000)

    lat_base = pack_to_shape(lat_w, shape)
    lat_proc_base = pack_to_shape(lat_proc_cores, shape)
    ita_proc_base = pack_to_shape(ita_proc_cores, shape)
    heb_base = pack_to_shape(heb_w, shape)
    syl_base = pack_to_shape(lat_syl, shape)

    # Construct 100% reversible re-keyed wheels
    rk1_folio_lat, n1 = ReKeyedWheel(lat_w, scope="folio", n_keys=0, seed=101).write_and_verify(lat_base)
    rk2_para_lat, n2 = ReKeyedWheel(lat_w, scope="para", n_keys=0, seed=102).write_and_verify(lat_base)
    rk2_para_proc, n3 = ReKeyedWheel(lat_proc_cores, scope="para", n_keys=0, seed=103).write_and_verify(lat_proc_base)
    rk3_para_syl, n4 = ReKeyedWheel(lat_syl, scope="para", n_keys=0, seed=104).write_and_verify(syl_base)
    rk4_para_4q_lat, n5 = ReKeyedWheel(lat_w, scope="para", n_keys=4, seed=105).write_and_verify(lat_base)
    print(f"Round-trip 100% PASS: RK1_FOLIO={n1}p, RK2_PARA={n2}p, RK2_PROC={n3}p, RK3_SYL={n4}p, RK4_4Q={n5}p")

    datasets = [
        ("CURRIER_B_ZL_SURF", zl_surf),
        ("CURRIER_B_IT_SURF", it_surf),
        ("CURRIER_B_ZL_COL", zl_col),
        ("CURRIER_B_IT_COL", it_col),
        ("SHUF_B_PARA_NULL", shuf_b_para),
        ("RAW_LAT_MED", lat_base),
        ("LAT_PROC_CORES", lat_proc_base),
        ("ITA_PROC_CORES", ita_proc_base),
        ("RAW_HEB_AST", heb_base),
        ("RK1_FOLIO_LAT", rk1_folio_lat),
        ("RK2_PARA_LAT", rk2_para_lat),
        ("RK2_PARA_PROC", rk2_para_proc),
        ("RK3_PARA_SYL", rk3_para_syl),
        ("RK4_PARA_4Q_LAT", rk4_para_4q_lat),
    ]

    print("\n--- TABLE: Global 5k vs Within-Folio vs Within-Para F5_distinct (A!=B, 100x matched shuffle) & Cross-Para Overlap ---")
    print(
        f"{'Dataset':<18} | {'Glob dTok':>9} {'dTyp':>7} | "
        f"{'Folio dTok':>10} {'p':>5} {'dTyp':>7} {'p':>5} | "
        f"{'Para dTok':>9} {'p':>5} {'dTyp':>7} {'p':>5} | {'XPara15':>7}"
    )
    for name, data in datasets:
        gt, gy = eval_global_5k(data, n_shuf=25, seed=41)
        rf = eval_scope_f5_distinct(data, scope="folio", n_shuf=100, seed=51)
        rp = eval_scope_f5_distinct(data, scope="para", n_shuf=100, seed=61)
        xp = cross_para_top15_overlap(data)
        print(
            f"{name:<18} | {gt:>+8.2f}p {gy:>+6.2f}p | "
            f"{rf['dtok']:>+9.2f}p {rf['ptok']:>3}/100 {rf['dtyp']:>+6.2f}p {rf['ptyp']:>3}/100 | "
            f"{rp['dtok']:>+8.2f}p {rp['ptok']:>3}/100 {rp['dtyp']:>+6.2f}p {rp['ptyp']:>3}/100 | {xp:>6.1f}%"
        )

    print("\n--- TABLE 2: Forensics of Within-Para F5_distinct (RARE > top15 vs ALL) ---")
    for lbl, data in [
        ("CURRIER_B_ZL_COL", zl_col),
        ("CURRIER_B_IT_COL", it_col),
        ("LAT_PROC_CORES", lat_proc_base),
        ("ITA_PROC_CORES", ita_proc_base),
        ("RAW_HEB_AST", heb_base),
    ]:
        all_w = [w for _, ps in data for p in ps for ln in p for w in ln]
        top15 = {w for w, _ in Counter(all_w).most_common(15)}

        def rare_distinct_stats(units):
            rt = tt = 0
            pair_hits = Counter()
            for u in units:
                bgs = []
                for ln in u:
                    for i in range(len(ln) - 1):
                        a, b = ln[i], ln[i + 1]
                        if a != b and (a not in top15) and (b not in top15):
                            bgs.append((a, b))
                c = Counter(bgs)
                tt += len(bgs)
                for k, v in c.items():
                    if v >= 2:
                        rt += v
                        pair_hits[k] += v
            return (rt / tt * 100.0 if tt else 0.0), tt, pair_hits

        units = [p for _, ps in data for p in ps]
        obs_r, n_bg, hits = rare_distinct_stats(units)
        flat_u = [([w for ln in u for w in ln], [len(ln) for ln in u]) for u in units]
        rng2 = random.Random(314)
        nulls = []
        for _ in range(100):
            su = []
            for flat, lens in flat_u:
                arr = list(flat)
                rng2.shuffle(arr)
                pos = 0
                sl = []
                for L in lens:
                    sl.append(arr[pos : pos + L])
                    pos += L
                su.append(sl)
            nr, _, _ = rare_distinct_stats(su)
            nulls.append(nr)
        mnull = sum(nulls) / len(nulls)
        pval = sum(1 for v in nulls if v >= obs_r)
        top_ex = ", ".join(f"{a}+{b}({v})" for (a, b), v in hits.most_common(5))
        print(
            f"  {lbl:<18} RARE(>top15) within-para: obs={obs_r:5.2f}% null={mnull:5.2f}% "
            f"exc={obs_r - mnull:+5.2f}pp ({pval:>3}/100, N={n_bg}) | top: {top_ex}"
        )


if __name__ == "__main__":
    main()
