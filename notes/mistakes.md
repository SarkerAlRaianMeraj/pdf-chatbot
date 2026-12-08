# Mistakes found while testing (becomes the TEST_REPORT mistakes section)

Each entry: what went wrong, why, and what we changed. All found on 8 Dec 2026 with `tests/run_eval.py`.

## 1. The calculator hid digits (my code, T16)
- **What happened:** in the medical-test question, the working showed `0.1 × 0.95 = 0.1` and `(1 − 0.1) × 0.05 = 0.05`.
- **Why:** `maths.fmt` rounded every number to 2 decimals for display, so 0.095 became "0.1" and 0.045 became "0.05". The maths itself was right, but the working the user reads was wrong.
- **Fix:** numbers below 100 now keep 4 significant figures (0.095, 0.6786, 31.67). A unit test (`test_small_intermediate_values_keep_their_digits`) keeps it from coming back.

## 2. "The book has no answer" when it has a method (LLM + prompt, T16)
- **What happened:** "If the disease affects 10% of people, what fraction of positive results are true cases?" got "I don't know" from both Gemini and Groq. Search was fine (the worked example was rank 1).
- **Why:** the book works the example for 1% and lists the 10% case as Exercise 2.1 *without an answer*. The LLM read our rule "if the excerpts do not contain the answer, say not_found" literally, and the raw reply said so: "Exercise 2.1 only poses the question without giving the answer".
- **Fix:** the prompt now says an answer that can be *calculated* with the book's formula or worked example counts as answerable, even when the book lists it as an exercise. Result: 950 / (950 + 450) = 67.86%, the book's own method.

## 3. Rounded book figure used instead of the model (LLM, T23)
- **What happened:** "Each late payment has weight 0.4 on the log-odds; factor after 3 more?" Groq answered 1.5³ = 3.375. The exact answer is e^(3 × 0.4) = e^1.2 ≈ 3.32.
- **Why:** the book says the odds are multiplied "by about 1.5" per payment. Groq used that rounded illustration instead of the model weight.
- **Fix:** a prompt rule to use the model's exact numbers. Gemini follows it (3.32); Groq still sometimes does not.

## 4. Trick question answered "I don't know" (LLM, T20)
- **What happened:** "Why does boosting mainly reduce variance?" got "I don't know" from Gemini Flash-Lite, although Table 7.2.1 (rank 1 in search) says boosting mainly reduces **bias**.
- **Why:** the model saw no text explaining "why boosting reduces variance" and chose not_found, skipping the false-premise rule, which came later in the prompt.
- **Fix:** rule 2 now says to check for a false premise before choosing not_found.

## 5. Correct "No", but the key fact left out (LLM, T31, Mr. X question 4)
- **What happened:** "Does ridge regression set weights to exactly zero?" was answered "No, it only shrinks them", without saying that lasso does.
- **Why:** our rule only said "give what the book really says". The task's expected answer is "No, only lasso does".
- **Fix:** the false-premise rule now asks to name what does have the property. Gemini follows it most of the time; Groq often does not. Still flaky (see 7).

## 6. My quota handling made things worse (my code)
- **What happened:** after Gemini 3.5 Flash's free quota ran out (only 20 requests per day), Groq hit its tokens-per-minute limit too. My new "rest a provider after a 429" rule then rested both, and 21 questions in a row got an instant 503.
- **Why:** I rested Groq for 60 seconds for a limit that clears in about 4 seconds, and when every provider was resting the code gave up without trying.
- **Fix:** read the wait time each provider sends (Gemini `retryDelay`, Groq "try again in 4.2s"); wait out short limits and retry; when every provider is resting, still try the one due back soonest. Unit tests cover all three.

## 7. The same question does not always get the same answer
- Even with temperature 0, two runs of the same 4 trick questions gave different results: T19 once cited only the text page and not Table 3.5.1, and T31 once left out lasso. Each passed in the other run.
- So any single score has some noise (about ±1 to 2 questions out of 31). We report the score of one full final run and say this openly.
- Fix for T31 (9 Dec): rule 3 now says the answer *must* name the alternative when a comparison table gives one. Run 6 named lasso.

## 8. Maths answer with gaps: "precision is ? and recall is ?" (LLM + my code, T15)
- **What happened:** the numbers were right in the working, but the answer sentence showed "?" where the results should be. In another run the sentence gave no result at all ("precision is 95 / (95 + 205)").
- **Why:** the LLM writes `{name}` blanks for Python to fill. It named a blank differently from its own calculation step (the same idea under another name), and my code put "?" in any blank it could not match. The test still passed, because the grader also reads the working.
- **Fix:** a blank like `{Precision}` or `{precision_value}` is matched to the step `precision`, but only when exactly one step fits, so a wrong number is never used. If a blank is still unknown, the answer shows only the computed results ("Result: precision = 0.3167, recall = 0.95"). If the sentence gives no result, that line is added. Unit tests cover all three.

## Not mistakes: grader too strict (T03, T07)
- "distance" vs "distances", and "sum of squares" vs "sum of squared weights". The answers were right; `run_eval.py` matched whole words only. Words now match at the start of a word, and T07 checks "square" instead of "sum of squares".
