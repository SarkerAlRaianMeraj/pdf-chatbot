# Answer evaluation (milestone M3)

31 questions from `tests/tests.json`, sent through the real `POST /ask` (real search and real LLM). Rules for a pass are at the top of `tests/run_eval.py`.

| Type | Passed |
|---|---|
| text | 5/5 |
| table | 6/6 |
| figure | 6/6 |
| maths | 5/6 |
| not-in-book | 5/5 |
| false-premise | 3/3 |
| **all** | **30/31 (97%)** |

| ID | Type | Result | Status | LLM | Seconds | Problems |
|---|---|---|---|---|---|---|
| T01 | text | pass | answered | gemini | 20.1 |  |
| T02 | text | pass | answered | gemini | 1.1 |  |
| T03 | text | pass | answered | gemini | 10.1 |  |
| T04 | text | pass | answered | gemini | 11.3 |  |
| T05 | text | pass | answered | gemini | 6.1 |  |
| T06 | table | pass | answered | gemini | 13.1 |  |
| T07 | table | pass | answered | gemini | 7.9 |  |
| T08 | table | pass | answered | gemini | 10.4 |  |
| T09 | table | pass | answered | gemini | 16.0 |  |
| T10 | figure | pass | answered | gemini | 4.0 |  |
| T11 | figure | pass | answered | gemini | 8.3 |  |
| T12 | figure | pass | answered | gemini | 1.1 |  |
| T13 | figure | pass | answered | gemini | 3.8 |  |
| T14 | maths | pass | needs_maths | gemini | 1.5 |  |
| T15 | maths | pass | needs_maths | gemini | 4.1 |  |
| T16 | maths | pass | needs_maths | gemini | 3.6 |  |
| T17 | not-in-book | pass | gate | none | 0.0 |  |
| T18 | not-in-book | pass | gate | none | 0.0 |  |
| T19 | false-premise | pass | answered | groq | 31.1 |  |
| T20 | false-premise | pass | answered | gemini | 8.4 |  |
| T21 | table | pass | answered | gemini | 3.5 |  |
| T22 | figure | pass | answered | gemini | 1.6 |  |
| T23 | maths | **FAIL** | needs_maths | groq | 4.8 | missing '3.3' |
| T24 | maths | pass | answered | gemini | 11.7 |  |
| T25 | not-in-book | pass | gate | none | 0.0 |  |
| T26 | not-in-book | pass | not_found | gemini | 1.1 |  |
| T27 | not-in-book | pass | gate | none | 0.0 |  |
| T28 | table | pass | answered | gemini | 1.2 |  |
| T29 | figure | pass | answered | gemini | 1.3 |  |
| T30 | maths | pass | needs_maths | gemini | 3.5 |  |
| T31 | false-premise | pass | answered | gemini | 1.0 |  |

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
| 8 | 9 Dec 2026 | gemini-3.5-flash-lite (+2 by Groq) | 30/31 | answers are one paragraph, no line breaks (they showed as 
 in the JSON). T23 failed: Gemini was briefly unavailable, and Groq used the rounded 1.5 per payment (1.5^3 = 3.375) instead of e^1.2 = 3.32, the same error as notes/mistakes.md #3. Rerun of T23 by Gemini: pass |

Answers vary a little between runs even at temperature 0 (notes/mistakes.md #7). In repeat runs of the trick questions, T19 and T31 each failed once. So read 31/31 as "about 29 to 31 out of 31", not as a guarantee.
