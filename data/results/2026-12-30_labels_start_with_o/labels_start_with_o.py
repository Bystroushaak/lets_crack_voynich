"""
Share of image labels whose first word starts with `o` (and `q`), against running text and a length-matched null.

Question: what fraction of labels (loci of kind L) start with `o`, for which set of loci, and is that more than a
word of the same length drawn from running text of the same page would give?
Measure: share of labels whose first word (as written, EVA) starts with `o` / `q`; per set, per type, one-word labels
separately; the same share for all words of paragraph text and for the first word of a line of paragraph text.
Null: for every label one word of the same length (characters of the first word) drawn from the paragraph words of
the same page (fallback: pages of the same picture kind, then all pages), N_DRAWS draws; the exact expectation
under the same pools is given too. Two-sided empirical p of the observed share.
Control: a planted excess of `o` (a fraction of the non-`o` pseudo-labels forced to start with `o`) must be detected
by the same test, and unplanted pseudo-labels must not be (false-positive rate at alpha 0.05).
Nothing is merged: the first word as written, ZL / IT / default reading (his pages where he has read them).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-12-30_labels_start_with_o/labels_start_with_o.py
"""

from __future__ import annotations

import collections
import sys
from pathlib import Path

import numpy as np

from box import sources
import metrics

OUT = Path(__file__).resolve().parent
N_DRAWS = 1000
CONTROL_TRIALS = 100
CONTROL_DRAWS = 300
SEED = 20261230
CLEAN = metrics.LAYERS["clean"]

WHEEL_PAGES = ("f57v", "f66r", "f49v", "f76r")
MAP_PAGES = ("f85", "f86", "fRos")
READINGS = (("default", None), ("zl", "zl"), ("it", "it"))


def load(reading, kind, layers):
    kw = {"kind": kind, "layers": layers}
    if reading:
        kw["reading"] = reading
    return sources.pages(**kw)


def labels_of(reading):
    """Returns one record per label locus: locus, page, type, words, picture."""
    text = load(reading, "L", ())
    pics = {page.name: page.picture for page in text}
    loci = collections.OrderedDict()
    for word in text.words():
        loci.setdefault(word.locus, []).append(word)
    out = []
    for locus, ws in loci.items():
        out.append({"locus": locus, "page": ws[0].page, "type": ws[0].locus_type, "first": ws[0].written,
                    "n_words": len(ws), "words": [w.written for w in ws], "picture": pics.get(ws[0].page, "")})
    return out


def reason_excluded(rec):
    if rec["type"] == "L0":
        return "L0"
    if rec["page"].startswith(MAP_PAGES):
        return "map"
    if rec["page"] in WHEEL_PAGES:
        return "wheel_page"
    return ""


def pools_of(reading):
    """Returns paragraph words by (scope, key) -> length -> array of first-letter flags, and the text baselines."""
    text = load(reading or "zl", "P", CLEAN)
    by_page = collections.defaultdict(lambda: collections.defaultdict(list))
    by_pic = collections.defaultdict(lambda: collections.defaultdict(list))
    by_all = collections.defaultdict(list)
    first_word = []
    all_words = []
    pic_of = {page.name: page.picture for page in text}
    for page in text:
        for line in page.lines():
            for word in line:
                s = word.written
                if not s:
                    continue
                flag = (s[0] == "o", s[0] == "q")
                by_page[page.name][len(s)].append(flag)
                by_pic[pic_of[page.name]][len(s)].append(flag)
                by_all[len(s)].append(flag)
                all_words.append(flag)
                if word.index == 0 and word.sign_kind != "P":
                    first_word.append(flag)
    freeze = lambda d: {k: np.array(v, dtype=np.int8) for k, v in d.items()}
    return ({k: freeze(v) for k, v in by_page.items()}, {k: freeze(v) for k, v in by_pic.items()}, freeze(by_all),
            np.array(all_words, dtype=np.int8), np.array(first_word, dtype=np.int8))


def pool_for(rec, pools):
    by_page, by_pic, by_all = pools[:3]
    n = len(rec["first"])
    for scope, arr in (("page", by_page.get(rec["page"], {}).get(n)), ("picture", by_pic.get(rec["picture"], {}).get(n)),
                       ("all", by_all.get(n))):
        if arr is not None and len(arr) >= 5:
            return scope, arr
    return "all", by_all[min(by_all, key=lambda k: abs(k - n))]


def null_matrix(arrs, n_draws, rng, col):
    """Returns the share of `o` (col 0) or `q` (col 1) per draw, one word per label."""
    total = np.zeros(n_draws)
    for arr in arrs:
        total += arr[rng.integers(0, len(arr), size=n_draws), col]
    return total / len(arrs)


def p_two_sided(obs, null):
    hi = (1 + np.sum(null >= obs - 1e-12)) / (1 + len(null))
    lo = (1 + np.sum(null <= obs + 1e-12)) / (1 + len(null))
    return min(1.0, 2 * min(hi, lo))


