"""Calculator tests: the book's worked examples, computed in Python."""
import math

import pytest

from app import maths


def test_house_price_mr_x():
    r = maths.run({"area": 70, "age": 5},
                  [{"name": "price", "expression": "40 + 2.1*area - 1.5*age", "unit": "thousand dollars"},
                   {"name": "price_dollars", "expression": "price * 1000", "unit": "dollars"}])
    assert r.values["price"] == pytest.approx(179.5)
    assert r.display["price_dollars"] == "179,500"
    # The "* 1000" step only changes the unit, so it is folded into one line (like the task's example).
    assert r.working == ["price = 40 + 2.1 × area − 1.5 × age = 40 + 2.1 × 70 − 1.5 × 5 "
                         "= 179.5 thousand dollars = $179,500"]
    assert r.values["price_dollars"] == pytest.approx(179500)
    # Dollar amounts get exactly one "$", however the LLM wrote it.
    assert maths.fill("The price is ${price_dollars}.", r) == "The price is $179,500."
    assert maths.fill("The price is {price_dollars}.", r) == "The price is $179,500."
    assert maths.fill("The price is {price_dollars} dollars.", r) == "The price is $179,500."
    assert maths.fill("{price} thousand dollars", r) == "179.5 thousand dollars"


def test_thousands_only_still_shows_full_amount():
    r = maths.run({"area": 70, "age": 5},
                  [{"name": "price", "expression": "40 + 2.1*area - 1.5*age", "unit": "thousand dollars"}])
    assert r.working[0].endswith("= 179.5 thousand dollars = $179,500")
    assert maths.fill("{price} thousand dollars", r) == "179.5 thousand dollars"


def test_sigmoid():
    r = maths.run({"z": 0.5}, [{"name": "p", "expression": "1 / (1 + exp(-z))"}])
    assert r.values["p"] == pytest.approx(1 / (1 + math.exp(-0.5)))
    assert r.display["p"] == "0.6225"


def test_bayes_medical_test():
    # 10% prevalence, 95% sensitivity, 5% false positive rate, 10,000 people
    r = maths.run({"people": 10000, "prevalence": 0.10, "sensitivity": 0.95, "fpr": 0.05},
                  [{"name": "tp", "expression": "people*prevalence*sensitivity"},
                   {"name": "fp", "expression": "people*(1-prevalence)*fpr"},
                   {"name": "share", "expression": "tp/(tp+fp)*100", "unit": "%"}])
    assert r.display["tp"] == "950" and r.display["fp"] == "450"
    assert r.values["share"] == pytest.approx(67.857, abs=1e-3)


def test_gradient_descent_step():
    r = maths.run({"w": 2.0, "lr": 0.1, "grad": 4.0}, [{"name": "w_new", "expression": "w - lr*grad"}])
    assert r.values["w_new"] == pytest.approx(1.6)


def test_softmax_and_book_symbols():
    r = maths.run({}, [{"name": "p1", "expression": "exp(2.0) / (exp(2.0) + exp(1.0) + exp(0.1))"},
                       {"name": "x", "expression": "2 × 3 − 1 ^ 2"}])
    assert r.values["p1"] == pytest.approx(0.659, abs=1e-3)
    assert r.values["x"] == 5


def test_negative_input_is_bracketed_in_working():
    r = maths.run({"w": -1.5, "age": 20}, [{"name": "effect", "expression": "w*age"}])
    assert "(-1.5) × 20" in r.working[0]
    assert r.display["effect"] == "-30"


@pytest.mark.parametrize("steps", [
    [{"name": "x", "expression": "1/0"}],
    [{"name": "x", "expression": "unknown_name + 1"}],
    [{"name": "x", "expression": "__import__('os')"}],
    [{"name": "x", "expression": "'text'"}],
    [{"name": "bad name", "expression": "1"}],
    [],
])
def test_bad_input_gives_maths_error(steps):
    with pytest.raises(maths.MathsError):
        maths.run({}, steps)


def test_fill_leaves_unknown_placeholders():
    r = maths.run({}, [{"name": "a", "expression": "1+1"}])
    assert maths.fill("{a} and {b}", r) == "2 and {b}"


@pytest.mark.parametrize("x,shown", [(179.5, "179.5"), (179500.0, "179,500"), (0.6590, "0.659"),
                                     (3.3201, "3.32"), (31.6667, "31.67"), (0.095, "0.095"),
                                     (0.00001234, "0.00001234"), (1234.567, "1,234.57"), (-30.0, "-30")])
def test_number_format(x, shown):
    assert maths.fmt(x) == shown


def test_small_intermediate_values_keep_their_digits():
    # Bug found by the eval (T16): 0.1 * 0.95 was shown as "0.1" instead of 0.095.
    r = maths.run({"prev": 0.1, "sens": 0.95}, [{"name": "tp", "expression": "prev*sens"}])
    assert r.working[0].endswith("= 0.095")


def test_meaningless_units_are_hidden():
    r = maths.run({"z": 1.2}, [{"name": "odds_factor", "expression": "exp(z)", "unit": "factor"},
                               {"name": "pct", "expression": "odds_factor * 100", "unit": "%"}])
    assert r.working[0] == "odds_factor = exp(z) = exp(1.2) = 3.32"
    assert r.working[1].endswith("= 332.01 %")


def test_finals_are_the_last_results():
    r = maths.run({"TP": 95, "flagged": 300, "total": 100},
                  [{"name": "FP", "expression": "flagged - TP"},
                   {"name": "precision", "expression": "TP / (TP + FP)"},
                   {"name": "recall", "expression": "TP / total"}])
    assert r.finals == ["precision", "recall"]


def test_near_miss_placeholder_names():
    r = maths.run({"TP": 95, "flagged": 300, "total": 100},
                  [{"name": "precision", "expression": "TP / flagged"},
                   {"name": "recall", "expression": "TP / total"}])
    assert maths.fill("{Precision} and {recall_value}", r) == "0.3167 and 0.95"
    assert maths.fill("{f1_score}", r) == "{f1_score}"          # unknown: never guessed
    assert maths.match_name("TP_value", r) is None                # inputs are not guessed either
