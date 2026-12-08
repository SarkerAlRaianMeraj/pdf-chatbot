"""Embed every chunk's search_text with bge-small and save data/index.faiss.

Usage (from the project folder):  python ingest/build_index.py
The first run downloads the model (about 130 MB) into the Hugging Face cache.
"""
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app import kb  # noqa: E402

t0 = time.time()
chunks = kb.load_chunks()
emb = kb.Embedder()
vectors = emb.encode_docs(c["search_text"] for c in chunks)
index = kb.build_faiss(vectors)
kb.save_index(index, chunks, emb.name)
print(f"Saved {index.ntotal} vectors of size {vectors.shape[1]} to {kb.INDEX_PATH.name} "
      f"({time.time() - t0:.1f} s, model {emb.name}).")
