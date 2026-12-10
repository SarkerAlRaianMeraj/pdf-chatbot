"""FastAPI app: POST /ask, GET /health, GET /stats and the web page at /.

Run:  uvicorn app.main:app --reload     (from the project folder)

Errors (DESIGN.md section 8):
  empty or too long question          -> 400
  missing field, wrong type, bad JSON -> 422 (FastAPI's own check)
  knowledge base could not be loaded  -> 503, with what to run to fix it
  LLM down after retry and backup     -> 503
  anything unexpected                 -> 500, with no stack trace
"""
import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app import config
from app.answer import Answerer
from app.llm import LLMUnavailable, get_usage, reset_usage
from app.schemas import AskRequest, AskResponse
from app.stats import Stats

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("pdf_chatbot.api")
for noisy in ("httpx", "google_genai.models", "faiss.loader", "sentence_transformers"):
    logging.getLogger(noisy).setLevel(logging.WARNING)


def load_answerer():
    """Load chunks, BM25, the embedding model and the FAISS index once."""
    from app.search import Searcher
    return Answerer(Searcher())


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.answerer, app.state.load_error = None, ""
    app.state.stats = Stats()
    if getattr(app.state, "answerer_factory", None) is None:
        app.state.answerer_factory = load_answerer
    try:
        t0 = time.time()
        app.state.answerer = app.state.answerer_factory()
        log.info("knowledge base ready: %d chunks (%.1fs)",
                 len(app.state.answerer.searcher.chunks), time.time() - t0)
    except Exception as e:   # missing or broken data/chunks.jsonl, index, model ...
        app.state.load_error = f"{type(e).__name__}: {e}"
        log.error("could not load the knowledge base: %s. Run `python ingest/build_kb.py` "
                  "and `python ingest/build_index.py`, then restart.", app.state.load_error)
    yield


app = FastAPI(title="Machine Learning Essentials chatbot",
              description="Answers questions using only the book, with page, table and figure sources.",
              lifespan=lifespan)
# The table and figure images, shown next to answers on the web page.
app.mount("/figures", StaticFiles(directory=config.ROOT / "data" / "figures", check_dir=False), name="figures")


@app.exception_handler(Exception)
async def unexpected_error(request: Request, exc: Exception):
    log.exception("unexpected error on %s", request.url.path)
    return JSONResponse(status_code=500, content={"detail": "Internal error."})


@app.get("/", include_in_schema=False)
def web_page():
    return FileResponse(config.ROOT / "app" / "static" / "index.html")


@app.get("/stats")
def stats(request: Request):
    return request.app.state.stats.summary()


@app.get("/health")
def health(request: Request):
    a = request.app.state.answerer
    if a is None:
        return JSONResponse(status_code=503, content={"status": "error",
                                                      "detail": "Knowledge base not loaded."})
    return {"status": "ok", "chunks": len(a.searcher.chunks)}


@app.post("/ask", response_model=AskResponse)
def ask(body: AskRequest, request: Request, response: Response):
    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question must not be empty.")
    if len(question) > config.MAX_QUESTION_CHARS:
        raise HTTPException(status_code=400,
                            detail=f"Question is too long (max {config.MAX_QUESTION_CHARS} characters).")
    answerer = request.app.state.answerer
    if answerer is None:
        raise HTTPException(status_code=503, detail="The knowledge base could not be loaded. "
                            "Run `python ingest/build_kb.py` and restart the server.")
    reset_usage()
    try:
        out = answerer.ask(question)
    except LLMUnavailable as e:
        log.error("LLM unavailable: %s", e)
        raise HTTPException(status_code=503, detail="The language model is not available. Try again.")

    tokens_in, tokens_out = get_usage()
    request.app.state.stats.add(out.seconds, tokens_in, tokens_out)
    log.info("ask status=%s provider=%s top=%s used=%s %.1fs tokens=%d/%d q=%r", out.status, out.provider or "-",
             out.chunk_ids[:3], out.used_ids, out.seconds, tokens_in, tokens_out, question[:120])
    # Extra info for debugging and tests, in headers so the JSON body keeps the exact format.
    response.headers["X-Answer-Status"] = out.status
    response.headers["X-LLM-Provider"] = out.provider or "none"
    response.headers["X-Time-Seconds"] = f"{out.seconds:.2f}"
    response.headers["X-Tokens-In"] = str(tokens_in)
    response.headers["X-Tokens-Out"] = str(tokens_out)
    return AskResponse(answer=out.answer, sources=out.sources)
