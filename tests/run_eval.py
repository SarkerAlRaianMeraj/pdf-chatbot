"""Send every question in tests/tests.json through the real POST /ask (real search,
real LLM) and score the answers. Needs the keys in .env.

Usage (from the project folder):
    python tests/run_eval.py                 # all questions
    python tests/run_eval.py T28 T29 T30     # only these

A question passes when (DESIGN.md section 10):
  - in-book: the answer holds every must_contain word, AND the sources include
    the expected page or label;
  - not-in-book: the answer is "I don't know" AND sources is empty.
Numbers are compared as numbers, rounded to the precision written in the test:
"31.7" matches 31.67, "68" matches 67.86 (or the fraction 0.6786), "179,500" matches $179,500.
Words match at the start of a word, so "distance" also matches "distances".
Writes tests/eval_results.json and notes/eval.md.
"""
import json
import os
import re
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient  # noqa: E402

from app import kb  # noqa: E402
from app.main import app  # noqa: E402

TESTS_PATH = ROOT / "tests" / "tests.json"
RESULTS_PATH = ROOT / "tests" / "eval_results.json"
REPORT_PATH = ROOT / "notes" / "eval.md"
SLEEP_S = float(os.getenv("EVAL_SLEEP_S", "2"))     # be gentle with the free API plans
NUM_RE = re.compile(r"[-−]?\d[\d,]*(?:\.\d+)?")


def norm(text):
    return kb.search_form(text).lower()


def numbers_in(text):
    out = []
    for m in NUM_RE.findall(text):
        m = m.replace("−", "-")
        m = re.sub(r",(?=\d{3}\b)", "", m).rstrip(",")
        try:
            out.append(float(m))
        except ValueError:
            pass
    return out


def has_word(answer, want):
    """Words: whole-word match, accents and dashes ignored. Numbers: compared as numbers."""
    w = want.strip()
    if re.fullmatch(r"[-−]?\d[\d,]*(\.\d+)?", w):
        target = float(w.replace("−", "-").replace(",", ""))
        decimals = len(w.split(".")[1]) if "." in w else 0
        tol = 0.5 * 10 ** -decimals + 1e-9
        found = numbers_in(answer)
        return any(abs(x - target) <= tol for x in found) or             (target > 1 and any(0 < x < 1 and abs(100 * x - target) <= tol for x in found))
    pattern = r"(?<![a-z0-9])" + re.escape(norm(w))
    return re.search(pattern, norm(answer)) is not None


def is_idk(answer):
    return norm(answer).startswith("i don't know")


def check(t, body):
    answer, sources = body.get("answer", ""), body.get("sources", [])
    if t["type"] == "not-in-book":
        ok = is_idk(answer) and sources == []
        return ok, [] if ok else ["should say I don't know with no sources"]
    problems = [f"missing '{w}'" for w in t.get("must_contain", []) if not has_word(answer, w)]
    label = t.get("expected_label") or ""
    if not any(s["page"] == t["expected_page"] or (label and s["label"] == label) for s in sources):
        problems.append(f"source p.{t['expected_page']} {label} not cited")
    if is_idk(answer):
        problems.append("said I don't know")
    return not problems, problems


def main(only):
    tests = json.load(open(TESTS_PATH, encoding="utf-8"))
    if only:
        tests = [t for t in tests if t["id"] in only]
    rows = []
    with TestClient(app) as client:
        if app.state.answerer is None:
            sys.exit(f"Knowledge base not loaded: {app.state.load_error}")
        for n, t in enumerate(tests):
            if n:
                time.sleep(SLEEP_S)
            t0 = time.time()
            r = client.post("/ask", json={"question": t["question"]})
            for wait in (20, 40):              # free plans: on 503, wait and ask again
                if r.status_code != 503:
                    break
                print(f"  {t['id']}: 503, waiting {wait}s for the free plan limit")
                time.sleep(wait)
                r = client.post("/ask", json={"question": t["question"]})
            secs = time.time() - t0
            body = r.json()
            if r.status_code == 200:
                ok, problems = check(t, body)
            else:
                ok, problems = False, [f"HTTP {r.status_code}: {body.get('detail')}"]
            row = {"id": t["id"], "type": t["type"], "question": t["question"], "pass": ok,
                   "problems": problems, "http": r.status_code,
                   "status": r.headers.get("X-Answer-Status", ""), "provider": r.headers.get("X-LLM-Provider", ""),
                   "seconds": round(secs, 1), "answer": body.get("answer"), "sources": body.get("sources"),
                   "expected": t.get("expected_answer")}
            rows.append(row)
            print(f"{'PASS' if ok else 'FAIL'} {t['id']} [{t['type']}] {row['status']}/{row['provider']} "
                  f"{secs:.1f}s  {'; '.join(problems)}")

    RESULTS_PATH.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    report(rows, partial=bool(only))


def report(rows, partial):
    types = ["text", "table", "figure", "maths", "not-in-book", "false-premise"]
    lines = ["# Answer evaluation (milestone M3)", "",
             f"{len(rows)} questions from `tests/tests.json`, sent through the real `POST /ask` "
             "(real search and real LLM). Rules for a pass are at the top of `tests/run_eval.py`.", ""]
    if partial:
        lines += ["*Partial run: only some questions.*", ""]
    lines += ["| Type | Passed |", "|---|---|"]
    for ty in types:
        sub = [r for r in rows if r["type"] == ty]
        if sub:
            lines.append(f"| {ty} | {sum(r['pass'] for r in sub)}/{len(sub)} |")
    total = sum(r["pass"] for r in rows)
    lines += [f"| **all** | **{total}/{len(rows)} ({100 * total / max(len(rows), 1):.0f}%)** |", "",
              "| ID | Type | Result | Status | LLM | Seconds | Problems |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['id']} | {r['type']} | {'pass' if r['pass'] else '**FAIL**'} | {r['status']} | "
                     f"{r['provider']} | {r['seconds']} | {'; '.join(r['problems'])} |")
    lines += ["", "Full answers and sources: `tests/eval_results.json`."]
    # Keep the hand-written "## Score history" section from the old report.
    old = REPORT_PATH.read_text(encoding="utf-8") if REPORT_PATH.exists() else ""
    if "## Score history" in old:
        lines += ["", "## Score history" + old.split("## Score history", 1)[1].rstrip()]
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n{total}/{len(rows)} passed. Saved {REPORT_PATH.relative_to(ROOT)} and {RESULTS_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
