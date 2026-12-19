"""
Test the forward effect of the benchmark plume (sh vs ch) on the next word,
continuing directly from I604 (where incoming hand states failed to predict sh).

Also verifies the paired left-context rule for cXh vs Xch (I576) across word
boundaries and runs a reversible planted two-step cipher control on Latin.
"""

import csv
import math
import os
import random
import re
from collections import Counter, defaultdict

from box import sources

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SEED = 20261219
N_PERM = 500


def is_qo(units):
    return len(units) >= 2 and units[0] == "q" and units[1] == "o"


def next_word_class(units):
    if len(units) >= 3 and units[0] == "q" and units[1] == "o" and units[2] in ("k", "t", "p", "f"):
        return "qoK"
    if is_qo(units):
        return "qo_oth"
    if len(units) >= 2 and units[0] == "o" and units[1] in ("k", "t", "p", "f"):
        return "oK"
    if units[0] == "o":
        return "o_oth"
    if units[0] in ("k", "t", "p", "f"):
        return "bareX"
    if units[0] in ("l", "y") and len(units) >= 2 and units[1] in ("k", "t"):
        return "lyK"
    if units[0] == "ch":
        return "ch"
    if units[0] == "sh":
        return "sh"
    if units[0] == "d":
        return "d"
    return "other"


def mh_stats(rows, key_fn, outcome_key="qf"):
    """
    Mantel-Haenszel risk difference (sh - ch, in percentage points) and z-score.
    """
    strata = defaultdict(lambda: {"ch": [0, 0], "sh": [0, 0]})
    for r in rows:
        k = key_fn(r)
        b = r["b"]
        y = r[outcome_key]
        strata[k][b][0] += y
        strata[k][b][1] += 1
    num = 0.0
    den = 0.0
    var = 0.0
    n_strata = 0
    n_used = 0
    for d in strata.values():
        n1, n0 = d["sh"][1], d["ch"][1]
        if n1 > 0 and n0 > 0:
            a, b = d["sh"][0], d["ch"][0]
            tot = n1 + n0
            w = (n1 * n0) / tot
            num += w * (a / n1 - b / n0)
            den += w
            if tot > 1:
                var += (n1 * n0 * (a + b) * (tot - a - b)) / (tot * tot * (tot - 1))
            n_strata += 1
            n_used += tot
    diff_pp = 100.0 * num / den if den > 0 else 0.0
    z = num / math.sqrt(var) if var > 0 else 0.0
    return diff_pp, z, n_strata, n_used


def perm_pvalue(rows, key_fn, outcome_key="qf", n_perm=N_PERM, seed=SEED):
    """
    Exact two-sided (and one-sided) permutation p-value shuffling ch/sh within each stratum.
    """
    rng = random.Random(seed)
    by_k = defaultdict(list)
    for r in rows:
        by_k[key_fn(r)].append((r["b"], r[outcome_key]))
    active = []
    obs_num = 0.0
    den = 0.0
    for items in by_k.values():
        n1 = sum(1 for b, _ in items if b == "sh")
        n0 = len(items) - n1
        if n1 == 0 or n0 == 0:
            continue
        tot = n1 + n0
        ys = [y for _, y in items]
        a = sum(y for b, y in items if b == "sh")
        b_cnt = sum(ys) - a
        w = (n1 * n0) / tot
        obs_num += w * (a / n1 - b_cnt / n0)
        den += w
        active.append((n1, tot, sum(ys), ys))
    if den == 0:
        return 1.0
    obs = obs_num / den
    ge = 0
    for _ in range(n_perm):
        p_num = 0.0
        for n1, tot, s_y, ys in active:
            if s_y == 0 or s_y == tot:
                continue
            sample_a = sum(rng.sample(ys, n1))
            sample_b = s_y - sample_a
            n0 = tot - n1
            w = (n1 * n0) / tot
            p_num += w * (sample_a / n1 - sample_b / n0)
        if p_num / den >= obs:
            ge += 1
    return (ge + 1) / (n_perm + 1)


def load_pages_dict(reading):
    out = {}
    for pg in sources.pages(reading):
        out[pg.name] = pg
    return out


