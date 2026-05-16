"""
JARVIS - Actions Module (Updated)
Google, YouTube, Spotify, WhatsApp chat, ChatGPT
"""

import os
import time
import smtplib
import webbrowser
import subprocess
import urllib.parse
import pyautogui
import pywhatkit
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5


# ─────────────────────────────────────────────
#  GOOGLE
# ─────────────────────────────────────────────

def google_search(query: str) -> str:
    """Open Chrome and search Google. Fixed — no double open."""
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
    subprocess.Popen([CHROME, url])
    return f"Searching Google for {query}"


def open_website(url: str) -> str:
    if not url.startswith("http"):
        url = "https://" + url
    subprocess.Popen([CHROME, url])
    return f"Opening {url}"


# ─────────────────────────────────────────────
#  YOUTUBE
# ─────────────────────────────────────────────

def youtube_search(query: str) -> str:
    """Search YouTube and show results to choose from."""
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
    subprocess.Popen([CHROME, url])
    return f"Here are YouTube results for {query}. Click the one you want to watch."


def youtube_play(query: str) -> str:
    """
    Search YouTube and automatically click and play the first video result.
    Uses pyautogui to click the first video thumbnail.
    """
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
    subprocess.Popen([CHROME, url])

    # Wait for page to load
    time.sleep(4)

    # Click the first video result
    # YouTube first video thumbnail is always around this position
    # pyautogui finds it by looking for the first video link
    try:
        # Press Tab twice to focus first video then Enter to open it
        pyautogui.hotkey("alt", "d")       # Focus address bar
        time.sleep(0.5)
        pyautogui.hotkey("ctrl", "l")      # Select address bar
        time.sleep(0.3)
        pyautogui.press("tab")             # Move to page
        time.sleep(0.3)

        # Use keyboard shortcut to click first result
        pyautogui.hotkey("ctrl", "f")      # Open find
        time.sleep(0.5)
        pyautogui.typewrite(query[:15], interval=0.05)
        time.sleep(0.5)
        pyautogui.press("escape")
        time.sleep(0.3)

        # Click first video thumbnail position (works for most screens)
        pyautogui.click(x=360, y=400)
        time.sleep(1)

        return f"Playing {query} on YouTube"
    except Exception as e:
        return f"Opened YouTube results for {query}. Please click the video you want."


# ─────────────────────────────────────────────
#  SPOTIFY
# ─────────────────────────────────────────────

SPOTIFY_PATH = rf"C:\Users\{os.getenv('USERNAME')}\AppData\Roaming\Spotify\Spotify.exe"

def spotify_play(song: str = None) -> str:
    """Open Spotify and play a song by name using keyboard shortcuts."""
    try:
        # Open Spotify if not running
        subprocess.Popen([SPOTIFY_PATH])
        time.sleep(3)

        if song:
            # Press Ctrl+L to focus search bar in Spotify
            pyautogui.hotkey("ctrl", "l")
            time.sleep(0.5)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.typewrite(song, interval=0.05)
            time.sleep(1)
            pyautogui.press("enter")
            time.sleep(2)
            # Press Tab to move to first result and Enter to play
            pyautogui.press("tab")
            time.sleep(0.3)
            pyautogui.press("enter")
            return f"Playing {song} on Spotify"
        else:
            return "Spotify is open. What should I play?"
    except Exception as e:
        return f"Could not control Spotify: {e}"


def spotify_pause() -> str:
    """Pause or resume Spotify."""
    try:
        pyautogui.hotkey("ctrl", "alt", "p") # Global Spotify shortcut (if set)
        # Fallback: space bar if Spotify window is focused
        subprocess.Popen([SPOTIFY_PATH])
        time.sleep(1)
        pyautogui.press("space")
        return "Spotify paused"
    except Exception as e:
        return f"Could not pause Spotify: {e}"


def spotify_next() -> str:
    """Skip to next song on Spotify."""
    try:
        subprocess.Popen([SPOTIFY_PATH])
        time.sleep(1)
        pyautogui.hotkey("ctrl", "right")
        return "Playing next song on Spotify"
    except Exception as e:
        return f"Could not skip song: {e}"


