# Chunking comparison (milestone M2)

22 in-book questions from `tests/tests.json`. Same book content in every row; only the cutting changes. Numbers are how often the right passage is in the top k results.

| Strategy | Chunks | Median words | Search | top 1 | top 3 | top 5 | Words in top 5 (avg) |
|---|---|---|---|---|---|---|---|
| structure | 274 | 47 | bm25 | 18/22 | 20/22 | 22/22 | 329 |
| structure | 274 | 47 | dense | 17/22 | 21/22 | 22/22 | 358 |
| structure | 274 | 47 | hybrid | 17/22 | 21/22 | 22/22 | 342 |
| fixed-200 | 77 | 200 | bm25 | 16/22 | 19/22 | 21/22 | 1000 |
| fixed-200 | 77 | 200 | dense | 11/22 | 19/22 | 20/22 | 1000 |
| fixed-200 | 77 | 200 | hybrid | 16/22 | 19/22 | 20/22 | 1000 |
| fixed-400 | 39 | 400 | bm25 | 18/22 | 22/22 | 22/22 | 2000 |
| fixed-400 | 39 | 400 | dense | 15/22 | 19/22 | 21/22 | 2000 |
| fixed-400 | 39 | 400 | hybrid | 17/22 | 21/22 | 22/22 | 2000 |

"Words in top 5" is how much text the LLM would have to read. Bigger chunks make "top 5" easier to hit, because 5 chunks of 400 words cover far more of the book.

## Misses in the top 5 (hybrid)

- structure: none
- fixed-200: T06, T15
- fixed-400: none

Fixed chunks are scored a little generously: a 400-word chunk that holds most of a table counts as a hit even though it also holds other topics, which makes the LLM's job harder and its sources less exact (one fixed chunk has no single label or type).
