"""Hybrid search over the knowledge base.

Steps for one question (DESIGN.md section 5):
1. Label shortcut: "Table 3.5.1" or "Figure 7.1.1" in the question fetches
   that record directly and puts it first.
2. BM25 (keyword search) over each chunk's search_text, top 20.
3. FAISS (meaning search) with bge-small embeddings, top 20.
4. Reciprocal Rank Fusion (RRF) joins the two lists: score = sum of 1/(60 + rank).
   Keep the top 5.
5. Confidence gate: if no label was named, the best meaning score is low AND
   the best keyword score is low, the book probably does not cover the
   question, so we answer "I don't know" without calling the LLM.

The two limits for step 5 were checked with tests/eval_search.py (see
notes/search.md, "Results"). They can be changed in .env without touching code.
"""
import os
import re
from dataclasses import dataclass, field

import numpy as np
from rank_bm25 import BM25Okapi

from app import config  # noqa: F401  (loads .env, so the limits below can be set there)
from app import kb

TOP_K = int(os.getenv("SEARCH_TOP_K", "5"))
CANDIDATES = 20          # how many each search method hands to the fusion step
RRF_K = 60               # the usual RRF constant; it stops one list from dominating
# Confidence gate limits (checked on tests.json; why these values: notes/search.md).
MIN_DENSE = float(os.getenv("SEARCH_MIN_DENSE", "0.70"))
MIN_BM25 = float(os.getenv("SEARCH_MIN_BM25", "9.0"))

LABEL_RE = re.compile(r"\b(table|fig(?:ure)?\.?)\s*([a-z]?\d*(?:\.\d+){1,2})\b", re.I)


@dataclass
class Hit:
    chunk: dict
    score: float                 # RRF score (higher = better)
    via: str                     # "label", "hybrid", "bm25" or "dense"
    bm25_rank: int | None = None
    bm25_score: float = 0.0
    dense_rank: int | None = None
    dense_score: float = 0.0


@dataclass
class SearchResult:
    question: str
    hits: list = field(default_factory=list)
    found: bool = True           # False = the gate says "not in the book"
    top_dense: float = 0.0       # best cosine score over all chunks
    top_bm25: float = 0.0        # best BM25 score over all chunks
    label_ids: list = field(default_factory=list)
    reason: str = ""


class Searcher:
    def __init__(self, chunks=None, embedder=None, index=None):
        self.chunks = chunks if chunks is not None else kb.load_chunks()
        self.by_id = {c["id"]: i for i, c in enumerate(self.chunks)}
        self.bm25 = BM25Okapi([kb.tokenize(c["search_text"]) for c in self.chunks])
        self.embedder = embedder if embedder is not None else kb.Embedder()
        self.index = index if index is not None else kb.load_index(self.chunks, self.embedder)

    # ---- the three ways to find chunks
    def label_ids(self, question):
        out = []
        for kind, num in LABEL_RE.findall(question):
            cid = ("tbl_" if kind.lower().startswith("table") else "fig_") + num.upper()
            if cid in self.by_id and cid not in out:
                out.append(cid)
        return out

    def bm25_scores(self, question):
        words = kb.tokenize(question)
        if not words:
            return np.zeros(len(self.chunks))
        return np.asarray(self.bm25.get_scores(words))

    def dense_scores(self, question):
        q = self.embedder.encode_query(question)
        scores, idx = self.index.search(q, len(self.chunks))
        out = np.zeros(len(self.chunks), dtype="float32")
        out[idx[0]] = scores[0]
        return out

    # ---- main entry point
    def search(self, question, k=TOP_K, mode="hybrid", use_gate=True):
        """mode: "hybrid" (normal), or "bm25" / "dense" alone (for comparisons)."""
        res = SearchResult(question=question)
        bm = self.bm25_scores(question) if mode in ("hybrid", "bm25") else np.zeros(len(self.chunks))
        de = self.dense_scores(question) if mode in ("hybrid", "dense") else np.zeros(len(self.chunks))
        res.top_bm25, res.top_dense = float(bm.max()), float(de.max())

        bm_order = [i for i in np.argsort(-bm, kind="stable")[:CANDIDATES] if bm[i] > 0]
        de_order = list(np.argsort(-de, kind="stable")[:CANDIDATES]) if mode != "bm25" else []
        bm_rank = {i: r + 1 for r, i in enumerate(bm_order)}
        de_rank = {i: r + 1 for r, i in enumerate(de_order)}

        fused = {}
        for ranks in (bm_rank, de_rank):
            for i, r in ranks.items():
                fused[i] = fused.get(i, 0.0) + 1.0 / (RRF_K + r)
        order = sorted(fused, key=lambda i: -fused[i])

        via = mode
        res.label_ids = self.label_ids(question)
        label_idx = [self.by_id[c] for c in res.label_ids]
        order = label_idx + [i for i in order if i not in label_idx]

        for i in order[:k]:
            res.hits.append(Hit(chunk=self.chunks[i], score=round(fused.get(i, 0.0), 5),
                                via="label" if i in label_idx else via,
                                bm25_rank=bm_rank.get(i), bm25_score=round(float(bm[i]), 3),
                                dense_rank=de_rank.get(i), dense_score=round(float(de[i]), 4)))

        if use_gate and not label_idx:
            dense_ok = mode != "bm25" and res.top_dense >= MIN_DENSE
            bm25_ok = mode != "dense" and res.top_bm25 >= MIN_BM25
            if not (dense_ok or bm25_ok):
                res.found = False
                res.reason = (f"best meaning score {res.top_dense:.3f} < {MIN_DENSE} and "
                              f"best keyword score {res.top_bm25:.2f} < {MIN_BM25}")
        return res


if __name__ == "__main__":       # quick try: python -m app.search "your question"
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    s = Searcher()
    q = " ".join(sys.argv[1:]) or "Does ridge set weights to exactly zero?"
    r = s.search(q)
    print(f"Q: {q}\nfound={r.found}  top_dense={r.top_dense:.3f}  top_bm25={r.top_bm25:.2f}  {r.reason}")
    for n, h in enumerate(r.hits, 1):
        c = h.chunk
        print(f"{n}. {c['id']:<40} p.{c['page']:<3} {c['type']:<7} via={h.via:<6} "
              f"bm25#{h.bm25_rank} dense#{h.dense_rank} ({h.dense_score:.3f})")
