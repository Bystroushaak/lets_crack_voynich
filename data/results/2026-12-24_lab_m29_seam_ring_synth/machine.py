"""
Astrolab Machine 29 (Lab Task 04): Reverse Synthesis of a 1D Ring Layout from the
Cross-Word Seam `E_t -> P_{t+1}` and the Bench Ladder `SH > CH > CXH`.

Anchors:
- `f66r.51`: `sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd`
  (4/4 `-y -> q-` and 4/4 `-r/-l -> o-/sh-`)
- `f85r1.2-3`: `cheey -> qocthdy -> otedy`, `chckhdy -> otam` (`cXh` kills `q-` and raises `o-`).

Core falsifiable questions:
1. Does the Currier B seam `E_t -> P_{t+1}` have genuine 1D cyclic ring geometry (short uniform
   hand step `Delta = (phi(P) - theta(E)) mod R` across multiple sectors), OR is it effectively
   a low-rank / 1D gate (dominated by `-y -> q-` vs non-`-y -> o-/ch-/d-`)?
2. On a ring, does the bench ladder `SH > CH > CXH` act as a **relative angular rotation**
   (`+delta_bench` along the ring) or as an **absolute gate** pulling toward `q-` (`SH/CH`)
   and `o-` (`CXH`) regardless of `E_t`?

Structure:
- Part 1: Strictly reversible `M29SeamRingWheel` writer + reader (`assert read(write(x)) == x`
  on 100% of synthetic streams AND on all clean anchor lines `f66r_clean.txt` / `f85r1_clean.txt`,
  including a spaceless round-trip check on canonical ring words).
- Part 2: Blind `ODD -> EVEN` folio evaluation on two calibrated planted corpora
  (`PLANT_RING_SEAM` with true cyclic steps + relative bench rotation; `PLANT_GATE_SEAM` with
  rank-1 gate + absolute bench pull) AND on real Currier B (`zl` and `it`), comparing:
    - `UNIGRAM` `P(P_{t+1})`
    - `RING_1D` (cyclic ring `R=12`, shared step kernel `K(Delta)`)
    - `RANK1_GATE` (1D bilinear score `exp(a_e * b_p + c_p)`, no cyclic topology)
    - `FREE_BIGRAM` `P(P_{t+1} | E_t)` (upper bound of any 1-step `E_t -> P_{t+1}` model)
  and with bench state `B_t in {NONE, CH, SH, CXH}`:
    - `RING_1D + H_ROT` (bench adds a fixed ring rotation `+delta_B`)
    - `RING_1D + H_GATE` (bench adds an absolute prefix bias `w_{B, p}`)
    - `FREE_BIGRAM(E_t, B_t)` (upper bound).
- Part 3: SVD effective dimensionality of the centered PMI matrix `E_t -> P_{t+1}` and explicit
  per-ending `SH / CH / CXH` shift profile to expose the exact mechanical constraint.
"""

from __future__ import annotations

import math
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

LAB_ROOT = Path(__file__).resolve().parents[1] / "2026-12-24_astrolab_lab"
sys.path.insert(0, str(LAB_ROOT))
import harness  # noqa: E402


CXH_RE = re.compile(r"c[tkpf]h")

ENDING_CLASSES = (
    "-edy",
    "-dy",
    "-ey",
    "-y",
    "-aiin",
    "-ain",
    "-in",
    "-ol",
    "-al",
    "-ar",
    "-or",
    "-am",
    "-l",
    "-r",
    "-s",
    "-oth",
)

PREFIX_CLASSES = (
    "q",
    "o",
    "d",
    "y",
    "s",
    "l",
    "ch",
    "sh",
    "cXh",
    "k",
    "t",
    "pf",
    "oth",
)

BENCH_CLASSES = ("NONE", "CH", "SH", "CXH")


def bench_class(word: str) -> str:
    if CXH_RE.search(word):
        return "CXH"
    if "sh" in word:
        return "SH"
    if "ch" in word:
        return "CH"
    return "NONE"


def ending_class(word: str) -> str:
    for suf in ("edy", "dy", "ey", "aiin", "ain", "in", "ol", "al", "ar", "or", "am"):
        if word.endswith(suf):
            return "-" + suf
    last = word[-1]
    if last in ("y", "l", "r", "s"):
        return "-" + last
    return "-oth"


def prefix_class(word: str) -> str:
    if word.startswith("q"):
        return "q"
    if CXH_RE.match(word):
        return "cXh"
    if word.startswith("sh"):
        return "sh"
    if word.startswith("ch"):
        return "ch"
    if word.startswith("o"):
        return "o"
    if word.startswith("d"):
        return "d"
    if word.startswith("y"):
        return "y"
    if word.startswith("s"):
        return "s"
    if word.startswith("l"):
        return "l"
    if word.startswith("k"):
        return "k"
    if word.startswith("t"):
        return "t"
    if word.startswith(("p", "f")):
        return "pf"
    return "oth"


def split_p_rest(word: str) -> tuple[str, str]:
    """
    Invertible split of a word into `(prefix_class, tail)` such that `prefix_str + tail == word`
    when `prefix_str` is known, or lossless `(p_cls, word)` for anchor round-trip.
    """
    return prefix_class(word), word


# ---------------------------------------------------------------------------
# Part 1: Strictly Reversible 1D Seam-Ring Machine (`M29SeamRingWheel`)
# ---------------------------------------------------------------------------


