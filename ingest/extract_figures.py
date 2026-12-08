"""Find the 18 figures, crop each one as a PNG, and save its caption.

Figures in this book are vector drawings, so there are no image files to pull
out. We render the area above each caption at 200 DPI instead.

Output: data/figures/fig_<label>.png and data/figure_captions.json
The descriptions themselves live in data/figures.json (written once by looking
at each PNG, then checked by eye).
"""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
import sys
from pathlib import Path

import layout

ROOT = Path(__file__).resolve().parent.parent


def caption_text(lines, i):
    """The caption can run onto a second line."""
    text = lines[i]["text"]
    j = i + 1
    while j < len(lines) and lines[j]["size"] <= 9.3 and \
            lines[j]["bbox"][1] - lines[j - 1]["bbox"][3] < 6:
        text += " " + lines[j]["text"]
        j += 1
    return " ".join(text.split()), list(range(i, j))


def main(pdf_path):
    doc = layout.open_pdf(pdf_path)
    out_dir = ROOT / "data" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    found = []
    for pno, page in enumerate(doc, start=1):
        lines = page_lines = layout.page_lines(page)
        for label, ci, area in layout.figure_areas(page, lines):
            cap, _ = caption_text(lines, ci)
            png = out_dir / f"fig_{label}.png"
            page.get_pixmap(clip=area, dpi=200).save(png)
            found.append({"label": f"Figure {label}", "page": pno,
                          "printed_page": pno - layout.PAGE_OFFSET,
                          "caption": cap, "bbox": [round(v, 1) for v in area],
                          "image": f"data/figures/fig_{label}.png"})
    (ROOT / "data" / "figure_captions.json").write_text(json.dumps(found, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"figures found: {len(found)}")
    if len(found) != 18:
        print("WARNING: expected 18 figures")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "raw" / "Machine_Learning_Essentials.pdf")
