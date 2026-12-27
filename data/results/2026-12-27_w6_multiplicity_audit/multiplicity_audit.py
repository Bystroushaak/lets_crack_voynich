#!/usr/bin/env python3
"""Multiplicity audit of the 96 imported astrolab lab runs and facts I679-I686.

Question: How many contrasts does each astrolab lab run test, and which promoted
facts I679-I686 survive Benjamini-Hochberg FDR within their run and across all
imported runs?
Measure: number of reported test statistics (permutation p-values k/N and
z-statistics) per run.txt, BH q-values within each run and globally, Bonferroni
bounds, and the survival of the promoted contrasts, the planted controls and the
null controls.
Null: uniform p-values under no effect; BH at q = 0.05 (also 0.10).
Control: the same BH table is applied to the lab's own planted tests (positive
control) and to null/dealt/rewired tests (negative control).  For empirical
permutation counts the primary p is (k+1)/(N+1) (avoids p=0); raw k/N is reported
as a sensitivity.  For z-statistics the two-sided normal p is used.

Run from the repository root:
    python3 data/results/2026-12-27_w6_multiplicity_audit/multiplicity_audit.py
or from data/:
    PYTHONPATH=../scripts python ../data/results/2026-12-27_w6_multiplicity_audit/multiplicity_audit.py
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2] if (HERE.parents[2] / "data").exists() else HERE.parents[2]
RESULTS = ROOT / "data" / "results"
OUT_JSON = HERE / "multiplicity.json"
DATE = "2026-12-27"
COMMIT = "a90339c6d2a9e2feac68d1de478832eca7b7f36f"

RUN_PREFIXES = ("2026-12-24_lab_", "2026-12-25_lab_", "2026-12-26_lab_")


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def normal_two_sided(z: float) -> float:
    p = math.erfc(abs(z) / math.sqrt(2.0))
    return min(1.0, max(p, 1e-300))


def bh_q(pvals: list[float]) -> tuple[list[float], list[int]]:
    """Benjamini-Hochberg q-values in the original order + 1-based ranks."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [1.0] * m
    ranks = [0] * m
    running = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        val = pvals[i] * m / rank
        running = min(running, val)
        q[i] = min(1.0, running)
        ranks[i] = rank
    return q, ranks


def norm_role(text: str) -> str:
    t = text or ""
    if re.search(r"plant", t, re.I) or "GlyphFirst" in t or "WordChosen" in t:
        return "planted"
    if re.search(r"(M59_0PT|M66|SHUF|\bnull\b|rewired|\bnoise\b|random|without input|0PT)", t, re.I):
        return "null"
    if re.search(r"\b(Latin|Italian)\b", t):
        return "content_control"
    return "manuscript"


def lab_folders() -> list[str]:
    out = []
    for d in sorted(os.listdir(RESULTS)):
        if not d.startswith(RUN_PREFIXES):
            continue
        if d.endswith("_astrolab_lab"):
            continue
        if os.path.isdir(RESULTS / d):
            out.append(d)
    return out


def read_txt(run: str) -> list[tuple[str, list[str]]]:
    d = RESULTS / run
    return [(fn, (d / fn).read_text(encoding="utf-8", errors="replace").splitlines())
            for fn in sorted(os.listdir(d)) if fn.endswith(".txt")]


# --------------------------------------------------------------------------
# extraction
# --------------------------------------------------------------------------
P_HEAD = r"(?<![A-Za-z])p(?:_ge|_le|_drop|G|Diff)?"
P_FULL = re.compile(P_HEAD + r"\s*=\s*(\d+)\s*/\s*(\d+)")
P_NODE = re.compile(P_HEAD + r"\s*=\s*(\d+)\s*(?=[)|,\]])")
FRAC = re.compile(r"(?<![\w/=.+\-])(\d+)\s*/\s*(\d+)(?![\w/.])")
Z_EXPL = re.compile(r"(?<![A-Za-z0-9_])z\s*[=:]?\s*([+-]?\d+(?:\.\d+)?)")
PAREN_Z = re.compile(r"\(\s*([+-]\d+(?:\.\d+)?)\s*\)")
ALLOWED_D = {10, 20, 50, 60, 100, 120, 200, 300, 400, 500, 1000, 2000, 5000}
EXCL_LINE = re.compile(
    r"(?i)(both ways|round[- ]?trip|RT CHECK|RT PASS|\[RT|streams|overlap"
    r"|\blines\b|paragraphs|steps of|places|rules)"
)
CORE_ROW = re.compile(
    r"^\s{2}(\S.*?)\s{2,}([\d.]+)\s+([\d.]+)\s+\+-\s+([\d.]+)\s+([+-]?[\d.]+)\s+"
    r"([\d.]+)\s+\+-\s+([\d.]+)\s+([+-]?[\d.]+)\s+([+-][\d.]+)\s*/\s*"
    r"([+-][\d.]+)\s*/\s*([+-][\d.]+)\s*$"
)


