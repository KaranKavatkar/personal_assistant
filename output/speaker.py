import sys
import threading
import pyttsx3

speak_lock = threading.Lock()   # only one voice at a time

def speak(text):
    with speak_lock:
        print(f"Assistant: {text}")
        if sys.platform == "win32":
            import comtypes
            comtypes.CoInitialize()   # needed to speak from a timer thread
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.say(text)
        engine.runAndWait()
        engine.stop()