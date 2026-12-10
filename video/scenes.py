"""Manim animations. make_video.py writes build/timing.json first (when each line of
narration starts), and each scene uses it to highlight the right box at the right time.
No LaTeX is needed: all text uses Manim's Text.
"""
import json
from pathlib import Path

from manim import (DOWN, LEFT, RIGHT, UP, Arrow, Create, CurvedArrow, FadeIn, FadeOut,
                   RoundedRectangle, Scene, ShowPassingFlash, Text, VGroup, config)

TIMING = json.loads((Path(__file__).parent / "build" / "timing.json").read_text(encoding="utf-8"))

BG, PANEL, LINE, TEXT, MUTED = "#0f1220", "#1b2036", "#4a5275", "#eef0f8", "#9aa3c0"
ACTIVE, ACTIVE_FILL, ACCENT, GOOD, BAD = "#ffd166", "#3a3420", "#8b7cf6", "#6ee7a8", "#ff8a8a"
FONT = "Segoe UI"
config.background_color = BG


def text(s, size=24, color=TEXT, weight="NORMAL"):
    """Text, with the rows of a multi-line label centred."""
    # Draw big and scale down: Manim spaces small text badly.
    rows = [Text(row, font=FONT, font_size=size * 2, color=color, weight=weight).scale(0.5) for row in s.splitlines()]
    return rows[0] if len(rows) == 1 else VGroup(*rows).arrange(DOWN, buff=0.12)


class Box(VGroup):
    def __init__(self, label, pos, width=2.5, height=0.95, size=19):
        super().__init__()
        self.frame = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                                      stroke_color=LINE, stroke_width=3, fill_color=PANEL, fill_opacity=1)
        words = text(label, size)
        if words.width > width - 0.2:
            words.scale_to_fit_width(width - 0.2)
        self.add(self.frame, words)
        self.move_to([pos[0], pos[1], 0])


def arrow(a, b, start=None, end=None):
    """Straight arrow between the facing edges of two boxes."""
    dx, dy = b.get_x() - a.get_x(), b.get_y() - a.get_y()
    if start is None:
        start = (RIGHT if dx > 0 else LEFT) if abs(dx) > abs(dy) * 1.8 else (UP if dy > 0 else DOWN)
    if end is None:
        end = -start
    return Arrow(a.get_critical_point(start), b.get_critical_point(end), buff=0.06, stroke_width=4,
                 color=MUTED, max_tip_length_to_length_ratio=0.18, max_stroke_width_to_length_ratio=8)


class Timed(Scene):
    """A scene that follows the narration of TIMING[key]."""
    key = ""

    def lines(self):
        return TIMING[self.key]["lines"]

    def until(self, t):
        left = t - self.renderer.time
        if left > 1 / config.frame_rate:
            self.wait(left)

    def at_line(self, i):
        self.until(self.lines()[i]["start"])

    def finish(self, duration=None):
        self.until(duration or TIMING[self.key]["duration"])


class Diagram(Timed):
    """Boxes appear when first mentioned; the ones being talked about are highlighted."""
    title = ""

    def setup(self):
        self.shown, self.lit = set(), []

    def step(self, line, boxes, arrows=()):
        self.at_line(line)
        anims = []
        for b in self.lit:
            if b not in boxes:
                anims.append(b.frame.animate.set_stroke(LINE, 3).set_fill(PANEL, 1))
        new = [b for b in boxes if id(b) not in self.shown]
        for b in new:
            b.frame.set_stroke(ACTIVE, 6).set_fill(ACTIVE_FILL, 1)
            self.shown.add(id(b))
            anims.append(FadeIn(b, shift=UP * 0.15))
        anims += [b.frame.animate.set_stroke(ACTIVE, 6).set_fill(ACTIVE_FILL, 1) for b in boxes if b not in new]
        anims += [Create(a) for a in arrows if id(a) not in self.shown]
        self.shown.update(id(a) for a in arrows)
        self.lit = list(boxes)
        if anims:
            self.play(*anims, run_time=0.7)
        if arrows:      # a bright pulse runs along the new arrows
            self.play(*[ShowPassingFlash(a.copy().set_color(ACTIVE).set_stroke(width=9), time_width=0.6)
                        for a in arrows], run_time=0.8)

    def heading(self):
        self.play(FadeIn(text(self.title, 34, weight="BOLD").to_edge(UP, buff=0.3)), run_time=0.4)


