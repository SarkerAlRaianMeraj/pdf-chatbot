"""Screen recordings of the running app, made with Playwright and Microsoft Edge.

Nothing in the app is changed: the page is only zoomed inside this browser, so the
text is readable in the video.
"""
import shutil
import time

from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8000"
SIZE = {"width": 1920, "height": 1080}
ZOOM = """addEventListener('DOMContentLoaded', () => {
    document.documentElement.style.zoom = '%s';
    document.body.style.paddingBottom = '320px';   // room to scroll above the subtitles
});"""


def scroll_to(page, selector, gap=12):
    page.evaluate("""([s, gap]) => {
        const top = document.querySelector(s).getBoundingClientRect().top + scrollY - gap;
        scrollTo({top, behavior: 'smooth'});
    }""", [selector, gap])


class Recorder:
    def __init__(self, folder):
        self.folder = folder
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir(parents=True)

    def __enter__(self):
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch(channel="msedge")
        return self

    def __exit__(self, *exc):
        self.browser.close()
        self.pw.stop()

    def _record(self, name, zoom, actions):
        """Run actions(page, ready) in a fresh recorded window.
        Returns (video file, seconds to skip at the start, seconds to keep)."""
        context = self.browser.new_context(viewport=SIZE, record_video_dir=str(self.folder),
                                           record_video_size=SIZE, color_scheme="light")
        context.add_init_script(ZOOM % zoom)
        t0 = time.time()
        page = context.new_page()
        start = {}
        actions(page, lambda: start.setdefault("t", time.time()))
        length = time.time() - start["t"]
        video = page.video
        context.close()
        path = self.folder / f"{name}.webm"
        video.save_as(str(path))
        return path, start["t"] - t0, length

    def home_screenshot(self, path):
        context = self.browser.new_context(viewport=SIZE)
        context.add_init_script(ZOOM % 1.5)
        page = context.new_page()
        page.goto(URL, wait_until="networkidle")
        page.screenshot(path=str(path))
        context.close()

    def question(self, name, question, narration_seconds):
        def actions(page, ready):
            page.goto(URL, wait_until="networkidle")
            page.wait_for_timeout(300)
            ready()
            began = time.time()
            page.wait_for_timeout(700)
            page.click("#question")
            page.keyboard.type(question, delay=65)
            page.wait_for_timeout(500)
            page.click("#ask")
            page.wait_for_function("!document.getElementById('ask').disabled && "
                                   "(!document.getElementById('result').hidden || "
                                   "document.getElementById('status').className === 'error')", timeout=90000)
            if page.eval_on_selector("#result", "e => e.hidden"):
                raise SystemExit("The app returned an error: " + page.inner_text("#status"))
            page.wait_for_function("[...document.images].every(i => i.complete)")
            print(f"    answer: {page.inner_text('#answer')[:110]}")
            scroll_to(page, "#form")
            # Stay long enough to read, and at least until the voice has finished.
            left = narration_seconds - (time.time() - began)
            page.wait_for_timeout(int(max(left, 5.0) * 1000))

        return self._record(name, 1.5, actions)

    def api_docs(self, name, seconds):
        def actions(page, ready):
            page.goto(URL + "/docs", wait_until="networkidle")
            page.wait_for_selector(".opblock-post")
            ready()
            began = time.time()
            page.wait_for_timeout(1200)
            post = page.locator(".opblock-post").first
            post.locator(".opblock-summary").click()
            page.wait_for_timeout(900)
            post.locator("button.try-out__btn").click()
            box = post.locator("textarea")
            box.fill('{"question": "Loan tree: income above 40k, debt ratio 0.5. Approve?"}')
            page.wait_for_timeout(900)
            post.locator("button.execute").click()
            response = post.locator(".live-responses-table .highlight-code").first
            response.wait_for(timeout=90000)
            response.evaluate("e => e.scrollIntoView({behavior: 'smooth', block: 'center'})")
            page.wait_for_timeout(int(max(seconds - (time.time() - began), 4.0) * 1000))

        return self._record(name, 1.4, actions)
