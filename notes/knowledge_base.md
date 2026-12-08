# Knowledge base notes (milestone M1)

## How to rebuild
```
python ingest/build_kb.py      # runs the 3 extractors, then writes data/chunks.jsonl
python ingest/check_kb.py      # Mr. X's 4 facts + every tests.json question
python ingest/review_kb.py     # writes data/chunks_review.md for checking by eye
```
The PDF goes in `data/raw/Machine_Learning_Essentials.pdf` (not committed).

## What is in chunks.jsonl (274 records)
| Kind | Count | type |
|---|---|---|
| Numbered definitions | 49 | text (2 with a formula are `formula`) |
| Bold-term definitions | 138 | text (sigmoid is `formula`) |
| Tables | 15 | table |
| Figures | 18 | figure |
| Worked examples | 10 | formula |
| Plain paragraphs (chapter intros, preface, checklist, reading list) | 18 | text (1 with Equation 3.1.1 is `formula`) |
| Chapter summaries | 9 | text |
| Exercises (one chunk per chapter) | 9 | text |
| Key Idea boxes + "Avoid data leakage" | 4 + 1 | text |
| Cover/book details, contents | 2 | text |

All 48 pages are covered. `page` is the PDF page; `printed_page` = page − 4.

## Choices
- One chunk per definition, term, table, figure, example and box, because the book is built from small labelled pieces. Plain paragraphs in one section are joined up to 250 words. Median chunk: 47 words.
- `label` is only set for tables and figures (SRS FR-31). The definition number, example title and so on go in `book_label`.
- `search_text` = label + caption/title + section + content, plus an accent-free copy ("Naive Bayes", "R2", "-") and, for tables, one line per row.
- Running headers, page numbers, matplotlib text inside figures and table cells are all kept out of the text chunks, so nothing is stored twice.

## Fixed by hand
- Tables 4.4.1, 5.3.1 (confusion matrix), 7.3.1 and A.1.1: see the `why` notes in `data/manual_fixes.json`.
- The 4 numbered formulas are written as one line, e.g. `sigmoid(z) = 1 / (1 + e^(−z))   (Equation 4.1.1)`.
- 3 worked examples (house price, medical test, fraud) get one extra line with the sums written out.
- Book details chunk says no person is named as author (preface is signed "Niduslab, December 2026").

## Still to check by eye
- Each figure description against its PNG (`checked_by_hand` is `false` in figures.json).
- Figure 5.5.1: the early-stop epoch (about 76) is read from the picture; the book gives no number.
