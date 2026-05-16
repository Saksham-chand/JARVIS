"""
JARVIS - Voice Module
Handles listening (mic -> text) and speaking (text -> audio)
"""

import os
import pyttsx3
import speech_recognition as sr
from dotenv import load_dotenv

load_dotenv()

WAKE_WORD = os.getenv("WAKE_WORD", "jarvis")

# ─────────────────────────────────────────────
#  SPEAKING
# ─────────────────────────────────────────────

engine = pyttsx3.init()

def configure_voice():
    voices = engine.getProperty("voices")
    for voice in voices:
        if "david" in voice.name.lower() or "mark" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            break
    engine.setProperty("rate", 175)
    engine.setProperty("volume", 0.9)

configure_voice()

def speak(text: str):
    """Make Jarvis say something out loud."""
    print(f"\n🤖 Jarvis: {text}\n")
    engine.say(text)
    engine.runAndWait()


# ─────────────────────────────────────────────
#  LISTENING
# ─────────────────────────────────────────────

recognizer = sr.Recognizer()
recognizer.pause_threshold = 1.0
recognizer.dynamic_energy_threshold = True

def listen() -> str:
    """Listen from mic and return what you said."""
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            return ""

    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print(f"👤 You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Speech service unavailable. Check your internet.")
        return ""


def wait_for_wake_word() -> bool:
    """Keep listening silently until you say 'Jarvis'."""
    print(f"\n💤 Sleeping... Say '{WAKE_WORD.capitalize()}' to wake me up.")

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        while True:
            try:
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=4)
                text = recognizer.recognize_google(audio, language="en-IN").lower()
                if WAKE_WORD in text:
                    print("🔔 Wake word detected!")
                    return True
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError:
                continue
            except KeyboardInterrupt:
                return False