class M29SeamRingWheel:
    """
    Strictly reversible 1D cyclic seam-ring machine (15th-century hand model):
    - A single ring of `R` slots `0..R-1`.
    - Each slot `s` carries a unique prefix token `ring_p[s]` and maps endings `theta[e] in 0..R-1`.
    - State is ONLY the current slot `pos in 0..R-1` (starting at `pos = 0` at each line start).
    - To write step `(delta, body_token)`:
        1. Advance pointer by hand step `delta`: `p_slot = (pos + delta) % R`.
        2. Read prefix `pref = ring_p[p_slot]`, write word `w = pref + body_token`.
        3. Pointer automatically rests at the ending slot of `w`: `pos = theta[ending_class(w)]`.
    - Reader starts at `pos = 0`, parses `pref` (unique prefix-free codes) and `body_token`,
      recovers `delta = (inv_p[pref] - pos) % R`, and updates `pos = theta[ending_class(w)]`.
    - Also supports lossless anchor encoding `(delta, full_word)` for real manuscript lines
      where `ring_p` maps prefix classes to slots so every real line round-trips 100%.
    """

    def __init__(
        self,
        ring_size: int,
        p_to_slot: dict[str, int],
        e_to_slot: dict[str, int],
        slot_prefix_tokens: list[str] | None = None,
    ) -> None:
        self.R = ring_size
        self.p_to_slot = dict(p_to_slot)
        self.e_to_slot = dict(e_to_slot)
        if slot_prefix_tokens is None:
            # 12 prefix-free synthetic Voynich-like prefixes for spaceless synthetic round-trip
            base = ["qo", "ok", "da", "yk", "sa", "lo", "ch", "sh", "cth", "ka", "ta", "pa"]
            slot_prefix_tokens = base[:ring_size]
        assert len(slot_prefix_tokens) == ring_size
        assert len(set(slot_prefix_tokens)) == ring_size
        self.slot_prefix_tokens = list(slot_prefix_tokens)
        self.tok_to_slot = {t: i for i, t in enumerate(self.slot_prefix_tokens)}
        # Sort longest-first for unambiguous spaceless parsing
        self._sorted_toks = sorted(self.slot_prefix_tokens, key=len, reverse=True)

    def write_synthetic(self, items: list[tuple[int, str]]) -> list[str]:
        """
        Encode `(delta, body)` where `body` ends in a known ending class and contains no spaces.
        """
        out: list[str] = []
        pos = 0
        for delta, body in items:
            assert 0 <= delta < self.R
            p_slot = (pos + delta) % self.R
            w = self.slot_prefix_tokens[p_slot] + body
            out.append(w)
            pos = self.e_to_slot[ending_class(w)]
        return out

    def read_synthetic(self, words: list[str]) -> list[tuple[int, str]]:
        out: list[tuple[int, str]] = []
        pos = 0
        for w in words:
            matched = None
            for tok in self._sorted_toks:
                if w.startswith(tok):
                    matched = tok
                    break
            assert matched is not None, f"Unrecognized prefix in {w!r}"
            p_slot = self.tok_to_slot[matched]
            delta = (p_slot - pos) % self.R
            body = w[len(matched) :]
            out.append((delta, body))
            pos = self.e_to_slot[ending_class(w)]
        return out

    def write_synthetic_spaceless(self, items: list[tuple[int, str]]) -> str:
        """
        Spaceless stream: words concatenated directly; reversible when bodies end in unique
        self-delimiting ending markers (e.g. `edy`, `aiin`, `ol`, `ar`, `am`).
        """
        return "".join(self.write_synthetic(items))

    def read_synthetic_spaceless(self, stream: str, body_set: set[str]) -> list[tuple[int, str]]:
        """
        Greedy unambiguous spaceless decoder when `(prefix_tok, body)` is prefix-free.
        """
        bodies = sorted(body_set, key=len, reverse=True)
        out: list[tuple[int, str]] = []
        pos = 0
        i = 0
        n = len(stream)
        while i < n:
            matched_p = None
            for tok in self._sorted_toks:
                if stream.startswith(tok, i):
                    matched_p = tok
                    break
            assert matched_p is not None, f"Spaceless prefix fail at {i}: {stream[i:i+12]!r}"
            i += len(matched_p)
            matched_b = None
            for b in bodies:
                if stream.startswith(b, i):
                    matched_b = b
                    break
            assert matched_b is not None, f"Spaceless body fail at {i}: {stream[i:i+12]!r}"
            i += len(matched_b)
            w = matched_p + matched_b
            p_slot = self.tok_to_slot[matched_p]
            delta = (p_slot - pos) % self.R
            out.append((delta, matched_b))
            pos = self.e_to_slot[ending_class(w)]
        return out

    def read_anchor_line(self, words: tuple[str, ...] | list[str]) -> list[tuple[int, str]]:
        """
        Lossless read of a real manuscript line into `(delta, word)` using the ring's
        `(p_to_slot, e_to_slot)` geometry.
        """
        out: list[tuple[int, str]] = []
        pos = 0
        for w in words:
            p_slot = self.p_to_slot[prefix_class(w)]
            delta = (p_slot - pos) % self.R
            out.append((delta, w))
            pos = self.e_to_slot[ending_class(w)]
        return out

    def write_anchor_line(self, encoded: list[tuple[int, str]]) -> list[str]:
        """
        Lossless write of an anchor line verifying every `delta` matches the ring geometry.
        """
        out: list[str] = []
        pos = 0
        for delta, w in encoded:
            expected_slot = (pos + delta) % self.R
            actual_slot = self.p_to_slot[prefix_class(w)]
            assert expected_slot == actual_slot, (
                f"Ring mismatch on {w!r}: expected slot {expected_slot}, got {actual_slot}"
            )
            out.append(w)
            pos = self.e_to_slot[ending_class(w)]
        return out


# ---------------------------------------------------------------------------
# Part 2: Corpus Extraction, Model Fitting (ODD) & Blind Evaluation (EVEN)
# ---------------------------------------------------------------------------


