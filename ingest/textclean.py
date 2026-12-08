"""Small text fixes shared by every extractor."""
import re
import unicodedata

SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

_vocab = set()


def set_vocab(words):
    """Words seen whole inside lines; used to decide how to join 'xxx- yyy'."""
    _vocab.clear()
    _vocab.update(w.lower() for w in words)


def line_text(line):
    """Join the spans of a line, turning raised small text into superscripts."""
    spans = line["spans"]
    main = max(spans, key=lambda s: len(s["text"].strip()))
    size, base = main["size"], main["origin"][1]
    out = ""
    for s in spans:
        t = s["text"]
        raised = s["size"] < 0.85 * size and s["origin"][1] < base - 1.5 and t.strip()
        if raised:
            t = t.strip()
            if t.isdigit():
                t = t.translate(SUP)
            else:
                t = "^(" + t + ")"
            out = out.rstrip()
        out += t
    return out


def join_lines(lines):
    """Join text lines into one paragraph, repairing words split by hyphens."""
    text = ""
    for t in lines:
        t = t.strip()
        if not t:
            continue
        if not text:
            text = t
            continue
        m = re.search(r"(\w+)-$", text)
        n = re.match(r"([a-z]\w*)", t)
        if m and n:
            left, right = m.group(1), n.group(1)
            joined = (left + right).lower()
            hyph = (left + "-" + right).lower()
            if joined in _vocab:
                keep = False
            elif hyph in _vocab:
                keep = True
            else:   # both halves real words -> a true compound ("seventy-five")
                keep = left.lower() in _vocab and right.lower() in _vocab and len(right) > 3
            text = text[:-1] + ("-" if keep else "") + t
        elif text.endswith(("—", "–", "/")):
            text += t
        else:
            text += " " + t
    return normalise(text)


def normalise(text):
    text = text.replace(" ", " ").replace(" ", " ")
    text = text.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    text = re.sub(r"(\d) (\d{3})\b", r"\1,\2", text)     # "10 000" -> "10,000"
    text = re.sub(r"\s+([.,;:])", r"\1", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def search_form(text):
    """Extra plain spelling so 'naive bayes', 'R2', 'm2', '-' all match."""
    t = unicodedata.normalize("NFKD", text)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.replace("−", "-").replace("–", "-").replace("—", " - ").replace("×", "x")
    return t
