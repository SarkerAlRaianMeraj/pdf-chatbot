# Machine Learning Essentials chatbot

A chatbot that answers questions using only the book *Machine Learning Essentials* (48 pages). It reads the text, tables, figures and formulas, shows where each answer came from, does the arithmetic in Python, and says "I don't know" when the book has no answer.

Built with Python and FastAPI.

## Documents

- [ARCHITECTURE.md](ARCHITECTURE.md)
- [TEST_REPORT.md](TEST_REPORT.md)
- [AI_USAGE.md](AI_USAGE.md)

Video: [demo on YouTube](https://youtu.be/JrfeCdOKOYY)

## How to run

You need Python 3.11 and a free API key from [Gemini](https://aistudio.google.com/apikey). A free [Groq](https://console.groq.com/keys) key is optional and is used as a backup.

**Windows (Command Prompt)**

```bat
git clone https://github.com/SarkerAlRaianMeraj/pdf-chatbot.git
cd pdf-chatbot
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
```

**macOS / Linux**

```bash
git clone https://github.com/SarkerAlRaianMeraj/pdf-chatbot.git
cd pdf-chatbot
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and paste your key after `GEMINI_API_KEY=`. Then:

```
python ingest/build_index.py
uvicorn app.main:app
```

`build_index.py` is needed once. It downloads a small search model (about 130 MB) and indexes the book.

When you see `Application startup complete`, open **http://127.0.0.1:8000**.

Each answer can take a few seconds on the free plans.

You do not need the PDF to run the chatbot: the extracted content is already in `data/`.

## The API

`POST /ask`

```json
{"question": "Loan tree: income above 40k, debt ratio 0.5. Approve?"}
```

returns

```json
{
  "answer": "No. ... the loan is rejected.",
  "sources": [
    {"section": "7.1 Decision Trees", "page": 33, "type": "figure", "label": "Figure 7.1.1"}
  ]
}
```

`page` is the PDF page (1 to 48). If the book has no answer, `sources` is empty.

| Situation | Status |
|---|---|
| Empty question, or over 1000 characters | 400 |
| Missing field, wrong type or broken JSON | 422 |
| Knowledge base cannot be read, or no language model is available | 503 |
| Anything unexpected | 500 |

There is also `GET /health`, `GET /stats`, and interactive API docs at `/docs`.

## How it works

1. **Extract** the book into 274 labelled pieces ("chunks").
2. **Search** for the 5 chunks that best match the question.
3. **Answer** with an LLM that may use only those 5 chunks.
4. **Cite** the section and page from the chunk's own record.

## Main choices

### Tables
Tables are extracted with PyMuPDF, using the position of each piece of text, and saved as Markdown, so rows and columns stay together. Each table is one chunk with its number, caption, section and page. Four tables came out wrong and were fixed by hand (Tables 4.4.1, 5.3.1, 7.3.1 and A.1.1). The fixes and reasons are in `data/manual_fixes.json`.

### Figures
The figures are drawn into the page, not stored as images, so each one is cropped from the page as a picture. A vision model (Claude) read each of the 18 crops once and wrote a description with the exact values, such as every branch of the loan decision tree. The descriptions are saved in `data/figures.json`, so you do not need a vision model to run the tool.

### Chunks
The book is built from small labelled pieces, so I cut it along those: one chunk per definition, table, figure, worked example, summary or box. Plain paragraphs are joined up to 250 words. The median chunk is 47 words. No table, formula or worked example is cut in half.

I compared this with fixed-size chunks on 22 questions:

| Chunking | Correct chunk found in top 5 | Words the LLM has to read |
|---|---|---|
| By structure (used) | 22/22 | about 340 |
| Fixed 200 words | 20/22 | 1000 |
| Fixed 400 words | 22/22 | 2000 |

### Search
Two searches are combined:

- **Keyword search (BM25)** is good at exact terms such as "lasso" or "AUC".
- **Meaning search** (`bge-small-en-v1.5` embeddings in FAISS) finds the right chunk when the question uses different words.

Their rankings are merged with Reciprocal Rank Fusion. If a question names a table or figure ("Table 3.5.1"), that one is fetched directly.

### Saying "I don't know"
There are two guards. If both search scores are low, the question is off-topic and the LLM is not called at all. Otherwise the LLM is told to say it does not know when the chunks do not answer the question. If a question assumes something false, it says what the book really says.

### Maths
The LLM never does the arithmetic. It returns the book's formula and the numbers, and Python calculates the result with `simpleeval` (a safe calculator, not `eval`). The answer shows the working:

```
price = 40 + 2.1 × area − 1.5 × age = 40 + 2.1 × 70 − 1.5 × 5 = 179.5 thousand dollars = $179,500
```

### Sources
Section, page and label are copied from the chunk records, never from text the LLM writes, so it cannot invent a page number.

### Models
- **Main:** Gemini (`gemini-3.5-flash-lite`), free plan.
- **Backup:** Groq (`openai/gpt-oss-120b`), used if Gemini fails or hits its limit.

## Extras

- A web page with example questions
- The matching table or figure shown next to the answer
- Time taken and tokens used for each answer, with running totals

## What does not work well yet

- **It sometimes borrows numbers from the book's exercises.** "What price does the model give for a 70 m² house?" should ask for the age, but it assumes 5 years, because an exercise in the book uses a 70 m² house aged 5.
- **Heavy spelling mistakes** can make it answer "I don't know" ("wat is data leekage??").
- **Rearranging a formula** occasionally goes wrong. Asked for a house's age from its price, it once answered -20 years instead of 20.
- **The Groq backup is weaker** at following the rules than Gemini. It once used a rounded number from the book instead of the exact one.
- **Answers can differ slightly** between runs, even for the same question.
- **Free plans have limits.** After many questions in a short time you may get a 503; wait a minute and try again.
- **The working can be long** and sometimes shows variable names or odd units.

## Tests

```
python -m pytest              # 66 fast tests, no API key needed
python tests/run_eval.py      # 31 real questions, needs your API key
```

In the run on 10 December 2026, all 31 questions passed. Full results are in [TEST_REPORT.md](TEST_REPORT.md).

## Project layout

```
app/       the API, search, answering, maths and the web page
ingest/    turns the PDF into chunks and builds the search index
data/      chunks, figure descriptions, table and figure images
tests/     unit tests, test questions and scoring scripts
notes/     working notes and results
```

To rebuild the knowledge base from the book, put the PDF in `data/raw/Machine_Learning_Essentials.pdf` and run `python ingest/build_kb.py`, then `python ingest/build_index.py`.