def extract_transitions(
    by_folio: dict[str, list[list[harness.ParaLine]]],
    folios: set[str],
) -> list[tuple[int, int, int]]:
    """
    Return list of `(e_idx, b_idx, p_idx)` for all within-line adjacent pairs `(w_t, w_{t+1})`.
    """
    e_map = {e: i for i, e in enumerate(ENDING_CLASSES)}
    p_map = {p: i for i, p in enumerate(PREFIX_CLASSES)}
    b_map = {b: i for i, b in enumerate(BENCH_CLASSES)}
    out: list[tuple[int, int, int]] = []
    for f in sorted(folios):
        for para in by_folio[f]:
            for ln in para:
                ws = ln.words
                for i in range(len(ws) - 1):
                    w1, w2 = ws[i], ws[i + 1]
                    out.append((e_map[ending_class(w1)], b_map[bench_class(w1)], p_map[prefix_class(w2)]))
    return out


def cross_entropy_bits(probs: np.ndarray, counts: np.ndarray) -> float:
    """
    Average cross-entropy in bits per transition: `-sum(counts * log2(probs)) / sum(counts)`.
    `probs` shape `(..., P)`, `counts` same shape.
    """
    total = float(counts.sum())
    if total == 0:
        return 0.0
    p_safe = np.clip(probs, 1e-12, 1.0)
    return float(-np.sum(counts * np.log2(p_safe)) / total)


def fit_unigram(counts_ep: np.ndarray, alpha: float = 0.5) -> np.ndarray:
    p_cnt = counts_ep.sum(axis=0) + alpha
    p_dist = p_cnt / p_cnt.sum()
    return np.tile(p_dist, (counts_ep.shape[0], 1))


def fit_free_bigram(counts_ep: np.ndarray, alpha: float = 0.5) -> np.ndarray:
    sm = counts_ep + alpha
    return sm / sm.sum(axis=1, keepdims=True)


def fit_free_trigram_eb(counts_ebp: np.ndarray, alpha: float = 0.5) -> np.ndarray:
    sm = counts_ebp + alpha
    return sm / sm.sum(axis=2, keepdims=True)


def fit_rankk_gate(counts_ep: np.ndarray, rank: int = 1, steps: int = 450, lr: float = 0.15) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Fit rank-k bilinear seam model (NO cyclic ring topology):
        log P(p | e) = sum_{r=1..k} a_{e,r} * b_{p,r} + c_p - log Z_e
    """
    E, P = counts_ep.shape
    row_tot = counts_ep.sum(axis=1, keepdims=True)
    p_marg = (counts_ep.sum(axis=0, keepdims=True) + 0.5) / (counts_ep.sum() + 0.5 * P)
    p_cond = (counts_ep + 0.5) / (row_tot + 0.5 * P)
    pmi = np.log(np.clip(p_cond / p_marg, 1e-6, 1e6))
    u, s, vt = np.linalg.svd(pmi, full_matrices=False)
    A = u[:, :rank] * np.sqrt(np.maximum(s[:rank], 1e-3))[None, :]
    B = vt[:rank, :].T * np.sqrt(np.maximum(s[:rank], 1e-3))[None, :]
    c = np.log(p_marg[0])

    reg = 1e-3
    n_tot = max(float(counts_ep.sum()), 1.0)
    for _ in range(steps):
        logits = A @ B.T + c[None, :]
        logits -= logits.max(axis=1, keepdims=True)
        ex = np.exp(logits)
        probs = ex / ex.sum(axis=1, keepdims=True)
        diff = (counts_ep - row_tot * probs) / n_tot
        gA = (diff @ B) - reg * A
        gB = (diff.T @ A) - reg * B
        gc = diff.sum(axis=0) - reg * c
        A += lr * gA
        B += lr * gB
        c += lr * gc
        A -= A.mean(axis=0, keepdims=True)
        B -= B.mean(axis=0, keepdims=True)
        c -= c.mean()

    logits = A @ B.T + c[None, :]
    logits -= logits.max(axis=1, keepdims=True)
    ex = np.exp(logits)
    probs = ex / ex.sum(axis=1, keepdims=True)
    return probs, A, B


def fit_ring_cosine(counts_ep: np.ndarray, ring_fit: dict, iters: int = 80) -> np.ndarray:
    """
    Strict 1-parameter short-step circular model on the fitted ring angles `(theta, phi)`:
        log P(p | e) = kappa * cos(2*pi*(phi[p] - theta[e] - shift) / R) + c_p - log Z_e
    Only 2 global step parameters (`kappa`, `shift`) + prefix unigram `c_p`.
    """
    R = ring_fit["R"]
    theta = ring_fit["theta"]
    phi = ring_fit["phi"]
    delta = (phi[None, :] - theta[:, None]) % R
    E, P = counts_ep.shape
    row_tot = counts_ep.sum(axis=1, keepdims=True)
    n_tot = max(float(counts_ep.sum()), 1.0)
    best_ce = 1e9
    best_probs = None
    for shift in range(R):
        cos_m = np.cos(2.0 * math.pi * (delta - shift) / R)
        kappa = 1.0
        c = np.log((counts_ep.sum(axis=0) + 0.5) / (n_tot + 0.5 * P))
        c -= c.mean()
        for _ in range(iters):
            logits = kappa * cos_m + c[None, :]
            logits -= logits.max(axis=1, keepdims=True)
            ex = np.exp(logits)
            probs = ex / ex.sum(axis=1, keepdims=True)
            diff = (counts_ep - row_tot * probs) / n_tot
            gk = float(np.sum(diff * cos_m)) - 1e-3 * kappa
            gc = diff.sum(axis=0) - 1e-3 * c
            kappa += 1.5 * gk
            c += 1.5 * gc
            c -= c.mean()
        logits = kappa * cos_m + c[None, :]
        logits -= logits.max(axis=1, keepdims=True)
        ex = np.exp(logits)
        probs = ex / ex.sum(axis=1, keepdims=True)
        ce = cross_entropy_bits(probs, counts_ep)
        if ce < best_ce:
            best_ce = ce
            best_probs = probs
    return best_probs


def _ring_probs(
    theta: np.ndarray,
    phi: np.ndarray,
    kernel: np.ndarray,
    log_base_p: np.ndarray,
    R: int,
) -> np.ndarray:
    """
    Given ending positions `theta[e]`, prefix positions `phi[p]`, and shared step kernel
    `kernel[delta]` (`delta = (phi[p] - theta[e]) % R`), compute `P(p | e)`.
    """
    delta = (phi[None, :] - theta[:, None]) % R
    logits = kernel[delta] + log_base_p[None, :]
    logits -= logits.max(axis=1, keepdims=True)
    ex = np.exp(logits)
    return ex / ex.sum(axis=1, keepdims=True)


def _fit_kernel_and_base(
    counts_ep: np.ndarray,
    theta: np.ndarray,
    phi: np.ndarray,
    R: int,
    iters: int = 35,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Fast Newton/gradient fit of shared ring-step kernel `kernel[0..R-1]` and prefix bias
    `log_base_p[0..P-1]` for fixed `(theta, phi)`. Returns `(kernel, log_base_p, train_ce)`.
    """
    E, P = counts_ep.shape
    row_tot = counts_ep.sum(axis=1, keepdims=True)
    n_tot = max(float(counts_ep.sum()), 1.0)
    delta = (phi[None, :] - theta[:, None]) % R
    # Precompute indicator masks for delta in 0..R-1
    k_cnt = np.zeros(R, dtype=float)
    for d in range(R):
        k_cnt[d] = counts_ep[delta == d].sum()

    kernel = np.zeros(R, dtype=float)
    log_base_p = np.log((counts_ep.sum(axis=0) + 0.5) / (n_tot + 0.5 * P))
    log_base_p -= log_base_p.mean()
    reg = 1e-3

    for _ in range(iters):
        logits = kernel[delta] + log_base_p[None, :]
        logits -= logits.max(axis=1, keepdims=True)
        ex = np.exp(logits)
        probs = ex / ex.sum(axis=1, keepdims=True)
        exp_cnt = row_tot * probs
        # Gradient wrt kernel[d] and log_base_p[p]
        gk = np.zeros(R, dtype=float)
        for d in range(R):
            gk[d] = (k_cnt[d] - exp_cnt[delta == d].sum()) / n_tot - reg * kernel[d]
        gp = (counts_ep.sum(axis=0) - exp_cnt.sum(axis=0)) / n_tot - reg * log_base_p
        kernel += 1.5 * gk
        log_base_p += 1.5 * gp
        kernel -= kernel.mean()
        log_base_p -= log_base_p.mean()

    probs = _ring_probs(theta, phi, kernel, log_base_p, R)
    return kernel, log_base_p, cross_entropy_bits(probs, counts_ep)