class Build(Diagram):
    key, title = "build", "Building the knowledge base (done once)"

    def construct(self):
        pdf = Box("Book PDF\n48 pages", (-5.6, 0.6), 2.1, 1.1)
        words = Box("Text and formulas\nPyMuPDF", (-2.5, 2.1), 2.7)
        tables = Box("15 tables\nPyMuPDF", (-2.5, 0.6), 2.7)
        figs = Box("18 figures\ncropped as pictures", (-2.5, -0.9), 2.7)
        desc = Box("Described in words\nonce, by Claude", (0.7, -0.9), 2.7)
        chunks = Box("274 chunks\nsection + page", (1.9, 0.9), 2.5, 1.15, 22)
        emb = Box("Embeddings\nbge-small", (5.2, 2.1), 2.5)
        faiss = Box("FAISS index\n(meaning)", (5.2, 0.5), 2.5)
        bm25 = Box("BM25 index\n(keywords)", (5.2, -1.1), 2.5)

        self.heading()
        self.step(0, [pdf])
        self.step(1, [words, tables], [arrow(pdf, words, RIGHT, LEFT), arrow(pdf, tables)])
        self.step(2, [figs], [arrow(pdf, figs, RIGHT, LEFT)])
        self.step(3, [desc], [arrow(figs, desc)])
        self.step(4, [chunks], [arrow(words, chunks, RIGHT, LEFT), arrow(tables, chunks, RIGHT, LEFT),
                                arrow(desc, chunks, UP, DOWN)])
        self.step(5, [emb, faiss, bm25], [arrow(chunks, emb, RIGHT, LEFT), arrow(emb, faiss),
                                          arrow(chunks, bm25, RIGHT, LEFT)])
        self.finish()


class Answer(Diagram):
    key, title = "answer", "Answering a question"

    def construct(self):
        q = Box("Question", (-5.6, 2.2), 2.1)
        check = Box("Empty or\ntoo long?", (-2.9, 2.2), 2.1)
        err = Box("Error 400", (-5.6, 0.6), 2.1)
        named = Box("Names a table\nor figure?", (0.1, 2.2), 2.5)
        first = Box("That chunk\ngoes first", (3.6, 2.2), 2.5)
        bm25 = Box("Keyword search\nBM25", (-1.6, 0.6), 2.6)
        dense = Box("Meaning search\nFAISS", (1.7, 0.6), 2.6)
        merge = Box("Rank Fusion\nbest 5 chunks", (5.2, 0.6), 2.6)
        gate = Box("Both scores\nlow?", (5.2, -0.95), 2.6)
        llm = Box("LLM reads only\nthose 5 chunks", (1.7, -0.95), 2.6)
        calc = Box("Python does\nthe maths", (-1.6, -0.95), 2.6)
        idk = Box("I don't know\nno sources", (3.45, -2.35), 2.6, 0.85)
        src = Box("Sources from\nchunk records", (-4.9, -0.95), 2.6)
        out = Box("Answer\n+ sources", (-4.9, -2.35), 2.6, 0.85)

        self.heading()
        self.step(0, [q, check, err], [arrow(q, check), arrow(check, err, DOWN, RIGHT)])
        self.step(1, [named, first], [arrow(check, named), arrow(named, first)])
        self.step(2, [bm25], [arrow(named, bm25, DOWN, UP)])
        self.step(3, [dense], [arrow(named, dense, DOWN, UP)])
        self.step(4, [merge], [CurvedArrow(bm25.get_top() + RIGHT * 0.7, merge.get_top() + LEFT * 0.7,
                                           angle=-0.55, color=MUTED, stroke_width=4, tip_length=0.18),
                               arrow(dense, merge)])
        self.step(5, [gate, idk], [arrow(merge, gate), arrow(gate, idk, DOWN, RIGHT)])
        self.step(6, [llm, idk], [arrow(gate, llm), arrow(llm, idk, DOWN, LEFT)])
        self.step(7, [calc], [arrow(llm, calc)])
        self.step(8, [src, out], [arrow(calc, src), arrow(src, out)])
        self.finish()


class Intro(Timed):
    key = "intro"

    def construct(self):
        title = text("Machine Learning Essentials", 54, weight="BOLD").shift(UP * 1.1)
        sub = text("A chatbot that answers only from the book", 30, ACCENT).next_to(title, DOWN, buff=0.45)
        kinds = VGroup(*[Box(k, (0, 0), 2.3, 0.85, 24) for k in ("Text", "Tables", "Figures", "Formulas")])
        kinds.arrange(RIGHT, buff=0.35).shift(DOWN * 1.4)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(sub), run_time=0.6)
        self.at_line(1)
        for box in kinds:
            self.play(FadeIn(box, shift=UP * 0.2), run_time=0.45)
        self.finish(self.lines()[2]["start"])      # the web page follows


