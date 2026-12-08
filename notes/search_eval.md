# Search evaluation (milestone M2)

Model: `BAAI/bge-small-en-v1.5` + BM25, fused with RRF (k = 60). 274 chunks, 26 in-book and 5 not-in-book questions from `tests/tests.json`. No LLM is used here.

## 1. Is the right chunk found? (in-book questions)

| Method | top 1 | top 3 | top 5 |
|---|---|---|---|
| bm25 | 20/26 (77%) | 24/26 (92%) | 26/26 (100%) |
| dense | 19/26 (73%) | 25/26 (96%) | 26/26 (100%) |
| hybrid | 19/26 (73%) | 25/26 (96%) | 26/26 (100%) |

## 2. Per question

| ID | Type | BM25 rank | Dense rank | Hybrid rank | Best dense | Best BM25 | Right chunk |
|---|---|---|---|---|---|---|---|
| T01 | text | 2 | 1 | 2 | 0.847 | 9.84 | def_5.1.2 |
| T02 | text | 1 | 1 | 1 | 0.884 | 23.77 | def_6.2.2 |
| T03 | text | 1 | 1 | 1 | 0.842 | 13.36 | def_6.1.2 |
| T04 | text | 1 | 1 | 1 | 0.786 | 14.46 | def_8.3.1 |
| T05 | text | 1 | 1 | 1 | 0.862 | 19.73 | term_residual_connection |
| T06 | table | 1 | 1 | 1 | 0.745 | 16.38 | tbl_A.1.1 |
| T07 | table | 1 | 1 | 1 | 0.861 | 44.42 | tbl_3.5.1 |
| T08 | table | 1 | 3 | 2 | 0.654 | 40.39 | tbl_8.2.1 |
| T09 | table | 1 | 1 | 1 | 0.763 | 19.02 | tbl_6.1.1 |
| T10 | figure | 1 | 1 | 1 | 0.744 | 18.26 | fig_7.1.1 |
| T11 | figure | 1 | 2 | 1 | 0.763 | 27.63 | fig_5.3.1 |
| T12 | figure | 1 | 1 | 1 | 0.730 | 24.61 | fig_3.2.1 |
| T13 | figure | 1 | 1 | 1 | 0.775 | 26.19 | fig_8.1.1 |
| T14 | maths | 1 | 1 | 1 | 0.747 | 68.03 | ex_reading_a_fitted_model |
| T15 | maths | 4 | 5 | 4 | 0.786 | 45.58 | tbl_5.3.2 |
| T16 | maths | 1 | 1 | 1 | 0.815 | 50.67 | ex_a_medical_test |
| T17 | not-in-book | | | | 0.647 | 6.42 | (none; top hit tbl_7.2.1) |
| T18 | not-in-book | | | | 0.692 | 6.80 | (none; top hit fig_1.5.1) |
| T19 | false-premise | 2 | 2 | 2 | 0.831 | 23.79 | tbl_3.5.1 |
| T20 | false-premise | 1 | 2 | 1 | 0.727 | 15.69 | tbl_7.2.1 |
| T21 | table | 4 | 1 | 2 | 0.780 | 13.37 | tbl_7.3.1 |
| T22 | figure | 1 | 1 | 1 | 0.837 | 36.19 | fig_6.1.1 |
| T23 | maths | 1 | 1 | 1 | 0.855 | 72.94 | ex_interpreting_a_credit_model |
| T24 | maths | 1 | 1 | 1 | 0.836 | 37.66 | ex_from_scores_to_probabilities |
| T25 | not-in-book | | | | 0.661 | 8.39 | (none; top hit term_support_vectors) |
| T26 | not-in-book | | | | 0.697 | 9.36 | (none; top hit term_perceptron) |
| T27 | not-in-book | | | | 0.453 | 0.00 | (none; top hit term_layer) |
| T28 | table | 1 | 1 | 1 | 0.727 | 17.61 | tbl_A.1.1 |
| T29 | figure | 1 | 1 | 1 | 0.793 | 61.71 | fig_7.1.1 |
| T30 | maths | 3 | 2 | 3 | 0.708 | 37.37 | ex_reading_a_fitted_model |
| T31 | false-premise | 2 | 2 | 2 | 0.824 | 23.79 | tbl_3.5.1 |

## 3. The "I don't know" gate

Lowest best-dense score of any in-book question: 0.654. Lowest best-BM25 score: 9.84.
Not-in-book best-dense scores: T17 0.647, T18 0.692, T25 0.661, T26 0.697, T27 0.453.
Not-in-book best-BM25 scores: T17 6.42, T18 6.80, T25 8.39, T26 9.36, T27 0.00.

Suggested limits: **MIN_DENSE = 0.702**, **MIN_BM25 = 9.60**. With these, 0 in-book questions are blocked and 5 of 5 not-in-book questions are stopped before the LLM.
Limits in use now (app/search.py or .env): MIN_DENSE = 0.7, MIN_BM25 = 9.0.

The gate only catches questions that are clearly off-topic. A question close to the book's topics (for example who invented the perceptron) still gets through, and the LLM must then say the book does not answer it.