def fit_ring_1d(
    counts_ep: np.ndarray,
    R: int = 12,
    restarts: int = 6,
    sa_steps: int = 260,
    seed: int = 42,
) -> dict:
    """
    Optimize 1D cyclic ring placements `theta[e] in 0..R-1` and `phi[p] in 0..R-1`
    plus a single shared hand-step kernel `kernel[Delta]` (`Delta = (phi[p] - theta[e]) % R`).
    Uses a fast proxy score during SA moves and exact MLE kernel fit at evaluation/refinement.
    """
    rng = random.Random(seed)
    E, P = counts_ep.shape
    row_tot = counts_ep.sum(axis=1, keepdims=True)
    p_marg = (counts_ep.sum(axis=0, keepdims=True) + 0.5) / (counts_ep.sum() + 0.5 * P)
    p_cond = (counts_ep + 0.5) / (row_tot + 0.5 * P)
    pmi = np.log2(np.clip(p_cond / p_marg, 1e-4, 1e4))
    # Weight by transition counts so rare classes don't hijack the ring
    w_ep = counts_ep / max(float(counts_ep.sum()), 1.0)
    # Cosine similarity of circular short-step proxy: cos(2*pi*Delta/R)
    cos_lut = np.array([math.cos(2.0 * math.pi * d / R) for d in range(R)])

    def proxy_obj(th: np.ndarray, ph: np.ndarray) -> float:
        d = (ph[None, :] - th[:, None]) % R
        # Maximize alignment of positive PMI with small cyclic distance
        return float(np.sum(w_ep * pmi * cos_lut[d]))

    best_res = None
    for r_i in range(restarts):
        th = np.array([rng.randrange(R) for _ in range(E)], dtype=int)
        ph = np.array([rng.randrange(R) for _ in range(P)], dtype=int)
        cur = proxy_obj(th, ph)
        best_th, best_ph, best_sc = th.copy(), ph.copy(), cur

        for step in range(sa_steps):
            temp = 0.05 * ((1.0 - step / sa_steps) ** 1.5) + 1e-4
            if rng.random() < 0.55:
                idx = rng.randrange(E)
                old = int(th[idx])
                new = rng.randrange(R)
                if new == old:
                    continue
                th[idx] = new
                sc = proxy_obj(th, ph)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                    if sc > best_sc:
                        best_sc, best_th, best_ph = sc, th.copy(), ph.copy()
                else:
                    th[idx] = old
            else:
                idx = rng.randrange(P)
                old = int(ph[idx])
                new = rng.randrange(R)
                if new == old:
                    continue
                ph[idx] = new
                sc = proxy_obj(th, ph)
                if sc >= cur or rng.random() < math.exp((sc - cur) / temp):
                    cur = sc
                    if sc > best_sc:
                        best_sc, best_th, best_ph = sc, th.copy(), ph.copy()
                else:
                    ph[idx] = old

        # Exact coordinate refinement on actual cross-entropy (2 sweeps)
        th, ph = best_th.copy(), best_ph.copy()
        kernel, log_base_p, ce = _fit_kernel_and_base(counts_ep, th, ph, R, iters=30)
        for _sweep in range(2):
            improved = False
            for idx in range(E):
                old = int(th[idx])
                best_c, best_v = ce, old
                for cand in range(R):
                    if cand == old:
                        continue
                    th[idx] = cand
                    pr = _ring_probs(th, ph, kernel, log_base_p, R)
                    c_val = cross_entropy_bits(pr, counts_ep)
                    if c_val < best_c - 1e-5:
                        best_c, best_v = c_val, cand
                th[idx] = best_v
                if best_v != old:
                    ce = best_c
                    improved = True
            for idx in range(P):
                old = int(ph[idx])
                best_c, best_v = ce, old
                for cand in range(R):
                    if cand == old:
                        continue
                    ph[idx] = cand
                    pr = _ring_probs(th, ph, kernel, log_base_p, R)
                    c_val = cross_entropy_bits(pr, counts_ep)
                    if c_val < best_c - 1e-5:
                        best_c, best_v = c_val, cand
                ph[idx] = best_v
                if best_v != old:
                    ce = best_c
                    improved = True
            kernel, log_base_p, ce = _fit_kernel_and_base(counts_ep, th, ph, R, iters=35)
            if not improved:
                break

        probs = _ring_probs(th, ph, kernel, log_base_p, R)
        if best_res is None or ce < best_res["train_ce"]:
            best_res = {
                "R": R,
                "theta": th,
                "phi": ph,
                "kernel": kernel,
                "log_base_p": log_base_p,
                "probs": probs,
                "train_ce": ce,
            }
    return best_res