def measure(recs, pools, rng, col=0):
    n = len(recs)
    if n == 0:
        return None
    obs = np.mean([r["first"][0] == "oq"[col] for r in recs])
    scoped = [pool_for(r, pools) for r in recs]
    arrs = [a for _, a in scoped]
    null = null_matrix(arrs, N_DRAWS, rng, col)
    expect = np.mean([a[:, col].mean() for a in arrs])
    return {"n": n, "obs": obs, "null_mean": null.mean(), "null_sd": null.std(), "expect": expect,
            "p": p_two_sided(obs, null), "fallback": sum(s != "page" for s, _ in scoped) / n}


def control(recs, pools, rng):
    """Planted excess of `o` into pseudo-labels drawn from the pools, tested by the same test."""
    arrs = [pool_for(r, pools)[1] for r in recs]
    n = len(arrs)
    out = {}
    for name, q in (("none", 0.0), ("plus_small", 0.06), ("plus_big", 0.15)):
        hits = 0
        for _ in range(CONTROL_TRIALS):
            pseudo = np.array([a[rng.integers(0, len(a)), 0] for a in arrs], dtype=float)
            flip = (pseudo == 0) & (rng.random(n) < q)
            pseudo[flip] = 1.0
            obs = pseudo.mean()
            null = null_matrix(arrs, CONTROL_DRAWS, rng, 0)
            hits += p_two_sided(obs, null) <= 0.05
        out[name] = hits / CONTROL_TRIALS
    return out


def second_char_shares(words):
    """Returns the shares (%) of the second character among the words starting with `o` that have one."""
    c = collections.Counter(w[1] for w in words if len(w) > 1 and w[0] == "o")
    n = sum(c.values())
    return {k: 100 * v / n for k, v in c.items()}, n


def extras(recs, pic, reading, emit, rows, rname):
    """Counts added after review: all words in labels, later words of multi-word labels, `ok`/`ot`, spread by page."""
    allw = [w for r in recs for w in r["words"] if w]
    for tag, rs in (("all_words_in_labels_all_loci", recs), ("all_words_in_labels_pictures", pic)):
        ws = [w for r in rs for w in r["words"] if w]
        k = sum(w[0] == "o" for w in ws)
        emit(f"{tag}: {k} of {len(ws)} = {fmt(k / len(ws))}% start with o")
        rows.append((rname, tag, "o", len(ws), k / len(ws), "", "", "", "", ""))
    multi = [r for r in pic if r["n_words"] > 1]
    first = [r["words"][0] for r in multi]
    later = [w for r in multi for w in r["words"][1:]]
    ko, kl = sum(w[0] == "o" for w in first), sum(w[0] == "o" for w in later)
    emit(f"multi-word image labels: {len(multi)}; first word o {ko} of {len(first)} = {fmt(ko / len(first))}%; later words o {kl} of {len(later)} = {fmt(kl / len(later))}%")
    rows.append((rname, "multi_word_pictures_first_word", "o", len(first), ko / len(first), "", "", "", "", ""))
    rows.append((rname, "multi_word_pictures_later_words", "o", len(later), kl / len(later), "", "", "", "", ""))
    text = load(reading or "zl", "P", CLEAN)
    tw = [w.written for w in text.words() if w.written]
    firsts = [r["first"] for r in pic]
    for pref in ("ok", "ot"):
        kk = sum(w.startswith(pref) for w in firsts)
        emit(f"image labels starting {pref}: {kk} of {len(firsts)} = {fmt(kk / len(firsts))}%")
    kk = sum(w.startswith(("ok", "ot")) for w in firsts)
    kt = sum(w.startswith(("ok", "ot")) for w in tw)
    emit(f"image labels starting ok or ot: {kk} of {len(firsts)} = {fmt(kk / len(firsts))}%; text words ok or ot: {kt} of {len(tw)} = {fmt(kt / len(tw))}%")
    rows.append((rname, "pictures_first_word_ok_or_ot", "ok|ot", len(firsts), kk / len(firsts), "", "", "", "", ""))
    rows.append((rname, "text_words_ok_or_ot", "ok|ot", len(tw), kt / len(tw), "", "", "", "", ""))
    sl, nl = second_char_shares(firsts)
    st, nt = second_char_shares(tw)
    top = lambda d: " ".join(f"{k} {v:.1f}" for k, v in sorted(d.items(), key=lambda x: -x[1])[:6])
    emit(f"second character after o (%), image labels (n={nl}): {top(sl)}")
    emit(f"second character after o (%), text words (n={nt}): {top(st)}")
    bypage = collections.defaultdict(list)
    for r in pic:
        bypage[r["page"]].append(r["first"][0] == "o")
    big = {p: v for p, v in bypage.items() if len(v) >= 8}
    shares = {p: sum(v) / len(v) for p, v in big.items()}
    low = sorted(p for p, x in shares.items() if x < 0.4)
    emit(f"pages with 8+ image labels: {len(big)}; share of o from {fmt(min(shares.values()))} to {fmt(max(shares.values()))}%; below 40%: {len(low)} ({' '.join(low)})")
    rows.append((rname, "pages_8plus_below_40pct", "o", len(big), len(low), "", "", "", "", ""))


