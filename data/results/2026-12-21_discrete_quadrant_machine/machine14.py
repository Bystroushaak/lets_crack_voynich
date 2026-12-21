"""
Working Machine #14: Discrete two-letters-per-word quadrant-carry wheel cipher
built strictly from drawn f57v item cuts (I640, Part 1).

Usage:
    python3 machine14.py --demo
    python3 machine14.py --write "galliaestomnisdivisa"
    python3 machine14.py --read "qokaiin shedy ..."
    python3 machine14.py --read-joined "qokaiinshedy..."
    python3 machine14.py --audit
"""

import argparse
import csv
import math
import os
import pathlib
import random
import re
import sys
from collections import Counter

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(OUT_DIR, "..", "..", ".."))
if os.path.join(ROOT, "scripts") not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, "scripts"))

from box import sources
from box.sources import wheel as wdata

ALPHABET = "abcdefghilmnorstu"  # 17-letter folded Latin alphabet (Astra working_machines #1)
FOLD_TABLE = str.maketrans(
    {"j": "i", "k": "c", "q": "c", "p": "b", "v": "u", "w": "u", "x": "s", "y": "i", "z": "s"}
)
EXCLUDED_PAGES = {"f57v", "f66r", "f49v", "f76r"}

# 17 strictly prefix-free left-cut heads per drawn f57v quadrant (Q1..Q4, Rings 1,3,4,0)
# Format: (head_string, source_ring, source_item)
HEAD_TABLES = {
    1: (
        ("ai", 4, "aiin"),
        ("ar", 0, "arkaldy"),
        ("da", 3, "daiin"),
        ("de", 1, "defo"),
        ("e", 4, "e"),
        ("f", 1, "f"),
        ("lk", 3, "lkeeol"),
        ("m", 1, "m"),
        ("of", 3, "ofchey"),
        ("okeeo", 3, "okeeod"),
        ("okees", 1, "okees"),
        ("okey", 1, "okey"),
        ("ot", 3, "otey"),
        ("sa", 1, "saly"),
        ("she", 3, "shes"),
        ("soef", 1, "soefchees"),
        ("sos", 1, "sos"),
    ),
    2: (
        ("ara", 0, "aralarar"),
        ("aro", 3, "aros"),
        ("che", 3, "chedaiin"),
        ("dai", 1, "daiir"),
        ("dd", 1, "ddal"),
        ("dk", 3, "dkedar"),
        ("ds", 1, "dshdy"),
        ("k", 3, "k"),
        ("l", 4, "l"),
        ("of", 1, "ofol"),
        ("oke", 0, "okeely"),
        ("ote", 1, "otey"),
        ("oto", 0, "otodaram"),
        ("rk", 1, "rkedam"),
        ("sa", 1, "sar"),
        ("sh", 1, "sh"),
        ("yt", 1, "yty"),
    ),
    3: (
        ("as", 4, "as"),
        ("che", 3, "chety"),
        ("dal", 1, "dal"),
        ("dar", 1, "daram"),
        ("de", 3, "deeodal"),
        ("dk", 1, "dkals"),
        ("ka", 1, "karody"),
        ("ke", 3, "kedar"),
        ("oke", 1, "okeey"),
        ("ol", 0, "olkeedal"),
        ("opai", 1, "opaiin"),
        ("opar", 0, "oparairdly"),
        ("oto", 4, "otodal"),
        ("oty", 1, "oty"),
        ("pc", 1, "pchchy"),
        ("sh", 3, "sh"),
        ("tc", 3, "tchor"),
    ),
    4: (
        ("ai", 3, "aiin"),
        ("dai", 3, "daiin"),
        ("dal", 3, "dal"),
        ("dar", 3, "daro"),
        ("dy", 1, "dydas"),
        ("k", 1, "k"),
        ("l", 1, "l"),
        ("oc", 0, "ocfhor"),
        ("oka", 1, "okal"),
        ("oke", 0, "okear"),
        ("otal", 3, "otal"),
        ("otar", 0, "otardaly"),
        ("ote", 4, "oteeody"),
        ("qok", 1, "qokar"),
        ("sa", 1, "saiin"),
        ("shek", 4, "sheky"),
        ("sher", 1, "sher"),
    ),
}

