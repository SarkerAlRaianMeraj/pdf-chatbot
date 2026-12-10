"""Running totals for speed and token use. Kept in memory, so they reset on restart."""
import threading


class Stats:
    def __init__(self):
        self._lock = threading.Lock()      # FastAPI can answer several questions at once
        self.questions, self.seconds, self.tokens_in, self.tokens_out = 0, 0.0, 0, 0

    def add(self, seconds, tokens_in, tokens_out):
        with self._lock:
            self.questions += 1
            self.seconds += seconds
            self.tokens_in += tokens_in
            self.tokens_out += tokens_out

    def summary(self):
        with self._lock:
            average = self.seconds / self.questions if self.questions else 0.0
            return {"questions": self.questions, "average_seconds": round(average, 2),
                    "tokens_in": self.tokens_in, "tokens_out": self.tokens_out}