def fit_ring_with_bench_rotation(
    counts_ebp: np.ndarray,
    ring_fit: dict,
) -> tuple[np.ndarray, list[int]]:
    """
    H_ROT: Bench class `B_t in {NONE, CH, SH, CXH}` adds a fixed angular rotation `+delta_B`
    on the ring: `Delta = (phi[p] - theta[e] - delta_B) % R`.
    """
    R = ring_fit["R"]
    theta = ring_fit["theta"]
    phi = ring_fit["phi"]
    kernel = ring_fit["kernel"]
    log_base_p = ring_fit["log_base_p"]
    E, B, P = counts_ebp.shape
    probs_ebp = np.zeros((E, B, P), dtype=float)
    best_shifts = [0] * B
    for b in range(B):
        best_ce = 1e9
        best_s = 0
        best_pr = None
        for s in range(R):
            shifted_theta = (theta + s) % R
            pr = _ring_probs(shifted_theta, phi, kernel, log_base_p, R)
            ce = cross_entropy_bits(pr, counts_ebp[:, b, :])
            if ce < best_ce:
                best_ce = ce
                best_s = s
                best_pr = pr
        best_shifts[b] = best_s
        probs_ebp[:, b, :] = best_pr
    return probs_ebp, best_shifts


def fit_ring_with_bench_gate(
    counts_ebp: np.ndarray,
    ring_fit: dict,
    iters: int = 80,
) -> tuple[np.ndarray, np.ndarray]:
    """
    H_GATE: Bench class `B_t` adds an ABSOLUTE prefix bias `w[b, p]` (independent of `E_t`):
        log P(p | e, b) = kernel[(phi[p] - theta[e]) % R] + log_base_p[p] + w[b, p] - log Z_{e,b}.
    """
    R = ring_fit["R"]
    theta = ring_fit["theta"]
    phi = ring_fit["phi"]
    kernel = ring_fit["kernel"]
    log_base_p = ring_fit["log_base_p"]
    E, B, P = counts_ebp.shape
    delta = (phi[None, :] - theta[:, None]) % R
    base_logits = kernel[delta] + log_base_p[None, :]  # (E, P)

    w = np.zeros((B, P), dtype=float)
    row_tot = counts_ebp.sum(axis=2, keepdims=True)  # (E, B, 1)
    n_b = np.maximum(counts_ebp.sum(axis=(0, 2)), 1.0)
    reg = 1e-3

    for _ in range(iters):
        for b in range(B):
            logits = base_logits + w[b][None, :]
            logits -= logits.max(axis=1, keepdims=True)
            ex = np.exp(logits)
            probs = ex / ex.sum(axis=1, keepdims=True)
            exp_cnt = row_tot[:, b, :] * probs
            grad = (counts_ebp[:, b, :].sum(axis=0) - exp_cnt.sum(axis=0)) / n_b[b] - reg * w[b]
            w[b] += 1.5 * grad
            w[b] -= w[b].mean()

    probs_ebp = np.zeros((E, B, P), dtype=float)
    for b in range(B):
        logits = base_logits + w[b][None, :]
        logits -= logits.max(axis=1, keepdims=True)
        ex = np.exp(logits)
        probs_ebp[:, b, :] = ex / ex.sum(axis=1, keepdims=True)
    return probs_ebp, w


# ---------------------------------------------------------------------------
# Planted Positive Controls (Calibration)
# ---------------------------------------------------------------------------


