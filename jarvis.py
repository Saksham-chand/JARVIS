"""
JARVIS - Main File
Run this file to start Jarvis.
  python jarvis.py         -> voice mode
  python jarvis.py --text  -> type instead of speak (for testing)
"""

import os
import sys
import time
from dotenv import load_dotenv

from voice import speak, listen, wait_for_wake_word
from brain import parse_command, clear_history
from contacts import get_phone, get_email
import actions

load_dotenv()

JARVIS_NAME = os.getenv("JARVIS_NAME", "Jarvis")


# ─────────────────────────────────────────────
#  ACTION DISPATCHER
#  Reads the action from brain.py and runs it
# ─────────────────────────────────────────────

def dispatch(action_dict: dict) -> str:

    action = action_dict.get("action", "chat")

    if action == "google_search":
        return actions.google_search(action_dict.get("query", ""))

    elif action == "open_website":
        return actions.open_website(action_dict.get("url", ""))

    elif action == "youtube_search":
        return actions.youtube_search(action_dict.get("query", ""))

    elif action == "send_whatsapp":
        phone   = action_dict.get("phone", "")
        message = action_dict.get("message", "")

        # If ChatGPT gave a name instead of number, look it up
        if not phone.startswith("+"):
            phone = get_phone(phone)

        if not phone:
            return "I need a phone number. Who should I send it to?"

        return actions.send_whatsapp(phone, message)

    elif action == "send_email":
        to      = action_dict.get("to", "")
        subject = action_dict.get("subject", "Message from Jarvis")
        body    = action_dict.get("body", "")

        # If a name was given instead of email, look it up
        if "@" not in to:
            to = get_email(to)

        if not to:
            return "I need an email address. Who should I send it to?"

        return actions.send_email(to, subject, body)

    elif action == "open_app":
        return actions.open_app(action_dict.get("app", ""))

    elif action == "close_app":
        return actions.close_app(action_dict.get("app", ""))

    elif action == "take_screenshot":
        return actions.take_screenshot()

    elif action == "set_volume":
        return actions.set_volume(int(action_dict.get("level", 50)))

    elif action == "mute_volume":
        return actions.mute_volume()

    elif action == "increase_volume":
        return actions.increase_volume()

    elif action == "decrease_volume":
        return actions.decrease_volume()

    elif action == "get_time":
        return actions.get_time()

    elif action == "get_battery":
        return actions.get_battery()

    elif action == "lock_screen":
        return actions.lock_screen()

    elif action == "shutdown":
        return actions.shutdown()

    elif action == "restart":
        return actions.restart()

    elif action == "chat":
        return action_dict.get("reply", "I didn't understand that.")

    else:
        return f"I don't know how to do that yet."


# ─────────────────────────────────────────────
#  STARTUP
# ─────────────────────────────────────────────

def startup():
    print("""
╔══════════════════════════════════════════╗
║         J.A.R.V.I.S  ONLINE             ║
║  Just A Rather Very Intelligent System  ║
╚══════════════════════════════════════════╝
    """)
    speak(f"{JARVIS_NAME} online. All systems ready. Say {JARVIS_NAME} to wake me up.")


# ─────────────────────────────────────────────
#  VOICE MODE
# ─────────────────────────────────────────────

def run_voice_mode():
    startup()

    while True:
        try:
            # Wait for wake word "Jarvis"
            woken = wait_for_wake_word()
            if not woken:
                break

            # Acknowledge
            speak("Yes, how can I help?")
            time.sleep(0.3)

            # Listen for command
            command = listen()

            if not command:
                speak("I didn't catch that. Please try again.")
                continue

            # Exit commands
            if any(word in command for word in ["goodbye", "bye", "exit", "quit", "shut down jarvis"]):
                speak("Goodbye! Have a great day!")
                break

            # Clear memory
            if "clear memory" in command or "forget everything" in command:
                clear_history()
                speak("Memory cleared. Starting fresh.")
                continue

            # Process command
            print(f"\n⚙️  Processing: {command}")
            action_dict = parse_command(command)
            print(f"📋 Action: {action_dict}")

            # Run the action
            result = dispatch(action_dict)

            # Speak the result
            speak(result)

        except KeyboardInterrupt:
            speak("Shutting down. Goodbye!")
            break
        except Exception as e:
            print(f"[Error] {e}")
            speak("I ran into an error. Please try again.")


# ─────────────────────────────────────────────
#  TEXT MODE (for testing without mic)
# ─────────────────────────────────────────────

def run_text_mode():
    startup()
    speak("Text mode active. Type your commands below.")

    while True:
        try:
            command = input("\n👤 You: ").strip().lower()

            if not command:
                continue

            if command in ["exit", "quit", "bye", "goodbye"]:
                speak("Goodbye!")
                break

            if "clear memory" in command:
                clear_history()
                speak("Memory cleared.")
                continue

            action_dict = parse_command(command)
            print(f"📋 Action: {action_dict}")

            result = dispatch(action_dict)
            speak(result)

        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except Exception as e:
            print(f"[Error] {e}")


# ─────────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    if "--text" in sys.argv:
        run_text_mode()
    else:
        run_voice_mode()