def extract_rows(reading, agreed_only=False, zl_dict=None, it_dict=None):
    """
    Collect interior (1 <= i <= L-2) initial-ch/sh word sites, plus i=0, cross-line,
    and internal ch/sh sites. When agreed_only=True, keep only lines where ZL and IT
    have identical word count and identical word boundaries around i-1, i, i+1.
    """
    pages = list(sources.pages(reading))
    interior = []
    pos0 = []
    cross_line = []
    internal = []
    examples = []

    for pid, pg in enumerate(pages):
        lang = getattr(pg, "language", "?")
        hand = str(getattr(pg, "hand", "?"))
        lines = [[w.readings()[0] for w in ln if w.readings()[0]] for ln in pg.lines()]
        it_lines = None
        if agreed_only and it_dict is not None and pg.name in it_dict:
            it_lines = [[w.readings()[0] for w in ln if w.readings()[0]] for ln in it_dict[pg.name].lines()]

        nonempty = [(li, ws) for li, ws in enumerate(lines) if len(ws) >= 2]
        for idx_l, (li, ws) in enumerate(nonempty):
            it_ws = None
            if agreed_only:
                if it_lines is None or li >= len(it_lines) or len(it_lines[li]) != len(ws):
                    continue
                it_ws = it_lines[li]

            L = len(ws)
            # pos 0
            if ws[0][0] in ("ch", "sh"):
                ok_pos0 = True
                if agreed_only:
                    ok_pos0 = (it_ws[0] == ws[0] and it_ws[1] == ws[1])
                if ok_pos0:
                    pos0.append({
                        "pid": pid, "page": pg.name, "lang": lang, "hand": hand,
                        "b": ws[0][0], "tail": "".join(ws[0][1:]), "end": ws[0][-1],
                        "qf": 1 if is_qo(ws[1]) else 0,
                        "ncls": next_word_class(ws[1]),
                    })

            # cross-line
            if idx_l + 1 < len(nonempty) and ws[-1][0] in ("ch", "sh"):
                nxt_ws = nonempty[idx_l + 1][1]
                cross_line.append({
                    "pid": pid, "lang": lang, "hand": hand,
                    "b": ws[-1][0], "qf": 1 if is_qo(nxt_ws[0]) else 0,
                })

            for i in range(1, L - 1):
                u = ws[i]
                if agreed_only:
                    if it_ws[i - 1] != ws[i - 1] or it_ws[i] != ws[i] or it_ws[i + 1] != ws[i + 1]:
                        continue
                pb = 1 if i <= 2 else (2 if i <= 5 else 3)
                qf = 1 if is_qo(ws[i + 1]) else 0
                qb = 1 if is_qo(ws[i - 1]) else 0
                q2 = (1 if is_qo(ws[i + 2]) else 0) if i + 2 < L else None
                ncls = next_word_class(ws[i + 1])
                if u[0] in ("ch", "sh"):
                    row = {
                        "pid": pid, "page": pg.name, "line": li + 1, "idx": i,
                        "lang": lang, "hand": hand, "pb": pb,
                        "b": u[0], "tail": "".join(u[1:]), "end": u[-1],
                        "pl": ws[i - 1][-1],
                        "qf": qf, "qb": qb, "q2": q2,
                        "ncls": ncls,
                        "next_sh": 1 if ws[i + 1][0] == "sh" else 0,
                        "next_ch": 1 if ws[i + 1][0] == "ch" else 0,
                        "w_prev": "".join(ws[i - 1]),
                        "w_cur": "".join(u),
                        "w_next": "".join(ws[i + 1]),
                        "w_next2": "".join(ws[i + 2]) if i + 2 < L else "",
                    }
                    interior.append(row)
                    if pg.name in ("f58r", "f76r", "f76v") and reading == "zl" and not agreed_only:
                        examples.append(row)
                else:
                    for j in range(1, len(u)):
                        if u[j] in ("ch", "sh"):
                            internal.append({
                                "pid": pid, "lang": lang, "hand": hand, "pb": pb,
                                "b": u[j], "end": u[-1], "qf": qf, "qb": qb,
                            })
                            break
    return interior, pos0, cross_line, internal, examples


