"""Join text, tables and figures into one knowledge base: data/chunks.jsonl.

Run after extract_text.py, extract_tables.py and extract_figures.py
(or just run this file: it runs them first).

Every record has the fields from DESIGN.md section 3.1 plus a few extras
(kind, book_label, pages, printed_page) that help search and checking.
`page` is always the PDF page (1-48). The printed page is kept as extra data.
"""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PAGE_OFFSET = 4
MAX_WORDS = 250          # plain paragraphs in one section are joined up to this size

sys.path.insert(0, str(Path(__file__).resolve().parent))
from textclean import search_form, normalise, join_lines, set_vocab  # noqa: E402

# Marks sentences we wrote ourselves, so they are not mistaken for the book's words.
ADDED_NOTE = "Added note (not printed in the book): "
# The contents list uses this title. The timeline also holds a cut-off copy ending in "Further".
APPENDIX_TITLE = "Appendix A Practical Guide and Further Reading"

# Clean maths lines for the worked examples, written from the book's own numbers.
EXAMPLE_MATHS = {
    "Worked Example: Reading a fitted model":
        "Model (price in thousands of dollars): price = 40 + 2.1 × area (m²) − 1.5 × age (years). "
        "Check: 40 + 2.1 × 100 − 1.5 × 20 = 40 + 210 − 30 = 220. Residual = actual − predicted = 235 − 220 = +15.",
    "Worked Example: A medical test":
        "Calculation: 10,000 people; 100 ill, 95 test positive; 9,900 healthy, 495 test positive. "
        "P(ill | positive) = 95 / (95 + 495) = 95 / 590 ≈ 16%.",
    "Worked Example: Why accuracy can mislead":
        "Calculation: TP = 80, FP = 40, FN = 20, TN = 9,860. Accuracy = (80 + 9,860) / 10,000 = 99.4%. "
        "Precision = 80 / 120 ≈ 67%. Recall = 80 / 100 = 80%. F1 = harmonic mean of precision and recall ≈ 73%. "
        "Never-flag model: accuracy = 9,900 / 10,000 = 99.0%, recall = 0%.",
}


def section_at(timeline, page, y):
    chap, sec = "", ""
    for p, yy, c, s in timeline:
        if (p, yy) <= (page, y):
            chap, sec = c, s
    return chap, sec


def section_of_label(num, toc, fallback):
    """Figure 3.4.1 and Table 3.4.1 belong to section 3.4 (the number says so).
    LaTeX may float them onto a page where the next section has started."""
    sec = ".".join(num.split(".")[:2])
    return f"{sec} {toc[sec]}" if sec in toc else fallback


def contents_lines(timeline):
    """One line per chapter, section and exercise list, with the first page it appears on."""
    first_page = {}
    for page, _y, _chapter, title in timeline:
        if title == APPENDIX_TITLE.removesuffix(" Reading"):
            continue
        first_page.setdefault(title, page)
    lines = []
    for title, page in first_page.items():
        indent = "" if title.startswith(("Chapter ", "Appendix ")) and not title.endswith(" Exercises") else "  "
        lines.append(f"{indent}{title} (PDF page {page}, printed page {page - PAGE_OFFSET})")
    return lines


def make_search_text(*parts):
    t = " ".join(p for p in parts if p)
    plain = search_form(t)
    return t if plain == t else t + "\n" + plain


def rec(id_, type_, kind, content, page, pages, section, chapter, label="", book_label="",
        caption="", title="", fixed=False, image="", extra_search=""):
    head = " | ".join(x for x in [label or book_label, caption or title, section] if x)
    return {
        "id": id_, "type": type_, "kind": kind, "label": label, "book_label": book_label,
        "section": section, "chapter": chapter, "page": page, "pages": pages,
        "printed_page": page - PAGE_OFFSET if page > PAGE_OFFSET else None,
        "caption": caption, "title": title, "content": content,
        "search_text": make_search_text(head, content, extra_search),
        "fixed_by_hand": fixed, "image": image,
    }


def table_row_lines(md):
    """'Ridge: Penalty on weights = sum of squares; ...' one line per row, for search."""
    rows = [r.strip().strip("|").split(" | ") for r in md.splitlines() if r.startswith("|")]
    if len(rows) < 3:
        return ""
    head, body = rows[0], rows[2:]
    out = []
    for r in body:
        pairs = [f"{h.strip() or 'item'} = {c.strip()}" for h, c in zip(head[1:], r[1:])]
        out.append(f"{r[0].strip()}: " + "; ".join(pairs))
    return "\n".join(out)


