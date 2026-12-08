"""Pull the running text out of the book as labelled 'units'.

A unit is one piece of the book that belongs together: a numbered definition,
a bold-term definition, a worked example, a Key Idea box, a chapter summary,
one exercise, or a plain paragraph. Figures and tables are skipped here (they
have their own scripts), and so are running headers and page numbers.

Output: data/text_units.json (read by build_kb.py)
"""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
import re
import sys
from pathlib import Path

import layout
from textclean import line_text, join_lines, set_vocab, normalise

ROOT = Path(__file__).resolve().parent.parent

HEADING_RE = re.compile(r"^((?:\d+|A)\.\d+)\s*(.*)$")
EQ_NO_RE = re.compile(r"^\((\d+\.\d+\.\d+)\)$")
DEF_RE = re.compile(r"^Definition\s+([A-Z0-9]+\.\d+\.\d+)\s*\(((?:[^()]|\([^()]*\))*)\)\.")
EXERCISE_RE = re.compile(r"^(\d+)\.(\d+)\s+\S")

# Clean one-line forms of the four numbered formulas (the PDF loses the layout)
FORMULAS = {
    "2.2.1": "P(hypothesis | evidence) = P(evidence | hypothesis) × P(hypothesis) / P(evidence)",
    "2.3.1": "new weights = old weights − learning rate × gradient",
    "3.1.1": "predicted value = intercept + weight × feature",
    "4.1.1": "sigmoid(z) = 1 / (1 + e^(−z))",
}

BOX_KINDS = [("Definition", "definition"), ("Worked Example", "worked_example"),
             ("Key Idea", "key_idea"), ("Avoid data leakage", "warning"),
             ("Chapter Summary", "summary")]


def skip_indexes(page, lines):
    """Lines that belong to figures or tables (or are noise)."""
    skip = set()
    for i, l in enumerate(lines):
        if layout.is_noise(l):
            skip.add(i)
    for _, ci, area in layout.figure_areas(page, lines):
        skip.add(ci)
        j = ci + 1
        while j < len(lines) and lines[j]["size"] <= 9.3 and \
                lines[j]["bbox"][1] - lines[j - 1]["bbox"][3] < 6:
            skip.add(j)
            j += 1
        for i, l in enumerate(lines):
            if layout.inside(l["bbox"], area):
                skip.add(i)
    for _, ci, rows in layout.table_areas(page, lines):
        skip.add(ci)
        skip.update(rows)
    return skip


def bold_lead(line):
    """The bold words at the start of a line ("Ridge regression.")."""
    lead = ""
    for s in line["spans"]:
        if "Bold" in s["font"]:
            lead += s["text"]
        elif s["text"].strip() == "" and lead:
            lead += s["text"]
        else:
            break
    return lead.strip()


def build_vocab(doc):
    """Every whole word in the book. Pieces of words split at a line end
    ("con-" / "trastive") are left out, so they cannot fool the hyphen fixer."""
    words = set()
    for page in doc:
        prev_hyph = False
        for line in page.get_text().splitlines():
            toks = re.findall(r"[A-Za-z][A-Za-z-]*[A-Za-z]|[A-Za-z]", line)
            ends_hyph = line.rstrip().endswith("-")
            if prev_hyph and toks:
                toks = toks[1:]
            if ends_hyph and toks:
                toks = toks[:-1]
            for w in toks:
                words.add(w)
                words.update(w.split("-"))
            prev_hyph = ends_hyph
    return words


class Builder:
    def __init__(self):
        self.timeline = []    # (page, y, chapter, section) each time the section changes
        self.units = []
        self.cur = None
        self.chapter = ""
        self.section = ""

    def new(self, kind, page, **kw):
        self.cur = {"kind": kind, "chapter": self.chapter, "section": self.section,
                    "pages": [page], "lines": [], **kw}
        self.units.append(self.cur)
        return self.cur

    def add(self, text, page):
        if self.cur is None:
            self.new("paragraph", page)
        if page not in self.cur["pages"]:
            self.cur["pages"].append(page)
        self.cur["lines"].append(text)


def read_toc(doc):
    """Section numbers -> titles, read from the contents pages (PDF pages 3-4)."""
    toc = {}
    for pno in (2, 3):
        rows = {}
        for l in layout.page_lines(doc[pno]):
            rows.setdefault(round(l["bbox"][1]), []).append(l)
        for y, ls in sorted(rows.items()):
            ls.sort(key=lambda l: l["bbox"][0])
            num = ls[0]["text"].strip()
            if len(ls) >= 2 and re.match(r"^(\d+|A)(\.\d+)?$", num):
                title = re.sub(r"[ .]+$", "", ls[1]["text"]).strip()
                toc[num] = normalise(title)
    return toc