# 17 strictly prefix-free right-cut tails from drawn f57v items;
# each tail carries the drawn quadrant of its source item as q_next!
# Format: (tail_string, next_quadrant, source_ring, source_item)
TAIL_TABLE = (
    ("aiin", 4, 3, "aiin"),
    ("al", 4, 1, "okal"),
    ("am", 3, 1, "daram"),
    ("ar", 1, 1, "ar"),
    ("as", 3, 4, "as"),
    ("chy", 3, 1, "pchchy"),
    ("dy", 4, 4, "oteeody"),
    ("eey", 3, 1, "okeey"),
    ("ey", 1, 1, "okey"),
    ("in", 2, 3, "chedaiin"),
    ("ir", 2, 1, "daiir"),
    ("ky", 4, 4, "sheky"),
    ("ly", 1, 1, "saly"),
    ("ol", 2, 1, "ofol"),
    ("or", 3, 3, "tchor"),
    ("os", 1, 1, "soeos"),
    ("ty", 2, 1, "yty"),
)


def fold_latin(text):
    """
    Fold raw Latin text to the 17-letter alphabet abcdefghilmnorstu.
    """
    clean = re.sub(r"[^a-z]", "", text.lower())
    return clean.translate(FOLD_TABLE)


def verify_tables_against_f57v():
    """
    Verify every head and tail string against drawn f57v items and quadrants,
    and verify strict prefix-freeness for space-free instantaneous decoding.
    """
    r2 = wdata.glyphs(2)
    q_starts = [r2[q * 17].start for q in range(4)]

    def quad_of(ang):
        s0, s1, s2, s3 = q_starts
        a = (ang - s0) % 360.0
        if a < (s1 - s0) % 360.0:
            return 1
        if a < (s2 - s0) % 360.0:
            return 2
        if a < (s3 - s0) % 360.0:
            return 3
        return 4

    by_ring_quad = {}
    for r in (0, 1, 3, 4):
        for it in wdata.glyphs(r):
            mid = (it.start + ((it.end - it.start) % 360.0) / 2.0) % 360.0
            by_ring_quad.setdefault((r, quad_of(mid)), set()).add(it.text)

    for q, rows in HEAD_TABLES.items():
        assert len(rows) == 17, f"Q{q} head count != 17"
        heads = [h for h, _, _ in rows]
        assert len(set(heads)) == 17, f"Q{q} duplicate heads"
        for i, h1 in enumerate(heads):
            for j, h2 in enumerate(heads):
                if i != j:
                    assert not h2.startswith(h1), f"Q{q} prefix collision: {h1} vs {h2}"
        for h, r, item in rows:
            assert item in by_ring_quad.get((r, q), set()), f"Missing item R{r}Q{q}:{item}"
            assert item.startswith(h), f"{item} does not start with {h}"

    assert len(TAIL_TABLE) == 17
    tails = [t for t, _, _, _ in TAIL_TABLE]
    assert len(set(tails)) == 17
    for i, t1 in enumerate(tails):
        for j, t2 in enumerate(tails):
            if i != j:
                assert not t2.startswith(t1), f"Tail prefix collision: {t1} vs {t2}"
    for t, qn, r, item in TAIL_TABLE:
        assert item in by_ring_quad.get((r, qn), set()), f"Missing tail item R{r}Q{qn}:{item}"
        assert item.endswith(t), f"{item} does not end with {t}"


HEAD_BY_QL = {
    (q, ALPHABET[i]): HEAD_TABLES[q][i][0] for q in (1, 2, 3, 4) for i in range(17)
}
HEAD_REV = {
    q: sorted([(HEAD_TABLES[q][i][0], ALPHABET[i]) for i in range(17)], key=lambda x: -len(x[0]))
    for q in (1, 2, 3, 4)
}
TAIL_BY_L = {ALPHABET[i]: (TAIL_TABLE[i][0], TAIL_TABLE[i][1]) for i in range(17)}
TAIL_REV = sorted(
    [(TAIL_TABLE[i][0], ALPHABET[i], TAIL_TABLE[i][1]) for i in range(17)],
    key=lambda x: -len(x[0]),
)


def write_words(plaintext, start_q=4):
    """
    Encode even-length 17-letter plaintext into a list of Voynich-shaped words.
    """
    if len(plaintext) % 2 != 0:
        raise ValueError("Plaintext length must be even (2 letters per word)")
    q = start_q
    words = []
    trace = []
    for i in range(0, len(plaintext), 2):
        l1, l2 = plaintext[i], plaintext[i + 1]
        h = HEAD_BY_QL[(q, l1)]
        t, q_next = TAIL_BY_L[l2]
        w = h + t
        words.append(w)
        trace.append((q, l1, h, l2, t, q_next, w))
        q = q_next
    return words, trace