def make_perm(run, fn, line_no, line, k, n, role, label, method, ptext):
    return {
        "run": run, "file": fn, "line": line_no, "kind": "perm", "method": method,
        "k": int(k), "N": int(n), "z": None,
        "p_raw": int(k) / int(n), "p_cons": (int(k) + 1) / (int(n) + 1),
        "role": role, "label": label, "text": line.strip()[:220], "ptext": ptext,
    }


def make_z(run, fn, line_no, line, z, role, label, method):
    z = float(z)
    return {
        "run": run, "file": fn, "line": line_no, "kind": "z", "method": method,
        "k": None, "N": None, "z": z, "p_raw": None, "p_cons": None,
        "role": role, "label": label, "text": line.strip()[:220], "ptext": f"z={z:+.1f}",
    }


def extract_run(run: str) -> list[dict]:
    tests: list[dict] = []
    for fn, lines in read_txt(run):
        section = ""
        reading = ""
        place = ""
        last_label = ""
        for i, line in enumerate(lines, 1):
            s = line.strip()
            if not s:
                continue
            # context markers
            if s.startswith("==="):
                section = s.strip("= ").strip()
            elif s.startswith("=="):
                section = s.strip("= ").strip()
            elif s.startswith("reading "):
                reading = s.split(";")[0].strip()
            elif re.match(r"^[a-z].*: \d+ words", s):
                place = s.split(":")[0].strip()
            if re.match(r"^(zl|it),\s", s):
                last_label = s.split("  ")[0].strip()

            # label and role text
            if "|" in line:
                label = line.split("|")[0].strip()
            elif section:
                label = section
            else:
                label = s[:30]
            ctx_for_role = " | ".join(x for x in (section, reading, place, label) if x)

            # special: core_at_stop table rows (z columns only, explicit roles)
            if run == "2026-12-26_lab_core_at_stop":
                m = CORE_ROW.match(line)
                if m:
                    g = m.groups()
                    meas = g[0].strip()
                    ctx = f"{reading} | {place} | {meas}"
                    zvals = [(g[4], "manuscript", "z_dealt"),
                             (g[7], "manuscript", "z_same_lengths"),
                             (g[8], "planted", "z_plant_run"),
                             (g[9], "planted", "z_plant_core"),
                             (g[10], "planted", "z_plant_core_run")]
                    for zv, role, mk in zvals:
                        t = make_z(run, fn, i, line, zv, role, ctx, "z_core_table:" + mk)
                        t["measure"] = meas
                        t["reading"] = reading
                        t["place"] = place
                        tests.append(t)
                    continue

            # --- permutation p-values with denominator ---
            spans = []
            p_matches = []
            for m in P_FULL.finditer(line):
                if m.group(0).lstrip().startswith("p_le") and "p_ge" in line:
                    continue  # complementary upper tail of the p_ge pair on the same line
                p_matches.append((m.start(), m.end(), m.group(1), m.group(2), "p_full"))
                spans.append((m.start(), m.end()))
            # --- denominator-less p=k) ---
            for m in P_NODE.finditer(line):
                if any(a <= m.start() < b for a, b in spans):
                    continue
                if m.group(0).lstrip().startswith("p_le") and "p_ge" in line:
                    continue
                k = m.group(1)
                # infer N: same line first, else previous 40 lines
                n = None
                same = FRAC.findall(line)
                if same:
                    n = same[0][1]
                else:
                    for back in range(i - 2, max(-1, i - 45), -1):
                        prev = lines[back]
                        cands = FRAC.findall(prev)
                        if cands:
                            n = cands[-1][1]
                            break
                        mx = re.findall(r"(\d+)\s*x\b", prev)
                        if mx:
                            n = mx[-1]
                            break
                p_matches.append((m.start(), m.end(), k, n, "p_node"))
                spans.append((m.start(), m.end()))
                if n is None:
                    tests.append({
                        "run": run, "file": fn, "line": i, "kind": "perm_unknown_N",
                        "method": "p_node_no_N", "k": int(k), "N": None, "z": None,
                        "p_raw": None, "p_cons": None, "role": norm_role(ctx_for_role),
                        "label": label, "text": s[:220], "ptext": f"p={k}",
                    })
            line_role = norm_role(ctx_for_role if run != "2026-12-26_lab_margin_ledger" else line)
            for a, b, k, n, meth in p_matches:
                if n is None:
                    continue
                tests.append(make_perm(run, fn, i, line, k, n, line_role, label, meth,
                                       line[a:b].strip()))

            # --- standalone permutation fractions ---
            if not EXCL_LINE.search(line):
                for m in FRAC.finditer(line):
                    if any(a <= m.start() < b for a, b in spans):
                        continue
                    k, n = int(m.group(1)), int(m.group(2))
                    if n not in ALLOWED_D:
                        continue
                    if k == n and "%" in line:
                        continue
                    # skip fractions that belong to another '=' expression (e.g. n=..., x=...)
                    pre = line[max(0, m.start() - 6):m.start()]
                    if re.search(r"[A-Za-z_]\s*=\s*$", pre):
                        continue
                    # skip fractions immediately followed by 'lines/words/paragraphs'
                    post = line[m.end():m.end() + 12]
                    if re.match(r"\s*(lines|words|paragraphs|streams|places)\b", post):
                        continue
                    role = norm_role(ctx_for_role)
                    if re.match(r"^\s{2,}half", line) and last_label:
                        role = norm_role(last_label)
                    if run == "2026-12-25_lab_mark_when_needed" and role == "planted":
                        # reach in a plant row is the number of texts that detected the
                        # plant (power), not a permutation tail p-value
                        tests.append({
                            "run": run, "file": fn, "line": i, "kind": "power",
                            "method": "plant_power_texts", "k": k, "N": n, "z": None,
                            "p_raw": None, "p_cons": None, "role": "planted",
                            "label": label, "text": s[:220], "ptext": f"{k}/{n} texts",
                        })
                        continue
                    tests.append(make_perm(run, fn, i, line, k, n, role, label,
                                           "standalone_frac", m.group(0)))

            # --- z-values ---
            has_perm = bool(p_matches) or any(
                t["line"] == i and t["file"] == fn and t["kind"].startswith("perm")
                for t in tests[-12:]
            )
            if run == "2026-12-24_lab_m62_gallows_clock_mechanism":
                if "|" in line:
                    pz = PAREN_Z.findall(line)
                    if len(pz) >= 2:
                        role = norm_role(label)
                        for zv in pz:
                            tests.append(make_z(run, fn, i, line, zv, role, label, "z_paren_m62"))
                        continue
            if has_perm:
                continue
            for m in Z_EXPL.finditer(line):
                val = float(m.group(1))
                if not (0.0 <= abs(val) <= 100.0):
                    continue
                # skip something like "z=..." inside a word already excluded
                if run == "2026-12-26_lab_margin_ledger":
                    before = line[:m.start()]
                    role = "planted" if re.search(r"plant", before, re.I) else "manuscript"
                else:
                    role = norm_role(ctx_for_role)
                tests.append(make_z(run, fn, i, line, val, role, label, "z_explicit"))
    return tests