def main(pdf_path):
    doc = layout.open_pdf(pdf_path)
    toc = read_toc(doc)
    (ROOT / "data" / "toc.json").write_text(json.dumps(toc, indent=1, ensure_ascii=False), encoding="utf-8")
    set_vocab(build_vocab(doc))
    B = Builder()
    in_exercises = False

    for pno, page in enumerate(doc, start=1):
        if pno in (3, 4):                 # table of contents: rebuilt in build_kb.py
            continue
        lines = layout.page_lines(page)
        skip = skip_indexes(page, lines)
        body = [l for i, l in enumerate(lines) if i not in skip]
        if not body:
            continue
        rects = layout.boxes(page)
        margin = min((l["bbox"][0] for l in body if l["size"] >= 9.5), default=47)

        if pno == 1:                      # cover page
            B.section = "Cover"
            B.new("cover", pno, title="Cover")
            for l in body:
                B.add(line_text(l), pno)
            B.cur = None
            continue
        if pno == 2:
            B.section = "Preface"
            B.chapter = "Preface"

        first_on_page = True
        prev_line = None
        right = max((l["bbox"][2] for l in body if l["size"] >= 9.5), default=450)
        cur_box = None
        display = False
        prev_bottom = None
        for l in body:
            text = line_text(l)
            x0, y0, x1, y1 = l["bbox"]
            box = next((r for r in rects if layout.inside(l["bbox"], r)), None)

            # chapter number (huge) and chapter title (24.8 pt)
            if l["size"] > 40:
                B.chapter_no = text.strip()
                continue
            if l["size"] >= 20:
                if pno == 2:
                    continue          # "Preface" title
                if B.cur is not None and B.cur["kind"] == "chapter_title" and B.cur["pages"] == [pno]:
                    B.cur["lines"].append(text)
                    if B.chapter_no not in toc:     # appendix: its title is not in the contents
                        B.chapter = "Appendix A " + join_lines(B.cur["lines"])
                else:
                    no = B.chapter_no
                    B.chapter = (f"Chapter {no} " if no != "A" else "Appendix A ") + toc.get(no, text.strip())
                    B.new("chapter_title", pno)
                    B.cur["lines"].append(text)
                B.section = B.chapter
                B.timeline.append((pno, y0, B.chapter, B.section))
                in_exercises = False
                cur_box, prev_bottom, first_on_page = None, y1, False
                continue
            if B.cur is not None and B.cur["kind"] == "chapter_title":
                B.cur = None          # chapter intro starts as a fresh paragraph

            # section headings (14.3 pt bold); may wrap onto a second line
            if l["size"] >= 12:
                t = text.strip()
                if t == "Exercises":
                    in_exercises = True
                    B.timeline.append((pno, y0, B.chapter, B.chapter.split(" ", 2)[0] + " " + B.chapter.split(" ", 2)[1] + " Exercises"))
                    B.section = B.chapter.split(" ", 2)[0] + " " + B.chapter.split(" ", 2)[1] + " Exercises"
                elif HEADING_RE.match(t) or (B.cur is not None and B.cur["kind"] == "heading"
                                             and B.cur["pages"] == [pno] and y0 - prev_bottom < 6):
                    if B.cur is not None and B.cur["kind"] == "heading" and not HEADING_RE.match(t):
                        pass      # second line of a wrapped heading: title comes from the contents
                    else:
                        num, title = HEADING_RE.match(t).groups()
                        B.section = normalise(f"{num} {toc.get(num, title)}")
                        in_exercises = False
                    B.new("heading", pno)
                    B.timeline.append((pno, y0, B.chapter, B.section))
                    prev_bottom = y1
                    continue
                B.cur = None
                cur_box, prev_bottom, first_on_page = None, y1, False
                continue
            if B.cur is not None and B.cur["kind"] == "heading":
                B.units.remove(B.cur)
                B.cur = None
                # fix sections of units started right after a 2-line heading
            # ---- display formulas ----
            mq = EQ_NO_RE.match(text.strip())
            if mq and x0 > 380:
                # drop the broken display lines after the line ending in ':'
                ls = B.cur["lines"]
                while ls and not ls[-1].rstrip().endswith(":"):
                    ls.pop()
                ls.append(f"{FORMULAS[mq.group(1)]}   (Equation {mq.group(1)})")
                B.cur.setdefault("equations", []).append(mq.group(1))
                B.cur["in_display"] = False
                display = True
                prev_bottom = y1
                continue
            if display:
                if x0 <= margin + 12 or (box is not None and (box != cur_box or x0 <= box.x0 + 15)) or \
                        (l["bold_start"] and layout.TERM_START.match(text)):
                    display = False
                else:
                    continue
            if B.cur is not None and B.cur["lines"] and x0 > margin + 25 and not l["bold_start"] \
                    and (B.cur["lines"][-1].rstrip().endswith(":") or B.cur.get("in_display")):
                # display line that has not met its equation number yet
                B.cur["lines"].append(text)
                B.cur["in_display"] = True
                prev_bottom = y1
                continue

            # ---- inside a coloured box ----
            if box is not None:
                if cur_box is None or box != cur_box:
                    cur_box = box
                    lead = bold_lead(l)
                    kind = next((k for p, k in BOX_KINDS if lead.startswith(p)), None)
                    if kind is None and first_on_page and B.cur is not None and \
                            B.cur["kind"] in ("definition", "worked_example", "summary", "key_idea", "warning"):
                        B.add(text, pno)      # box continued from the previous page
                    else:
                        kind = kind or "box"
                        m = DEF_RE.match(text)
                        title = ""
                        if kind == "definition" and m:
                            title = f"Definition {m.group(1)} ({m.group(2)})"
                        elif kind == "worked_example":
                            title = normalise(lead.replace("Worked Example:", "Worked Example:"))
                        elif kind == "summary":
                            title = f"{B.chapter} - Chapter Summary"
                        elif kind in ("key_idea", "warning"):
                            title = "Key Idea" if kind == "key_idea" else "Avoid data leakage"
                        B.new(kind, pno, title=title)
                        if kind == "summary":
                            B.cur["section"] = B.chapter
                        B.add(text, pno)
                else:
                    if l["text"].lstrip().startswith("•") and B.cur["kind"] == "summary":
                        B.cur["lines"].append("\n")
                    B.add(text, pno)
                first_on_page = False
                prev_bottom = y1
                continue
            cur_box = None

            # ---- normal text ----
            lead = bold_lead(l)
            gap = (y0 - prev_bottom) if prev_bottom is not None else 0
            if in_exercises and EXERCISE_RE.match(text) and l["bold_start"]:
                m = EXERCISE_RE.match(text)
                B.new("exercise", pno, title=f"Exercise {m.group(1)}.{m.group(2)}")
                B.add(text, pno)
            elif lead and layout.TERM_START.match(text) and lead.endswith(".") and len(lead) < 80 \
                    and x0 < margin + 10:
                term = lead.rstrip(".").strip()
                B.new("term", pno, title=term)
                B.add(text, pno)
            elif first_on_page and B.cur is not None and B.cur["kind"] not in ("heading",) \
                    and x0 < margin + 8:
                B.add(text, pno)             # paragraph runs on from the last page
            elif B.cur is None or gap > 7 or \
                    (x0 > margin + 8 and prev_line is not None and prev_line["bbox"][2] < right - 20
                     and B.cur["kind"] != "exercise") or \
                    B.cur["kind"] in ("definition", "worked_example", "summary", "key_idea", "warning", "cover"):
                B.new("paragraph", pno)
                B.add(text, pno)
            else:
                if re.match(r"^(\d+\.|•)\s", text.strip()):
                    B.cur["lines"].append("\n")
                B.add(text, pno)
            first_on_page = False
            prev_bottom = y1
            prev_line = l

    units = []
    for u in B.units:
        if u["kind"] in ("heading", "chapter_title"):
            continue
        lines = u.pop("lines")
        if "\n" in lines:
            parts, cur = [], []
            for t in lines:
                if t == "\n":
                    parts.append(cur); cur = []
                else:
                    cur.append(t)
            parts.append(cur)
            u["text"] = "\n".join(join_lines(p) for p in parts if p)
        elif u.get("equations"):
            # keep each clean formula on its own line
            out, cur = [], []
            for t in lines:
                if "(Equation " in t:
                    out.append(join_lines(cur)); out.append(t); cur = []
                else:
                    cur.append(t)
            out.append(join_lines(cur))
            u["text"] = "\n".join(x for x in out if x)
        else:
            u["text"] = join_lines(lines)
        u.setdefault("title", "")
        u.pop("in_display", None)
        units.append(u)

    (ROOT / "data" / "sections_timeline.json").write_text(json.dumps(B.timeline, ensure_ascii=False), encoding="utf-8")
    (ROOT / "data" / "text_units.json").write_text(json.dumps(units, indent=1, ensure_ascii=False), encoding="utf-8")
    from collections import Counter
    print("units:", len(units), dict(Counter(u["kind"] for u in units)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "raw" / "Machine_Learning_Essentials.pdf")
