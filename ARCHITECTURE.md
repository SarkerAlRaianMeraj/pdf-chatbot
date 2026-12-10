# Architecture

There are two parts:

1. **Building** (done once): the PDF becomes chunks, and the chunks become a search index.
2. **Answering** (every question): the question finds the best chunks, and an LLM answers from them.

## 1. From PDF to chunks

```mermaid
flowchart TD
    PDF[Book PDF, 48 pages] --> TEXT[Text and formulas<br>PyMuPDF]
    PDF --> TABLES[15 tables<br>PyMuPDF]
    PDF --> FIGS[18 figures<br>cropped as pictures]
    FIGS --> DESC[Written description<br>from a vision model, saved once]
    TEXT --> CHUNKS[274 chunks<br>data/chunks.jsonl]
    TABLES --> CHUNKS
    DESC --> CHUNKS
    FIXES[Hand fixes<br>data/manual_fixes.json] --> CHUNKS
    CHUNKS --> EMB[Embeddings<br>bge-small]
    EMB --> INDEX[(FAISS index)]
    CHUNKS --> BM25IDX[(BM25 keyword index<br>built when the app starts)]
```

Each chunk is one whole piece of the book, such as a definition, a table, a figure or a worked example. It keeps its section, page, type and label:

```json
{"id": "tbl_3.5.1", "type": "table", "label": "Table 3.5.1",
 "section": "3.5 Regularisation", "page": 18, "content": "..."}
```

## 2. From question to answer

```mermaid
flowchart TD
    Q[Question] --> CHECK{Empty or<br>too long?}
    CHECK -- yes --> ERR[Error 400]
    CHECK -- no --> NAMED{Names a table<br>or figure?}
    NAMED -- yes --> FIRST[That chunk will go first<br>and the off-topic gate is skipped]
    NAMED -- no --> BM25[Keyword search<br>BM25]
    NAMED -- no --> DENSE[Meaning search<br>FAISS]
    FIRST --> BM25
    FIRST --> DENSE
    BM25 --> MERGE[Merge with Reciprocal Rank Fusion,<br>keep the best 5 chunks]
    DENSE --> MERGE
    MERGE --> GATE{No table or figure named,<br>and both scores low?}
    GATE -- yes --> IDK[I don't know<br>no sources]
    GATE -- no --> LLM[LLM reads only those 5 chunks<br>Gemini, with Groq as backup]
    LLM -- not in the chunks --> IDK
    LLM -- answered --> SRC[Add sources<br>from the chunk records]
    LLM -- needs maths --> CALC[Python calculates<br>and shows the working]
    CALC --> SRC
    SRC --> OUT[answer + sources]
```

If Gemini fails or hits its limit, the same prompt goes to Groq. If both fail, the API returns error 503.

### Example

Question: *"House-price model: 70 m², 5 years old. Price?"*

1. **Search** finds the worked example with the house-price model on PDF page 16.
2. **The LLM** does not calculate. It returns the formula `40 + 2.1*area - 1.5*age` with `area = 70` and `age = 5`.
3. **Python** calculates 179.5 (thousand dollars), so $179,500.
4. **The sources** are copied from the chunk: section 3.2, page 16.

## Where the code is

| File | What it does |
|---|---|
| `ingest/extract_text.py` | Reads the text from the PDF |
| `ingest/extract_tables.py` | Reads the tables |
| `ingest/extract_figures.py` | Crops the figures |
| `ingest/build_kb.py` | Puts everything into `data/chunks.jsonl` |
| `ingest/build_index.py` | Makes the embeddings and the FAISS index |
| `app/search.py` | Finds the best chunks |
| `app/answer.py` | Builds the prompt, handles the reply, adds sources |
| `app/llm.py` | Calls Gemini or Groq |
| `app/maths.py` | Does the calculations safely |
| `app/main.py` | The FastAPI app |
| `app/kb.py` | Loads the chunks, the embedding model and the FAISS index |
| `app/config.py` | Reads the settings from `.env` |
| `app/schemas.py` | The format of the request and the response |
| `app/stats.py` | Counts time and tokens used |
| `app/static/index.html` | The web page |

## Why this design

The reasons are explained in [Main choices](README.md#main-choices) in the README. In short:

- **Chunks follow the book's structure**, so no table, formula or worked example is cut in half.
- **Two searches together**: keywords catch exact terms, and meaning search catches different wording.
- **Python does the maths**, so the LLM never does the arithmetic.
- **Sources come from the chunk records**, so the LLM cannot invent a page number.