# --------------------------------------------------------------------------
# promoted contrasts of I679-I686
# --------------------------------------------------------------------------
FACT_META = {
    "I679": ("2026-12-24_lab_m65_inline_drawing_breaks", "holds"),
    "I680": ("2026-12-24_lab_m62_gallows_clock_mechanism", "holds"),
    "I681": ("2026-12-24_lab_m54_codex_bifolio_drift", "weak"),
    "I682": ("2026-12-24_lab_line_start_ring_from_text", "holds"),
    "I683": ("2026-12-24_lab_company_dose", "refuted"),
    "I684": ("2026-12-25_lab_mark_when_needed", "holds"),
    "I685": ("2026-12-26_lab_margin_ledger", "holds"),
    "I686": ("2026-12-26_lab_core_at_stop", "holds"),
}

# (fact, label, run, line, contains, idx)
PROMOTED = [
    # I679: seam -y -> q- inside vs across an inline drawing
    ("I679", "B ZL inside seam -y->q", 46, "-y->q", 1),
    ("I679", "B ZL across drawing -y->q", 47, "-y->q", 1),
    ("I679", "B IT inside seam -y->q", 62, "-y->q", 1),
    ("I679", "B IT across drawing -y->q", 63, "-y->q", 1),
    ("I679", "A ZL inside seam -y->q", 78, "-y->q", 1),
    ("I679", "A ZL across drawing -y->q", 79, "-y->q", 1),
    ("I679", "A IT inside seam -y->q", 94, "-y->q", 1),
    ("I679", "A IT across drawing -y->q", 95, "-y->q", 1),
    # I680: within-line gallows clock (m62)
    ("I680", "Table1 B ZL t bG", 17, "CURRIER_B_ZL", 0),
    ("I680", "Table1 B ZL ee bG", 17, "CURRIER_B_ZL", 2),
    ("I680", "Table1 B IT t bG", 18, "CURRIER_B_IT", 0),
    ("I680", "Table1 B IT ee bG", 18, "CURRIER_B_IT", 2),
    ("I680", "Table2 B ZL t nG", 31, "CURRIER_B_ZL", 0),
    ("I680", "Table2 B IT t nG", 32, "CURRIER_B_IT", 0),
    ("I680", "Table2 B ZL ee nG", 41, "CURRIER_B_ZL", 0),
    ("I680", "Table2 B IT ee nG", 42, "CURRIER_B_IT", 0),
    ("I680", "Table2B B ZL t nG", 55, "CURRIER_B_ZL", 0),
    ("I680", "Table2B B IT t nG", 64, "CURRIER_B_IT", 0),
    ("I680", "Table2B B ZL ee nG", 56, "CURRIER_B_ZL", 0),
    ("I680", "Table2B B IT ee nG", 65, "CURRIER_B_IT", 0),
    # I681: bifolio / leaf likeness (m54)
    ("I681", "ZL same leaf vs facing knobs", 37, "SAME_LEAF", 0),
    ("I681", "ZL same bifolio far vs diff knobs", 38, "SAME_BIFOLIO", 0),
    ("I681", "ZL same bifolio far Q=M,T knobs", 39, "SAME_BIFOLIO", 0),
    ("I681", "IT same leaf vs facing knobs", 44, "SAME_LEAF", 0),
    ("I681", "IT same bifolio far vs diff knobs", 45, "SAME_BIFOLIO", 0),
    ("I681", "IT same bifolio far Q=M,T knobs", 46, "SAME_BIFOLIO", 0),
    # I682: line-start ring from text
    ("I682", "ZL manuscript one-way table (inside)", 3, "manuscript", 0),
    ("I682", "ZL manuscript one-way table (rank)", 3, "manuscript", 1),
    ("I682", "IT manuscript one-way table (inside)", 18, "manuscript", 0),
    ("I682", "IT manuscript one-way table (rank)", 18, "manuscript", 1),
    # I683: company dose
    ("I683", "B ZL reach (text ratio 1.031)", 13, "Currier B, ZL", 0),
    ("I683", "B IT reach (text ratio 1.034)", 14, "Currier B, IT", 0),
    ("I683", "content control Latin 1 code word", 3, "Latin, 1 code", 0),
    ("I683", "content control Italian 1 code word", 8, "Italian, 1 code", 0),
    ("I683", "null M66 seed 6602", 10, "M66", 0),
    ("I683", "null M66 seed 6603", 11, "M66", 0),
    ("I683", "null M66 seed 6604", 12, "M66", 0),
    # I684: mark when needed
    ("I684", "B manuscript marked at clash", 4, "B, manuscript", 0),
    ("I684", "B plant GlyphFirst", 5, "GlyphFirst", 0),
    ("I684", "B plant WordChosen", 6, "WordChosen", 0),
    ("I684", "A manuscript marked at clash", 10, "A, manuscript", 0),
    ("I684", "A plant GlyphFirst", 11, "GlyphFirst", 0),
    ("I684", "A plant WordChosen", 12, "WordChosen", 0),
    # I685: margin ledger
    ("I685", "B ZL main run-of-e at last place", 66, "e run at the last place", 0),
    ("I685", "B ZL plant half left out", 67, "plant", 0),
    ("I685", "B ZL before drawing", 69, "before a drawing", 0),
    ("I685", "B ZL last of line", 70, "last of a line", 0),
    ("I685", "B ZL last of paragraph", 71, "last of a paragraph", 0),
    ("I685", "B IT main run-of-e at last place", 237, "e run at the last place", 0),
    ("I685", "B IT before drawing", 240, "before a drawing", 0),
    ("I685", "B IT last of line", 241, "last of a line", 0),
    ("I685", "B IT last of paragraph", 242, "last of a paragraph", 0),
    # I686: core at stop (core_at_stop table; idx 0 z_dealt, 1 z_same_lengths)
    ("I686", "B ZL last of line | with a core (same length)", 43, None, 1),
    ("I686", "B IT last of line | with a core (same length)", 134, None, 1),
    ("I686", "A ZL last of line | with a core (same length)", 219, None, 1),
    ("I686", "B ZL first of line | with a core (same length)", 82, None, 1),
    ("I686", "B ZL last of paragraph | with a core (same length)", 56, None, 1),
    ("I686", "B ZL last of paragraph | q in front, core (same len)", 62, None, 1),
    ("I686", "B ZL before a drawing | with a core (same length)", 30, None, 1),
    ("I686", "B ZL after a drawing | with a core (same length)", 69, None, 1),
]


