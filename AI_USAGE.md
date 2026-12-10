# How I used AI

I made the vital decisions myself. I used AI (Claude) to help me implement them, and I reviewed everything it produced, in planning, design and development.

## How I worked (SDLC)

I built the project in stages and used AI as a helper in each one:

1. **Requirements:** I made an SRS (requirements document) from the task PDF, with AI help.
2. **Planning:** a roadmap with milestones: knowledge base, search, answering, API, tests and docs.
3. **Design:** a design doc for modules, data formats, prompts and API error codes.
4. **Development:** the knowledge base, then hybrid search, then answering and maths, then FastAPI.
5. **Testing:** unit tests plus a set of 31 real questions.
6. **Documentation:** README, ARCHITECTURE, TEST_REPORT and this file.

## Tools

| Tool | What I used it for |
|---|---|
| Claude (chat) | Planning, design and reading the textbook |
| Claude Code (VS Code) | Helping write and debug the code |
| Claude vision | Writing the 18 figure descriptions, once. I checked them against the pictures. |
| Claude Code, edge-tts and Manim | Making the demo video. The voice is AI-generated. |

Gemini (`gemini-3.5-flash-lite`) and Groq are the chatbot's own LLMs, not tools I built it with.

## My main decisions

| Decision | Why |
|---|---|
| A hand-checked, labelled knowledge base before any search code | Answers can only be as good as the chunks |
| Chunks follow the book's structure, not fixed sizes | No table, formula or worked example is cut in half |
| Hybrid search (BM25 + embeddings), no LangChain | Simple and easy to explain |
| Python does the maths, not the LLM | The LLM can get arithmetic wrong |
| Sources come from the chunk records, not from the LLM | It cannot invent a page number |
| Only free tools, with a Groq backup | No cost, and it keeps working if Gemini hits its limit |

## AI ideas I turned down or changed

| AI suggestion | My decision | Why |
|---|---|---|
| Build in Colab first, then move to VS Code | Rejected | Moving code wastes time and adds bugs, and no GPU is needed |
| Cite the printed page number | Rejected | The task needs the PDF page (1 to 48) |
| MiniLM + ChromaDB for search | Changed to bge-small + FAISS | Better matches, and simpler to set up |
| Gemini vision to describe the figures | Changed to Claude | No API key was needed |

## Who did what

Claude wrote the code. I made the main decisions, tested the tool and asked for changes. Three examples:

1. **A web page that shows the table or figure next to the answer.** I chose this from the bonus list.
2. **Both page numbers on the web page.** The book's printed number is different from the PDF page, so I asked for both.
3. **Fixes after a hard test.** I asked for the test. It showed the bot guessing missing numbers and failing some trick "why" questions, and I had both fixed.

I reviewed and checked the whole codebase. I know which part does what, and I use that to make changes and fix things.

## AI mistakes I caught

| Mistake | How I found it |
|---|---|
| The AI said it followed its own plan for reading the textbook, but it had skipped parts | I asked, it admitted this, and we redid it |
| pdfplumber split words inside tables, so we switched to PyMuPDF. 4 tables still needed fixes (`data/manual_fixes.json`). | Checking the tables by eye |
| Files opened without UTF-8 encoding crashed on Windows | Running it on my laptop |
| The working showed `0.1 × 0.95 = 0.1`, because the AI's code rounded too much | Running the test questions |
| The AI's code for API limits paused both models, so 21 questions in a row failed | Running the test questions |
| The AI wrote in the docs that tables are read with pdfplumber, but the code uses PyMuPDF | Having the docs checked against the code |
| The SRS showed the AI's own choices as if they were NidusLab's rules | I asked for a full recheck of the SRS against the task PDF |

## How I checked the AI's work

I read every plan and design doc before building. I reviewed the code changes, ran the tests on my laptop, and checked the knowledge base and figure descriptions by eye.
