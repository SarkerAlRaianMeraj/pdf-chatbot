# Search notes (milestone M2)

## How to run
```
python ingest/build_index.py        # embeds the 274 chunks -> data/index.faiss (+ index_info.json)
python -m app.search "Does ridge set weights to zero?"   # try one question
python tests/eval_search.py         # is the right chunk in the top 1/3/5? picks the gate limits
python tests/compare_chunking.py    # structure chunks vs fixed 200 / 400 word chunks
python -m pytest tests/test_search.py -q                 # fast checks, no model download
```
Results are written to `notes/search_eval.md` and `notes/chunking_compare.md`.

## What happens to a question (app/search.py)
1. **Label shortcut.** "Table 3.5.1" or "Figure 7.1.1" (also "Fig. 7.1.1") in the question puts that record first. Why: when a user names a label, there is no doubt which chunk they mean, so we should not leave it to a similarity score.
2. **BM25 keyword search**, top 20. Why: the book is full of exact terms (lasso, ROC, AUC, tanh, 40k). Keyword search is very good at these. Common words like "what", "is", "the" are dropped so they do not create fake matches.
3. **FAISS meaning search** with `BAAI/bge-small-en-v1.5`, top 20. Why: it finds the right chunk when the question uses different words from the book ("slow to scale to big data" vs "scales poorly"). bge-small is free, runs on a normal laptop CPU, is about 130 MB and ranks well on retrieval benchmarks for its size. The question gets bge's search prefix; the chunks do not (that is how bge is meant to be used). `IndexFlatIP` = exact search; with 274 chunks no approximate index is needed.
4. **Reciprocal Rank Fusion (RRF)**: each chunk gets 1/(60 + its rank) from each list, added up; keep the top 5. Why: BM25 scores and cosine scores are on different scales, so we cannot just add them. RRF only uses the ranks, needs no tuning, and a chunk that both methods like rises to the top. 60 is the standard constant from the original RRF paper.
5. **Confidence gate**: if no label was named, and the best meaning score is below `MIN_DENSE`, and the best keyword score is below `MIN_BM25`, the answer is "I don't know" with `sources = []`, and the LLM is not called. Why: it is the cheapest way to stop the bot inventing answers for off-topic questions. Both limits were set from the test scores (`tests/eval_search.py`) and can be changed in `.env` (`SEARCH_MIN_DENSE`, `SEARCH_MIN_BM25`).

The gate is a first filter only. A question close to the book (e.g. "Who invented the perceptron?") passes it, because the book does talk about the perceptron. The LLM prompt must then say the book does not answer it. That is by design: a stricter gate would start blocking real questions.

## Why top 5
With chunks of ~47 words (median), 5 chunks is about 300-350 words of context: enough to hold the answer plus a neighbour (e.g. a table and the definition next to it), small enough that the LLM is not distracted.

## Tests added in M2
`tests/tests.json` went from 20 to 27 questions. The task asks for at least 4 per type, and maths (3) and not-in-book (2) were short. Added: 1 table (T21), 1 figure (T22), 2 maths (T23 credit odds, T24 softmax) and 3 not-in-book (T25 word2vec, T26 who invented the perceptron, T27 an off-topic question). Now: 5 text, 5 table, 5 figure, 5 maths, 5 not-in-book, 2 false-premise.

## BM25 alone (measured 8 Dec, before the embedding model was run)
Right chunk in top 1 for 18/22 in-book questions, top 3 for 20/22, top 5 for 22/22. The slowest finds were T15 (fraud precision/recall -> Table 5.3.2, rank 4) and T21 (SVM kernel degree -> Table 7.3.1, rank 4).

## Results with the real model (measured 8 Dec, Windows laptop)
Full tables: `notes/search_eval.md` and `notes/chunking_compare.md`.

| Method | top 1 | top 3 | top 5 |
|---|---|---|---|
| BM25 | 18/22 | 20/22 | 22/22 |
| Dense (bge-small) | 17/22 | 21/22 | 22/22 |
| Hybrid (RRF) | 17/22 | 21/22 | **22/22 (100%)** |

- The M2 exit check (right chunk in the top 5 for at least 90%) is met: 100%. Mr. X's 4 questions (T06, T07, T10, T14) are all rank 1.
- Hybrid is not better than either method alone on this small set. It is the safest choice: it never drops below the better of the two in top 5, and each method covers the other's weak spot (T21 is BM25 rank 4 but dense rank 1; T08 is dense rank 3 but BM25 rank 1).
- Slowest find: T15 (fraud precision/recall, Table 5.3.2), hybrid rank 4. It is still inside the top 5, so the LLM sees it.

## Gate limits: why 0.70 and 9.0
`eval_search.py` suggests MIN_DENSE = 0.712 and MIN_BM25 = 9.60, which would block all 5 not-in-book questions. **We kept 0.70 and 9.0** because the suggestion is fitted to only 5 off-topic questions and leaves almost no safety margin:
- The lowest in-book BM25 score is 9.84 (T01), only 0.24 above 9.60. A slightly differently worded real question would be blocked, and a wrongly blocked in-book question is worse than an off-topic one reaching the LLM.
- With 0.70 / 9.0, all 22 in-book questions pass and 4 of 5 not-in-book questions are stopped (T17, T18, T25, T27).
- T26 ("Who invented the perceptron?") passes on BM25 (9.36). That is expected (see above): the book talks about the perceptron but does not say who invented it, so the LLM prompt must answer "I don't know".
- These limits are noisy, so we treat the gate as a cheap first filter only. The answer prompt is the real guard.

## Chunk size: structure vs fixed 200 / 400 words
| Strategy | Chunks | Hybrid top 1 / 3 / 5 | Words the LLM reads (top 5) |
|---|---|---|---|
| Structure (ours) | 274 | 17 / 21 / 22 | 342 |
| Fixed 200 words | 77 | 16 / 19 / 20 | 1000 |
| Fixed 400 words | 39 | 17 / 21 / 22 | 2000 |

Structure chunks match the best hit rate with about 1/6 of the text, and each chunk has one page, type and label, so sources are exact. Fixed 200-word chunks miss T06 (Mr. X's Table A.1.1) and T15. Fixed 400 only ties because 5 chunks of 400 words cover a large part of the 48-page book.

## Rerun with Mr. X's 4 questions added (8 Dec, 26 in-book questions)
Hybrid: top 1 19/26, top 3 25/26, **top 5 26/26 (100%)**. Mr. X's new questions: T28 (Table A.1.1) rank 1, T29 (Figure 7.1.1) rank 1, T30 (house-price example) rank 3, T31 (Table 3.5.1) rank 2. The gate limits 0.70 / 9.0 still let every in-book question through.
