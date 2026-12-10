"""Ask the LLM and get JSON back. Gemini first, Groq as the backup.

Rules (DESIGN.md section 6.4):
- Temperature 0 and JSON output mode, so answers are steady and easy to read.
- Each provider gets 2 tries. A wrong key or wrong model name (400/401/403/404)
  is not retried, because trying again cannot fix it.
- An answer that is not valid JSON counts as a failure.
- If both providers fail, raise LLMUnavailable; the API turns it into HTTP 503.
"""
import json
import logging
import re
import threading
import time

from app import config

log = logging.getLogger("pdf_chatbot.llm")

TRIES_PER_PROVIDER = 2
RETRY_WAIT_S = 2.0
NO_RETRY_CODES = {400, 401, 403, 404}
DEFAULT_REST_S = 60.0
SHORT_WAIT_S = 15.0                  # a 429 that asks for a shorter wait than this: wait, then retry


class LLMUnavailable(Exception):
    """No provider gave a usable answer."""


class LLMBadOutput(Exception):
    """The provider answered, but not with a JSON object."""


def parse_json(text):
    """Read a JSON object from model text. Strips ```json fences if present."""
    t = (text or "").strip()
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", t, flags=re.I).strip()
    try:
        obj = json.loads(t)
    except json.JSONDecodeError:
        start, end = t.find("{"), t.rfind("}")      # text before/after the object
        if start == -1 or end <= start:
            raise LLMBadOutput("no JSON object in the reply") from None
        try:
            obj = json.loads(t[start:end + 1])
        except json.JSONDecodeError as e:
            raise LLMBadOutput(f"bad JSON: {e}") from None
    if not isinstance(obj, dict):
        raise LLMBadOutput("the reply is JSON but not an object")
    return obj


def _rest_seconds(err):
    """How long the provider asks us to wait after a 429.
    Gemini sends retryDelay: '57185s'; Groq says 'Please try again in 1m2.5s' or '3.2s'."""
    s = str(err)
    m = re.search(r"retryDelay'?\"?:\s*'?\"?(\d+(?:\.\d+)?)s", s)
    if m:
        return min(float(m.group(1)), 24 * 3600)
    m = re.search(r"try again in (\d+(?:\.\d+)?)ms", s)
    if m:
        return float(m.group(1)) / 1000
    m = re.search(r"try again in (?:(\d+)h)?(?:(\d+)m(?!s))?(?:(\d+(?:\.\d+)?)s)?", s)
    if m and any(m.groups()):
        h, mi, se = (float(x) if x else 0.0 for x in m.groups())
        return h * 3600 + mi * 60 + se
    return DEFAULT_REST_S


def _is_timeout(err):
    return "timeout" in type(err).__name__.lower() or isinstance(err, TimeoutError)


def _status_code(err):
    for attr in ("code", "status_code"):
        v = getattr(err, attr, None)
        if isinstance(v, int):
            return v
    return None


# ---------------------------------------------------------------- token counting

_usage = threading.local()      # one count per request thread


def reset_usage():
    _usage.tokens_in, _usage.tokens_out = 0, 0


def get_usage():
    """(tokens in, tokens out) since reset_usage(), counting retries too."""
    return getattr(_usage, "tokens_in", 0), getattr(_usage, "tokens_out", 0)


def add_usage(tokens_in, tokens_out):
    """Providers may leave a count empty (None); that counts as 0."""
    before_in, before_out = get_usage()
    _usage.tokens_in = before_in + (tokens_in or 0)
    _usage.tokens_out = before_out + (tokens_out or 0)


# ---------------------------------------------------------------- providers

class GeminiProvider:
    name = "gemini"

    def __init__(self):
        from google import genai
        from google.genai import types
        self.types = types
        self.model = config.GEMINI_MODEL
        self.client = genai.Client(api_key=config.GEMINI_API_KEY,
                                   http_options=types.HttpOptions(timeout=int(config.LLM_TIMEOUT_S * 1000)))

    def complete(self, system, user):
        r = self.client.models.generate_content(
            model=self.model, contents=user,
            config=self.types.GenerateContentConfig(system_instruction=system, temperature=0,
                                                    response_mime_type="application/json"))
        u = r.usage_metadata
        if u:       # thinking tokens are part of the output
            add_usage(u.prompt_token_count, (u.candidates_token_count or 0) + (u.thoughts_token_count or 0))
        return r.text


class GroqProvider:
    name = "groq"

    def __init__(self):
        from groq import Groq
        self.model = config.GROQ_MODEL
        self.client = Groq(api_key=config.GROQ_API_KEY, timeout=config.LLM_TIMEOUT_S, max_retries=0)

    def complete(self, system, user):
        r = self.client.chat.completions.create(
            model=self.model, temperature=0, response_format={"type": "json_object"},
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        if r.usage:
            add_usage(r.usage.prompt_tokens, r.usage.completion_tokens)
        return r.choices[0].message.content


def default_providers():
    out = []
    if config.GEMINI_API_KEY:
        out.append(GeminiProvider())
    if config.GROQ_API_KEY:
        out.append(GroqProvider())
    if not out:
        log.warning("No LLM key found in .env (GEMINI_API_KEY / GROQ_API_KEY); /ask will return 503.")
    return out


# ---------------------------------------------------------------- client

class LLMClient:
    def __init__(self, providers=None, retry_wait_s=RETRY_WAIT_S):
        self.providers = default_providers() if providers is None else providers
        self.retry_wait_s = retry_wait_s
        self.rest_until = {}          # provider name -> time when we may use it again

    def _order(self):
        """Providers that are not resting, in order. If every provider is resting, still
        try the one that is due back soonest: a try that may work beats a certain 503."""
        now = time.time()
        ready = [p for p in self.providers if now >= self.rest_until.get(p.name, 0)]
        if ready or not self.providers:
            return ready
        return [min(self.providers, key=lambda p: self.rest_until.get(p.name, 0))]

    def ask_json(self, system, user):
        """Returns (dict, provider name). Raises LLMUnavailable if every try fails."""
        problems = [f"{p.name} resting after a quota error" for p in self.providers
                    if time.time() < self.rest_until.get(p.name, 0)]
        for p in self._order():
            for attempt in range(1, TRIES_PER_PROVIDER + 1):
                t0 = time.time()
                try:
                    obj = parse_json(p.complete(system, user))
                    log.info("llm ok provider=%s try=%d %.1fs", p.name, attempt, time.time() - t0)
                    self.rest_until.pop(p.name, None)
                    return obj, p.name
                except Exception as e:  # network, timeout, rate limit, server error, bad JSON
                    code = _status_code(e)
                    problems.append(f"{p.name} try {attempt}: {type(e).__name__} {code or ''}".strip())
                    log.warning("llm failed provider=%s try=%d code=%s error=%s: %s",
                                p.name, attempt, code, type(e).__name__, str(e)[:200])
                    if code == 429:
                        wait = _rest_seconds(e)
                        if wait <= SHORT_WAIT_S and attempt < TRIES_PER_PROVIDER:
                            log.info("llm provider=%s asks to wait %.1fs; waiting", p.name, wait)
                            time.sleep(wait + 0.5)
                            continue
                        self.rest_until[p.name] = time.time() + wait
                        log.warning("llm provider=%s hit its quota; resting it for %.0fs", p.name, wait)
                        break
                    if code in NO_RETRY_CODES or code == 504 or _is_timeout(e):
                        break
                    if attempt < TRIES_PER_PROVIDER:
                        time.sleep(self.retry_wait_s)
        raise LLMUnavailable("; ".join(problems) or "no LLM provider is set up")
