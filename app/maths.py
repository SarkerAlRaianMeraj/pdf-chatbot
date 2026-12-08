"""Safe calculator for the book's formulas. The LLM never does arithmetic.

The LLM picks the formula from the book and the numbers from the question, and
sends them as steps, for example:

    inputs = {"area": 70, "age": 5}
    steps  = [{"name": "price", "expression": "40 + 2.1*area - 1.5*age", "unit": "thousand dollars"},
              {"name": "price_dollars", "expression": "price * 1000", "unit": "dollars"}]

Each step can use the inputs and the results of earlier steps. simpleeval only
allows plain maths (no imports, no attribute access), so a bad expression can
never run code. We return the results and the working, ready to show the user:

    price = 40 + 2.1 × area − 1.5 × age = 40 + 2.1 × 70 − 1.5 × 5 = 179.5 thousand dollars
"""
import math
import re
from dataclasses import dataclass, field

from simpleeval import SimpleEval

FUNCTIONS = {"exp": math.exp, "log": math.log, "ln": math.log, "log10": math.log10,
             "log2": math.log2, "sqrt": math.sqrt, "pow": pow, "abs": abs,
             "min": min, "max": max, "round": round}
CONSTANTS = {"e": math.e, "pi": math.pi}
NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
MAX_STEPS = 12
MAX_EXPRESSION_CHARS = 300


class MathsError(Exception):
    """The formula could not be computed (bad expression, unknown name, x / 0 ...)."""


@dataclass
class MathsResult:
    values: dict = field(default_factory=dict)        # name -> number (inputs and results)
    display: dict = field(default_factory=dict)       # name -> formatted number, e.g. "179,500"
    working: list = field(default_factory=list)       # one line per step
    money: set = field(default_factory=set)           # step names whose unit is dollars ($ is added)
    steps: list = field(default_factory=list)         # step names, in order
    finals: list = field(default_factory=list)        # steps no later step uses: the final results


def fmt(x):
    """Show a number the way the book does: 179.5, 179,500, 0.66, 3.32, 0.0012."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return str(x)
    if math.isnan(x) or math.isinf(x):
        raise MathsError("the result is not a finite number")
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x)):,}"
    if abs(x) >= 100:
        return f"{x:,.2f}".rstrip("0").rstrip(".")
    text = f"{x:.4g}"                       # 4 significant figures: 0.095, 0.6786, 31.67
    return f"{float(text):,.10f}".rstrip("0").rstrip(".") if "e" in text else text


def pretty(expression):
    """'40 + 2.1*area - 1.5*age' -> '40 + 2.1 × area − 1.5 × age' (for reading only)."""
    t = re.sub(r"\s*\*\*\s*", "^", expression)
    t = re.sub(r"\s*\*\s*", " × ", t)
    t = re.sub(r"\s*/\s*", " / ", t)
    t = re.sub(r"(?<=[\w)])\s*-\s*", " − ", t)
    t = re.sub(r"\s*\+\s*", " + ", t)
    return re.sub(r"\s{2,}", " ", t).strip()


def clean(expression):
    """Accept the book's symbols too: × ÷ − ^ and thousands commas inside numbers."""
    t = str(expression).replace("×", "*").replace("÷", "/").replace("−", "-").replace("^", "**")
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
    return t.strip()


def substitute(expression, values):
    """Put the numbers in place of the names: 'area' -> '70'."""
    def repl(m):
        name = m.group(0)
        if name in values and name not in FUNCTIONS:
            v = values[name]
            s = fmt(v).replace(",", "")
            return f"({s})" if v < 0 else s
        return name
    return NAME_RE.sub(repl, expression)


def to_number(value, name):
    if isinstance(value, bool):
        raise MathsError(f"input '{name}' is not a number")
    if isinstance(value, (int, float)):
        return value
    try:
        return float(clean(str(value)).replace("%", "").replace("$", ""))
    except ValueError:
        raise MathsError(f"input '{name}' is not a number: {value!r}") from None