def fmt(x):
    return f"{100 * x:.1f}"


def main():
    rng = np.random.default_rng(SEED)
    lines = []
    rows = []
    ctl_rows = []

    def emit(s=""):
        print(s)
        lines.append(s)

    emit(sources.banner(sources.pages(kind="L", reading="zl", layers=())))
    emit(f"seed {SEED}; draws {N_DRAWS}; control trials {CONTROL_TRIALS} x {CONTROL_DRAWS} draws; first word as written (EVA), nothing merged")
    for rname, reading in READINGS:
        recs = labels_of(reading)
        pools = pools_of(reading)
        all_w, first_w = pools[3], pools[4]
        emit(f"\n=== reading {rname} ===")
        emit(f"text baseline (paragraph words, clean layers): all words n={len(all_w)} o {fmt(all_w[:, 0].mean())}% q {fmt(all_w[:, 1].mean())}%; "
             f"first word of a line (not paragraph start) n={len(first_w)} o {fmt(first_w[:, 0].mean())}% q {fmt(first_w[:, 1].mean())}%")
        for key, val in (("text_all_words", all_w), ("text_line_first", first_w)):
            rows.append((rname, key, "o", len(val), val[:, 0].mean(), "", "", "", "", ""))
            rows.append((rname, key, "q", len(val), val[:, 1].mean(), "", "", "", "", ""))
        why = collections.Counter(reason_excluded(r) for r in recs)
        emit(f"label loci {len(recs)}; excluded for (b): {dict(why)}")
        sets = collections.OrderedDict()
        sets["a_all_loci"] = recs
        pic = [r for r in recs if not reason_excluded(r)]
        sets["b_pictures"] = pic
        for t in sorted({r["type"] for r in recs}):
            sets[f"c_type_{t}_all_pages"] = [r for r in recs if r["type"] == t]
            if t != "L0":
                sets[f"c_type_{t}_pictures"] = [r for r in pic if r["type"] == t]
        sets["d_one_word_all_loci"] = [r for r in recs if r["n_words"] == 1]
        sets["d_one_word_pictures"] = [r for r in pic if r["n_words"] == 1]
        sets["d_multi_word_pictures"] = [r for r in pic if r["n_words"] > 1]
        emit(f"{'set':34s} {'n':>5s} {'o%':>6s} {'null%':>6s} {'sd':>4s} {'p':>6s} {'q%':>5s} {'qnull%':>6s} {'fallback%':>9s}")
        for sname, sub in sets.items():
            if not sub:
                continue
            mo = measure(sub, pools, rng, 0)
            mq = measure(sub, pools, rng, 1)
            emit(f"{sname:34s} {mo['n']:5d} {fmt(mo['obs']):>6s} {fmt(mo['null_mean']):>6s} {fmt(mo['null_sd']):>4s} "
                 f"{mo['p']:6.3f} {fmt(mq['obs']):>5s} {fmt(mq['null_mean']):>6s} {fmt(mo['fallback']):>9s}")
            rows.append((rname, sname, "o", mo["n"], mo["obs"], mo["null_mean"], mo["null_sd"], mo["expect"], mo["p"], mo["fallback"]))
            rows.append((rname, sname, "q", mq["n"], mq["obs"], mq["null_mean"], mq["null_sd"], mq["expect"], mq["p"], mq["fallback"]))
        extras(recs, pic, reading, emit, rows, rname)
        emit("control (detection rate at p<=0.05; none = false-positive rate; plus_small = 6% of the non-o pseudo-labels forced to o, about +5 pp; plus_big = 15%, about +12 pp):")
        for sname in ("a_all_loci", "b_pictures", "c_type_Lz_pictures", "c_type_Lf_pictures", "d_one_word_pictures"):
            sub = sets.get(sname)
            if not sub:
                continue
            c = control(sub, pools, rng)
            emit(f"  {sname:30s} n={len(sub):4d} none {c['none']:.2f}  plus_small {c['plus_small']:.2f}  plus_big {c['plus_big']:.2f}")
            ctl_rows.append((rname, sname, len(sub), c["none"], c["plus_small"], c["plus_big"]))

    with open(OUT / "labels_start_with_o.tsv", "w") as f:
        f.write("reading\tset\tletter\tn\tobserved\tnull_mean\tnull_sd\texpected\tp_two_sided\tfallback_share\n")
        for r in rows:
            f.write("\t".join(f"{x:.4f}" if isinstance(x, float) else str(x) for x in r) + "\n")
    with open(OUT / "labels_start_with_o_control.tsv", "w") as f:
        f.write("reading\tset\tn\tfalse_positive_rate\tdetected_plus_small\tdetected_plus_big\n")
        for r in ctl_rows:
            f.write("\t".join(f"{x:.2f}" if isinstance(x, float) else str(x) for x in r) + "\n")
    (OUT / "labels_start_with_o_run.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