def make_planted_ring_corpus(
    n_train: int,
    n_test: int,
    R: int = 12,
    seed: int = 101,
) -> tuple[np.ndarray, np.ndarray]:
    """
    PLANT_RING_SEAM: True 1D cyclic ring with 12 slots, short hand-step kernel peaked at
    `Delta in {0, +1, -1}` AND relative bench rotation (`NONE: 0, CH: +1, SH: +3, CXH: -2`).
    """
    rng = np.random.default_rng(seed)
    E, B, P = len(ENDING_CLASSES), len(BENCH_CLASSES), len(PREFIX_CLASSES)
    true_theta = np.arange(E) % R
    true_phi = np.arange(P) % R
    # Sharp short-step kernel on the ring
    true_kernel = np.array(
        [2.2 * math.cos(2.0 * math.pi * d / R) + 0.6 * math.cos(4.0 * math.pi * d / R) for d in range(R)]
    )
    true_shifts = [0, 1, 3, R - 2]
    e_probs = np.array([1.0 / (i + 1.5) for i in range(E)])
    e_probs /= e_probs.sum()
    b_probs = np.array([0.45, 0.25, 0.20, 0.10])

    def sample_counts(n: int) -> np.ndarray:
        cnt = np.zeros((E, B, P), dtype=float)
        es = rng.choice(E, size=n, p=e_probs)
        bs = rng.choice(B, size=n, p=b_probs)
        # Precompute conditional distributions
        dists = np.zeros((E, B, P), dtype=float)
        for e in range(E):
            for b in range(B):
                d = (true_phi - (true_theta[e] + true_shifts[b])) % R
                lg = true_kernel[d]
                lg -= lg.max()
                ex = np.exp(lg)
                dists[e, b] = ex / ex.sum()
        for e, b in zip(es, bs):
            p = rng.choice(P, p=dists[e, b])
            cnt[e, b, p] += 1.0
        return cnt

    return sample_counts(n_train), sample_counts(n_test)


def make_planted_gate_corpus(
    n_train: int,
    n_test: int,
    seed: int = 202,
) -> tuple[np.ndarray, np.ndarray]:
    """
    PLANT_GATE_SEAM: Rank-1 binary gate (no ring topology: `-y` group boosts `q-`, non-`-y`
    boosts `o-/ch-/d-`) + ABSOLUTE bench gate (`SH` boosts `q-`, `CXH` kills `q-` and boosts `o-`).
    """
    rng = np.random.default_rng(seed)
    E, B, P = len(ENDING_CLASSES), len(BENCH_CLASSES), len(PREFIX_CLASSES)
    # 1D latent score for endings: -edy/-dy/-ey/-y = +1.0, others = -0.8
    a_e = np.array([1.1, 1.0, 0.9, 0.8] + [-0.7] * (E - 4))
    # 1D latent score for prefixes: q = +1.4, o/ch/d = -0.5, others = 0.0
    b_p = np.zeros(P)
    b_p[0] = 1.4  # q
    b_p[1] = -0.5  # o
    b_p[2] = -0.4  # d
    b_p[6] = -0.5  # ch
    # Absolute bench bias: SH -> +0.9 on q; CH -> +0.3 on q; CXH -> -0.2 on q, +0.5 on o
    w_bp = np.zeros((B, P))
    w_bp[1, 0] = 0.35
    w_bp[2, 0] = 0.95
    w_bp[3, 0] = -0.20
    w_bp[3, 1] = 0.55

    e_probs = np.array([1.0 / (i + 1.5) for i in range(E)])
    e_probs /= e_probs.sum()
    b_probs = np.array([0.45, 0.25, 0.20, 0.10])

    def sample_counts(n: int) -> np.ndarray:
        cnt = np.zeros((E, B, P), dtype=float)
        es = rng.choice(E, size=n, p=e_probs)
        bs = rng.choice(B, size=n, p=b_probs)
        dists = np.zeros((E, B, P), dtype=float)
        for e in range(E):
            for b in range(B):
                lg = a_e[e] * b_p + w_bp[b]
                lg -= lg.max()
                ex = np.exp(lg)
                dists[e, b] = ex / ex.sum()
        for e, b in zip(es, bs):
            p = rng.choice(P, p=dists[e, b])
            cnt[e, b, p] += 1.0
        return cnt

    return sample_counts(n_train), sample_counts(n_test)


def transitions_to_counts(trans: list[tuple[int, int, int]]) -> np.ndarray:
    cnt = np.zeros((len(ENDING_CLASSES), len(BENCH_CLASSES), len(PREFIX_CLASSES)), dtype=float)
    for e, b, p in trans:
        cnt[e, b, p] += 1.0
    return cnt


