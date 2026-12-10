# Demo video

Builds `demo.mp4`: an AI voice-over, animated diagrams and a screen recording of the app.
All tools are free. Run the commands from the project folder, in Command Prompt.

## Install (once)

**1. ffmpeg** (joins the video). Check with `ffmpeg -version`. If it is missing:

```bat
winget install Gyan.FFmpeg
```

Then open a new Command Prompt.

**2. Python packages**, in their own environment so the app is not touched:

```bat
py -3.11 -m venv video\.venv
video\.venv\Scripts\python.exe -m pip install -r video\requirements.txt
video\.venv\Scripts\python.exe -m playwright install ffmpeg
```

This installs:

- **Manim Community** draws the animations. On Windows, pip is enough. LaTeX is not needed.
- **edge-tts** makes the voice. It needs internet: the script text is sent to Microsoft.
- **Playwright** records the app, using the Microsoft Edge that comes with Windows.

## Build

Start the app in one window, **without** `--reload`:

```bat
C:\venvs\pdf-chatbot\Scripts\activate.bat
uvicorn app.main:app
```

Then in another window:

```bat
video\.venv\Scripts\python.exe video\make_video.py
```

It takes about 7 minutes and asks the app 6 real questions.

## Change something

| To change | Edit |
|---|---|
| What the voice says | `script.md` (lines starting with `>`) |
| The demo questions | `script.md` (`Question typed:` lines) |
| The voice or its speed | `VOICE` and `RATE` at the top of `make_video.py` |
| The animations | `scenes.py` |
| The screen recording | `record.py` |

Each line of the voice-over lights up one step in the diagrams, so if you add or remove a line in
scene 2 or 3, update the `self.step(...)` numbers in `scenes.py` too.

Watch the video after every build: the answers come from a live model, so their wording can change.
