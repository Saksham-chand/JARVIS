"""
JARVIS - Brain Module (Gemini Version)
"""

import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# Remembers conversation
conversation_history = []

SYSTEM_PROMPT = """
You are Jarvis, a smart AI assistant that controls a Windows laptop.

When the user gives you a command, respond with a JSON object ONLY.
No extra text. No explanation. Just raw JSON.

Available actions:

{"action": "google_search",   "query": "..."}
{"action": "open_website",    "url": "..."}
{"action": "youtube_search",  "query": "..."}
{"action": "send_whatsapp",   "phone": "+91XXXXXXXXXX", "message": "..."}
{"action": "send_email",      "to": "email@gmail.com", "subject": "...", "body": "..."}
{"action": "open_app",        "app": "chrome/spotify/notepad/etc"}
{"action": "close_app",       "app": "chrome"}
{"action": "take_screenshot"}
{"action": "set_volume",      "level": 50}
{"action": "mute_volume"}
{"action": "increase_volume"}
{"action": "decrease_volume"}
{"action": "get_time"}
{"action": "get_battery"}
{"action": "lock_screen"}
{"action": "shutdown"}
{"action": "restart"}
{"action": "chat",            "reply": "your response here"}

Rules:
- Use "chat" for questions that don't need laptop control.
- If WhatsApp phone number is missing, use "chat" to ask for it.
- If email address is missing, use "chat" to ask for it.
- For contacts like "shashank sharma", "mummy", "papa" — put the name in the phone field, jarvis will look up the number.

Examples:
User: open google and search for cricket scores
-> {"action": "google_search", "query": "cricket scores"}

User: send whatsapp to mummy saying I will be late
-> {"action": "send_whatsapp", "phone": "mummy", "message": "I will be late"}

User: send whatsapp to shashank sharma saying hello
-> {"action": "send_whatsapp", "phone": "shashank sharma", "message": "hello"}

User: open spotify
-> {"action": "open_app", "app": "spotify"}

User: what time is it
-> {"action": "get_time"}

User: who is Elon Musk
-> {"action": "chat", "reply": "Elon Musk is a businessman and investor..."}
"""


def parse_command(user_input: str) -> dict:
    """Send command to Gemini, get back action dict."""

    conversation_history.append(f"User: {user_input}")

    full_prompt = SYSTEM_PROMPT + "\n\n" + "\n".join(conversation_history)

    try:
        response = model.generate_content(full_prompt)
        raw = response.text.strip()

        # Remove markdown code blocks if Gemini adds them
        raw = raw.replace("```json", "").replace("```", "").strip()

        conversation_history.append(f"Jarvis: {raw}")

        return json.loads(raw)

    except json.JSONDecodeError:
        return {"action": "chat", "reply": raw}

    except Exception as e:
        return {"action": "chat", "reply": f"Error in brain: {e}"}


def clear_history():
    """Forget the conversation so far."""
    conversation_history.clear()