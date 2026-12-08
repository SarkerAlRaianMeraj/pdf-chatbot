"""Pull the 15 tables out as Markdown.

Each table cell in this PDF is its own text line, so we rebuild the grid from
line positions: the header sits between the top rule and the middle rule,
columns come from the header cells, and a body line whose first column is
empty is a wrapped continuation of the row above.

pdfplumber was tried first (see notes/ai_log.md) but it cut words in half on
these borderless tables, so this position method is used instead. Every table
is still checked by eye; hand fixes live in data/manual_fixes.json.

Output: data/tables_auto.json and data/figures/table_<label>.png
"""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
import re
import sys
from pathlib import Path

import pymupdf as fitz
import layout
from textclean import line_text, join_lines, set_vocab
from extract_text import build_vocab

ROOT = Path(__file__).resolve().parent.parent


def rules(page):
    """All booktabs rules on the page: (y, width)."""
    out = set()
    for d in page.get_drawings():
        w = d.get("width") or 0
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1 and abs(a.x - b.x) > 80 and w > 0.45:
                    out.add((round(a.y, 1), round(w, 2), round(min(a.x, b.x)), round(max(a.x, b.x))))
    return sorted(out)


def to_markdown(header, body):
    def esc(c):
        return c.replace("|", "\\|")
    md = "| " + " | ".join(esc(c) for c in header) + " |\n"
    md += "|" + "---|" * len(header) + "\n"
    for r in body:
        md += "| " + " | ".join(esc(c) for c in r) + " |\n"
    return md.strip()


def build_grid(cells, header_bottom, col_x):
    """cells: list of (x0, x1, y, text). col_x: list of (x0, x1) per column."""
    ncol = len(col_x)

    def col_of(x0, x1):
        best, score = 0, -1e9
        for k, (a, b) in enumerate(col_x):
            ov = min(x1, b) - max(x0, a)
            if ov > score:
                best, score = k, ov
        return best

    rows = []
    for x0, x1, y, t in sorted(cells, key=lambda c: (c[2], c[0])):
        if rows and abs(rows[-1]["y"] - y) < 3:
            row = rows[-1]
        else:
            row = {"y": y, "cols": [[] for _ in range(ncol)]}
            rows.append(row)
        row["cols"][col_of(x0, x1)].append(t)
    return rows


def extract(page, lines, label, ci, row_idx):
    cap_line = lines[ci]
    rs = [r for r in rules(page) if r[0] > cap_line["bbox"][3]]
    cells = [lines[j] for j in row_idx]
    if not cells:
        return None
    if len(rs) >= 3:
        top, mid = rs[0][0], rs[1][0]
        bottom = next((r[0] for r in rs[2:] if r[1] > 0.7), rs[-1][0])
    else:
        top, mid, bottom = None, None, None
    head = [l for l in cells if mid is not None and l["bbox"][1] < mid]
    body = [l for l in cells if mid is None or l["bbox"][1] >= mid]
    if not head:            # confusion matrix: no rules, handled by hand
        return {"header": [], "rows": [[line_text(l) for l in cells]]}

    # columns: start from header cell x positions, extended by body cells
    head_rows = {}
    for l in head:
        head_rows.setdefault(round(l["bbox"][1] / 4), []).append(l)
    starts = sorted({round(l["bbox"][0]) for l in head})
    # merge header fragments that belong to one column (stacked header lines)
    cols = []
    for l in sorted(head, key=lambda l: l["bbox"][0]):
        x0, x1 = l["bbox"][0], l["bbox"][2]
        for c in cols:
            if min(x1, c["x1"]) - max(x0, c["x0"]) > 0:
                c["x0"], c["x1"] = min(c["x0"], x0), max(c["x1"], x1)
                c["parts"].append(l)
                break
        else:
            cols.append({"x0": x0, "x1": x1, "parts": [l]})
    # a first column with no header (row labels) shows up only in the body
    body_left = min(l["bbox"][0] for l in body)
    if cols and body_left < cols[0]["x0"] - 15 and \
            not any(min(l["bbox"][2], cols[0]["x1"]) - max(l["bbox"][0], cols[0]["x0"]) > 0
                    for l in body if abs(l["bbox"][0] - body_left) < 2):
        cols.insert(0, {"x0": body_left, "x1": cols[0]["x0"] - 5, "parts": []})
    cols.sort(key=lambda c: c["x0"])
    # widen columns to touch each other so every cell lands somewhere
    col_x = []
    for k, c in enumerate(cols):
        a = c["x0"] if k == 0 else (cols[k - 1]["x1"] + c["x0"]) / 2
        b = cols[k + 1]["x0"] - 2 if k + 1 < len(cols) else 1e4
        col_x.append((min(a, c["x0"]), max(b, c["x1"])))
    header = [join_lines([line_text(p) for p in sorted(c["parts"], key=lambda p: p["bbox"][1])])
              for c in cols]
    grid = build_grid([(l["bbox"][0], l["bbox"][2], l["bbox"][1], line_text(l)) for l in body],
                      mid, col_x)
    # wrapped lines: a row with an empty first column continues the row above
    merged = []
    for r in grid:
        if merged and not r["cols"][0]:
            for k, part in enumerate(r["cols"]):
                merged[-1][k].extend(part)
        else:
            merged.append([list(p) for p in r["cols"]])
    rows = [[join_lines(p) for p in r] for r in merged]
    return {"header": header, "rows": rows}


def main(pdf_path):
    doc = layout.open_pdf(pdf_path)
    set_vocab(build_vocab(doc))
    out = []
    for pno, page in enumerate(doc, start=1):
        lines = layout.page_lines(page)
        for label, ci, row_idx in layout.table_areas(page, lines):
            cap = lines[ci]["text"]
            j = ci + 1
            g = extract(page, lines, label, ci, row_idx)
            # crop for checking by eye
            ys = [lines[k]["bbox"] for k in [ci] + row_idx]
            rect = fitz.Rect(min(b[0] for b in ys) - 6, min(b[1] for b in ys) - 4,
                             max(b[2] for b in ys) + 6, max(b[3] for b in ys) + 6)
            img = f"data/figures/table_{label}.png"
            page.get_pixmap(clip=rect, dpi=150).save(ROOT / img)
            md = to_markdown(g["header"], g["rows"]) if g and g["header"] else ""
            out.append({"label": f"Table {label}", "page": pno, "y": round(lines[ci]["bbox"][1], 1),
                        "printed_page": pno - layout.PAGE_OFFSET,
                        "caption": join_lines([cap]), "markdown": md,
                        "header": g["header"] if g else [], "rows": g["rows"] if g else [],
                        "image": img})
    (ROOT / "data" / "tables_auto.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"tables found: {len(out)}")
    if len(out) != 15:
        print("WARNING: expected 15 tables")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "raw" / "Machine_Learning_Essentials.pdf")