def read_words(words, start_q=4):
    """
    Decode a list of spaced words back to 17-letter plaintext.
    """
    q = start_q
    out = []
    for w in words:
        matched_h = None
        for h, l1 in HEAD_REV[q]:
            if w.startswith(h):
                matched_h = (h, l1)
                break
        if matched_h is None:
            return None
        rem = w[len(matched_h[0]) :]
        matched_t = None
        for t, l2, q_next in TAIL_REV:
            if rem == t:
                matched_t = (t, l2, q_next)
                break
        if matched_t is None:
            return None
        out.append(matched_h[1])
        out.append(matched_t[1])
        q = matched_t[2]
    return "".join(out)


def read_joined(stream, start_q=4):
    """
    Decode a continuous space-free ciphertext stream instantaneously left-to-right.
    Returns (plaintext, decoded_words) or (None, partial_words) on failure.
    """
    q = start_q
    pos = 0
    n = len(stream)
    out = []
    words = []
    while pos < n:
        matched_h = None
        for h, l1 in HEAD_REV[q]:
            if stream.startswith(h, pos):
                matched_h = (h, l1)
                break
        if matched_h is None:
            return None, words
        pos += len(matched_h[0])
        matched_t = None
        for t, l2, q_next in TAIL_REV:
            if stream.startswith(t, pos):
                matched_t = (t, l2, q_next)
                break
        if matched_t is None:
            return None, words
        pos += len(matched_t[0])
        out.append(matched_h[1])
        out.append(matched_t[1])
        words.append(matched_h[0] + matched_t[0])
        q = matched_t[2]
    return "".join(out), words


def try_decode_word_any_q(w):
    """
    Return list of (q_in, l1, l2, q_out) readings for word w under Machine #14.
    """
    res = []
    for q in (1, 2, 3, 4):
        for h, l1 in HEAD_REV[q]:
            if w.startswith(h):
                rem = w[len(h) :]
                for t, l2, q_next in TAIL_REV:
                    if rem == t:
                        res.append((q, l1, l2, q_next))
                break
    return res


def longest_run_with_carry(words):
    """
    Longest contiguous word run readable by Machine #14 carrying q across spaces.
    """
    best = 0
    cur_qs = set()
    cur_len = 0
    for w in words:
        readings = try_decode_word_any_q(w)
        if not readings:
            cur_qs = set()
            cur_len = 0
            continue
        if cur_len == 0:
            cur_qs = {r[3] for r in readings}
            cur_len = 1
        else:
            nxt = {r[3] for r in readings if r[0] in cur_qs}
            if nxt:
                cur_qs = nxt
                cur_len += 1
            else:
                cur_qs = {r[3] for r in readings}
                cur_len = 1
        if cur_len > best:
            best = cur_len
    return best


