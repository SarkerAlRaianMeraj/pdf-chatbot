"""Build video/demo.mp4 from video/script.md.

    1. voice      edge-tts reads each line of the script
    2. animation  Manim draws the diagrams and cards, timed to the voice
    3. recording  Playwright records the running app
    4. assembly   ffmpeg joins everything, with fades and burned-in subtitles

Start the app first (uvicorn app.main:app), then:
    video\\.venv\\Scripts\\python.exe video\\make_video.py
"""
import asyncio
import json
import re
import shutil
import subprocess
import sys
import urllib.request
import wave
from pathlib import Path

import edge_tts

from record import URL, Recorder

HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"
VOICE = "en-GB-RyanNeural"
RATE = "+3%"
LEAD, GAP, TAIL = 0.45, 0.3, 0.7       # silence before, between and after lines (seconds)
FADE = 0.35
SAMPLE_RATE = 48000
SCENES = {"1": "intro", "2": "build", "3": "answer", "4": "models", "5": "demo", "6": "api", "7": "limits"}
# Spelled so the voice says them properly. Subtitles keep the normal spelling.
SAY = {"PyMuPDF": "Pie Mew P D F", "BM25": "B M twenty five", "FAISS": "face", "bge-small": "B G E small",
       "FastAPI": "Fast A P I"}
SHOW = {"A U C": "AUC", "S V M": "SVM"}


def run(*cmd, cwd=None):
    r = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True, errors="replace")
    if r.returncode:
        sys.exit(f"Command failed: {' '.join(str(c) for c in cmd[:6])} ...\n{r.stderr[-2500:]}")
    return r.stdout


def ffmpeg(*args, cwd=None):
    run("ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args, cwd=cwd)


def seconds_of(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path))


def check_app():
    try:
        # Long timeout: a server started with --reload may be busy restarting.
        with urllib.request.urlopen(URL + "/health", timeout=60) as r:
            assert json.load(r)["status"] == "ok"
    except Exception as e:
        sys.exit(f"The app is not running at {URL} ({type(e).__name__}).\n"
                 "Start it first:  uvicorn app.main:app")


# ---------------------------------------------------------------- script