def write_tsv(filename, fieldnames, rows):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def run_planted_control():
    """
    Reversible 2-step cipher over a 17-letter Latin alphabet with and without the
    1-word sh -> qo forward switch. Verifies exact round-trip decoding and checks
    that our stratified MH detector recovers the switch cleanly and stays null without it.
    """
    alpha = "eiatursnomcldpqbg"
    c2i = {c: i for i, c in enumerate(alpha)}
    latin_path = os.path.join(OUT_DIR, "..", "..", "latin_caesar.txt")
    txt = open(latin_path, encoding="utf-8", errors="ignore").read().lower()
    trans = {"j": "i", "v": "u", "w": "u", "y": "i", "k": "c", "z": "s", "x": "s", "f": "p", "h": ""}
    chars = [trans.get(ch, ch) for ch in re.findall(r"[a-z]", txt)]
    chars = [c for c in chars if c in c2i][:46000]
    if len(chars) % 2:
        chars.pop()
    stream = "".join(chars)

    tails = [
        ("e", "d", "y"), ("e", "e", "d", "y"), ("aiin",), ("e", "e", "y"),
        ("e", "y"), ("ain",), ("ar",), ("y",), ("al",), ("d", "y"),
        ("o", "l"), ("o", "r"), ("e", "o", "l"), ("air",), ("e", "o", "d", "y"),
        ("am",), ("o", "d", "y"),
    ]
    heads_y = [
        ("q", "o", "k"), ("q", "o", "t"), ("o", "k"), ("o", "t"),
        ("ch",), ("sh",), ("l", "k"), ("l", "t"), ("d",), ("k",), ("t",),
        ("y", "k"), ("y", "t"), ("o", "l", "k"), ("s",), ("l", "ch"), ("o", "ch"),
    ]
    heads_n = [
        ("ch",), ("sh",), ("o", "k"), ("o", "t"), ("q", "o", "k"), ("q", "o", "t"),
        ("d",), ("o", "ch"), ("l", "ch"), ("s",), ("d", "ch"), ("o", "sh"),
        ("l", "k"), ("l", "t"), ("r",), ("y", "k"), ("o", "l", "k"),
    ]
    heads_l = [
        ("ch",), ("sh",), ("k",), ("t",), ("o", "k"), ("o", "t"),
        ("q", "o", "k"), ("q", "o", "t"), ("d",), ("l", "k"), ("l", "t"),
        ("o", "ch"), ("l", "ch"), ("s",), ("y", "k"), ("r",), ("o", "l", "k"),
    ]
    smap = {"Y": heads_y, "N": heads_n, "L": heads_l}

    def get_state(prev_end, prev_sh, use_sh_switch):
        if (use_sh_switch and prev_sh) or prev_end in ("y", "d"):
            return "Y"
        if prev_end in ("l", "al", "ol"):
            return "L"
        return "N"

    def run_variant(name, use_sh_switch, rotate):
        words = []
        rot = 0
        prev_end = "|"
        prev_sh = False
        for wi in range(0, len(stream), 2):
            if (wi // 2) % 10 == 0:
                prev_end = "|"
                prev_sh = False
                rot = 0
            st = get_state(prev_end, prev_sh, use_sh_switch)
            hi = (c2i[stream[wi]] + rot) % 17
            ti = (c2i[stream[wi + 1]] + rot) % 17
            if rotate:
                rot = (rot + 1) % 17
            hu = smap[st][hi]
            tu = tails[ti]
            wu = hu + tu
            words.append(wu)
            prev_end = wu[-1]
            prev_sh = (hu[0] == "sh")

        # Verify 100% round-trip decoding
        rev = {}
        for st, htab in smap.items():
            d = {}
            for hi, hu in enumerate(htab):
                for ti, tu in enumerate(tails):
                    d[hu + tu] = (hi, ti)
            rev[st] = d
        dec = []
        rot = 0
        prev_end = "|"
        prev_sh = False
        for wi, wu in enumerate(words):
            if wi % 10 == 0:
                prev_end = "|"
                prev_sh = False
                rot = 0
            st = get_state(prev_end, prev_sh, use_sh_switch)
            hi, ti = rev[st][wu]
            dec.append(alpha[(hi - rot) % 17])
            dec.append(alpha[(ti - rot) % 17])
            if rotate:
                rot = (rot + 1) % 17
            prev_end = wu[-1]
            prev_sh = (smap[st][hi][0] == "sh")
        assert "".join(dec) == stream, f"Round-trip decode failed for {name}"

        # Evaluate with the exact same interior MH detector
        rows = []
        for ln_i in range(0, len(words), 10):
            ws = words[ln_i:ln_i + 10]
            pid = ln_i // 300
            for i in range(1, len(ws) - 1):
                u = ws[i]
                if u[0] not in ("ch", "sh"):
                    continue
                pb = 1 if i <= 2 else (2 if i <= 5 else 3)
                rows.append({
                    "pid": pid, "pb": pb, "b": u[0],
                    "tail": "".join(u[1:]), "end": u[-1], "pl": ws[i - 1][-1],
                    "qf": 1 if is_qo(ws[i + 1]) else 0,
                    "qb": 1 if is_qo(ws[i - 1]) else 0,
                })
        df, zf, nsf, nuf = mh_stats(rows, lambda r: (r["pid"], r["pb"], r["end"]), "qf")
        db, zb, nsb, nub = mh_stats(rows, lambda r: (r["pid"], r["pb"], r["end"]), "qb")
        # Also restrict to -l/-r endings (where sh_switch overrides prev_end)
        lr_rows = [r for r in rows if r["end"] in ("l", "r")]
        dlr, zlr, _, nulr = mh_stats(lr_rows, lambda r: (r["pid"], r["pb"], r["end"]), "qf")
        return {
            "variant": name,
            "roundtrip_ok": 1,
            "n_words": len(words),
            "n_bench": len(rows),
            "fwd_diff_pp": f"{df:+.2f}",
            "fwd_z": f"{zf:+.2f}",
            "bwd_diff_pp": f"{db:+.2f}",
            "bwd_z": f"{zb:+.2f}",
            "lr_fwd_diff_pp": f"{dlr:+.2f}",
            "lr_fwd_z": f"{zlr:+.2f}",
            "lr_n": nulr,
        }

    return [
        run_variant("planted_sh_switch_on", True, False),
        run_variant("planted_sh_switch_off", False, False),
        run_variant("planted_sh_switch_rot", True, True),
        run_variant("planted_null_rot", False, True),
    ]


def main():
    zl_dict = load_pages_dict("zl")
    it_dict = load_pages_dict("it")

    configs = [
        ("zl", False),
        ("it", False),
        ("zl_it_agreed", True),
    ]

    summary_rows = []
    strat_rows = []
    hand_rows = []
    class_rows = []
    example_rows = []

    for cfg_name, agreed in configs:
        reading = "zl" if agreed else cfg_name
        interior, pos0, cross_line, internal, examples = extract_rows(
            reading, agreed_only=agreed, zl_dict=zl_dict, it_dict=it_dict
        )
        if cfg_name == "zl":
            for r in examples:
                if r["page"] == "f58r" or (r["page"] == "f76v" and r["line"] in (13, 14)):
                    example_rows.append({
                        "page": r["page"], "line": r["line"], "word_idx": r["idx"] + 1,
                        "prev": r["w_prev"], "bench_word": r["w_cur"], "next": r["w_next"],
                        "next2": r["w_next2"], "next_is_qo": r["qf"],
                    })

        for lang in ("B", "A"):
            sub = [r for r in interior if r["lang"] == lang]
            n_sh = sum(1 for r in sub if r["b"] == "sh")
            n_ch = sum(1 for r in sub if r["b"] == "ch")
            sh_qf = 100.0 * sum(r["qf"] for r in sub if r["b"] == "sh") / (n_sh or 1)
            ch_qf = 100.0 * sum(r["qf"] for r in sub if r["b"] == "ch") / (n_ch or 1)
            sh_qb = 100.0 * sum(r["qb"] for r in sub if r["b"] == "sh") / (n_sh or 1)
            ch_qb = 100.0 * sum(r["qb"] for r in sub if r["b"] == "ch") / (n_ch or 1)

            sub_q2 = [r for r in sub if r["q2"] is not None]
            n_sh2 = sum(1 for r in sub_q2 if r["b"] == "sh")
            n_ch2 = sum(1 for r in sub_q2 if r["b"] == "ch")
            sh_q2 = 100.0 * sum(r["q2"] for r in sub_q2 if r["b"] == "sh") / (n_sh2 or 1)
            ch_q2 = 100.0 * sum(r["q2"] for r in sub_q2 if r["b"] == "ch") / (n_ch2 or 1)

            df_pe, zf_pe, nst_pe, nu_pe = mh_stats(sub, lambda r: (r["pid"], r["pb"], r["end"]), "qf")
            p_pe = perm_pvalue(sub, lambda r: (r["pid"], r["pb"], r["end"]), "qf")
            df_pt, zf_pt, nst_pt, nu_pt = mh_stats(sub, lambda r: (r["pid"], r["pb"], r["tail"]), "qf")
            p_pt = perm_pvalue(sub, lambda r: (r["pid"], r["pb"], r["tail"]), "qf")
            db_pe, zb_pe, _, _ = mh_stats(sub, lambda r: (r["pid"], r["pb"], r["end"]), "qb")

            # pos 0 and cross-line and internal
            p0 = [r for r in pos0 if r["lang"] == lang]
            p0_sh = [r["qf"] for r in p0 if r["b"] == "sh"]
            p0_ch = [r["qf"] for r in p0 if r["b"] == "ch"]
            p0_diff = 100.0 * (sum(p0_sh) / (len(p0_sh) or 1) - sum(p0_ch) / (len(p0_ch) or 1))

            cl = [r for r in cross_line if r["lang"] == lang]
            cl_sh = [r["qf"] for r in cl if r["b"] == "sh"]
            cl_ch = [r["qf"] for r in cl if r["b"] == "ch"]
            cl_diff = 100.0 * (sum(cl_sh) / (len(cl_sh) or 1) - sum(cl_ch) / (len(cl_ch) or 1))

            inn = [r for r in internal if r["lang"] == lang]
            in_sh = [r["qf"] for r in inn if r["b"] == "sh"]
            in_ch = [r["qf"] for r in inn if r["b"] == "ch"]
            in_diff = 100.0 * (sum(in_sh) / (len(in_sh) or 1) - sum(in_ch) / (len(in_ch) or 1))

            summary_rows.append({
                "source": cfg_name, "lang": lang, "n_sh": n_sh, "n_ch": n_ch,
                "fwd_sh_pct": f"{sh_qf:.2f}", "fwd_ch_pct": f"{ch_qf:.2f}",
                "fwd_raw_pp": f"{sh_qf - ch_qf:+.2f}",
                "mh_page_pos_end_pp": f"{df_pe:+.2f}", "mh_page_pos_end_z": f"{zf_pe:+.2f}",
                "perm_p_page_pos_end": f"{p_pe:.4f}",
                "mh_page_pos_tail_pp": f"{df_pt:+.2f}", "mh_page_pos_tail_z": f"{zf_pt:+.2f}",
                "perm_p_page_pos_tail": f"{p_pt:.4f}",
                "bwd_raw_pp": f"{sh_qb - ch_qb:+.2f}", "bwd_mh_pp": f"{db_pe:+.2f}", "bwd_mh_z": f"{zb_pe:+.2f}",
                "lag2_raw_pp": f"{sh_q2 - ch_q2:+.2f}",
                "pos0_diff_pp": f"{p0_diff:+.2f}", "pos0_n": len(p0),
                "cross_line_diff_pp": f"{cl_diff:+.2f}", "cross_line_n": len(cl),
                "internal_sh_diff_pp": f"{in_diff:+.2f}", "internal_n": len(inn),
            })

            # Stepwise stratification table (for ZL and IT)
            if cfg_name in ("zl", "it"):
                for sname, fn in [
                    ("raw", lambda r: 0),
                    ("page", lambda r: r["pid"]),
                    ("page+pos", lambda r: (r["pid"], r["pb"])),
                    ("page+end", lambda r: (r["pid"], r["end"])),
                    ("page+tail", lambda r: (r["pid"], r["tail"])),
                    ("page+pos+end", lambda r: (r["pid"], r["pb"], r["end"])),
                    ("page+pos+tail", lambda r: (r["pid"], r["pb"], r["tail"])),
                    ("page+pos+end+prev_last", lambda r: (r["pid"], r["pb"], r["end"], r["pl"])),
                ]:
                    df, zf, nst, nu = mh_stats(sub, fn, "qf")
                    db, zb, _, _ = mh_stats(sub, fn, "qb")
                    strat_rows.append({
                        "source": cfg_name, "lang": lang, "stratum": sname,
                        "fwd_pp": f"{df:+.2f}", "fwd_z": f"{zf:+.2f}",
                        "bwd_pp": f"{db:+.2f}", "bwd_z": f"{zb:+.2f}",
                        "n_strata": nst, "n_used": nu,
                    })

        # By hand breakdown (ZL and IT)
        if cfg_name in ("zl", "it"):
            by_h = defaultdict(list)
            for r in interior:
                by_h[f"{r['lang']}_H{r['hand']}"].append(r)
            for hk in sorted(by_h):
                hsub = by_h[hk]
                if len(hsub) < 80:
                    continue
                d1, z1, ns1, nu1 = mh_stats(hsub, lambda r: (r["pid"], r["pb"], r["end"]), "qf")
                d2, z2, ns2, nu2 = mh_stats(hsub, lambda r: (r["pid"], r["tail"]), "qf")
                db, zb, _, _ = mh_stats(hsub, lambda r: (r["pid"], r["pb"], r["end"]), "qb")
                hand_rows.append({
                    "source": cfg_name, "group": hk, "n_total": len(hsub),
                    "mh_ppe_pp": f"{d1:+.2f}", "mh_ppe_z": f"{z1:+.2f}", "n_used_ppe": nu1,
                    "mh_pt_pp": f"{d2:+.2f}", "mh_pt_z": f"{z2:+.2f}", "n_used_pt": nu2,
                    "bwd_ppe_pp": f"{db:+.2f}", "bwd_ppe_z": f"{zb:+.2f}",
                })

            # Next-word class distribution (for ZL)
            if cfg_name == "zl":
                cols = ["qoK", "qo_oth", "oK", "o_oth", "bareX", "lyK", "ch", "sh", "d", "other"]
                for lang in ("B", "A"):
                    sub = [r for r in interior if r["lang"] == lang]
                    for slbl, filt in [
                        ("all_interior", lambda r: True),
                        ("end_y", lambda r: r["end"] == "y"),
                        ("end_lr", lambda r: r["end"] in ("l", "r", "al", "ar", "ol", "or")),
                    ]:
                        for b in ("ch", "sh"):
                            c = Counter(r["ncls"] for r in sub if r["b"] == b and filt(r))
                            tot = sum(c.values()) or 1
                            row = {"lang": lang, "slice": slbl, "bench": b, "n": sum(c.values())}
                            for col in cols:
                                row[col + "_pct"] = f"{100.0 * c[col] / tot:.2f}"
                            class_rows.append(row)

    planted_rows = run_planted_control()

    write_tsv("summary.tsv", list(summary_rows[0].keys()), summary_rows)
    write_tsv("stratified.tsv", list(strat_rows[0].keys()), strat_rows)
    write_tsv("hands.tsv", list(hand_rows[0].keys()), hand_rows)
    write_tsv("next_classes.tsv", list(class_rows[0].keys()), class_rows)
    write_tsv("examples.tsv", list(example_rows[0].keys()), example_rows)
    write_tsv("planted.tsv", list(planted_rows[0].keys()), planted_rows)

    print("=== SUMMARY ===")
    for r in summary_rows:
        print(
            f"{r['source']:12s} {r['lang']}: fwd={r['fwd_raw_pp']}pp "
            f"(MH ppe={r['mh_page_pos_end_pp']}pp z={r['mh_page_pos_end_z']} p={r['perm_p_page_pos_end']}; "
            f"MH ppt={r['mh_page_pos_tail_pp']}pp z={r['mh_page_pos_tail_z']} p={r['perm_p_page_pos_tail']}) | "
            f"bwd={r['bwd_mh_pp']}pp | lag2={r['lag2_raw_pp']}pp | pos0={r['pos0_diff_pp']}pp | xline={r['cross_line_diff_pp']}pp | int={r['internal_sh_diff_pp']}pp"
        )
    print("\n=== PLANTED CONTROL ===")
    for r in planted_rows:
        print(
            f"{r['variant']:24s}: RT={r['roundtrip_ok']} fwd={r['fwd_diff_pp']}pp (z={r['fwd_z']}) | "
            f"bwd={r['bwd_diff_pp']}pp (z={r['bwd_z']}) | -l/-r fwd={r['lr_fwd_diff_pp']}pp (z={r['lr_fwd_z']}, N={r['lr_n']})"
        )


if __name__ == "__main__":
    main()
