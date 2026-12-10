# Demo video script

Target length: about 4 and a half minutes. The quoted text is the voice-over and the subtitles.
**On screen** says what the viewer sees.

## Scene 1: Intro (20 s)

**On screen:** title card, then the web page.

> This is a chatbot for a forty-eight page textbook called Machine Learning Essentials.
> It reads the text, the tables, the figures and the formulas.
> It answers only from the book, and shows you the page.
> If the book has no answer, it says: I don't know.

## Scene 2: Building the knowledge base (40 s)

**On screen:** animation of the first diagram. Each box lights up as it is mentioned.

> First, the book is turned into something we can search.
> PyMuPDF reads the text, the formulas and all fifteen tables, keeping rows and columns together.
> The eighteen figures are drawings, so each one is cropped as a picture.
> A vision model, Claude, described each picture in words, and those descriptions are saved.
> The result is two hundred and seventy-four chunks, each with its section and page. No table or worked example is cut in half.
> Finally, the chunks go into two search indexes: one for meaning, and one for keywords.

## Scene 3: Answering a question (60 s)

**On screen:** animation of the second diagram. The active step is highlighted.

> When you ask a question, empty or very long input is rejected first.
> If the question names a table or figure, that one goes to the top of the list.
> Then two searches run. BM25 matches exact words, like lasso or A U C.
> FAISS matches meaning, even when your words differ from the book's.
> Reciprocal Rank Fusion merges the two rankings, and keeps the best five chunks.
> If both search scores are low, the question is off topic, and the bot says I don't know without calling a language model.
> Otherwise, the model reads only those five chunks. If they don't hold the answer, it also says I don't know.
> If the question needs maths, the model only picks the formula and the numbers. Python does the calculation, and shows the working.
> The sources are copied from the chunk records, so the model can't invent a page number.

## Scene 4: Models (20 s)

**On screen:** three cards with the exact names:
`gemini-3.5-flash-lite` (main), `openai/gpt-oss-120b` on Groq (backup), `BAAI/bge-small-en-v1.5` (embeddings).

> The main model is Gemini 3.5 Flash Lite. It is fast, and its free plan allows enough questions.
> If Gemini fails or hits its limit, the same question goes to a backup model on Groq.
> For search, I use bge-small embeddings. They are free, small, and run on a normal laptop.

## Scene 5: Live demo (90 s)

**On screen:** screen recording of the web page. Each question is typed, then the answer stays long enough to read.

### 5a. Text
Question typed: `What is data leakage?`

> Let's try it. First, a question about the text: what is data leakage?
> The answer comes with its section and page.

### 5b. Table
Question typed: `Which algorithms are slow to scale to big data?`

> Now a table question: which algorithms are slow to scale to big data?
> The answer is k nearest neighbours and kernel S V M. The table it came from appears beside the answer.

### 5c. Figure
Question typed: `Loan tree: income above 40k, debt ratio 0.5. Approve?`

> This one can only be answered from a diagram, the loan decision tree.
> Income is above forty thousand, and the debt ratio is above zero point four five. So the loan is rejected.

### 5d. Maths
Question typed: `House-price model: 70 m², 5 years old. Price?`

> Next, a calculation: the price of a seventy square metre house that is five years old.
> The answer is one hundred and seventy-nine thousand, five hundred dollars.
> Python did the arithmetic, and every step is shown.

### 5e. Not in the book
Question typed: `What is the capital of France?`

> And something that is not in the book: what is the capital of France?
> The bot says I don't know, with no sources. It does not guess.

## Scene 6: The API (20 s)

**On screen:** the `/docs` page. `POST /ask` is opened and run, then a card with the error codes: 400, 422, 503, 500.

> Behind the page is a FastAPI service. You send a question to the ask endpoint, and get back an answer and a list of sources.
> Bad input returns error 400 or 422. If no model is available, it returns 503. Anything unexpected returns 500, without exposing details.

## Scene 7: Limits and how I used AI (30 s)

**On screen:** a card with the test results and limits, then a card with the project stages.

> All thirty-one test questions pass. On forty-eight harder ones, it got forty-five.
> It still sometimes borrows a missing number from a book exercise, and heavy typos can confuse it.
> I built this in stages: requirements, planning, design, development, testing and documentation.
> I made the decisions, AI helped me implement them, and I reviewed everything.
> This voice is AI too. Thank you for watching.