def read_script():
    """script.md -> list of parts: {"key", "question", "lines": [text, ...]}."""
    parts, scene, part = [], None, None
    for line in (HERE / "script.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"## Scene (\d)", line):
            scene = SCENES[m.group(1)]
            part = None
            if scene != "demo":
                part = {"key": scene, "question": None, "lines": []}
                parts.append(part)
        elif m := re.match(r"### 5([a-z])", line):
            part = {"key": f"demo_{m.group(1)}", "question": None, "lines": []}
            parts.append(part)
        elif m := re.match(r"Question typed: `(.+)`", line):
            part["question"] = m.group(1)
        elif line.startswith("> ") and part:
            part["lines"].append(line[2:].strip())
    return parts


# ---------------------------------------------------------------- 1. voice

def make_voice(parts):
    """One MP3 per scene (per question in the demo). Returns the timing of every line."""
    audio = BUILD / "audio"
    audio.mkdir(parents=True, exist_ok=True)
    timing = {}
    for part in parts:
        key = part["key"]
        track = bytearray(silence(LEAD))
        lines = []
        for i, shown in enumerate(part["lines"]):
            spoken = shown
            for word, sound in SAY.items():
                spoken = spoken.replace(word, sound)
            mp3, wav = audio / f"{key}_{i}.mp3", audio / f"{key}_{i}.wav"
            asyncio.run(edge_tts.Communicate(spoken, VOICE, rate=RATE).save(str(mp3)))
            ffmpeg("-i", mp3, "-ar", SAMPLE_RATE, "-ac", 1, wav)
            with wave.open(str(wav)) as w:
                frames = w.readframes(w.getnframes())
            start = len(track) / 2 / SAMPLE_RATE
            lines.append({"text": shown, "start": start, "dur": len(frames) / 2 / SAMPLE_RATE})
            track += frames
            track += silence(GAP if i < len(part["lines"]) - 1 else TAIL)
        full = audio / f"{key}.wav"
        with wave.open(str(full), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SAMPLE_RATE)
            w.writeframes(bytes(track))
        ffmpeg("-i", full, "-b:a", "160k", audio / f"{key}.mp3")
        timing[key] = {"lines": lines, "duration": len(track) / 2 / SAMPLE_RATE}
        print(f"  {key}: {timing[key]['duration']:.1f} s")
    return timing


def silence(seconds):
    return bytes(int(seconds * SAMPLE_RATE) * 2)


# ---------------------------------------------------------------- 2. animation

def render(scene_class):
    media = BUILD / "manim"
    run(sys.executable, "-m", "manim", "render", "-r", "1920,1080", "--fps", "30", "--disable_caching",
        "--media_dir", media, "-o", scene_class, "scenes.py", scene_class, cwd=HERE)
    found = list(media.rglob(f"{scene_class}.mp4"))
    if not found:
        sys.exit(f"Manim made no video for {scene_class}")
    print(f"  {scene_class}: {seconds_of(found[0]):.1f} s")
    return found[0]


# ---------------------------------------------------------------- 4. assembly

def normal(out, source, seconds, skip=0.0, still=False):
    """Any input -> a silent 1920x1080, 30 fps clip of exactly `seconds`."""
    head = ["-loop", "1"] if still else []
    # tpad repeats the last frame if the source is a little short.
    ffmpeg(*head, "-i", source, "-vf",
           f"fps=30,trim=start={skip:.3f},setpts=PTS-STARTPTS,scale=1920:1080,format=yuv420p,"
           "tpad=stop_mode=clone:stop_duration=15",
           "-t", f"{seconds:.3f}", "-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", out)
    return out


def join(out, clips):
    listing = out.with_suffix(".txt")
    listing.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
    ffmpeg("-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", out)
    return out


def stamp(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def subtitle_pieces(text, limit=84):
    """Cut a line of narration into subtitles of at most about two rows."""
    pieces = []
    for sentence in re.split(r"(?<=[.?!:])\s+", text):
        current = ""
        for word in sentence.split():
            if current and len(current) + len(word) + 1 > limit:
                pieces.append(current)
                current = word
            else:
                current = f"{current} {word}".strip()
        if pieces and len(pieces[-1]) + len(current) + 1 <= limit and len(current) < 25:
            pieces[-1] += " " + current
        elif current:
            pieces.append(current)
    return pieces


def write_subtitles(path, lines):
    entries = []
    for line in lines:
        text = line["text"]
        for spoken, shown in SHOW.items():
            text = text.replace(spoken, shown)
        pieces = subtitle_pieces(text)
        total, t = sum(len(p) for p in pieces), line["start"]
        for p in pieces:
            d = line["dur"] * len(p) / total       # longer text stays longer
            entries.append(f"{len(entries) + 1}\n{stamp(t)} --> {stamp(t + d)}\n{p}\n")
            t += d
    path.write_text("\n".join(entries), encoding="utf-8")


def finish_part(key, video, timing, seconds):
    """Add voice, subtitles and fades to one part."""
    srt = BUILD / f"{key}.srt"
    write_subtitles(srt, timing["lines"])
    out = BUILD / f"part_{key}.mp4"
    style = ("FontName=Segoe UI,FontSize=13,PrimaryColour=&H00FFFFFF,OutlineColour=&H50000000,"
             "BorderStyle=3,Outline=2,Shadow=0,MarginV=10")
    end = seconds - FADE
    # Run inside build/ so the subtitle filter gets a plain file name (Windows paths confuse it).
    ffmpeg("-i", video, "-i", BUILD / "audio" / f"{key}.mp3",
           "-vf", f"subtitles={srt.name}:force_style='{style}',"
                  f"fade=t=in:st=0:d={FADE},fade=t=out:st={end:.3f}:d={FADE}",
           # loudnorm brings the voice up to the usual volume for online video.
           "-af", f"loudnorm=I=-16:TP=-1.5,apad,afade=t=out:st={end:.3f}:d={FADE}",
           "-t", f"{seconds:.3f}", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-r", "30",
           "-c:a", "aac", "-b:a", "160k", "-ar", SAMPLE_RATE, "-ac", 2, out, cwd=BUILD)
    return out


def main():
    check_app()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("ffmpeg is not installed or not on PATH (see video/README.md).")
    BUILD.mkdir(exist_ok=True)
    parts = read_script()

    print("1. Voice")
    timing = make_voice(parts)
    # The API scene is a screen recording for the first line, then a card of error codes.
    api_split = timing["api"]["lines"][1]["start"]
    timing["api"]["card_duration"] = timing["api"]["duration"] - api_split
    # The card is its own animation, so its clock starts at zero.
    (BUILD / "timing.json").write_text(json.dumps(timing, indent=1), encoding="utf-8")

    print("2. Screen recording")
    recordings = {}
    with Recorder(BUILD / "recordings") as rec:
        rec.home_screenshot(BUILD / "home.png")
        for part in parts:
            if part["question"]:
                print(f"  {part['key']}: {part['question']}")
                recordings[part["key"]] = rec.question(part["key"], part["question"],
                                                       timing[part["key"]]["duration"])
        print("  api: /docs")
        recordings["api"] = rec.api_docs("api", api_split)

    print("3. Animation (takes a few minutes)")
    animations = {name: render(name) for name in ("Intro", "Build", "Answer", "Models", "ApiCodes", "Limits")}

    print("4. Putting it together")
    finished = []
    for part in parts:
        key = part["key"]
        t = timing[key]
        total = t["duration"]
        if key == "intro":
            split = t["lines"][2]["start"]
            video = join(BUILD / "intro_video.mp4", [
                normal(BUILD / "intro_a.mp4", animations["Intro"], split),
                normal(BUILD / "intro_b.mp4", BUILD / "home.png", total - split, still=True)])
        elif key == "api":
            path, skip, length = recordings[key]
            first = max(api_split, length)
            video = join(BUILD / "api_video.mp4", [
                normal(BUILD / "api_a.mp4", path, first, skip),
                normal(BUILD / "api_b.mp4", animations["ApiCodes"], total - api_split)])
            # If the recording ran long, the second line of the voice waits for the card.
            if first > api_split:
                delay_second_line(key, t, api_split, first - api_split)
            total += first - api_split
        elif key in recordings:
            path, skip, length = recordings[key]
            total = max(total, length)
            video = normal(BUILD / f"{key}_video.mp4", path, total, skip)
        else:
            video = normal(BUILD / f"{key}_video.mp4", animations[key.capitalize()], total)
        finished.append(finish_part(key, video, t, total))
        print(f"  {key}: {total:.1f} s")

    out = HERE / "demo.mp4"
    join(BUILD / "demo.mp4", finished)
    shutil.move(BUILD / "demo.mp4", out)
    length = seconds_of(out)
    print(f"\nDone: {out}\nLength: {int(length // 60)} min {int(length % 60)} s, "
          f"{out.stat().st_size / 1e6:.0f} MB")
    if not 180 <= length <= 300:
        print("WARNING: the task asks for 3 to 5 minutes. Shorten or lengthen script.md, or change RATE.")


def delay_second_line(key, timing, at, extra):
    """Insert `extra` seconds of silence into a scene's voice at time `at`, and move later subtitles."""
    audio = BUILD / "audio"
    with wave.open(str(audio / f"{key}.wav")) as w:
        frames = w.readframes(w.getnframes())
    cut = int((at - GAP / 2) * SAMPLE_RATE) * 2
    full = audio / f"{key}_delayed.wav"
    with wave.open(str(full), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(frames[:cut] + silence(extra) + frames[cut:])
    ffmpeg("-i", full, "-b:a", "160k", audio / f"{key}.mp3")
    for line in timing["lines"]:
        if line["start"] >= at - 0.01:
            line["start"] += extra


if __name__ == "__main__":
    main()
