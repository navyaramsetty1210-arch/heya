# speech.py
import pyttsx3

engine = pyttsx3.init()

def speak(text: str):
    print(f"[SPEAK] {text}")
    engine.say(text)
    engine.runAndWait()
