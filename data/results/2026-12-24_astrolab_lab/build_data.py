"""
Reproducible data compiler for astrolab-lab.

Reads verified sources from `~/public/tmp/voynich` (using `box.sources`) and exports compact,
self-contained clean-room files into `~/astrolab_lab/data/`:
- `f66r_clean.txt`, `f85r1_clean.txt`
- `currier_b_zl.json`, `currier_b_it.json`
- `f57v_wheel.json` (post-`tedar`, including explicit `unwritten_in_b` flags)
"""

from __future__ import annotations

import json
import shutil
import sys
from collections import Counter
from pathlib import Path


VOYNICH_ROOT = Path(__file__).resolve().parents[3]
LAB_DATA = Path(__file__).resolve().parent / "data"

sys.path.insert(0, str(VOYNICH_ROOT / "scripts"))
from box import sources  # noqa: E402
from box.sources import wheel  # noqa: E402


def export_clean_pages() -> None:
    LAB_DATA.mkdir(parents=True, exist_ok=True)
    for page in ("f66r", "f85r1"):
        src = VOYNICH_ROOT / "remotefox" / "cteni" / f"{page}.txt"
        dst = LAB_DATA / f"{page}_clean.txt"
        shutil.copyfile(src, dst)
        print(f"Copied {dst.name} ({dst.stat().st_size} bytes)")


def export_currier_b() -> dict[str, Counter]:
    vocab_by_reading: dict[str, Counter] = {}
    for reading in ("zl", "it"):
        folios: dict[str, list[list[dict[str, object]]]] = {}
        vocab: Counter = Counter()
        n_paras = 0
        n_lines = 0
        n_words = 0
        for p in sources.pages(reading=reading):
            fname = getattr(p, "name", "")
            if fname == "f57v" or getattr(p, "language", None) != "B":
                continue
            raw_paras = list(p.paragraphs()) if callable(p.paragraphs) else list(p.paragraphs)
            f_paras = []
            for para in raw_paras:
                p_lines = []
                for raw_ln in para:
                    if not raw_ln:
                        continue
                    loc = getattr(raw_ln[0], "locus", "")
                    ws = [
                        getattr(w, "written", getattr(w, "text", ""))
                        for w in raw_ln
                        if not w.uncertain and getattr(w, "written", getattr(w, "text", ""))
                    ]
                    if ws:
                        p_lines.append({"locus": loc, "words": ws})
                        n_lines += 1
                        n_words += len(ws)
                        vocab.update(ws)
                if p_lines:
                    f_paras.append(p_lines)
                    n_paras += 1
            if f_paras:
                folios[fname] = f_paras
        out_path = LAB_DATA / f"currier_b_{reading}.json"
        out_path.write_text(
            json.dumps(
                {
                    "reading": reading,
                    "language": "B",
                    "excluded_folios": ["f57v"],
                    "stats": {
                        "folios": len(folios),
                        "paragraphs": n_paras,
                        "lines": n_lines,
                        "words": n_words,
                        "unique_words": len(vocab),
                    },
                    "folios": folios,
                },
                ensure_ascii=False,
                separators=(",", ":"),
            ),
            encoding="utf-8",
        )
        vocab_by_reading[reading] = vocab
        print(
            f"Exported {out_path.name}: {len(folios)} folios, {n_paras} paras, {n_lines} lines, {n_words} words ({out_path.stat().st_size // 1024} KB)"
        )
    return vocab_by_reading


