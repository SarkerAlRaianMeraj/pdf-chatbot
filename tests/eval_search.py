"""Measure search alone (no LLM): is the right chunk in the top 1 / 3 / 5?
Then pick the two "I don't know" gate limits from the scores.

Usage (from the project folder):  python tests/eval_search.py
Writes notes/search_eval.md and prints the same summary.
"""
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from app import kb, search  # noqa: E402

TESTS_PATH = ROOT / "tests" / "tests.json"
OUT_PATH = ROOT / "notes" / "search_eval.md"
KS = (1, 3, 5)


def load_tests(path=TESTS_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def in_book(t):
    return t["type"] != "not-in-book" and t.get("expected_page")


def gold_ids(t, chunks):
    """The chunk(s) that hold the answer: on the expected page and carrying the
    expected label (Table/Figure/Definition/Worked Example ...). Same rule as
    ingest/check_kb.py."""
    want = kb.search_form(t.get("expected_label") or t.get("book_label") or "").lower()
    want = want.split(" (")[0]
    page = t["expected_page"]

    def on_page(c):
        return c["page"] == page or page in c["pages"]

    def labelled(c):
        names = kb.search_form(c["label"] + " " + c["book_label"] + " " + c["title"]).lower()
        return want in names or want.replace("worked example: ", "") in names

    found = [c["id"] for c in chunks if on_page(c) and (not want or labelled(c))]
    if not found:   # fall back to the chunk on that page holding the must_contain words
        words = [w for w in t.get("must_contain", []) if not any(ch.isdigit() for ch in w)]
        found = [c["id"] for c in chunks if on_page(c)
                 and all(kb.search_form(w).lower() in kb.search_form(c["content"]).lower() for w in words)]
    return set(found)


def first_rank(result_ids, gold):
    return next((r for r, cid in enumerate(result_ids, 1) if cid in gold), None)


def recall_table(rows, methods):
    lines = ["| Method | " + " | ".join(f"top {k}" for k in KS) + " |",
             "|---|" + "---|" * len(KS)]
    n = len(rows)
    for m in methods:
        cells = [f"{sum(1 for r in rows if r[m] and r[m] <= k)}/{n} "
                 f"({100 * sum(1 for r in rows if r[m] and r[m] <= k) / n:.0f}%)" for k in KS]
        lines.append(f"| {m} | " + " | ".join(cells) + " |")
    return lines


def pick_gate(rows_in, rows_out):
    """Find limits that block as many not-in-book questions as possible while
    blocking NO in-book question. A question passes if its best dense score is
    >= MIN_DENSE OR its best BM25 score is >= MIN_BM25. We put each limit halfway
    between the nearest scores on either side, to leave a safety margin."""
    best = None
    dense_vals = sorted({r["top_dense"] for r in rows_in + rows_out})
    bm25_vals = sorted({r["top_bm25"] for r in rows_in + rows_out})
    cands_d = [0.0] + [(a + b) / 2 for a, b in zip(dense_vals, dense_vals[1:])] + [9.0]
    cands_b = [0.0] + [(a + b) / 2 for a, b in zip(bm25_vals, bm25_vals[1:])] + [999.0]
    for d in cands_d:
        for b in cands_b:
            passes = lambda r: r["top_dense"] >= d or r["top_bm25"] >= b
            if not all(passes(r) for r in rows_in):
                continue
            blocked = sum(not passes(r) for r in rows_out)
            # tie-break: keep the limits as low as possible (fewer in-book risks)
            key = (blocked, -d, -b)
            if best is None or key > best[0]:
                best = (key, d, b, blocked)
    return best[1], best[2], best[3]


def main():
    tests = load_tests()
    s = search.Searcher()
    chunks = s.chunks
    rows_in, rows_out, detail = [], [], []
    for t in tests:
        res = {m: s.search(t["question"], k=20, mode=m, use_gate=False)
               for m in ("bm25", "dense", "hybrid")}
        row = {"id": t["id"], "type": t["type"], "q": t["question"],
               "top_dense": res["hybrid"].top_dense, "top_bm25": res["hybrid"].top_bm25,
               "top3": [h.chunk["id"] for h in res["hybrid"].hits[:3]]}
        if in_book(t):
            gold = gold_ids(t, chunks)
            row["gold"] = sorted(gold)
            for m in res:
                row[m] = first_rank([h.chunk["id"] for h in res[m].hits], gold)
            rows_in.append(row)
        else:
            rows_out.append(row)
        detail.append(row)

    d, b, blocked = pick_gate(rows_in, rows_out)
    out = ["# Search evaluation (milestone M2)", "",
           f"Model: `{kb.EMBED_MODEL}` + BM25, fused with RRF (k = {search.RRF_K}). "
           f"{len(chunks)} chunks, {len(rows_in)} in-book and {len(rows_out)} not-in-book questions "
           "from `tests/tests.json`. No LLM is used here.", "",
           "## 1. Is the right chunk found? (in-book questions)", ""]
    out += recall_table(rows_in, ["bm25", "dense", "hybrid"])
    out += ["", "## 2. Per question", "",
            "| ID | Type | BM25 rank | Dense rank | Hybrid rank | Best dense | Best BM25 | Right chunk |",
            "|---|---|---|---|---|---|---|---|"]
    for r in detail:
        if "gold" in r:
            out.append(f"| {r['id']} | {r['type']} | {r['bm25'] or '-'} | {r['dense'] or '-'} | "
                       f"{r['hybrid'] or '-'} | {r['top_dense']:.3f} | {r['top_bm25']:.2f} | "
                       f"{', '.join(r['gold'])} |")
        else:
            out.append(f"| {r['id']} | {r['type']} | | | | {r['top_dense']:.3f} | {r['top_bm25']:.2f} | "
                       f"(none; top hit {r['top3'][0]}) |")
    lo_d = min(r["top_dense"] for r in rows_in)
    lo_b = min(r["top_bm25"] for r in rows_in)
    out += ["", "## 3. The \"I don't know\" gate", "",
            f"Lowest best-dense score of any in-book question: {lo_d:.3f}. "
            f"Lowest best-BM25 score: {lo_b:.2f}.",
            f"Not-in-book best-dense scores: " + ", ".join(f"{r['id']} {r['top_dense']:.3f}" for r in rows_out) + ".",
            f"Not-in-book best-BM25 scores: " + ", ".join(f"{r['id']} {r['top_bm25']:.2f}" for r in rows_out) + ".",
            "",
            f"Suggested limits: **MIN_DENSE = {d:.3f}**, **MIN_BM25 = {b:.2f}**. "
            f"With these, 0 in-book questions are blocked and {blocked} of {len(rows_out)} "
            "not-in-book questions are stopped before the LLM.",
            f"Limits in use now (app/search.py or .env): MIN_DENSE = {search.MIN_DENSE}, "
            f"MIN_BM25 = {search.MIN_BM25}.",
            "",
            "The gate only catches questions that are clearly off-topic. A question close to the "
            "book's topics (for example who invented the perceptron) still gets through, and the "
            "LLM must then say the book does not answer it."]
    text = "\n".join(out) + "\n"
    OUT_PATH.parent.mkdir(exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    print(text)
    print(f"(saved to {OUT_PATH})")


if __name__ == "__main__":
    main()
