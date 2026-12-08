"""Write data/chunks_review.md: every chunk in page order, easy to check by eye
against the PDF. Tables and figures come first, since they need the most care."""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
chunks = [json.loads(l) for l in open(ROOT / "data" / "chunks.jsonl", encoding="utf-8")]
out = ["# Knowledge base review",
       "",
       f"{len(chunks)} chunks. Page = PDF page (1-48). Tick each box once you have compared it with the PDF.",
       "Images of every table and figure are in `data/figures/`.", ""]

def block(c):
    head = c["label"] or c["book_label"] or c["title"] or c["id"]
    pages = ", ".join(map(str, c["pages"]))
    lines = [f"### [ ] {head}  ·  `{c['id']}`",
             f"PDF page {pages} · {c['type']} ({c['kind']}) · {c['section']}" +
             (" · fixed by hand" if c["fixed_by_hand"] else ""), ""]
    if c["image"]:
        lines.append(f"![{head}](../{c['image']})")
        lines.append("")
    body = c["content"]
    lines.append(body if c["type"] == "table" else "> " + body.replace("\n", "\n> "))
    lines.append("")
    return lines

out.append("## 1. Tables (15)\n")
for c in chunks:
    if c["type"] == "table":
        out += block(c)
out.append("## 2. Figures (18)\n")
for c in chunks:
    if c["type"] == "figure":
        out += block(c)
out.append("## 3. Everything else, in page order\n")
for c in sorted([c for c in chunks if c["type"] not in ("table", "figure")], key=lambda c: c["page"]):
    out += block(c)
(ROOT / "data" / "chunks_review.md").write_text("\n".join(out), encoding="utf-8")
print("wrote data/chunks_review.md")
