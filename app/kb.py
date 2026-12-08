"""Load the knowledge base (chunks.jsonl), the FAISS index and the embedding model.

Everything here is loaded once (when the API starts, or when a script runs)
and then shared.
"""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CHUNKS_PATH = DATA / "chunks.jsonl"
INDEX_PATH = DATA / "index.faiss"
INDEX_INFO_PATH = DATA / "index_info.json"

EMBED_MODEL = "BAAI/bge-small-en-v1.5"
# bge v1.5 works best when the QUESTION (not the chunks) gets this prefix.
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "


# ---------------------------------------------------------------- chunks

def load_chunks(path=CHUNKS_PATH):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def file_hash(path):
    """Short fingerprint of a file, so we can tell if the index is out of date."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


# ---------------------------------------------------------------- words (for BM25)

# Small list of very common words. Dropping them stops BM25 from scoring a
# question like "What is the capital of France?" on "what", "is", "the".
STOPWORDS = set("""
a an the is are was were be been being am do does did doing done have has had
of to in on at by for from with about into over under between through during
and or but if then so than that this these those it its it's they them their
there here what which who whom whose when where why how can could would should
will shall may might must i me my we our you your he she his her not no nor
as also any all some such each both other very just only own same too more most
according book book's according using use used give gives show shows tell
""".split())


def search_form(text):
    """Plain spelling so 'Naïve', 'R²', '−' and '×' match 'naive', 'r2', '-', 'x'."""
    t = unicodedata.normalize("NFKD", text)
    t = "".join(c for c in t if not unicodedata.combining(c))
    return t.replace("−", "-").replace("–", "-").replace("—", " - ").replace("×", "x")


def tokenize(text, drop_stopwords=True):
    """Lower-case words and numbers; '7.1.1' and '0.45' stay whole."""
    words = re.findall(r"[a-z0-9]+(?:\.[0-9]+)*", search_form(text).lower())
    if drop_stopwords:
        words = [w for w in words if w not in STOPWORDS]
    return words


# ---------------------------------------------------------------- embeddings

class Embedder:
    """Wraps the bge-small model. Vectors are normalised, so the dot product is
    the cosine similarity (1 = same meaning, 0 = unrelated)."""

    def __init__(self, model_name=EMBED_MODEL):
        from sentence_transformers import SentenceTransformer  # slow import, so here
        self.name = model_name
        self.model = SentenceTransformer(model_name, device="cpu")

    def encode_docs(self, texts):
        v = self.model.encode(list(texts), batch_size=32, normalize_embeddings=True,
                              show_progress_bar=False)
        return np.asarray(v, dtype="float32")

    def encode_query(self, text):
        v = self.model.encode([QUERY_PREFIX + text], normalize_embeddings=True,
                              show_progress_bar=False)
        return np.asarray(v, dtype="float32")


def build_faiss(vectors):
    import faiss
    index = faiss.IndexFlatIP(vectors.shape[1])   # exact search: fine for ~300 chunks
    index.add(vectors)
    return index


def save_index(index, chunks, model_name):
    import faiss
    faiss.write_index(index, str(INDEX_PATH))
    info = {"model": model_name, "chunks_file_hash": file_hash(CHUNKS_PATH),
            "count": len(chunks), "ids": [c["id"] for c in chunks]}
    with open(INDEX_INFO_PATH, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=1)


def load_index(chunks, embedder):
    """Load data/index.faiss. If it is missing or was built from an older
    chunks.jsonl, rebuild it in memory (takes a few seconds) and say so."""
    import faiss
    ids = [c["id"] for c in chunks]
    if INDEX_PATH.exists() and INDEX_INFO_PATH.exists():
        with open(INDEX_INFO_PATH, encoding="utf-8") as f:
            info = json.load(f)
        if info.get("ids") == ids and info.get("model") == embedder.name \
                and info.get("chunks_file_hash") == file_hash(CHUNKS_PATH):
            return faiss.read_index(str(INDEX_PATH))
        print("WARNING: data/index.faiss is out of date; rebuilding it in memory. "
              "Run `python ingest/build_index.py` to save a fresh one.")
    else:
        print("WARNING: data/index.faiss not found; building it in memory. "
              "Run `python ingest/build_index.py` to save it.")
    return build_faiss(embedder.encode_docs(c["search_text"] for c in chunks))