def main():
    units = json.loads((DATA / "text_units.json").read_text(encoding="utf-8"))
    timeline = json.loads((DATA / "sections_timeline.json").read_text(encoding="utf-8"))
    tables = json.loads((DATA / "tables_auto.json").read_text(encoding="utf-8"))
    figures = json.loads((DATA / "figures.json").read_text(encoding="utf-8"))
    caps = {c["label"]: c for c in json.loads((DATA / "figure_captions.json").read_text(encoding="utf-8"))}
    toc = json.loads((DATA / "toc.json").read_text(encoding="utf-8"))
    fixes = json.loads((DATA / "manual_fixes.json").read_text(encoding="utf-8"))
    chunks = []
    n_txt = 0

    # ---- book information (cover + contents) ----
    cover = next(u for u in units if u["kind"] == "cover")
    chunks.append(rec("book_cover", "text", "book_info",
                      "Book title: Machine Learning Essentials: Theory, Algorithms, and Practice. "
                      "A compact first course covering the mathematics, the core algorithms, and the working habits "
                      "of modern machine learning. Niduslab Learning Series, First Edition, 2026. "
                      + ADDED_NOTE +
                      "No individual author is named anywhere in the book; the preface is signed "
                      "\"Niduslab, December 2026\".",
                      1, [1], "Cover", "", title="Cover and book details",
                      fixed=True, extra_search="author who wrote publisher edition " + cover["text"]))
    chunks.append(rec("book_contents", "text", "contents", "\n".join(contents_lines(timeline)), 3, [3, 4],
                      "Contents", "", title="Table of contents", fixed=True,
                      extra_search="chapters list topics covered"))

    # ---- text units ----
    pending = None

    def flush():
        nonlocal pending, n_txt
        if pending:
            n_txt += 1
            u = pending
            chunks.append(rec(f"txt_{n_txt:03d}", "formula" if u.get("equations") else "text",
                              "formula" if u.get("equations") else "paragraph",
                              u["text"], u["pages"][0], u["pages"], u["section"], u["chapter"],
                              book_label=" ".join(f"Equation {e}" for e in u.get("equations", []))))
            pending = None

    exercises = {}
    for u in units:
        k = u["kind"]
        if k == "cover":
            continue
        if k == "paragraph" or (k == "term" and u["section"] == "Preface"):
            if pending and pending["section"] == u["section"] and not u.get("equations") \
                    and not pending.get("equations") \
                    and len((pending["text"] + " " + u["text"]).split()) <= MAX_WORDS:
                pending["text"] += "\n" + u["text"]
                pending["pages"] = sorted(set(pending["pages"] + u["pages"]))
            else:
                flush()
                pending = dict(u)
            continue
        flush()
        if k == "exercise":
            exercises.setdefault(u["section"], []).append(u)
            continue
        page, pages = u["pages"][0], u["pages"]
        if k == "definition":
            num = re.match(r"Definition ([A-Z0-9.]+)", u["title"]).group(1)
            typ = "formula" if u.get("equations") else "text"
            chunks.append(rec(f"def_{num}", typ, "definition", u["text"], page, pages, u["section"],
                              u["chapter"], book_label=f"Definition {num}", title=u["title"]))
        elif k == "term":
            slug = re.sub(r"[^a-z0-9]+", "_", search_form(u["title"]).lower()).strip("_")
            typ = "formula" if u.get("equations") else "text"
            chunks.append(rec(f"term_{slug}", typ, "term", u["text"], page, pages, u["section"],
                              u["chapter"], book_label=u["title"], title=u["title"],
                              extra_search=f"What is {u['title']}? definition of {u['title']}"))
        elif k == "worked_example":
            slug = re.sub(r"[^a-z0-9]+", "_", u["title"].split(":", 1)[1].lower()).strip("_")
            content = u["title"] + ".\n" + u["text"][len(u["title"]):].strip()
            if u["title"] in EXAMPLE_MATHS:
                content += "\n" + ADDED_NOTE + EXAMPLE_MATHS[u["title"]]
            chunks.append(rec(f"ex_{slug}", "formula", "worked_example", content, page, pages,
                              u["section"], u["chapter"], book_label=u["title"], title=u["title"],
                              fixed=u["title"] in EXAMPLE_MATHS))
        elif k == "summary":
            no = u["chapter"].split(" ")[1]
            chunks.append(rec(f"sum_ch{no}", "text", "summary", u["text"], page, pages,
                              u["section"], u["chapter"], book_label="Chapter Summary", title=u["title"]))
        elif k in ("key_idea", "warning"):
            sec_no = u["section"].split(" ")[0]
            text = u["title"] + ": " + u["text"][len(u["title"]):].strip()
            chunks.append(rec(f"{'key' if k == 'key_idea' else 'warn'}_{sec_no}", "text", k, text,
                              page, pages, u["section"], u["chapter"], book_label=u["title"], title=u["title"]))
        else:
            raise ValueError(f"unknown unit kind {k}")
    flush()

    for sec, exs in exercises.items():
        no = exs[0]["title"].split(" ")[1].split(".")[0]
        text = "\n".join(e["text"] for e in exs)
        chunks.append(rec(f"exercises_ch{no}", "text", "exercises", text, exs[0]["pages"][0],
                          sorted({p for e in exs for p in e["pages"]}), sec, exs[0]["chapter"],
                          book_label=f"Exercises {exs[0]['title'].split(' ')[1]}–{exs[-1]['title'].split(' ')[1]}",
                          title=sec, extra_search=" ".join(e["title"] for e in exs)))

    # ---- tables ----
    for t in tables:
        fix = fixes["tables"].get(t["label"])
        md = fix["markdown"] if fix else t["markdown"]
        chap, sec = section_at(timeline, t["page"], t["y"])
        caption = re.sub(r"^Table [A-Z0-9]+(?:\.\d+)+\.\s*", "", t["caption"])
        num = t["label"].split(" ")[1]
        sec = section_of_label(num, toc, sec)
        chunks.append(rec(f"tbl_{num}", "table", "table", md, t["page"], [t["page"]], sec, chap,
                          label=t["label"], caption=caption, fixed=bool(fix), image=t["image"],
                          extra_search=table_row_lines(md)))

    # ---- figures ----
    for f in figures:
        c = caps[f["label"]]
        chap, sec = section_at(timeline, f["page"], c["bbox"][3])
        set_vocab(set())
        caption = re.sub(r"^Figure [A-Z0-9]+(?:\.\d+)+\.\s*", "", f["caption"])
        caption = caption.replace("two- dimensional", "two-dimensional").replace("seventy- five", "seventy-five")
        num = f["label"].split(" ")[1]
        sec = section_of_label(num, toc, sec)
        content = f"Caption: {caption}\nWhat the figure shows: {f['description']}"
        chunks.append(rec(f"fig_{num}", "figure", "figure", content, f["page"], [f["page"]], sec, chap,
                          label=f["label"], caption=caption, fixed=True, image=f["image"]))

    # ---- checks (FR-9a and DESIGN 4.5) ----
    warn = []
    cnt = Counter(c["type"] for c in chunks)
    kinds = Counter(c["kind"] for c in chunks)
    if kinds["table"] != 15:
        warn.append(f"expected 15 tables, found {kinds['table']}")
    if kinds["figure"] != 18:
        warn.append(f"expected 18 figures, found {kinds['figure']}")
    if kinds["definition"] != 49:
        warn.append(f"expected 49 numbered definitions, found {kinds['definition']}")
    if kinds["worked_example"] != 10:
        warn.append(f"expected 10 worked examples, found {kinds['worked_example']}")
    ids = Counter(c["id"] for c in chunks)
    warn += [f"duplicate id {i}" for i, n in ids.items() if n > 1]
    for c in chunks:
        if not 1 <= c["page"] <= 48:
            warn.append(f"{c['id']}: page {c['page']} out of range")
        if c["type"] not in ("text", "table", "figure", "formula"):
            warn.append(f"{c['id']}: bad type {c['type']}")
        if not c["content"].strip():
            warn.append(f"{c['id']}: empty content")
        if not c["section"]:
            warn.append(f"{c['id']}: no section")
        if re.search(r"C\s?HAPTER|\b[a-z]+- (?!or\b|and\b)[a-z]", c["content"]):
            warn.append(f"{c['id']}: header text or broken hyphen left in content")

    with open(DATA / "chunks.jsonl", "w", encoding="utf-8") as fh:
        for c in chunks:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    words = [len(c["content"].split()) for c in chunks]
    print(f"chunks: {len(chunks)}  by type: {dict(cnt)}")
    print(f"by kind: {dict(kinds)}")
    print(f"words per chunk: min {min(words)}, median {sorted(words)[len(words)//2]}, max {max(words)}")
    pages = {p for c in chunks for p in c["pages"]}
    missing = sorted(set(range(1, 49)) - pages)
    print(f"pages covered: {len(pages)} of 48" + (f" (missing {missing})" if missing else ""))
    print("checks: " + ("all passed" if not warn else "\n  WARNING " + "\n  WARNING ".join(warn)))


if __name__ == "__main__":
    if "--no-extract" not in sys.argv:
        import extract_text, extract_tables, extract_figures
        pdf = ROOT / "data" / "raw" / "Machine_Learning_Essentials.pdf"
        extract_text.main(pdf)
        extract_tables.main(pdf)
        extract_figures.main(pdf)
    main()
