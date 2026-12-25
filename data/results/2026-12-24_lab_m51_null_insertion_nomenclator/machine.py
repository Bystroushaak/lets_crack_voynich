"""
M51: 15th-century Northern Italian nomenclator with null-word insertion
(25%-40% reversible nulls) + medieval medical glossary (latin_alphita) vs
Currier B (ZL + IT).

Tests two complementary detectors calibrated on 100%-RT null-inserted plants:
1. Within-paragraph skip-gram RARE (>top15) F5_distinct (A != B) at lag 1, 2, 3
   and union window dist <= 3 (catches ANY null insertion even if null class is unknown).
2. Systematic 12-class visible-null deletion unmasking on Currier B (ZL + IT):
   if a visible word class (qo-, o-, bench, gallows, short<=3, -y, -aiin, top15,
   no-e, has-e, non-gallows, non-bench) consists of nulls, deleting it immediately
   restores natural-language lag+1 RARE F5_distinct!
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


def fold_proclitics(words, proc_set):
    out = []
    i = 0
    n = len(words)
    while i < n:
        while i < n - 1 and words[i] in proc_set:
            i += 1
        out.append(words[i])
        i += 1
    return out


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


def load_voynich_paras(reading):
    pages = harness.load_b(reading)
    paras_surf = []
    paras_col = []
    shape = []
    for _, paras in pages.items():
        for para in paras:
            ls_s = [list(pl.words) for pl in para if pl.words]
            if ls_s:
                paras_surf.append(ls_s)
                paras_col.append([[parse_voynich_col(w) for w in ln] for ln in ls_s])
                shape.append([len(ln) for ln in ls_s])
    return paras_surf, paras_col, shape


def pack_paras_to_shape(tokens, shape):
    out = []
    pos = 0
    n = len(tokens)
    for lens in shape:
        lines = []
        for L in lens:
            if pos + L > n:
                pos = 0
            lines.append(tokens[pos : pos + L])
            pos += L
        out.append(lines)
    return out


class NullInsertionNomenclator:
    """
    100% reversible 15th-century nomenclator with visible null-word insertion.

    Inserts null words from a disjoint visible marker class ('NULL_00'..'NULL_19')
    at rate p_null per emitted slot, packing output into exact Currier B paragraph
    line lengths while guaranteeing read(write(plain)) == plain.
    """

    def __init__(self, p_null=0.35, n_null_types=20, seed=42):
        self.p_null = p_null
        self.null_vocab = [f"NULL_{i:02d}" for i in range(n_null_types)]
        self.seed = seed

    def write_stream(self, plain_words, total_slots):
        rng = random.Random(self.seed)
        out = []
        used_plain = []
        pi = 0
        n = len(plain_words)
        while len(out) < total_slots:
            if rng.random() < self.p_null:
                out.append(rng.choice(self.null_vocab))
            else:
                w = plain_words[pi % n]
                pi += 1
                out.append(w)
                used_plain.append(w)
        return out, used_plain

    def read_stream(self, coded_words):
        return [w for w in coded_words if not w.startswith("NULL_")]

    def build_and_verify(self, plain_words, shape):
        total_slots = sum(sum(lens) for lens in shape)
        coded, used_plain = self.write_stream(plain_words, total_slots)
        decoded = self.read_stream(coded)
        assert decoded == used_plain, "NullInsertionNomenclator RT mismatch!"
        return pack_paras_to_shape(coded, shape), len(used_plain), total_slots


def rare_skipgram_stats(paras, top15, max_lag=3):
    """
    Compute within-paragraph RARE (>top15) distinct (A != B) repeat token%
    at lag=1, lag=2, lag=3, and union dist<=3 (ordered pairs within distance 1..3).
    """
    out_rt = [0] * (max_lag + 1)
    out_tt = [0] * (max_lag + 1)
    for para in paras:
        bgs_lag = [[] for _ in range(max_lag + 1)]
        for ln in para:
            L = len(ln)
            for i in range(L):
                a = ln[i]
                if a in top15:
                    continue
                for d in range(1, max_lag + 1):
                    if i + d < L:
                        b = ln[i + d]
                        if b != a and b not in top15:
                            bgs_lag[d - 1].append((a, b))
                            bgs_lag[max_lag].append((a, b))
        for k in range(max_lag + 1):
            c = Counter(bgs_lag[k])
            out_tt[k] += len(bgs_lag[k])
            out_rt[k] += sum(v for v in c.values() if v >= 2)
    return [
        (out_rt[k] / out_tt[k] * 100.0 if out_tt[k] else 0.0)
        for k in range(max_lag + 1)
    ]


def eval_skipgrams(name, paras, n_shuf=60, seed=17):
    all_w = [w for p in paras for ln in p for w in ln]
    top15 = {w for w, _ in Counter(all_w).most_common(15)}
    c_all = Counter(all_w)
    hapax_pct = sum(1 for v in c_all.values() if v == 1) / len(c_all) * 100.0 if c_all else 0.0

    obs = rare_skipgram_stats(paras, top15, max_lag=3)
    flat_p = [([w for ln in p for w in ln], [len(ln) for ln in p]) for p in paras]
    rng = random.Random(seed)
    nulls = [[] for _ in range(4)]
    for _ in range(n_shuf):
        sp = []
        for flat, lens in flat_p:
            arr = list(flat)
            rng.shuffle(arr)
            pos = 0
            sl = []
            for L in lens:
                sl.append(arr[pos : pos + L])
                pos += L
            sp.append(sl)
        res = rare_skipgram_stats(sp, top15, max_lag=3)
        for k in range(4):
            nulls[k].append(res[k])
    excs = []
    pvals = []
    for k in range(4):
        m = sum(nulls[k]) / n_shuf
        excs.append(obs[k] - m)
        pvals.append(sum(1 for v in nulls[k] if v >= obs[k]))
    return {
        "name": name, "N": len(all_w), "hapax": hapax_pct,
        "obs": obs, "exc": excs, "p": pvals,
    }


def filter_and_eval_lag1(name, paras_surf, pred_keep, to_col=True, n_shuf=60, seed=51):
    """
    Delete all surface words where pred_keep(w) is False, optionally collapse
    remaining words to [COL], and measure within-paragraph lag+1 RARE (>top15) F5_distinct.
    """
    filtered = []
    kept = 0
    total = 0
    for para in paras_surf:
        new_lines = []
        for ln in para:
            total += len(ln)
            rem = [w for w in ln if pred_keep(w)]
            kept += len(rem)
            if len(rem) >= 2:
                new_lines.append([parse_voynich_col(w) for w in rem] if to_col else rem)
        if new_lines:
            filtered.append(new_lines)
    all_w = [w for p in filtered for ln in p for w in ln]
    top15 = {w for w, _ in Counter(all_w).most_common(15)}
    obs = rare_skipgram_stats(filtered, top15, max_lag=1)[0]
    flat_p = [([w for ln in p for w in ln], [len(ln) for ln in p]) for p in filtered]
    rng = random.Random(seed)
    nulls = []
    for _ in range(n_shuf):
        sp = []
        for flat, lens in flat_p:
            arr = list(flat)
            rng.shuffle(arr)
            pos = 0
            sl = []
            for L in lens:
                sl.append(arr[pos : pos + L])
                pos += L
            sp.append(sl)
        nulls.append(rare_skipgram_stats(sp, top15, max_lag=1)[0])
    m = sum(nulls) / n_shuf
    pv = sum(1 for v in nulls if v >= obs)
    del_pct = (1.0 - kept / total) * 100.0 if total else 0.0
    return name, del_pct, obs, obs - m, pv


def main():
    print("=== M51: 15th-century Null-Insertion Nomenclator & Glossary vs Currier B ===")
    zl_surf, zl_col, shape = load_voynich_paras("zl")
    it_surf, it_col, _ = load_voynich_paras("it")

    # Within-paragraph shuffled Currier B null
    rng = random.Random(777)
    shuf_b = []
    for para in zl_col:
        flat = [w for ln in para for w in ln]
        rng.shuffle(flat)
        pos = 0
        sl = []
        for ln in para:
            sl.append(flat[pos : pos + len(ln)])
            pos += len(ln)
        shuf_b.append(sl)

    lat_w = fold_proclitics(
        load_alpha_words(["latin_herbarium_egerton747.txt", "latin_trotula.txt", "latin_viterbo_de_balneis.txt"]),
        LAT_PROCLITICS,
    )
    ita_w = fold_proclitics(
        load_alpha_words(["italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt", "italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt"]),
        ITA_PROCLITICS,
    )
    alphita_w = fold_proclitics(load_alpha_words(["latin_alphita.txt"], max_words=35000), LAT_PROCLITICS)

    lat_paras = pack_paras_to_shape(lat_w, shape)
    alphita_paras = pack_paras_to_shape(alphita_w, shape)

    n25_paras, u25, t25 = NullInsertionNomenclator(p_null=0.25, seed=101).build_and_verify(lat_w, shape)
    n40_paras, u40, t40 = NullInsertionNomenclator(p_null=0.40, seed=102).build_and_verify(lat_w, shape)
    n35_ita, u35, t35 = NullInsertionNomenclator(p_null=0.35, seed=103).build_and_verify(ita_w, shape)
    print(
        f"Round-trip 100% PASS: NULL25_LAT ({u25}/{t25} real), "
        f"NULL40_LAT ({u40}/{t40} real), NULL35_ITA ({u35}/{t35} real)"
    )

    print("\n--- TABLE 1: Within-Para Skip-Gram RARE (>top15) F5_distinct (A!=B, 60x shuffle) ---")
    print(f"{'Dataset':<18} {'Hapax%':>6} | {'Lag+1':>11} {'Lag+2':>11} {'Lag+3':>11} | {'Union<=3':>11}")
    for name, data in [
        ("CURRIER_B_ZL_COL", zl_col),
        ("CURRIER_B_IT_COL", it_col),
        ("CURRIER_B_ZL_SURF", zl_surf),
        ("SHUF_B_PARA_NULL", shuf_b),
        ("LAT_PROC_0NULL", lat_paras),
        ("NULL25_LAT", n25_paras),
        ("NULL40_LAT", n40_paras),
        ("NULL35_ITA", n35_ita),
        ("LAT_ALPHITA_GLOS", alphita_paras),
    ]:
        r = eval_skipgrams(name, data, n_shuf=60, seed=17)
        c1 = f"{r['exc'][0]:+5.2f}({r['p'][0]:>2})"
        c2 = f"{r['exc'][1]:+5.2f}({r['p'][1]:>2})"
        c3 = f"{r['exc'][2]:+5.2f}({r['p'][2]:>2})"
        cu = f"{r['exc'][3]:+5.2f}({r['p'][3]:>2})"
        print(f"{r['name']:<18} {r['hapax']:>5.1f}% | {c1:>11} {c2:>11} {c3:>11} | {cu:>11}")

    print("\n--- TABLE 2: Calibration & 12-Class Visible-Null Deletion Unmasking (lag+1 RARE F5_distinct, 60x shuffle) ---")
    print(f"{'Filter':<18} | {'Plant40% (del%, exc, p)':<26} | {'ZL [COL] (del%, exc, p)':<26} | {'IT [COL] (del%, exc, p)':<26}")
    # Plant calibration: before vs after deleting NULL_*
    _, d0, _, e0, p0 = filter_and_eval_lag1("NO_DEL", n40_paras, lambda w: True, to_col=False, n_shuf=60)
    _, d1, _, e1, p1 = filter_and_eval_lag1("DEL_NULL", n40_paras, lambda w: not w.startswith("NULL_"), to_col=False, n_shuf=60)
    print(f"{'PLANT_BEFORE':<18} | del={d0:4.1f}% exc={e0:+5.2f}p ({p0:>2}/60) | {'—':<26} | {'—':<26}")
    print(f"{'PLANT_DEL_NULL':<18} | del={d1:4.1f}% exc={e1:+5.2f}p ({p1:>2}/60) | {'—':<26} | {'—':<26}")

    top15_zl = {w for w, _ in Counter(w for p in zl_surf for ln in p for w in ln).most_common(15)}
    top15_it = {w for w, _ in Counter(w for p in it_surf for ln in p for w in ln).most_common(15)}

    def make_filters(top15_set):
        return [
            ("DEL_QO", lambda w: not w.startswith("qo")),
            ("DEL_O_BARE", lambda w: not (w.startswith("o") and not w.startswith("qo"))),
            ("DEL_BENCH", lambda w: ("ch" not in w and "sh" not in w and not re.search(r"c[ktpf]h", w))),
            ("DEL_GALLOWS", lambda w: not any(c in w for c in "ktpf")),
            ("DEL_SHORT<=3", lambda w: len(w) > 3),
            ("DEL_END_Y", lambda w: not w.endswith("y")),
            ("DEL_END_AIIN", lambda w: not (w.endswith("aiin") or w.endswith("ain") or w.endswith("in"))),
            ("DEL_TOP15", lambda w: w not in top15_set),
            ("DEL_NO_E", lambda w: "e" in w),
            ("DEL_HAS_E", lambda w: "e" not in w),
            ("KEEP_ONLY_GAL", lambda w: any(c in w for c in "ktpf")),
            ("KEEP_ONLY_BNCH", lambda w: ("ch" in w or "sh" in w or bool(re.search(r"c[ktpf]h", w)))),
        ]

    f_zl = make_filters(top15_zl)
    f_it = make_filters(top15_it)
    for (fname, pred_z), (_, pred_i) in zip(f_zl, f_it):
        _, dz, _, ez, pz = filter_and_eval_lag1(fname, zl_surf, pred_z, to_col=True, n_shuf=60)
        _, di, _, ei, pi = filter_and_eval_lag1(fname, it_surf, pred_i, to_col=True, n_shuf=60)
        sz = f"del={dz:4.1f}% exc={ez:+5.2f}p ({pz:>2}/60)"
        si = f"del={di:4.1f}% exc={ei:+5.2f}p ({pi:>2}/60)"
        print(f"{fname:<18} | {'—':<26} | {sz:<26} | {si:<26}")


if __name__ == "__main__":
    main()
