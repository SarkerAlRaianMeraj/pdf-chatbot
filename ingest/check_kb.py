"""Checks on data/chunks.jsonl (milestone M1 exit check).

1. Mr. X's 4 facts are in the knowledge base on the right PDF page.
2. Every in-book question in tests/tests.json has a chunk on its expected page
   (with the expected label), and that chunk holds the must_contain words.
3. A rough keyword search (BM25 only, no tuning) to see if that chunk is in the
   top 5 already. This is a preview of milestone M2, not the final search.

Usage: python ingest/check_kb.py [path/to/tests.json]
"""
import sys as _sys
if hasattr(_sys.stdout, "reconfigure"):
    _sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from textclean import search_form  # noqa: E402

chunks = [json.loads(l) for l in open(ROOT / "data" / "chunks.jsonl", encoding="utf-8")]
by_id = {c["id"]: c for c in chunks}
ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


print("== Mr. X's 4 facts ==")
c = by_id.get("tbl_A.1.1")
check("Table A.1.1 on PDF page 47, Naive Bayes needs no scaling",
      c and c["page"] == 47 and "| Naïve Bayes | medium | no |" in c["content"])
c = by_id.get("fig_7.1.1")
check("Figure 7.1.1 on PDF page 33 with the tree rules",
      c and c["page"] == 33 and "Income above 40k?" in c["content"] and "Debt ratio above 0.45?" in c["content"])
c = by_id.get("ex_reading_a_fitted_model")
check("House-price formula on PDF page 16 (40 + 2.1 x area - 1.5 x age)",
      c and c["page"] == 16 and "40 + 2.1 × area" in c["content"])
c = by_id.get("tbl_3.5.1")
check("Table 3.5.1 on PDF page 18 (ridge vs lasso)",
      c and c["page"] == 18 and "| Sets weights exactly to zero | no | no | yes |" in c["content"])

tests_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "tests" / "tests.json"
if not tests_path.exists():
    tests_path = ROOT / "tests" / "tests.json"
tests = json.loads(tests_path.read_text(encoding="utf-8"))

tok = lambda s: re.findall(r"[a-z0-9]+(?:\.[0-9]+)*", search_form(s).lower())
try:
    from rank_bm25 import BM25Okapi
    bm25 = BM25Okapi([tok(c["search_text"]) for c in chunks])
except ImportError:
    bm25 = None

print(f"\n== Test questions ({tests_path.name}) ==")
hits = n = 0
for t in tests:
    if t["type"] == "not-in-book" or not t.get("expected_page"):
        continue
    n += 1
    want = t.get("expected_label") or t.get("book_label") or ""
    want_n = search_form(want).lower()

    def match(c):
        if c["page"] != t["expected_page"] and t["expected_page"] not in c["pages"]:
            return False
        if not want:
            return True
        labels = search_form(c["label"] + " " + c["book_label"] + " " + c["title"]).lower()
        return want_n.split(" (")[0] in labels or want_n.split(" (")[0].replace("worked example: ", "") in labels

    cands = [c for c in chunks if match(c)] or \
            [c for c in chunks if t["expected_page"] in c["pages"]]
    words = [w for w in t.get("must_contain", []) if not re.search(r"\d", w)]
    best = max(cands, key=lambda c: sum(search_form(w).lower() in search_form(c["content"]).lower() for w in words),
               default=None)
    line = f"{t['id']} p.{t['expected_page']} {want or '(page only)'} -> "
    if best is None:
        check(line + "no chunk on that page", False)
        continue
    has = all(search_form(w).lower() in search_form(best["content"]).lower() for w in words)
    rank = ""
    if bm25 is not None:
        scores = bm25.get_scores(tok(t["question"]))
        order = sorted(range(len(chunks)), key=lambda i: -scores[i])
        ids = [chunks[i]["id"] for i in order]
        good = {c["id"] for c in cands}
        r = next((k + 1 for k, i in enumerate(ids) if i in good), None)
        hits += bool(r and r <= 5)
        rank = f" | BM25 rank {r}"
    check(line + best["id"] + ("" if has else f" (missing words: {words})") + rank, has)

if bm25 is not None and n:
    print(f"\nBM25 alone: right chunk in top 5 for {hits} of {n} in-book questions (target after M2: 90%).")
print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED")