def write_svg_diagram(svg_path, demo_trace):
    """
    Generate a clean static SVG diagram showing f57v's 4 discrete quadrants and
    a 5-word hand-traceable Latin example.
    """
    q_colors = {1: "#e8f1fa", 2: "#edf7ec", 3: "#fdf3e3", 4: "#fce8ec"}
    q_strokes = {1: "#2b6cb0", 2: "#2f855a", 3: "#b7791f", 4: "#b83280"}
    q_titles = {
        1: "Q1 (308.6°–46.2°): she, okeeo, ot, of, da, sa...",
        2: "Q2 (46.2°–135.2°): che, sh, ds, dk, ote, rk...",
        3: "Q3 (135.2°–219.8°): che, tc, pc, ke, dal, dar...",
        4: "Q4 (219.8°–308.6°): qok, oka, otal, shek, dai...",
    }

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="520" viewBox="0 0 920 520">',
        '  <style>',
        '    .title { font: bold 18px sans-serif; fill: #1a202c; }',
        '    .sub { font: 13px sans-serif; fill: #4a5568; }',
        '    .qtxt { font: bold 12px monospace; fill: #1a202c; }',
        '    .lbl { font: 12px monospace; fill: #2d3748; }',
        '    .hdr { font: bold 12px sans-serif; fill: #2d3748; }',
        '  </style>',
        '  <rect width="920" height="520" fill="#ffffff"/>',
        '  <text x="24" y="34" class="title">Working Machine #14: Two Letters per Word, Discrete Quadrant Carry on f57v (I640)</text>',
        '  <text x="24" y="54" class="sub">Zero 0.2° slits, zero mental arithmetic, instantaneously decodable without spaces (17 prefix-free heads/quadrant x 17 tails).</text>',
    ]

    # Left: 4-quadrant schematic wheel (center 220, 275, radius 165)
    cx, cy, r = 220, 275, 160
    # Draw 4 quadrant wedges
    wedges = [
        (1, f"M {cx} {cy} L {cx} {cy-r} A {r} {r} 0 0 1 {cx+r} {cy} Z", cx + 78, cy - 75),
        (2, f"M {cx} {cy} L {cx+r} {cy} A {r} {r} 0 0 1 {cx} {cy+r} Z", cx + 78, cy + 82),
        (3, f"M {cx} {cy} L {cx} {cy+r} A {r} {r} 0 0 1 {cx-r} {cy} Z", cx - 78, cy + 82),
        (4, f"M {cx} {cy} L {cx-r} {cy} A {r} {r} 0 0 1 {cx} {cy-r} Z", cx - 78, cy - 75),
    ]
    q_short = {
        1: ("Q1", "she, of, ot", "tails: ar,ey,ly,os"),
        2: ("Q2", "che, sh, ds", "tails: in,ir,ol,ty"),
        3: ("Q3", "che, tc, ke", "tails: am,as,chy,eey,or"),
        4: ("Q4", "qok, oka, shek", "tails: aiin,al,dy,ky"),
    }
    for q, dpath, tx, ty in wedges:
        lines.append(f'  <path d="{dpath}" fill="{q_colors[q]}" stroke="{q_strokes[q]}" stroke-width="2"/>')
        a, b, c = q_short[q]
        lines.append(f'  <text x="{tx}" y="{ty-14}" text-anchor="middle" class="qtxt">{a}</text>')
        lines.append(f'  <text x="{tx}" y="{ty+4}" text-anchor="middle" class="lbl">{b}</text>')
        lines.append(f'  <text x="{tx}" y="{ty+20}" text-anchor="middle" class="lbl" font-size="10">{c}</text>')
    lines.append(f'  <circle cx="{cx}" cy="{cy}" r="34" fill="#ffffff" stroke="#2d3748" stroke-width="2"/>')
    lines.append(f'  <text x="{cx}" y="{cy-4}" text-anchor="middle" class="qtxt">f57v</text>')
    lines.append(f'  <text x="{cx}" y="{cy+12}" text-anchor="middle" class="lbl">4 quads</text>')
    lines.append('  <text x="24" y="468" class="sub">Rule: (L1, L2) from active quadrant q -> write head(q, L1) + tail(L2); next word starts in tail(L2)\'s drawn quadrant.</text>')

    # Right: 5-word worked Latin trace table
    rx, ry = 425, 105
    lines.append(f'  <text x="{rx}" y="{ry}" class="hdr">Hand-Traceable Example: Latin "galliaestm" (10 letters -> 5 words, start Q4)</text>')
    headers = [("Step", 0), ("Q_in", 42), ("L1->Head", 90), ("L2->Tail", 195), ("Written", 300), ("Q_out", 415)]
    y = ry + 26
    lines.append(f'  <line x1="{rx}" y1="{y+6}" x2="895" y2="{y+6}" stroke="#cbd5e0" stroke-width="1.5"/>')
    for htxt, dx in headers:
        lines.append(f'  <text x="{rx+dx}" y="{y}" class="hdr">{htxt}</text>')
    for idx, (qi, l1, h, l2, t, qn, w) in enumerate(demo_trace[:5], 1):
        y = ry + 26 + idx * 36
        lines.append(f'  <rect x="{rx-4}" y="{y-18}" width="478" height="28" rx="4" fill="{q_colors[qi]}" opacity="0.55"/>')
        lines.append(f'  <text x="{rx}" y="{y}" class="lbl">{idx}</text>')
        lines.append(f'  <text x="{rx+42}" y="{y}" class="qtxt">Q{qi}</text>')
        lines.append(f'  <text x="{rx+90}" y="{y}" class="lbl">{l1} -&gt; {h}</text>')
        lines.append(f'  <text x="{rx+195}" y="{y}" class="lbl">{l2} -&gt; {t}</text>')
        lines.append(f'  <text x="{rx+300}" y="{y}" class="qtxt">{w}</text>')
        lines.append(f'  <text x="{rx+415}" y="{y}" class="qtxt">Q{qn}</text>')

    joined = "".join(row[6] for row in demo_trace[:5])
    y_bot = ry + 245
    lines.append(f'  <text x="{rx}" y="{y_bot}" class="hdr">Space-free joined stream (instantaneous left-to-right decode):</text>')
    lines.append(f'  <text x="{rx}" y="{y_bot+22}" class="qtxt">{joined}</text>')
    lines.append(f'  <text x="{rx}" y="{y_bot+46}" class="sub">Unique decode from Q4 without spaces -&gt; "galliaestm" (100% lossless).</text>')
    lines.append('</svg>')
    pathlib.Path(svg_path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_audit():
    """
    Run Startup Sanity Check 1 (10,000-char Caesar Latin + 1,000 random strings),
    generate machine14_diagram.svg, and audit Machine #14 honestly on real f58v
    and Currier B prose (ZL & IT).
    """
    verify_tables_against_f57v()

    # 1. Caesar Latin 10,000 folded letters (5,000 words)
    caesar_raw = pathlib.Path(ROOT, "data", "latin_caesar.txt").read_text(encoding="utf-8", errors="ignore")
    caesar17 = fold_latin(caesar_raw)[:10000]
    assert len(caesar17) == 10000
    c_words, _ = write_words(caesar17, start_q=4)
    assert read_words(c_words, start_q=4) == caesar17, "Spaced Caesar round-trip failed!"
    joined = "".join(c_words)
    dec_pt, dec_words = read_joined(joined, start_q=4)
    assert dec_pt == caesar17 and dec_words == c_words, "Space-free Caesar round-trip failed!"

    # 1,000 random 17-letter strings (lengths 2..40)
    rng = random.Random(20261221)
    for _ in range(1000):
        ln = rng.randint(1, 20) * 2
        s = "".join(rng.choices(ALPHABET, k=ln))
        q0 = rng.randint(1, 4)
        ws, _ = write_words(s, start_q=q0)
        assert read_words(ws, start_q=q0) == s
        dp, dw = read_joined("".join(ws), start_q=q0)
        assert dp == s and dw == ws

    # Caesar word stats
    c_cnt = Counter(c_words)
    n_tot = len(c_words)
    h_word = -sum((v / n_tot) * math.log2(v / n_tot) for v in c_cnt.values())
    mean_len = sum(len(w) for w in c_words) / n_tot
    print(
        f"[SANITY 1 OK] Machine #14 verified 100% lossless spaced & space-free on 10,000 Caesar letters "
        f"(5,000 words, {len(c_cnt)} uniq types, mean_len={mean_len:.2f}, H_word={h_word:.2f} b) + 1,000 random strings",
        flush=True,
    )

    # Demo diagram on "galliaestm"
    demo_pt = fold_latin("galliaestm")
    _, demo_trace = write_words(demo_pt, start_q=4)
    svg_path = os.path.join(OUT_DIR, "machine14_diagram.svg")
    write_svg_diagram(svg_path, demo_trace)
    print(f"Wrote {svg_path}", flush=True)

    # Honest manuscript audit on f58rv and Currier B (ZL & IT)
    audit_rows = []
    audit_rows.append(
        {
            "dataset": "CAESAR_LATIN_5000W",
            "n_words": n_tot,
            "n_types": len(c_cnt),
            "word_hits": n_tot,
            "word_pct": "100.00",
            "adj_pairs": n_tot - 1,
            "pair_carry_hits": n_tot - 1,
            "pair_carry_pct": "100.00",
            "longest_carry_run": n_tot,
            "mean_word_len": f"{mean_len:.2f}",
            "word_entropy_b": f"{h_word:.2f}",
        }
    )

    for reading in ("zl", "it"):
        for scope_name, filt in (
            ("f58rv", lambda p: p.name in ("f58r", "f58v")),
            ("Currier_B", lambda p: p.language == "B" and p.name not in EXCLUDED_PAGES),
            ("Currier_A", lambda p: p.language == "A" and p.name not in EXCLUDED_PAGES),
        ):
            all_ws = []
            pair_tot = 0
            pair_carry = 0
            best_run = 0
            for p in sources.pages(reading, kind="P"):
                if not filt(p):
                    continue
                for ln in p.lines():
                    ws = [w.written for w in ln if not w.uncertain and w.written]
                    all_ws.extend(ws)
                    r_len = longest_run_with_carry(ws)
                    if r_len > best_run:
                        best_run = r_len
                    for j in range(len(ws) - 1):
                        pair_tot += 1
                        r1 = try_decode_word_any_q(ws[j])
                        r2 = try_decode_word_any_q(ws[j + 1])
                        if r1 and r2:
                            q1_outs = {x[3] for x in r1}
                            q2_ins = {x[0] for x in r2}
                            if q1_outs & q2_ins:
                                pair_carry += 1
            w_hits = sum(1 for w in all_ws if try_decode_word_any_q(w))
            cnt = Counter(all_ws)
            n = len(all_ws)
            ent = -sum((v / n) * math.log2(v / n) for v in cnt.values()) if n else 0.0
            ml = sum(len(w) for w in all_ws) / n if n else 0.0
            audit_rows.append(
                {
                    "dataset": f"{reading.upper()}_{scope_name}",
                    "n_words": n,
                    "n_types": len(cnt),
                    "word_hits": w_hits,
                    "word_pct": f"{100.0 * w_hits / n:.2f}" if n else "0.00",
                    "adj_pairs": pair_tot,
                    "pair_carry_hits": pair_carry,
                    "pair_carry_pct": f"{100.0 * pair_carry / pair_tot:.2f}" if pair_tot else "0.00",
                    "longest_carry_run": best_run,
                    "mean_word_len": f"{ml:.2f}",
                    "word_entropy_b": f"{ent:.2f}",
                }
            )

    tsv_path = os.path.join(OUT_DIR, "machine14_audit.tsv")
    with open(tsv_path, "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(audit_rows[0].keys()), delimiter="\t")
        wr.writeheader()
        wr.writerows(audit_rows)

    print("\n=== MACHINE #14 HONEST AUDIT ===")
    for row in audit_rows:
        print(
            f"  {row['dataset']:20s}: words={row['word_hits']:5d}/{row['n_words']:5d} ({row['word_pct']:6s}%), "
            f"carry_pairs={row['pair_carry_hits']:5d}/{row['adj_pairs']:5d} ({row['pair_carry_pct']:6s}%), "
            f"max_run={row['longest_carry_run']:4d}, len={row['mean_word_len']}, H={row['word_entropy_b']}b"
        )

    # Print explicit line trace on f58v L30 and L31
    for p in sources.pages("zl"):
        if p.name == "f58v":
            lns = p.lines()
            for li in (30, 31):
                ws = [w.written for w in lns[li - 1]]
                print(f"\n--- Machine #14 honest trace on f58v L{li} ---")
                for w in ws:
                    rs = try_decode_word_any_q(w)
                    if rs:
                        s = ", ".join(f"Q{a}:{l1}{l2}->Q{b}" for a, l1, l2, b in rs)
                        print(f"  {w:12s}: HIT  ({s})")
                    else:
                        print(f"  {w:12s}: MISS")


def main():
    ap = argparse.ArgumentParser(description="Working Machine #14 (I640)")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--write", type=str)
    ap.add_argument("--read", type=str)
    ap.add_argument("--read-joined", type=str)
    ap.add_argument("--start-q", type=int, default=4)
    ap.add_argument("--audit", action="store_true")
    args = ap.parse_args()

    verify_tables_against_f57v()

    if args.demo:
        pt = fold_latin("galliaestm")
        ws, tr = write_words(pt, start_q=args.start_q)
        print("Plaintext:", pt)
        for row in tr:
            print(f"  Q{row[0]}: {row[1]}->{row[2]} + {row[3]}->{row[4]} = {row[6]} (-> Q{row[5]})")
        print("Joined:", "".join(ws))
        print("Space-free decode:", read_joined("".join(ws), start_q=args.start_q))
    elif args.write:
        pt = fold_latin(args.write)
        if len(pt) % 2 == 1:
            pt += "a"
        ws, _ = write_words(pt, start_q=args.start_q)
        print(" ".join(ws))
    elif args.read:
        print(read_words(args.read.split(), start_q=args.start_q))
    elif args.read_joined:
        print(read_joined(args.read_joined.strip(), start_q=args.start_q))
    else:
        run_audit()


if __name__ == "__main__":
    main()