class Models(Timed):
    key = "models"

    def construct(self):
        self.play(FadeIn(text("Models", 34, weight="BOLD").to_edge(UP, buff=0.4)), run_time=0.4)
        cards = [("Main", "gemini-3.5-flash-lite", "Google Gemini, free plan"),
                 ("Backup", "openai/gpt-oss-120b", "on Groq, if Gemini fails"),
                 ("Search", "BAAI/bge-small-en-v1.5", "free, runs on a laptop")]
        for i, (role, name, why) in enumerate(cards):
            frame = RoundedRectangle(corner_radius=0.2, width=4.3, height=3.0, stroke_color=ACCENT,
                                     stroke_width=4, fill_color=PANEL, fill_opacity=1)
            label = text(name, 24, ACTIVE, "BOLD")
            if label.width > 3.9:
                label.scale_to_fit_width(3.9)
            words = VGroup(text(role, 28, weight="BOLD"), label, text(why, 20, MUTED)).arrange(DOWN, buff=0.45)
            card = VGroup(frame, words).move_to([(i - 1) * 4.6, 0, 0])
            self.at_line(i)
            self.play(FadeIn(card, shift=UP * 0.25), run_time=0.7)
        self.finish()


class ApiCodes(Timed):
    key = "api"

    def construct(self):
        self.play(FadeIn(text("POST /ask error codes", 34, weight="BOLD").to_edge(UP, buff=0.5)), run_time=0.4)
        rows = [("400", "Empty or too long question"), ("422", "Missing field, wrong type or broken JSON"),
                ("503", "Knowledge base or model not available"), ("500", "Anything unexpected, no details shown")]
        for i, (code, meaning) in enumerate(rows):
            y = 1.7 - i * 1.15
            row = VGroup(Box(code, (-4.1, y), 1.7, 0.85, 30), text(meaning, 28).move_to([-2.8, y, 0], aligned_edge=LEFT))
            self.play(FadeIn(row, shift=RIGHT * 0.2), run_time=0.45)
            self.wait(0.6)
        self.until(TIMING["api"]["card_duration"])


def bullet_list(items, color=TEXT, size=28):
    return VGroup(*[text(i, size, color) for i in items]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)


class Limits(Timed):
    key = "limits"

    def construct(self):
        head = text("Test results", 34, weight="BOLD").to_edge(UP, buff=0.5)
        scores = VGroup(text("31 / 31  test questions", 44, GOOD, "BOLD"),
                        text("45 / 48  harder questions", 36, GOOD)).arrange(DOWN, buff=0.35).shift(UP * 1.2)
        self.play(FadeIn(head), FadeIn(scores), run_time=0.6)
        self.at_line(1)
        limits = VGroup(text("Still weak", 28, BAD, "BOLD"),
                        bullet_list(["Sometimes borrows a missing number from a book exercise",
                                     "Heavy typos can make it say \"I don't know\""], size=24)
                        ).arrange(DOWN, buff=0.35).shift(DOWN * 1.1)
        self.play(FadeIn(limits, shift=UP * 0.2), run_time=0.6)
        self.at_line(2)
        self.play(FadeOut(head), FadeOut(scores), FadeOut(limits), run_time=0.4)
        self.play(FadeIn(text("How I built it", 34, weight="BOLD").to_edge(UP, buff=0.5)), run_time=0.3)
        names = ["Requirements", "Planning", "Design", "Development", "Testing", "Documentation"]
        stages = [Box(n, ((i % 3 - 1) * 4.2, 1.3 - (i // 3) * 1.35), 3.2, 0.9, 25) for i, n in enumerate(names)]
        for stage in stages:
            self.play(FadeIn(stage, shift=UP * 0.15), run_time=0.35)
        self.at_line(3)
        roles = bullet_list(["I made the decisions", "AI helped me implement them", "I reviewed everything"],
                            ACTIVE).shift(DOWN * 1.9)
        self.play(FadeIn(roles, shift=UP * 0.2), run_time=0.7)
        self.at_line(4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)
        self.play(FadeIn(VGroup(text("Thank you for watching", 46, weight="BOLD"),
                                text("This voice is AI-generated", 24, MUTED)).arrange(DOWN, buff=0.5)), run_time=0.6)
        self.finish()