def export_wheel(vocab_by_reading: dict[str, Counter]) -> None:
    zl_vocab = vocab_by_reading["zl"]
    it_vocab = vocab_by_reading["it"]
    zl_chars = Counter(ch for w, c in zl_vocab.items() for ch in w for _ in range(c))
    it_chars = Counter(ch for w, c in it_vocab.items() for ch in w for _ in range(c))

    rs = wheel.rings()
    rings_out: dict[str, list[dict[str, object]]] = {}
    unwritten_marks: list[dict[str, object]] = []
    unwritten_words: list[dict[str, object]] = []
    ring2_row: list[str] = []

    for rnum in (1, 2, 3, 4):
        items_out = []
        for it in rs[rnum]:
            units = [list(u[0]) if u else [] for u in it.units]
            flat_units = [u[0] for u in units if u]
            mid = round(((it.start + it.end) / 2.0) % 360.0, 3)
            # Check whether this exact token/unit appears in Currier B
            in_zl_word = zl_vocab[it.text]
            in_it_word = it_vocab[it.text]
            # For single-unit/mark items, also check substring presence in any Currier B word
            substr_zl = sum(c for w, c in zl_vocab.items() if it.text in w) if len(it.text) <= 4 else in_zl_word
            substr_it = sum(c for w, c in it_vocab.items() if it.text in w) if len(it.text) <= 4 else in_it_word
            is_symbol = it.kind in ("mark", "sign")
            unwritten = (substr_zl == 0 and substr_it == 0) if is_symbol else (in_zl_word == 0 and in_it_word == 0)

            rec = {
                "ring": it.ring,
                "place": it.place,
                "text": it.text,
                "units": flat_units,
                "kind": it.kind,
                "red": bool(it.red),
                "doubted": bool(it.doubted),
                "start": it.start,
                "end": it.end,
                "mid": mid,
                "in_b_zl_word": in_zl_word,
                "in_b_it_word": in_it_word,
                "in_b_zl_substr": substr_zl,
                "in_b_it_substr": substr_it,
                "unwritten_in_b": unwritten,
            }
            items_out.append(rec)
            if rnum == 2:
                ring2_row.append(it.text)
            if unwritten:
                entry = {
                    "ring": rnum,
                    "place": it.place,
                    "text": it.text,
                    "kind": it.kind,
                    "red": bool(it.red),
                    "mid": mid,
                }
                if is_symbol:
                    unwritten_marks.append(entry)
                else:
                    unwritten_words.append(entry)
        rings_out[str(rnum)] = items_out

    centre_out = []
    for it in wheel.centre():
        centre_out.append({
            "place": it.place,
            "text": it.text,
            "kind": it.kind,
            "angle": it.start,
            "in_b_zl_word": zl_vocab[it.text],
            "in_b_it_word": it_vocab[it.text],
        })

    # Verify R3:23 is `tedar` (post-2026-12-21 correction!)
    r3_texts = [x["text"] for x in rings_out["3"]]
    assert "tedar" in r3_texts and "kedar" not in r3_texts, f"Expected tedar in R3, got: {r3_texts}"

    geom = wheel.geometry()
    unwritten_mark_symbols = sorted({x["text"] for x in unwritten_marks})
    r2_unique = sorted(set(ring2_row))
    r2_unwritten = sorted({x["text"] for x in rings_out["2"] if x["unwritten_in_b"]})
    r2_v_places = [x["place"] for x in rings_out["2"] if x["text"] == "v"]
    red_items = [
        {"ring": int(rk), "place": x["place"], "text": x["text"], "kind": x["kind"], "mid": x["mid"]}
        for rk, lst in rings_out.items()
        for x in lst
        if x["red"]
    ]

    payload = {
        "note": "Corrected f57v wheel (R3:23 = tedar), exported from box.sources.wheel for astrolab-lab.",
        "quarters_deg": list(geom.quarters),
        "ring2_row_68": ring2_row,
        "ring2_unique_17": r2_unique,
        "ring2_v_places": r2_v_places,
        "red_items": red_items,
        "unwritten_symbols": unwritten_mark_symbols,
        "unwritten_ring2_symbols": r2_unwritten,
        "unwritten_marks_and_signs": unwritten_marks,
        "unwritten_words": unwritten_words,
        "rings": rings_out,
        "centre": centre_out,
    }
    out_path = LAB_DATA / "f57v_wheel.json"
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"Exported {out_path.name}: R1={len(rings_out['1'])}, R2={len(rings_out['2'])}, "
        f"R3={len(rings_out['3'])}, R4={len(rings_out['4'])}, centre={len(centre_out)}"
    )
    print(f"  Quarters (deg):                {list(geom.quarters)}")
    print(f"  Unwritten symbols (all rings): {unwritten_mark_symbols} (count={len(unwritten_marks)})")
    print(f"  R2 `v` places:                 {r2_v_places}")
    print(f"  Red items (all rings):         {[(x['ring'], x['place'], x['text']) for x in red_items]}")


def main() -> None:
    export_clean_pages()
    vocabs = export_currier_b()
    export_wheel(vocabs)


if __name__ == "__main__":
    main()