def run(inputs, steps):
    """Compute the steps in order. Raises MathsError with a short reason on any problem."""
    if not steps:
        raise MathsError("no calculation steps were given")
    if len(steps) > MAX_STEPS:
        raise MathsError("too many calculation steps")
    res = MathsResult()
    thousands = {}    # step name -> working line index, for steps in thousands of dollars
    merged = set()    # thousands steps whose "* 1000" step was folded into their line
    for name, value in (inputs or {}).items():
        if not NAME_RE.fullmatch(str(name)):
            raise MathsError(f"bad input name {name!r}")
        res.values[name] = to_number(value, name)
        res.display[name] = fmt(res.values[name])

    for n, step in enumerate(steps, 1):
        name = str(step.get("name") or f"result_{n}")
        expression = clean(step.get("expression", ""))
        unit = str(step.get("unit") or "").strip()
        if unit.lower() in NO_UNIT:
            unit = ""          # "0.6786 ratio" and "3.32 factor" read badly: show the number only
        if not NAME_RE.fullmatch(name):
            raise MathsError(f"bad step name {name!r}")
        if not expression or len(expression) > MAX_EXPRESSION_CHARS:
            raise MathsError(f"step '{name}' has no usable expression")
        ev = SimpleEval(functions=FUNCTIONS, names={**CONSTANTS, **res.values})
        try:
            value = ev.eval(expression)
        except ZeroDivisionError:
            raise MathsError(f"step '{name}' divides by zero") from None
        except Exception as e:   # unknown name, bad syntax, number too big ...
            raise MathsError(f"step '{name}' could not be computed ({type(e).__name__}: {e})") from None
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise MathsError(f"step '{name}' did not give a number")
        value = float(value)
        res.values[name] = value
        res.display[name] = fmt(value)

        money = bool(DOLLARS_RE.fullmatch(unit.lower()))
        if money:
            res.money.add(name)
        converted = CONVERT_RE.fullmatch(expression)
        source = converted and (converted.group(1) or converted.group(2))
        if money and source in thousands and source not in merged:
            # "price_dollars = price * 1000" only changes the unit: add "= $179,500" to the
            # line of the thousands step instead of a second line that repeats the number.
            res.working[thousands[source]] += f" = ${res.display[name]}"
            merged.add(source)
            continue

        shown = pretty(expression)
        filled = pretty(substitute(expression, res.values))
        parts = [f"{name} = {shown}"]
        if filled != shown:
            parts.append(filled)
        parts.append(f"${res.display[name]}" if money else f"{res.display[name]}{' ' + unit if unit else ''}")
        if THOUSAND_DOLLARS_RE.fullmatch(unit.lower()):
            thousands[name] = len(res.working)
        res.working.append(" = ".join(parts))
    # A thousands step with no "* 1000" step after it still shows the full amount.
    for name, i in thousands.items():
        if name not in merged:
            res.working[i] += f" = ${fmt(res.values[name] * 1000)}"
    names = [str(st.get("name") or f"result_{n}") for n, st in enumerate(steps, 1)]
    res.steps = names
    for k, name in enumerate(names):
        later = " ".join(str(st.get("expression", "")) for st in steps[k + 1:])
        if not re.search(r"\b" + re.escape(name) + r"\b", later):
            res.finals.append(name)
    return res


DOLLARS_RE = re.compile(r"(?:us )?dollars?|usd|\$")
NO_UNIT = {"ratio", "factor", "times", "fraction", "proportion", "probability", "number", "value", "none"}
# "price * 1000" or "1000 * price": a pure thousands -> dollars conversion.
CONVERT_RE = re.compile(r"\s*(?:([A-Za-z_]\w*)\s*\*\s*1000|1000\s*\*\s*([A-Za-z_]\w*))\s*")
THOUSAND_DOLLARS_RE = re.compile(r"thousands? (?:of )?dollars?")
PLACEHOLDER_RE = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")
# A placeholder with an optional "$" before it and an optional "dollars" after it.
FILL_RE = re.compile(r"(\$?)\{([A-Za-z_][A-Za-z0-9_]*)\}(\s+(?:US\s+)?dollars?\b)?", re.IGNORECASE)


def match_name(name, result):
    """The computed name a placeholder means, or None if it is unknown or unclear."""
    if name in result.display:
        return name
    key = name.lower().replace("_", "")
    known = {n: n.lower().replace("_", "") for n in result.display}
    same = [n for n, k in known.items() if k == key]
    if len(same) == 1:
        return same[0]
    # "precision_value" -> "precision", "fp_count" -> "FP": a computed name plus a word.
    # Only steps count (not inputs), and only when one fits, so no wrong number is used.
    fits = [n for n in result.steps if len(known[n]) >= 2 and key.startswith(known[n])]
    if fits:
        longest = max(fits, key=lambda n: len(known[n]))
        if sum(len(known[n]) == len(known[longest]) for n in fits) == 1:
            return longest
    return None


def fill(text, result):
    """Put computed numbers into the LLM's answer text: '{price}' -> '179.5'.
    Dollar amounts always get one "$": '{price_dollars}', '${price_dollars}' and
    '{price_dollars} dollars' all become '$179,500'.
    A near-miss name is matched to the computed one ('{Precision}', '{precision_value}' ->
    precision) only when exactly one computed name fits.
    Other unknown names are left as they are, so nothing is invented."""
    def one(m):
        dollar, name, word = m.groups()
        name = match_name(name, result)
        if name is None:
            return m.group(0)
        if name in result.money:
            return "$" + result.display[name]
        return dollar + result.display[name] + (word or "")
    return FILL_RE.sub(one, text or "")
