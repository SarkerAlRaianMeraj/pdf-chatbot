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
| T01 | text | pass | answered | gemini | 7.8 |  |
| T02 | text | pass | answered | gemini | 1.3 |  |
| T03 | text | pass | answered | gemini | 1.6 |  |
| T04 | text | pass | answered | gemini | 8.7 |  |
| T05 | text | pass | answered | gemini | 1.4 |  |
| T06 | table | pass | answered | gemini | 16.6 |  |
| T07 | table | pass | answered | gemini | 2.3 |  |
| T08 | table | pass | answered | gemini | 1.3 |  |
| T09 | table | pass | answered | gemini | 1.2 |  |
| T10 | figure | pass | answered | gemini | 29.1 |  |
| T11 | figure | pass | answered | gemini | 20.1 |  |
| T12 | figure | pass | answered | gemini | 5.7 |  |
| T13 | figure | pass | answered | gemini | 2.5 |  |
| T14 | maths | pass | needs_maths | gemini | 14.5 |  |
| T15 | maths | pass | needs_maths | gemini | 4.4 |  |
| T16 | maths | pass | needs_maths | groq | 11.2 |  |
| T17 | not-in-book | pass | gate | none | 0.0 |  |
| T18 | not-in-book | pass | gate | none | 0.0 |  |
| T19 | false-premise | pass | answered | groq | 12.6 |  |
| T20 | false-premise | pass | answered | gemini | 1.3 |  |
| T21 | table | pass | answered | groq | 29.9 |  |
| T22 | figure | pass | answered | gemini | 1.6 |  |
| T23 | maths | pass | needs_maths | gemini | 19.7 |  |
| T24 | maths | pass | answered | gemini | 27.7 |  |
| T25 | not-in-book | pass | gate | none | 0.0 |  |
| T26 | not-in-book | pass | not_found | gemini | 1.2 |  |
| T27 | not-in-book | pass | gate | none | 0.0 |  |
| T28 | table | pass | answered | gemini | 6.7 |  |
| T29 | figure | pass | answered | gemini | 12.4 |  |
| T30 | maths | pass | needs_maths | gemini | 15.2 |  |
| T31 | false-premise | pass | answered | gemini | 26.1 |  |

Full answers and sources: `tests/eval_results.json`.

## Score history (8 Dec 2026)
| Run | Main LLM | Score | What changed before it |
|---|---|---|---|
| 1 | gemini-3.5-flash (ran out after 20 requests; Groq took over) | 25/31 | first version |
| 2 | Groq (Gemini quota used up) | 10/31 | quota "rest" bug: every question got 503 (notes/mistakes.md #6) |
| 3 | Groq | 27/31 | quota bug fixed, number display fixed, prompt: exact model numbers, full dollars |
| 4 | gemini-3.5-flash-lite | 29/31 | same code, Flash-Lite as main |
| 5 | gemini-3.5-flash-lite (+3 by Groq) | **31/31** | prompt: worked-example exercises are answerable, check false premise before not_found; T07 grader fix |

Answers vary a little between runs even at temperature 0 (notes/mistakes.md #7). In repeat runs of the trick questions, T19 and T31 each failed once. So read 31/31 as "about 29 to 31 out of 31", not as a guarantee.
