# AI usage log

## 8 Dec 2026 — Milestone M1: clean knowledge base (Claude, in the project thread)

**What the AI wrote**
- `ingest/layout.py`, `textclean.py`, `extract_text.py`, `extract_tables.py`, `extract_figures.py`, `build_kb.py`, `check_kb.py`, `review_kb.py`.
- The 18 figure descriptions in `data/figures.json`. Claude looked at each 200 DPI crop once and wrote down every value it could read (axis ranges, legend entries, tree splits). This replaces the one-time Gemini vision call in DESIGN.md §4.3: same idea (a vision model reads each figure once, the text is saved and committed), and no API key was needed. `checked_by_hand` stays `false` until a person compares each description with its PNG.
- The 4 hand table fixes in `data/manual_fixes.json`, and the clean one-line forms of the 4 numbered formulas and 3 worked examples.

**Ideas tried and dropped**
- pdfplumber for tables (DESIGN.md §4.2). On these borderless LaTeX tables it cut words in half ("Are | a (m2)", "Naïve B"). Each cell is its own text line in PyMuPDF, so the grid is rebuilt from line positions instead. pdfplumber is still in requirements in case a later step needs it.
- A word list built from the raw page text to fix line-break hyphens. It learned fake words like "con" and "trastive" from the split itself, so "contrastive" came out as "con-trastive". Fixed by leaving out the pieces next to a line-break hyphen.

**Mistakes caught**
- Figure and table sections: LaTeX floats some figures onto the next section's page (Figure 3.4.1 sat under 3.5, Figure 5.3.1 under 5.4). The section now comes from the label number (Figure 3.4.1 → 3.4).
- Caption cleaning cut "Figure 5.5.1." at the first dot and left "5.1." in the caption.
- Key Idea boxes have an orange frame, not the blue one, so they were first read as plain paragraphs and cut in half.
- Definition titles with brackets inside, like "(Gaussian (normal) distribution)", broke the title pattern.

## 8 Dec 2026 — Milestone M2: hybrid search (Claude, in the project thread)

**What the AI wrote**
- `app/kb.py`, `app/search.py`, `ingest/build_index.py`, `tests/eval_search.py`, `tests/compare_chunking.py`, `tests/test_search.py`, `notes/search.md`.
- 7 new test questions (T21-T27) in `tests/tests.json`, with answers checked against the chunks.

**Gaps and mistakes caught**
- The test set had only 3 maths and 2 not-in-book questions; the task asks for at least 4 of each. Added 7 questions.
- The gate needs scores from the real bge model, which could not be downloaded in Claude's sandbox. The search code and evaluation scripts were tested there with a word-count stand-in model; the real numbers come from running the scripts on the Windows laptop.
- First version of the chunking comparison only counted hits. Bigger chunks hit "top 5" more easily just because 5 big chunks cover more of the book, so a "words in top 5" column was added to make the comparison fair.

## 8 Dec 2026 — M2 run on the laptop (Claude Code)
- Installed faiss-cpu, sentence-transformers and pytest, built `data/index.faiss` (274 x 384) and ran `eval_search.py`, `compare_chunking.py` and `test_search.py` (7 passed).
- **Rejected AI suggestion:** the eval script's auto-picked gate limits (0.712 / 9.60). They blocked all 5 off-topic test questions but left a 0.24 BM25 margin above a real in-book question (T01). Kept 0.70 / 9.0 (4 of 5 blocked, all in-book pass). Reasons in `notes/search.md`.

## 8 Dec 2026 — Milestone M3: answers, maths and the API (Claude Code)

**What the AI wrote**
- `app/config.py`, `app/llm.py`, `app/answer.py` (prompt and flow), `app/maths.py`, `app/schemas.py`, `app/main.py`.
- `tests/test_maths.py`, `tests/test_api.py` (fake search and fake LLM, so no key needed), `tests/run_eval.py` (real API, real LLM).
- Mr. X's 4 questions from the task PDF, word for word, as T28-T31 (the older T06/T10/T14/T19 ask the same facts in other words).

**Decisions**
- Maths: the LLM returns named steps (`price = 40 + 2.1*area - 1.5*age`) and writes the answer with `{price}` placeholders; Python (simpleeval) computes and fills them in, and adds the working. One LLM call instead of the two in DESIGN.md §6.2, which matters on free plans.
- Main model `gemini-3.5-flash-lite`, backup Groq `openai/gpt-oss-120b`. `gemini-2.5-flash` is closed to new keys, and `gemini-3.5-flash` allows only 20 requests a day for free. Flash-Lite scored 29/31 against Groq's 27/31 and followed the rules better.
- Extra info (answer status, which LLM) goes in response headers, so the JSON body keeps the exact task format.

**Mistakes caught**: see `notes/mistakes.md` (8 entries, 3 of them in the AI's own code).

**Rejected**
- Tuning the prompt until every test passed. After the false-premise fix, the remaining failures change from run to run, so more tuning would only fit our 31 questions.
