"""Shared helpers: read the PDF line by line and find figure and table areas.

Every later script uses these, so text that belongs to a figure or table
is never stored twice in the knowledge base.
"""
import re
import pymupdf as fitz

PAGE_OFFSET = 4            # PDF page = printed page + 4
HEADER_Y = 40              # running header and top page number sit above this
FOOTER_Y = 680             # lone page numbers at the bottom (front matter)

FIG_RE = re.compile(r"^Figure\s+([A-Z0-9]+(?:\.\d+)+)\.")
TAB_RE = re.compile(r"^Table\s+([A-Z0-9]+(?:\.\d+)+)\.")
BOX_DARK = (0.12, 0.31, 0.47)   # dark blue frame: definitions, examples, summaries
BOX_ORANGE = (0.87, 0.42, 0.13) # orange frame: Key Idea and warning boxes


def open_pdf(path):
    return fitz.open(path)


def page_lines(page):
    """All text lines on a page as dicts: text, bbox, font, size, bold_start."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            spans = [s for s in l["spans"] if s["text"]]
            if not spans:
                continue
            text = "".join(s["text"] for s in spans)
            if not text.strip():
                continue
            first = next(s for s in spans if s["text"].strip())
            out.append({
                "text": text,
                "spans": spans,
                "bbox": tuple(l["bbox"]),
                "font": first["font"],
                "size": round(first["size"], 1),
                "bold_start": "Bold" in first["font"],
            })
    out.sort(key=lambda l: (round(l["bbox"][1]), l["bbox"][0]))
    return out


def is_noise(line):
    """Running header, page number, or text drawn by matplotlib (DejaVu font)."""
    y0 = line["bbox"][1]
    if y0 < HEADER_Y or y0 > FOOTER_Y:
        return True
    if line["font"].startswith("DejaVu"):
        return True
    return False


def boxes(page):
    """Coloured boxes (definitions, worked examples, key ideas, summaries).

    Returns the outer rect of each box (the dark-blue frame)."""
    rects = []
    for d in page.get_drawings():
        fill = d.get("fill")
        r = d["rect"]
        if not fill or r.width < 100 or r.height < 10:
            continue
        if any(all(abs(a - b) < 0.02 for a, b in zip(fill, c)) for c in (BOX_DARK, BOX_ORANGE)):
            # a worked example has a dark header bar plus a frame: keep the biggest
            if any(abs(r.y0 - o.y0) < 3 and abs(r.x0 - o.x0) < 3 for o in rects):
                continue
            rects.append(fitz.Rect(r))
    return rects


def _union(rects):
    u = fitz.Rect(rects[0])
    for r in rects[1:]:
        u |= r
    return u


def figure_areas(page, lines):
    """Find each figure caption and the drawing area above it.

    Returns list of (label, caption_lines_index_list, figure_rect)."""
    drawings = [fitz.Rect(d["rect"]) for d in page.get_drawings()]
    box_rects = boxes(page)
    found = []
    for i, l in enumerate(lines):
        m = FIG_RE.match(l["text"]) if l["bold_start"] else None
        if not m:
            continue
        cap_top = l["bbox"][1]
        # drawings that end just above the caption, walking upwards with small gaps
        cands = [r for r in drawings
                 if r.y1 <= cap_top + 1 and r.y0 >= cap_top - 420 and r.height < 400
                 and not any(abs(r.y0 - b.y0) < 2 and abs(r.x0 - b.x0) < 4 for b in box_rects)]
        cands.sort(key=lambda r: -r.y1)
        area = None
        edge = cap_top
        for r in cands:
            if r.y1 >= edge - 30:          # touches the growing area
                area = fitz.Rect(r) if area is None else area | r
                edge = min(edge, r.y0)
        if area is None:
            area = fitz.Rect(40, cap_top - 150, 460, cap_top)
        # text labels hang a little outside the drawn lines
        top = max(area.y0 - 28, HEADER_Y)
        # never reach up into the body text above the figure
        for o in lines:
            w = o["bbox"][2] - o["bbox"][0]
            if o["bbox"][3] <= area.y0 + 2 and o["bbox"][3] > top and \
                    (w > 250 or o["size"] >= 12 or (o["bbox"][0] < 60 and o["size"] >= 9.5)) and not o["font"].startswith("DejaVu"):
                top = o["bbox"][3] + 1
        area = fitz.Rect(area.x0 - 25, top, area.x1 + 25, cap_top - 1)
        found.append((m.group(1), i, area))
    return found


def _booktabs_rules(page):
    """Thick horizontal rules (top and bottom rule of a LaTeX booktabs table)."""
    ys = set()
    for d in page.get_drawings():
        w = d.get("width") or 0
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1 and abs(a.x - b.x) > 80 and abs(w - 0.797) < 0.05:
                    ys.add(round(a.y, 1))
    return sorted(ys)


TERM_START = re.compile(r"^[A-Z][^.]{0,70}\.\s")


def table_areas(page, lines):
    """A table = its bold caption line plus every line down to the bottom rule.

    Returns list of (label, caption_index, [row line indexes])."""
    rules = _booktabs_rules(page)
    found = []
    for i, l in enumerate(lines):
        m = TAB_RE.match(l["text"]) if l["bold_start"] else None
        if not m:
            continue
        cap_y = l["bbox"][3]
        below = [y for y in rules if y > cap_y]
        if len(below) >= 2:
            bottom = below[1]
            rows = [j for j in range(i + 1, len(lines))
                    if cap_y - 1 <= lines[j]["bbox"][1] < bottom]
        else:   # no booktabs rules (confusion matrix): stop at the next paragraph
            rows = []
            for j in range(i + 1, len(lines)):
                lj = lines[j]
                if lj["bold_start"] and lj["bbox"][0] < 62 and TERM_START.match(lj["text"]):
                    break
                if lj["bbox"][1] - cap_y > 120:
                    break
                rows.append(j)
        found.append((m.group(1), i, rows))
    return found


def inside(bbox, rect):
    x0, y0, x1, y1 = bbox
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return rect.x0 <= cx <= rect.x1 and rect.y0 <= cy <= rect.y1
