import os
import subprocess
from datetime import datetime
from pathlib import Path
from urllib.parse import quote, quote_plus
import webbrowser

# name: (what to start, process to close). Only apps listed here can be controlled.
APPS = {
    "notepad": ("notepad.exe", "notepad.exe"),
    "calculator": ("calc.exe", "CalculatorApp.exe"),
    "paint": ("mspaint.exe", "mspaint.exe"),
    "spotify": ("spotify:", "Spotify.exe"),
    "chrome": ("chrome", "chrome.exe"),
    "vscode": ("code", "Code.exe"),
}

NOTES_DIR = Path(__file__).resolve().parent.parent / "data"

MEDIA_KEYS = {
    "play_pause": "playpause", "next": "nexttrack", "previous": "prevtrack",
    "volume_up": "volumeup", "volume_down": "volumedown", "mute": "volumemute",
}


def _key(name):
    return name.lower().replace(" ", "")


def open_app(name):
    if _key(name) not in APPS:
        return f"I can open only: {', '.join(APPS)}."
    try:
        os.startfile(APPS[_key(name)][0])
    except OSError:
        return f"I couldn't find {name} on this computer."
    return f"Opening {name}."


def close_app(name):
    if _key(name) not in APPS:
        return f"I can close only: {', '.join(APPS)}."
    # no /F flag, so apps can still ask you to save your work
    done = subprocess.run(["taskkill", "/IM", APPS[_key(name)][1]], capture_output=True)
    return f"Asked {name} to close." if done.returncode == 0 else f"I couldn't close {name}."


def write_in_notepad(text):
    NOTES_DIR.mkdir(exist_ok=True)
    path = NOTES_DIR / f"note_{datetime.now():%Y%m%d_%H%M%S}.txt"
    path.write_text(text, encoding="utf-8")
    subprocess.Popen(["notepad.exe", str(path)])
    return "I wrote it in Notepad."


def spotify_search(query):
    os.startfile(f"spotify:search:{quote(query)}")
    return f"Showing '{query}' in Spotify."


def youtube_search(query):
    webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
    return f"Searching YouTube for '{query}'."


def media_control(action):
    if action not in MEDIA_KEYS:
        return f"Unknown action. Use one of: {', '.join(MEDIA_KEYS)}."
    import pyautogui
    pyautogui.press(MEDIA_KEYS[action])
    return f"Done: {action.replace('_', ' ')}."
