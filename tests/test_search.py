"""Fast checks for app/search.py. They use a tiny stand-in for the embedding
model, so they run in a second without downloading bge-small.

Run:  python -m pytest tests/test_search.py -q
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import kb, search  # noqa: E402


class WordCountEmbedder:
    """Stand-in for bge: a bag-of-words vector. Only for these tests."""
    name = "test-bag-of-words"

    def _vec(self, text):
        v = np.zeros(1024, dtype="float32")
        for w in kb.tokenize(text):
            v[sum(map(ord, w)) % 1024] += 1
        n = np.linalg.norm(v)
        return v / n if n else v

    def encode_docs(self, texts):
        return np.stack([self._vec(t) for t in texts])

    def encode_query(self, text):
        return self._vec(text)[None]


@pytest.fixture(scope="module")
def searcher():
    chunks = kb.load_chunks()
    emb = WordCountEmbedder()
    index = kb.build_faiss(emb.encode_docs(c["search_text"] for c in chunks))
    return search.Searcher(chunks=chunks, embedder=emb, index=index)


def test_tokenize_keeps_numbers_and_drops_stopwords():
    assert kb.tokenize("What is Table 3.5.1 about Naïve Bayes?") == ["table", "3.5.1", "naive", "bayes"]


def test_label_shortcut_puts_named_table_first(searcher):
    r = searcher.search("What does Table A.1.1 say about scaling?")
    assert r.hits[0].chunk["id"] == "tbl_A.1.1" and r.hits[0].via == "label"
    assert r.found


def test_label_shortcut_figure_and_fig_dot(searcher):
    assert searcher.label_ids("see figure 7.1.1 and Fig. 3.2.1") == ["fig_7.1.1", "fig_3.2.1"]


def test_unknown_label_is_ignored(searcher):
    assert searcher.label_ids("Table 99.9.9") == []


def test_mr_x_questions_find_their_chunk(searcher):
    cases = {
        "Which algorithms are slow to scale to big data?": "tbl_A.1.1",
        "Does ridge regression set weights to exactly zero?": "tbl_3.5.1",
        "House price model: what is the price of a 70 m2 house aged 5 years?": "ex_reading_a_fitted_model",
        "In the loan decision tree, is an applicant with income above 40k and debt ratio 0.5 approved?": "fig_7.1.1",
    }
    for q, cid in cases.items():
        ids = [h.chunk["id"] for h in searcher.search(q, use_gate=False).hits]
        assert cid in ids, (q, ids)


def test_gate_blocks_off_topic_question(searcher, monkeypatch):
    monkeypatch.setattr(search, "MIN_DENSE", 0.99)
    monkeypatch.setattr(search, "MIN_BM25", 5.0)
    r = searcher.search("What is the capital of France?")
    assert not r.found and r.reason


def test_top_k_and_no_duplicates(searcher):
    ids = [h.chunk["id"] for h in searcher.search("Table 3.5.1 ridge lasso", k=5).hits]
    assert len(ids) == 5 and len(set(ids)) == 5