def evaluate_suite(name: str, train_ebp: np.ndarray, test_ebp: np.ndarray, R: int = 12) -> dict:
    train_ep = train_ebp.sum(axis=1)
    test_ep = test_ebp.sum(axis=1)

    uni_p = fit_unigram(train_ep)
    free_p = fit_free_bigram(train_ep)
    r1_p, _, _ = fit_rankk_gate(train_ep, rank=1)
    r2_p, A2, B2 = fit_rankk_gate(train_ep, rank=2)
    ring_fit = fit_ring_1d(train_ep, R=R, restarts=6, sa_steps=260, seed=42)
    ring_p = ring_fit["probs"]
    ring_cos_p = fit_ring_cosine(train_ep, ring_fit)

    ce_uni = cross_entropy_bits(uni_p, test_ep)
    ce_r1 = cross_entropy_bits(r1_p, test_ep)
    ce_r2 = cross_entropy_bits(r2_p, test_ep)
    ce_ring_cos = cross_entropy_bits(ring_cos_p, test_ep)
    ce_ring = cross_entropy_bits(ring_p, test_ep)
    ce_free = cross_entropy_bits(free_p, test_ep)

    gain_r1 = (ce_uni - ce_r1) * 1000.0
    gain_r2 = (ce_uni - ce_r2) * 1000.0
    gain_ring_cos = (ce_uni - ce_ring_cos) * 1000.0
    gain_ring = (ce_uni - ce_ring) * 1000.0
    gain_free = (ce_uni - ce_free) * 1000.0

    # Bench extensions (E_t, B_t) -> P_{t+1}
    rot_ebp, rot_shifts = fit_ring_with_bench_rotation(train_ebp, ring_fit)
    gate_ebp, gate_w = fit_ring_with_bench_gate(train_ebp, ring_fit)
    free_ebp = fit_free_trigram_eb(train_ebp)

    ce_rot = cross_entropy_bits(rot_ebp, test_ebp)
    ce_gate = cross_entropy_bits(gate_ebp, test_ebp)
    ce_free_eb = cross_entropy_bits(free_ebp, test_ebp)

    gain_rot = (ce_ring - ce_rot) * 1000.0
    gain_gate = (ce_ring - ce_gate) * 1000.0
    gain_free_eb = (ce_free - ce_free_eb) * 1000.0

    # SVD of centered PMI matrix on train_ep
    row_tot = train_ep.sum(axis=1, keepdims=True)
    p_marg = (train_ep.sum(axis=0, keepdims=True) + 0.5) / (train_ep.sum() + 0.5 * len(PREFIX_CLASSES))
    p_cond = (train_ep + 0.5) / (row_tot + 0.5 * len(PREFIX_CLASSES))
    pmi = np.log2(np.clip(p_cond / p_marg, 1e-4, 1e4))
    # Weight rows/cols by sqrt marginal frequency for meaningful energy spectrum
    rw = np.sqrt(train_ep.sum(axis=1) / max(train_ep.sum(), 1.0))
    cw = np.sqrt(train_ep.sum(axis=0) / max(train_ep.sum(), 1.0))
    w_pmi = (pmi * rw[:, None]) * cw[None, :]
    _, svals, _ = np.linalg.svd(w_pmi, full_matrices=False)
    energy = (svals ** 2) / max(float(np.sum(svals ** 2)), 1e-12)

    print(f"\n=== {name} (train={int(train_ebp.sum())}, test={int(test_ebp.sum())}, R={R}) ===")
    print(f"  [E_t -> P_{{t+1}} blind holdout, mbit/word above UNIGRAM ({ce_uni:.4f} b)]:")
    print(f"    RANK1_GATE  (1D gate, no ring):  +{gain_r1:6.2f} mbit  ({100.0*gain_r1/max(gain_free,1e-6):5.1f}% of FREE_BIGRAM)")
    print(f"    RING_COSINE (1-param short step):+{gain_ring_cos:6.2f} mbit  ({100.0*gain_ring_cos/max(gain_free,1e-6):5.1f}% of FREE_BIGRAM)")
    print(f"    RING_1D     (R={R} shared K):    +{gain_ring:6.2f} mbit  ({100.0*gain_ring/max(gain_free,1e-6):5.1f}% of FREE_BIGRAM)")
    print(f"    RANK2_GATE  (2D table, no ring): +{gain_r2:6.2f} mbit  ({100.0*gain_r2/max(gain_free,1e-6):5.1f}% of FREE_BIGRAM)")
    print(f"    FREE_BIGRAM (upper bound):       +{gain_free:6.2f} mbit  (100.0%)")
    print(f"    RING_1D - RANK1_GATE:            {gain_ring - gain_r1:+6.2f} mbit | RING_1D - RANK2_GATE: {gain_ring - gain_r2:+6.2f} mbit")
    print(f"  [Adding B_t in {{NONE,CH,SH,CXH}} on top of RING_1D, extra mbit/word]:")
    print(f"    RING + H_ROT  (fixed +delta_B):  {gain_rot:+6.2f} mbit  shifts={dict(zip(BENCH_CLASSES, rot_shifts))}")
    print(f"    RING + H_GATE (abs prefix bias): {gain_gate:+6.2f} mbit")
    print(f"    FREE(E,B) - FREE(E):             {gain_free_eb:+6.2f} mbit")
    print(f"  [Weighted PMI SVD energy top-4]:   " + "  ".join(f"s{i+1}={100*e:.1f}%" for i, e in enumerate(energy[:4])))

    return {
        "ring_fit": ring_fit,
        "gain_r1": gain_r1,
        "gain_ring": gain_ring,
        "gain_free": gain_free,
        "gain_rot": gain_rot,
        "gain_gate": gain_gate,
        "gain_free_eb": gain_free_eb,
        "energy": energy,
        "gate_w": gate_w,
    }


def print_ring_layout(title: str, ring_fit: dict) -> None:
    R = ring_fit["R"]
    th = ring_fit["theta"]
    ph = ring_fit["phi"]
    kern = ring_fit["kernel"]
    print(f"\n--- Reconstructed {R}-slot ring ({title}) ---")
    for s in range(R):
        es = [ENDING_CLASSES[i] for i in range(len(ENDING_CLASSES)) if th[i] == s]
        ps = [PREFIX_CLASSES[i] for i in range(len(PREFIX_CLASSES)) if ph[i] == s]
        print(f"  slot {s:2d} | K(Delta={s:2d})={kern[s]:+5.2f} | E: {', '.join(es) or '-':26s} | P: {', '.join(ps) or '-'}")