def spotify_previous() -> str:
    """Go to previous song on Spotify."""
    try:
        subprocess.Popen([SPOTIFY_PATH])
        time.sleep(1)
        pyautogui.hotkey("ctrl", "left")
        return "Playing previous song on Spotify"
    except Exception as e:
        return f"Could not go to previous song: {e}"


# ─────────────────────────────────────────────
#  WHATSAPP — FULL CHAT CONTROL
# ─────────────────────────────────────────────

def open_whatsapp_chat(contact_name: str) -> str:
    """
    Open WhatsApp Web and open a specific contact's chat.
    After this Jarvis waits for you to say 'send message: hello'
    """
    try:
        url = f"https://web.whatsapp.com"
        subprocess.Popen([CHROME, url])
        time.sleep(5)  # Wait for WhatsApp Web to load

        # Click the search box at top left
        pyautogui.hotkey("ctrl", "f")
        time.sleep(1)

        # Type contact name
        pyautogui.typewrite(contact_name, interval=0.08)
        time.sleep(2)

        # Press Enter to open the first matching chat
        pyautogui.press("enter")
        time.sleep(1)

        return f"Opened chat with {contact_name} on WhatsApp. What message should I send?"
    except Exception as e:
        return f"Could not open WhatsApp chat: {e}"


def send_whatsapp_message_in_chat(message: str) -> str:
    """
    Type and send a message in the currently open WhatsApp chat.
    Call this AFTER open_whatsapp_chat().
    """
    try:
        # Click the message input box at bottom
        # WhatsApp Web message box is roughly at bottom center of screen
        screen_width, screen_height = pyautogui.size()
        msg_box_x = screen_width // 2
        msg_box_y = screen_height - 80

        pyautogui.click(msg_box_x, msg_box_y)
        time.sleep(0.5)

        # Type the message
        pyautogui.typewrite(message, interval=0.05)
        time.sleep(0.3)

        # Press Enter to send
        pyautogui.press("enter")
        time.sleep(0.5)

        return f"Message sent: {message}"
    except Exception as e:
        return f"Could not send message: {e}"


def send_whatsapp(phone_number: str, message: str) -> str:
    """Send WhatsApp instantly via pywhatkit (phone number method)."""
    try:
        pywhatkit.sendwhatmsg_instantly(
            phone_number,
            message,
            wait_time=15,
            tab_close=True
        )
        return f"WhatsApp message sent to {phone_number}"
    except Exception as e:
        return f"Could not send WhatsApp: {e}"


# ─────────────────────────────────────────────
#  CHATGPT
# ─────────────────────────────────────────────

