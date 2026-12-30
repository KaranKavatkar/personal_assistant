import pyttsx3

def speak(text):
    print(f"Assistant: {text}")
    engine = pyttsx3.init()   # fresh instance every call — avoids the "stops after 1st time" bug
    engine.setProperty('rate', 175)
    engine.say(text)
    engine.runAndWait()
    engine.stop()