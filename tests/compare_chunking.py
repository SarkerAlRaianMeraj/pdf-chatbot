"""Compare chunking strategies with the same test questions (recall@k).

Strategies:
  structure  - our chunks.jsonl: one chunk per definition, table, figure,
               worked example, summary... (built in milestone M1)
  fixed-200  - the SAME book text, cut every 200 words, in page order
  fixed-400  - the same, cut every 400 words

Fixed chunks are made from exactly the same content as the structure chunks
(same table Markdown, same figure descriptions), so the only thing that
changes is WHERE the text is cut. Each word remembers which structure chunk
it came from.

A fixed chunk counts as "the right chunk" when it is mostly the right passage:
it holds at least half of the answer chunk's words, or at least half of its
own words come from the answer chunk. (Holding only a sliver of a table
does not count.)

Usage (from the project folder):  python tests/compare_chunking.py
Writes notes/chunking_compare.md.
"""
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))
from app import kb, search  # noqa: E402
from eval_search import KS, gold_ids, in_book, load_tests  # noqa: E402

OUT_PATH = ROOT / "notes" / "chunking_compare.md"
SIZES = (200, 400)


def fixed_chunks(chunks, size):
    ordered = sorted(enumerate(chunks), key=lambda x: (x[1]["page"], x[0]))
    words = []      # (word, page, source chunk id)
    for _, c in ordered:
        for w in c["content"].split():
            words.append((w, c["page"], c["id"]))
    out = []
    for n, start in enumerate(range(0, len(words), size)):
        part = words[start:start + size]
        text = " ".join(w for w, _, _ in part)
        src = {}
        for _, _, cid in part:
            src[cid] = src.get(cid, 0) + 1
        pages = sorted({p for _, p, _ in part})
        out.append({"id": f"fixed{size}_{n:03d}", "type": "text", "label": "", "book_label": "",
                    "title": "", "section": "", "page": pages[0], "pages": pages,
                    "content": text, "search_text": text, "_src": src})
    return out


def is_hit(fc, gold, words_in):
    for g in gold:
        got = fc["_src"].get(g, 0)
        if got >= 0.5 * words_in[g] or got >= 0.5 * len(fc["content"].split()):
            return True
    return False


def evaluate(chunks, tests, embedder, gold_fn):
    index = kb.build_faiss(embedder.encode_docs(c["search_text"] for c in chunks))
    s = search.Searcher(chunks=chunks, embedder=embedder, index=index)
    ranks = {m: [] for m in ("bm25", "dense", "hybrid")}
    words = {m: [] for m in ranks}
    for t in tests:
        for m in ranks:
            hits = s.search(t["question"], k=max(KS), mode=m, use_gate=False).hits
            r = next((i for i, h in enumerate(hits, 1) if gold_fn(t, h.chunk)), None)
            ranks[m].append(r)
            words[m].append(sum(len(h.chunk["content"].split()) for h in hits[:5]))
    return ranks, words


def main():
    tests = [t for t in load_tests() if in_book(t)]
    base = kb.load_chunks()
    words_in = {c["id"]: len(c["content"].split()) for c in base}
    gold = {t["id"]: gold_ids(t, base) for t in tests}
    emb = kb.Embedder()

    results = {"structure": (base, evaluate(base, tests, emb, lambda t, c: c["id"] in gold[t["id"]]))}
    for size in SIZES:
        fc = fixed_chunks(base, size)
        results[f"fixed-{size}"] = (fc, evaluate(fc, tests, emb,
                                                 lambda t, c: is_hit(c, gold[t["id"]], words_in)))

    n = len(tests)
    out = ["# Chunking comparison (milestone M2)", "",
           f"{n} in-book questions from `tests/tests.json`. Same book content in every row; only "
           "the cutting changes. Numbers are how often the right passage is in the top k results.", "",
           "| Strategy | Chunks | Median words | Search | " + " | ".join(f"top {k}" for k in KS)
           + " | Words in top 5 (avg) |",
           "|---|---|---|---|" + "---|" * len(KS) + "---|"]
    for name, (chs, (ranks, words)) in results.items():
        lens = sorted(len(c["content"].split()) for c in chs)
        for m, rs in ranks.items():
            cells = [f"{sum(1 for r in rs if r and r <= k)}/{n}" for k in KS]
            out.append(f"| {name} | {len(chs)} | {lens[len(lens) // 2]} | {m} | " + " | ".join(cells)
                       + f" | {sum(words[m]) / n:.0f} |")
    out += ["", "\"Words in top 5\" is how much text the LLM would have to read. Bigger chunks make "
            "\"top 5\" easier to hit, because 5 chunks of 400 words cover far more of the book.",
            "", "## Misses in the top 5 (hybrid)", ""]
    for name, (_, (ranks, _w)) in results.items():
        miss = [t["id"] for t, r in zip(tests, ranks["hybrid"]) if not (r and r <= 5)]
        out.append(f"- {name}: {', '.join(miss) if miss else 'none'}")
    out += ["", "Fixed chunks are scored a little generously: a 400-word chunk that holds most of a "
            "table counts as a hit even though it also holds other topics, which makes the LLM's job "
            "harder and its sources less exact (one fixed chunk has no single label or type)."]
    text = "\n".join(out) + "\n"
    OUT_PATH.parent.mkdir(exist_ok=True)
    OUT_PATH.write_text(text, encoding="utf-8")
    print(text)
    print(f"(saved to {OUT_PATH})")


if __name__ == "__main__":
    main()