CONTROL_CONTRASTS = [
    ("I679", "plant continuous across -y->q (no reset; must stay significant)", 31, "-y->q", 1),
    ("I679", "plant reset across -y->q (reset plant)", 15, "-y->q", 1),
    ("I680", "plant cumul t bG (Table 1)", 12, "PLANT_CUMUL", 0),
    ("I680", "plant cumul t nG (Table 2)", 26, "PLANT_CUMUL", 0),
    ("I680", "plant cumul ee nG (Table 2)", 36, "PLANT_CUMUL", 0),
    ("I680", "null M59 t bG (Table 1)", 16, "M59_0PT", 0),
    ("I680", "null M59 ee bG (Table 1)", 16, "M59_0PT", 2),
    ("I680", "null M59 t nG (Table 2)", 30, "M59_0PT", 0),
    ("I680", "null M59 ee nG (Table 2)", 40, "M59_0PT", 0),
    ("I681", "plant bifolio same leaf", 15, "SAME_LEAF", 0),
    ("I681", "plant bifolio same bifolio", 16, "SAME_BIFOLIO", 0),
    ("I681", "negative plant section-only same leaf", 29, "SAME_LEAF", 0),
    ("I681", "negative plant section-only same bifolio", 30, "SAME_BIFOLIO", 0),
    ("I682", "plant 0.5 one-way inside", 6, "planted 0.5", 0),
    ("I682", "plant 0.1 one-way inside", 12, "planted 0.1", 0),
    ("I683", "content control Latin 1 code word", 3, "Latin, 1 code", 0),
    ("I683", "null M66 seed 6604", 12, "M66", 0),
    ("I684", "plant power GlyphFirst B", 5, "GlyphFirst", 0),
    ("I684", "plant power WordChosen B", 6, "WordChosen", 0),
    ("I684", "plant power GlyphFirst A", 11, "GlyphFirst", 0),
    ("I684", "plant power WordChosen A", 12, "WordChosen", 0),
    ("I685", "plant half left out B ZL main", 67, "plant", 0),
    ("I685", "plant half left out B ZL last of line", 70, "last of a line", 1),
    ("I685", "plant half left out B IT main", 238, "plant", 0),
    ("I686", "plant core last of line B ZL", 43, None, 3),
    ("I686", "plant core+run last of line B ZL", 43, None, 4),
    ("I686", "plant run last of line B ZL (calibration, near zero)", 43, None, 2),
]