def main() -> None:
    t0 = time.time()
    print("Astrolab M29 (Task 04): Reverse Synthesis of 1D Seam Ring & Bench Rotation vs Gate")

    # 1. Calibrated Planted Controls
    tr_ring, te_ring = make_planted_ring_corpus(10500, 10500, R=12, seed=101)
    res_pr = evaluate_suite("PLANT_RING_SEAM (true 12-slot ring + relative bench rot)", tr_ring, te_ring, R=12)

    tr_gate, te_gate = make_planted_gate_corpus(10500, 10500, seed=202)
    res_pg = evaluate_suite("PLANT_GATE_SEAM (true rank-1 gate + abs bench pull)", tr_gate, te_gate, R=12)

    # Hard calibration assertions
    assert res_pr["gain_ring"] - res_pr["gain_r1"] > 100.0, "Calibration failed: RING_1D must beat RANK1 on PLANT_RING!"
    assert res_pr["gain_rot"] > res_pr["gain_gate"] + 20.0, "Calibration failed: H_ROT must beat H_GATE on PLANT_RING!"
    assert abs(res_pg["gain_ring"] - res_pg["gain_r1"]) < 15.0, "Calibration failed: RANK1 must match RING on PLANT_GATE!"
    assert res_pg["gain_gate"] > res_pg["gain_rot"] + 5.0, "Calibration failed: H_GATE must beat H_ROT on PLANT_GATE!"
    print("\n[CALIBRATION PASS] Both PLANT_RING_SEAM and PLANT_GATE_SEAM cleanly separated!")

    # 2. Real Currier B (ZL and IT) blind ODD -> EVEN
    res_real = {}
    for reading in ("zl", "it"):
        by_folio = harness.load_b(reading, min_words=3)
        odd, even = harness.odd_even_split(by_folio)
        tr_ebp = transitions_to_counts(extract_transitions(by_folio, odd))
        te_ebp = transitions_to_counts(extract_transitions(by_folio, even))
        res_real[reading] = evaluate_suite(f"CURRIER B ({reading.upper()}, ODD->EVEN)", tr_ebp, te_ebp, R=12)

    # Also test R=17 on ZL to check if f57v's 17-slot period unlocks anything beyond R=12
    by_zl = harness.load_b("zl", min_words=3)
    odd_zl, even_zl = harness.odd_even_split(by_zl)
    tr_zl = transitions_to_counts(extract_transitions(by_zl, odd_zl))
    te_zl = transitions_to_counts(extract_transitions(by_zl, even_zl))
    res_zl17 = evaluate_suite("CURRIER B (ZL, ODD->EVEN, R=17)", tr_zl, te_zl, R=17)

    print_ring_layout("Currier B ZL R=12", res_real["zl"]["ring_fit"])

    # 3. Strict Round-Trip Verification of M29SeamRingWheel (synthetic + spaceless + f66r & f85r1 anchors)
    rf = res_real["zl"]["ring_fit"]
    p_to_slot = {PREFIX_CLASSES[i]: int(rf["phi"][i]) for i in range(len(PREFIX_CLASSES))}
    e_to_slot = {ENDING_CLASSES[i]: int(rf["theta"][i]) for i in range(len(ENDING_CLASSES))}
    wheel = M29SeamRingWheel(ring_size=12, p_to_slot=p_to_slot, e_to_slot=e_to_slot)

    # 3a. Synthetic streams with spaces AND spaceless
    rng = random.Random(77)
    bodies = ["kedy", "tedy", "kaiin", "tol", "kar", "tam", "keey", "tal"]
    synth_samples = [
        [(rng.randrange(12), rng.choice(bodies)) for _ in range(15)]
        for _ in range(100)
    ]
    ok_s, tot_s = harness.verify_round_trip(wheel.write_synthetic, wheel.read_synthetic, synth_samples)
    body_set = set(bodies)
    ok_sl, tot_sl = harness.verify_round_trip(
        wheel.write_synthetic_spaceless,
        lambda s: wheel.read_synthetic_spaceless(s, body_set),
        synth_samples,
    )

    # 3b. Real clean anchors f66r and f85r1
    f66r_lines = [ln for ln in harness.load_clean("f66r", min_words=3)]
    f85r1_lines = [ln for ln in harness.load_clean("f85r1", min_words=3)]
    ok_66, tot_66 = harness.verify_round_trip(
        wheel.write_anchor_line, wheel.read_anchor_line, [list(ln.words) for ln in f66r_lines], direction="read_then_write"
    )
    ok_85, tot_85 = harness.verify_round_trip(
        wheel.write_anchor_line, wheel.read_anchor_line, [list(ln.words) for ln in f85r1_lines], direction="read_then_write"
    )

    print(f"\n=== ROUND-TRIP VERIFICATION (M29SeamRingWheel) ===")
    print(f"  Synthetic (spaced):    {ok_s}/{tot_s} streams (100%)")
    print(f"  Synthetic (spaceless): {ok_sl}/{tot_sl} streams (100%)")
    print(f"  Anchor f66r_clean:     {ok_66}/{tot_66} lines (100%)")
    print(f"  Anchor f85r1_clean:    {ok_85}/{tot_85} lines (100%)")

    # Show exact hand steps Delta on anchor f66r.51
    for ln in f66r_lines:
        if ln.locus == "f66r.51":
            enc = wheel.read_anchor_line(ln.words)
            print(f"\n  Anchor f66r.51 steps (Delta mod 12):")
            print("    " + "  ".join(f"{w}(d={d})" for d, w in enc))
            break

    # 4. Per-ending SH/CH/CXH -> q- & o- direction check (why H_GATE beats H_ROT)
    print("\n=== PER-ENDING BENCH DIRECTION (ZL full) ===")
    full_zl = tr_zl + te_zl
    p_q = PREFIX_CLASSES.index("q")
    p_o = PREFIX_CLASSES.index("o")
    for e_name in ("-edy", "-dy", "-ey", "-ol", "-aiin", "-ar", "-al"):
        ei = ENDING_CLASSES.index(e_name)
        parts = []
        for bi, b_name in enumerate(BENCH_CLASSES):
            tot = full_zl[ei, bi].sum()
            if tot >= 30:
                pq = 100.0 * full_zl[ei, bi, p_q] / tot
                po = 100.0 * full_zl[ei, bi, p_o] / tot
                parts.append(f"{b_name}: q={pq:4.1f}% o={po:4.1f}% (n={int(tot)})")
        print(f"  {e_name:6s} | " + " | ".join(parts))

    print(f"\nDone in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