def open_chatgpt(query: str = None) -> str:
    """Open ChatGPT in browser and optionally type a question."""
    try:
        subprocess.Popen([CHROME, "https://chatgpt.com"])
        time.sleep(4)

        if query:
            # Click the message input box
            screen_width, screen_height = pyautogui.size()
            pyautogui.click(screen_width // 2, screen_height - 100)
            time.sleep(1)
            pyautogui.typewrite(query, interval=0.05)
            time.sleep(0.3)
            pyautogui.press("enter")
            return f"Asked ChatGPT: {query}"

        return "ChatGPT is open. What do you want to ask?"
    except Exception as e:
        return f"Could not open ChatGPT: {e}"


def search_chatgpt_history(keyword: str) -> str:
    """Open ChatGPT and search for a past conversation."""
    try:
        subprocess.Popen([CHROME, "https://chatgpt.com"])
        time.sleep(4)

        # Click search icon (top left in ChatGPT sidebar)
        pyautogui.hotkey("ctrl", "shift", "o")  # Opens history panel
        time.sleep(1)

        # Search box appears — type keyword
        pyautogui.typewrite(keyword, interval=0.05)
        time.sleep(1.5)
        pyautogui.press("enter")

        return f"Searching ChatGPT history for: {keyword}"
    except Exception as e:
        return f"Could not search ChatGPT history: {e}"


# ─────────────────────────────────────────────
#  OPEN / CLOSE APPS
# ─────────────────────────────────────────────

APP_MAP = {
    "notepad":        "notepad.exe",
    "calculator":     "calc.exe",
    "paint":          "mspaint.exe",
    "chrome":         CHROME,
    "firefox":        r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "edge":           r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "spotify":        SPOTIFY_PATH,
    "whatsapp":       rf"C:\Users\{os.getenv('USERNAME')}\AppData\Local\WhatsApp\WhatsApp.exe",
    "discord":        rf"C:\Users\{os.getenv('USERNAME')}\AppData\Local\Discord\Update.exe",
    "vscode":         rf"C:\Users\{os.getenv('USERNAME')}\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "vs code":        rf"C:\Users\{os.getenv('USERNAME')}\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "explorer":       "explorer.exe",
    "file explorer":  "explorer.exe",
    "task manager":   "taskmgr.exe",
    "cmd":            "cmd.exe",
    "word":           "WINWORD.EXE",
    "excel":          "EXCEL.EXE",
    "powerpoint":     "POWERPNT.EXE",
}

def open_app(app_name: str) -> str:
    key  = app_name.lower().strip()
    path = APP_MAP.get(key)
    if path:
        try:
            subprocess.Popen([path])
            return f"Opening {app_name}"
        except:
            pass
    try:
        subprocess.Popen(["start", app_name], shell=True)
        return f"Opening {app_name}"
    except Exception as e:
        return f"Could not open {app_name}: {e}"

def close_app(app_name: str) -> str:
    try:
        subprocess.run(["taskkill", "/f", "/im", f"{app_name}.exe"],
                       capture_output=True)
        return f"Closed {app_name}"
    except Exception as e:
        return f"Could not close {app_name}: {e}"


# ─────────────────────────────────────────────
#  SYSTEM
# ─────────────────────────────────────────────

def take_screenshot() -> str:
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        desktop   = os.path.join(os.path.expanduser("~"), "Desktop",
                                 f"screenshot_{timestamp}.png")
        pyautogui.screenshot().save(desktop)
        return f"Screenshot saved to Desktop"
    except Exception as e:
        return f"Could not take screenshot: {e}"

def set_volume(level: int) -> str:
    try:
        from ctypes import cast, POINTER
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        devices   = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume    = cast(interface, POINTER(IAudioEndpointVolume))
        volume.SetMasterVolumeLevelScalar(level / 100.0, None)
        return f"Volume set to {level}%"
    except Exception as e:
        return f"Could not set volume: {e}"

def mute_volume() -> str:
    pyautogui.press("volumemute")
    return "Volume muted"

def increase_volume() -> str:
    for _ in range(5):
        pyautogui.press("volumeup")
    return "Volume increased"

def decrease_volume() -> str:
    for _ in range(5):
        pyautogui.press("volumedown")
    return "Volume decreased"

def get_time() -> str:
    return datetime.now().strftime("It is %I:%M %p on %A, %B %d, %Y")

def get_battery() -> str:
    try:
        import psutil
        b = psutil.sensors_battery()
        if b:
            status = "charging" if b.power_plugged else "not charging"
            return f"Battery is at {b.percent:.0f}%, {status}"
        return "Could not read battery"
    except:
        return "Install psutil for battery info"

def lock_screen() -> str:
    subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])
    return "Screen locked"

def shutdown() -> str:
    subprocess.run(["shutdown", "/s", "/t", "60"])
    return "Shutting down in 60 seconds"

def restart() -> str:
    subprocess.run(["shutdown", "/r", "/t", "5"])
    return "Restarting in 5 seconds"

def send_email(to_address: str, subject: str, body: str) -> str:
    try:
        msg = MIMEMultipart()
        msg["From"]    = EMAIL_ADDRESS
        msg["To"]      = to_address
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, to_address, msg.as_string())
        return f"Email sent to {to_address}"
    except Exception as e:
        return f"Could not send email: {e}"