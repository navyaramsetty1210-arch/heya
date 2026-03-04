# main.py
import speech_recognition as sr
from train_ml import pipeline          # ML pipeline lives in train_ml.py
from assistant_router import handle_command, random_telugu_funny  # make sure you define random_telugu_funny in assistant_router.py
from speech import speak   # make sure this import is here

class EventBus:
    def post(self, event: str, data: str):
        if event == "speak":
            print(f"[BUS] {data}")
            speak(data)   # ✅ actually speak it

def transcribe(recognizer, audio):
    try:
        return recognizer.recognize_google(audio)
    except (sr.UnknownValueError, sr.RequestError):
        return None

def main():
    bus = EventBus()
    recognizer = sr.Recognizer()
    with sr.Microphone() as mic:
        recognizer.adjust_for_ambient_noise(mic, duration=0.7)
        print("🎙️ Listening...")

        while True:
            audio = recognizer.listen(mic)
            text = transcribe(recognizer, audio)
            if not text:
                continue
            print(f"📝 Heard: {text}")

            # Exit command
            if text.lower() in ["exit", "quit", "stop", "goodbye"]:
                print("👋 Exiting assistant...")
                break

            # --- Intent classification ---
            intent = pipeline.predict([text])[0]
            conf = max(pipeline.predict_proba([text])[0])
            print(f"[DEBUG] Dispatch intent='{intent}' conf={conf:.2f}")

            # Normalize intent string so it matches commands.py
            normalized_text = intent.replace("_", " ")

            if conf > 0.02:  # trust only if confidence is decent
                handled = handle_command(bus=bus, text=normalized_text)
                if handled:
                    continue
            else:
                msg = "Sorry, I didn't get that. Can you please repeat it again or go for another command?"
                bus.post("speak", msg)   # sends to EventBus
                speak(msg)               # actually speaks it out loud (from speech.py)

if __name__ == "__main__":
    main()