def pick(tests, run, line, contains, idx):
    cand = [t for t in tests if t["run"] == run and t["file"] == "run.txt"
            and t["line"] == line and (contains is None or contains in t["text"])]
    if idx >= len(cand):
        return None
    return cand[idx]


def enrich(tests):
    """Attach primary p, raw p, and per-run BH q / rank."""
    by_run: dict[str, list[dict]] = {}
    for t in tests:
        if t["kind"] == "perm":
            t["p"] = t["p_cons"]
            t["p_alt"] = t["p_raw"]
            by_run.setdefault(t["run"], []).append(t)
        elif t["kind"] == "z":
            t["p"] = normal_two_sided(t["z"])
            t["p_alt"] = t["p"]
            by_run.setdefault(t["run"], []).append(t)
    for run, ts in by_run.items():
        q, ranks = bh_q([t["p"] for t in ts])
        qa, ranksa = bh_q([t["p_alt"] for t in ts])
        for t, qv, rk, qav, rka in zip(ts, q, ranks, qa, ranksa):
            t["q_run"] = qv
            t["rank_run"] = rk
            t["q_run_raw"] = qav
            t["rank_run_raw"] = rka
    # global
    allp = [t["p"] for t in tests if t.get("p") is not None]
    return by_run


def main() -> None:
    runs = lab_folders()
    all_tests: list[dict] = []
    per_run: dict[str, list[dict]] = {}
    files_n = 0
    for run in runs:
        files_n += len(read_txt(run))
        ts = extract_run(run)
        all_tests.extend(ts)
        per_run[run] = ts
    enrich(all_tests)

    # global BH (primary and raw sensitivity)
    g_tests = [t for t in all_tests if t.get("p") is not None]
    gq, grank = bh_q([t["p"] for t in g_tests])
    gq_raw, grank_raw = bh_q([t["p_alt"] for t in g_tests])
    for t, qv, rk, qr, rr in zip(g_tests, gq, grank, gq_raw, grank_raw):
        t["q_global"] = qv
        t["rank_global"] = rk
        t["q_global_raw"] = qr
        t["rank_global_raw"] = rr

    out = []
    P = out.append
    P("Multiplicity audit of the astrolab lab runs (facts I679-I686)")
    P(f"date: {DATE}   commit: {COMMIT}")
    P(f"lab run folders: {len(runs)} (run .txt files: {files_n})")
    P("sources: data/results/2026-12-2[456]_lab_*/{run*.txt,README.md}, docs/fakta/fakta.toml (by kod)")
    P("primary p: permutation (k+1)/(N+1); z -> two-sided normal p. raw sensitivity: k/N.")
    P("BH q within each run over all extracted test statistics of that run; alpha 0.05 and 0.10.")
    P("")

    # ---- 1. extraction summary ----
    kinds = {}
    methods = {}
    roles = {}
    for t in all_tests:
        kinds[t["kind"]] = kinds.get(t["kind"], 0) + 1
        methods[t["method"]] = methods.get(t["method"], 0) + 1
        roles[t["role"]] = roles.get(t["role"], 0) + 1
    n_perm = sum(1 for t in all_tests if t["kind"] == "perm")
    n_z = sum(1 for t in all_tests if t["kind"] == "z")
    n_unk = sum(1 for t in all_tests if t["kind"] == "perm_unknown_N")
    runs_perm = sum(1 for r in runs if any(t["kind"] == "perm" for t in per_run[r]))
    runs_z = sum(1 for r in runs if any(t["kind"] == "z" for t in per_run[r]))
    runs_both = sum(1 for r in runs if any(t["kind"] == "perm" for t in per_run[r])
                    and any(t["kind"] == "z" for t in per_run[r]))
    runs_none = [r for r in runs if not any(t["kind"] in ("perm", "z") for t in per_run[r])]
    P("== 1. Extraction summary ==")
    P(f"extracted tests: {n_perm} permutation, {n_z} z-statistics, {n_unk} p=k with unknown N (excluded)")
    P(f"kinds: {kinds}")
    P(f"methods: {methods}")
    P(f"roles: {roles}")
    P(f"runs with permutation p: {runs_perm}; with z: {runs_z}; with both: {runs_both}; "
      f"with neither: {len(runs_none)}")
    P("runs with neither (no test statistic in the parsed formats; may still print counts/ratios or other formats):")
    for r in runs_none:
        P(f"  {r}")
    P("")

    # ---- 2. multiplicity discipline in READMEs ----
    mention = []
    for r in runs:
        rp = RESULTS / r / "README.md"
        if not rp.exists():
            continue
        txt = rp.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"(?i)(FDR|Bonferroni|multiple[- ]compar|multiple testing|multiplicity|q[- ]value)", txt)
        if m:
            mention.append((r, m.group(1)))
    P("== 2. Multiplicity discipline stated in the lab READMEs ==")
    P(f"runs whose README mentions FDR/Bonferroni/multiple testing/multiplicity/q-value: {len(mention)} of {len(runs)}")
    for r, w in mention:
        P(f"  {r}  [{w}]")
    P("")

    # ---- 3. promoted facts I679-I686 ----
    P("== 3. Promoted facts I679-I686: survival of the lab contrasts ==")
    P("(idx selects the test on that output line; run family = all extracted tests of the linked run)")
    fact_rows = {}
    control_rows = {}
    for fact in ["I679", "I680", "I681", "I682", "I683", "I684", "I685", "I686"]:
        run, state = FACT_META[fact]
        ts = per_run[run]
        valid = [t for t in ts if t.get("q_run") is not None]
        P(f"\n--- {fact} ({state}) -> {run}: family size {len(valid)} "
          f"({sum(1 for t in valid if t['kind']=='perm')} perm, {sum(1 for t in valid if t['kind']=='z')} z)")
        rows = []
        for f2, label, line, contains, idx in PROMOTED:
            if f2 != fact:
                continue
            t = pick(ts, run, line, contains, idx)
            if t is not None and t["kind"] == "power":
                P(f"  {label:52} {t['ptext']:11} role={t['role']:15} (plant power count of texts, not a p-value)")
                rows.append({"fact": fact, "label": label, "line": line, "role": "planted",
                             "kind": "power", "stat": t["ptext"], "p": None, "q_run": None,
                             "rank_run": None, "surv05": None, "surv10": None,
                             "q_run_raw": None, "surv_raw05": None, "bonferroni_sig": None,
                             "q_global": None, "q_global_raw": None, "global_rank": None})
                continue
            if t is None or t.get("q_run") is None:
                P(f"  MISSING: {label} (line {line}, idx {idx})")
                continue
            stat = (f"p={t['k']}/{t['N']}" if t["kind"] == "perm" else f"z={t['z']:+.1f}")
            bonf = 0.05 / len(valid)
            rows.append({
                "fact": fact, "label": label, "line": line, "role": t["role"],
                "kind": t["kind"], "stat": stat, "p": t["p"], "q_run": t["q_run"],
                "rank_run": t["rank_run"], "surv05": t["q_run"] <= 0.05,
                "surv10": t["q_run"] <= 0.10, "q_run_raw": t["q_run_raw"],
                "surv_raw05": t["q_run_raw"] <= 0.05, "bonferroni_sig": t["p"] <= bonf,
                "q_global": t.get("q_global"), "q_global_raw": t.get("q_global_raw"),
                "global_rank": t.get("rank_global"),
            })
            P(f"  {label:52} {stat:11} role={t['role']:15} p={t['p']:.3g} "
              f"rank={t['rank_run']:4}/{len(valid)} q_run={t['q_run']:.3g} "
              f"BH05={'YES' if t['q_run']<=0.05 else 'no ':3} BH10={'YES' if t['q_run']<=0.10 else 'no ':3} "
              f"Bonf={'YES' if t['p']<=bonf else 'no '} "
              f"| raw q={t['q_run_raw']:.3g} {'YES' if t['q_run_raw']<=0.05 else 'no'} "
              f"| global q={t.get('q_global', float('nan')):.3g} raw {t.get('q_global_raw', float('nan')):.3g}")
        P("  control contrasts (same run family; planted positive must survive, null must not):")
        crows = []
        for f2, label, line, contains, idx in CONTROL_CONTRASTS:
            if f2 != fact:
                continue
            t = pick(ts, run, line, contains, idx)
            if t is None:
                P(f"    MISSING {label}")
                continue
            if t["kind"] == "power":
                P(f"    {label:58} {t['ptext']:11} (plant power: texts detected of N)")
                crows.append({"fact": fact, "label": label, "line": line, "kind": "power",
                              "stat": t["ptext"], "role": "planted"})
                continue
            stat = f"p={t['k']}/{t['N']}" if t["kind"] == "perm" else f"z={t['z']:+.1f}"
            P(f"    {label:58} {stat:11} role={t['role']:9} p={t['p']:.3g} q_run={t['q_run']:.3g} "
              f"{'BH05=YES' if t['q_run']<=0.05 else 'BH05=no '} | raw q={t['q_run_raw']:.3g} "
              f"{'YES' if t['q_run_raw']<=0.05 else 'no'}")
            crows.append({"fact": fact, "label": label, "line": line, "kind": t["kind"],
                          "stat": stat, "role": t["role"], "p": t["p"],
                          "q_run": t["q_run"], "survives_bh05": t["q_run"] <= 0.05,
                          "q_run_raw": t["q_run_raw"], "survives_raw05": t["q_run_raw"] <= 0.05})
        control_rows[fact] = crows
        fact_rows[fact] = rows
        # control blocks for this run
        for role in ("planted", "null", "content_control", "manuscript"):
            sub = [t for t in valid if t["role"] == role]
            if not sub:
                continue
            s05 = sum(1 for t in sub if t["q_run"] <= 0.05)
            s05r = sum(1 for t in sub if t["q_run_raw"] <= 0.05)
            P(f"    run control [{role:15}]: {len(sub):3} tests, survive BH05 primary {s05:3} "
              f"({100*s05/len(sub):5.1f}%), raw {s05r:3} ({100*s05r/len(sub):5.1f}%)")

    # ---- 4. per-run table ----
    P("\n== 4. Per-run counts (96 runs) ==")
    P(f"{'run':56} {'perm':>5} {'z':>5} {'unk':>3} {'fam':>5} {'surv05':>6} {'raw05':>6} "
      f"{'plant_s/t':>10} {'null_s/t':>9}")
    run_rows = []
    for run in runs:
        ts = per_run[run]
        valid = [t for t in ts if t.get("q_run") is not None]
        nperm = sum(1 for t in ts if t["kind"] == "perm")
        nz = sum(1 for t in ts if t["kind"] == "z")
        nunk = sum(1 for t in ts if t["kind"] == "perm_unknown_N")
        s05 = sum(1 for t in valid if t["q_run"] <= 0.05)
        s05r = sum(1 for t in valid if t["q_run_raw"] <= 0.05)
        pl = [t for t in valid if t["role"] == "planted"]
        nu = [t for t in valid if t["role"] == "null"]
        pls = sum(1 for t in pl if t["q_run"] <= 0.05)
        nus = sum(1 for t in nu if t["q_run"] <= 0.05)
        run_rows.append({
            "run": run, "n_perm": nperm, "n_z": nz, "n_unknown": nunk, "family": len(valid),
            "survive_bh05": s05, "survive_raw05": s05r,
            "planted_tests": len(pl), "planted_survive": pls,
            "null_tests": len(nu), "null_survive": nus,
        })
        P(f"{run:56} {nperm:5d} {nz:5d} {nunk:3d} {len(valid):5d} {s05:6d} {s05r:6d} "
          f"{(str(pls)+'/'+str(len(pl))) if pl else '-':>10} {(str(nus)+'/'+str(len(nu))) if nu else '-':>9}")

    # ---- 5. global BH ----
    P("\n== 5. Global BH across all imported runs ==")
    m = len(g_tests)
    gs05 = sum(1 for t in g_tests if t["q_global"] <= 0.05)
    gs05r = sum(1 for t in g_tests if t["q_global_raw"] <= 0.05)
    P(f"total extracted tests in global family: {m} "
      f"({sum(1 for t in g_tests if t['kind']=='perm')} perm, {sum(1 for t in g_tests if t['kind']=='z')} z)")
    P(f"global BH q<=0.05 survivors: primary {gs05} ({100*gs05/m:.1f}%), raw sensitivity {gs05r} ({100*gs05r/m:.1f}%)")
    P(f"global Bonferroni threshold at alpha 0.05: p <= {0.05/m:.3g}")
    for role in ("planted", "null", "content_control", "manuscript"):
        sub = [t for t in g_tests if t["role"] == role]
        if not sub:
            continue
        s = sum(1 for t in sub if t["q_global"] <= 0.05)
        sr = sum(1 for t in sub if t["q_global_raw"] <= 0.05)
        P(f"  global control [{role:15}]: {len(sub):4} tests, survive primary {s:4} ({100*s/len(sub):5.1f}%), "
          f"raw {sr:4} ({100*sr/len(sub):5.1f}%)")
    P("  global survivors by kind: " + ", ".join(
        f"{k}: {sum(1 for t in g_tests if t['kind']==k and t['q_global']<=0.05)}/"
        f"{sum(1 for t in g_tests if t['kind']==k)}" for k in ("perm", "z")))
    P("  top 12 tests by primary p (global):")
    for t in sorted(g_tests, key=lambda x: x["p"])[:12]:
        stat = f"p={t['k']}/{t['N']}" if t["kind"] == "perm" else f"z={t['z']:+.1f}"
        P(f"    {t['run'][-40:]:40} L{t['line']:<4} {t['role']:10} {stat:11} "
          f"p={t['p']:.2g} rank={t['rank_global']} q={t['q_global']:.2g}")

    # ---- 6. promoted facts: global survival summary ----
    P("\n== 6. Promoted facts I679-I686: within-run and global verdict summary ==")
    for fact in ["I679", "I680", "I681", "I682", "I683", "I684", "I685", "I686"]:
        rows = [r for r in fact_rows.get(fact, [])
                if r.get("role") == "manuscript" and r.get("kind") != "power"]
        if not rows:
            continue
        sr = [r["label"] for r in rows if r.get("surv05")]
        sg = [r["label"] for r in rows if (r.get("q_global") or 1) <= 0.05]
        sraw = [r["label"] for r in rows if r.get("surv_raw05")]
        P(f"{fact} ({FACT_META[fact][1]}): {len(sr)}/{len(rows)} promoted manuscript contrasts survive "
          f"within-run BH05 primary; {len(sg)}/{len(rows)} survive global BH05 primary; "
          f"{len(sraw)}/{len(rows)} under raw-p sensitivity")
        P(f"    within-run BH05: {', '.join(sr) if sr else 'none'}")
        P(f"    global BH05: {', '.join(sg) if sg else 'none'}")
        P(f"    raw-p sensitivity: {', '.join(sraw) if sraw else 'none'}")

    # ---- 7. what would show it was done wrong ----
    P("\n== 7. Limits and failure modes ==")
    P("- Extraction uses regexes over mixed-format printouts; p=k without denominator is")
    P("  given N from the same line or nearest earlier /N or Nx. Unknown-N tests are excluded.")
    P("  m62 parenthesised z's and the core_at_stop table z columns are parsed by format-")
    P("  specific rules; m61, m87 and other tables with alternative formats are not fully")
    P("  parsed, so their per-run counts undercount all contrasts printed in prose.")
    P("- z-derived p is clamped at 1e-300; p_ge/p_le complementary pairs are counted once.")
    P("- A test statistic is not always one contrast: m64 prints both z and p for the same")
    P("  contrast (z skipped on lines with a permutation p). Deduplication is line-based.")
    P("- BH over the whole printed family includes planted controls and null checks, so the")
    P("  family is wider than the manuscript hypotheses alone; the promoted-only BH is")
    P("  narrower and is not shown as primary because it hides the scan size.")
    P("- With N=50..500 permutations and tens of tests, (k+1)/(N+1) cannot reach the BH")
    P("  threshold at small rank; a failed plant control under primary BH means the table")
    P("  is underpowered, not that the effect is absent (raw k/N is shown separately).")
    P("- The wheel-agent recount behind the fact rows is not in the repo (W6 audit); this")
    P("  audit can only score the lab outputs linked from each fact row.")
    P("- If the promoted contrast does not survive while the fact row claims holds, the")
    P("  fact needs a traceable recount or a pre-registered narrower family.")

    text = "\n".join(out) + "\n"
    OUT_JSON.write_text(json.dumps({
        "date": DATE, "commit": COMMIT, "runs": len(runs), "files": files_n,
        "counts": {"perm": n_perm, "z": n_z, "unknown_N": n_unk,
                   "runs_perm": runs_perm, "runs_z": runs_z, "runs_both": runs_both,
                   "runs_none": len(runs_none), "methods": methods, "roles": roles},
        "global": {"m": m, "survivors_primary": gs05, "survivors_raw": gs05r,
                   "bonferroni_threshold": 0.05 / m if m else None},
        "facts": fact_rows, "controls": control_rows, "per_run": run_rows,
        "readme_multiplicity_mentions": mention,
        "runs_none": runs_none,
    }, indent=1), encoding="utf-8")
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
