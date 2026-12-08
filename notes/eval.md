# Answer evaluation (milestone M3)

31 questions from `tests/tests.json`, sent through the real `POST /ask` (real search and real LLM). Rules for a pass are at the top of `tests/run_eval.py`.

| Type | Passed |
|---|---|
| text | 5/5 |
| table | 6/6 |
| figure | 6/6 |
| maths | 6/6 |
| not-in-book | 5/5 |
| false-premise | 3/3 |
| **all** | **31/31 (100%)** |

| ID | Type | Result | Status | LLM | Seconds | Problems |
|---|---|---|---|---|---|---|
| T01 | text | pass | answered | gemini | 9.8 |  |
| T02 | text | pass | answered | gemini | 7.0 |  |
| T03 | text | pass | answered | gemini | 1.4 |  |
| T04 | text | pass | answered | gemini | 1.1 |  |
| T05 | text | pass | answered | gemini | 6.6 |  |
| T06 | table | pass | answered | gemini | 1.4 |  |
| T07 | table | pass | answered | gemini | 10.3 |  |
| T08 | table | pass | answered | gemini | 0.9 |  |
| T09 | table | pass | answered | gemini | 2.0 |  |
| T10 | figure | pass | answered | gemini | 5.1 |  |
| T11 | figure | pass | answered | gemini | 1.3 |  |
| T12 | figure | pass | answered | gemini | 1.6 |  |
| T13 | figure | pass | answered | gemini | 14.6 |  |
| T14 | maths | pass | needs_maths | gemini | 7.6 |  |
| T15 | maths | pass | needs_maths | gemini | 4.3 |  |
| T16 | maths | pass | needs_maths | gemini | 1.8 |  |
| T17 | not-in-book | pass | gate | none | 0.0 |  |
| T18 | not-in-book | pass | gate | none | 0.0 |  |
| T19 | false-premise | pass | answered | gemini | 0.8 |  |
| T20 | false-premise | pass | answered | gemini | 3.0 |  |
| T21 | table | pass | answered | gemini | 6.0 |  |
| T22 | figure | pass | answered | gemini | 9.8 |  |
| T23 | maths | pass | needs_maths | gemini | 10.1 |  |
| T24 | maths | pass | answered | gemini | 11.8 |  |
| T25 | not-in-book | pass | gate | none | 0.0 |  |
| T26 | not-in-book | pass | not_found | gemini | 7.6 |  |
| T27 | not-in-book | pass | gate | none | 0.0 |  |
| T28 | table | pass | answered | gemini | 7.5 |  |
| T29 | figure | pass | answered | gemini | 6.5 |  |
| T30 | maths | pass | needs_maths | gemini | 9.5 |  |
| T31 | false-premise | pass | answered | gemini | 5.0 |  |

Full answers and sources: `tests/eval_results.json`.

## Score history
| Run | Date | Main LLM | Score | What changed before it |
|---|---|---|---|---|
| 1 | 8 Dec 2026 | gemini-3.5-flash (ran out after 20 requests; Groq took over) | 25/31 | first version |
| 2 | 8 Dec 2026 | Groq (Gemini quota used up) | 10/31 | quota "rest" bug: every question got 503 (notes/mistakes.md #6) |
| 3 | 8 Dec 2026 | Groq | 27/31 | quota bug fixed, number display fixed, prompt: exact model numbers, full dollars |
| 4 | 8 Dec 2026 | gemini-3.5-flash-lite | 29/31 | same code, Flash-Lite as main |
| 5 | 8 Dec 2026 | gemini-3.5-flash-lite (+3 by Groq) | **31/31** | prompt: worked-example exercises are answerable, check false premise before not_found; T07 grader fix |
| 6 | 9 Dec 2026 | gemini-3.5-flash-lite (all 31) | **31/31** | dollar amounts always shown with one "$" and no repeated line in the working; prompt rule 3 now requires naming the alternative (T31 names lasso) |
| 7 | 9 Dec 2026 | gemini-3.5-flash-lite (all 31) | **31/31** | shorter maths working: the "× 1000" step joins the thousands line (one line, like the task's example); no "factor"/"ratio" units; a "Result:" line when the sentence gives no number. After this run, near-miss placeholder names are matched and an unknown one no longer shows "?"; the 6 maths questions were rerun with that code: 6/6 |

Answers vary a little between runs even at temperature 0 (notes/mistakes.md #7). In repeat runs of the trick questions, T19 and T31 each failed once. So read 31/31 as "about 29 to 31 out of 31", not as a guarantee.
