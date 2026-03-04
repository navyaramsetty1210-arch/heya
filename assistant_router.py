from asyncio import subprocess
from sys import platform
import time
import os
import pyttsx3
import random
import threading
import re
import webbrowser
import random
from speech import speak
from datetime import datetime
from intent_hybrid import get_intent
from commands import handle_command
from smalltalk import generate_reply

def speak(text: str):
    """Speak text aloud using pyttsx3 in a fresh thread."""
    print(f"[SPEAK] {text}")
    def _run():
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    threading.Thread(target=_run).start()

_last_ts = 0
_DEBOUNCE_MS = 700

ALIASES = {
    "vs code": "vscode",
    "visual studio code": "vscode",
}

def _should_execute():
    global _last_ts
    now = time.time() * 1000
    if (now - _last_ts) < _DEBOUNCE_MS:
        return False
    _last_ts = now
    return True

def _normalize_intent_to_phrase(intent: str) -> str:
    phrase = intent.replace("_", " ").lower()
    for k, v in ALIASES.items():
        phrase = phrase.replace(k, v)
    return phrase
import random
from speech import speak

def random_telugu_funny(bus):
    telugu_jokes = [
        "Mahesh Babu dialogue: 'Nenu oka sari cheppina 100 sari cheppina la.' — My dad when I forget to switch off the fan.",
        "IPL commentary: 'Sixer!' — Me eating pani puri: 'Sixer ante 6 puri batch.'",
        "Pawan Kalyan: 'Nenu cheppina mata okkate!' — Me after promising to wash dishes but not doing it."
    ]
    reply = random.choice(telugu_jokes)
    bus.post("speak", reply)
    speak(reply)
    return True
def dispatch(text: str, bus):
    """Route recognized text to the right intent handler."""
    if not _should_execute():
        return None

    # normalize once at the start
    t = text.lower().strip()

    intent, conf = get_intent(text)
    print(f"[DEBUG] Dispatch intent='{intent}' conf={conf:.2f}")

    # Conversational intents
    if intent == "greet":
        reply = "Hello Navya, how can I help you today?"
        speak(reply)
        bus.post("speak", reply)
        return None

    if intent == "farewell":
        reply = "Goodbye! Have a wonderful day."
        speak(reply)
        bus.post("speak", reply)
        return None

    if intent == "tell_time":
        now = datetime.now().strftime("%H:%M")
        reply = f"The time is {now}"
        speak(reply)
        bus.post("speak", reply)
        return None

    if intent == "tell_date":
        today = datetime.now().strftime("%d %B %Y")
        reply = f"Today's date is {today}"
        speak(reply)
        bus.post("speak", reply)
        return None

    if intent == "tell_quote":
        quotes = [
            "The only limit to our realization of tomorrow is our doubts of today.",
            "Success is not final, failure is not fatal: it is the courage to continue that counts.",
            "Happiness depends upon ourselves.",
            "Do what you can, with what you have, where you are."
        ]
        reply = random.choice(quotes)
        speak(reply)
        bus.post("speak", reply)
        return None

    # --- English / General jokes ---
    if text == "tell me joke" or "joke" in t:
        jokes = [
            "Why do Java developers wear glasses? Because they don’t C#!",
            "Parallel lines have so much in common… it’s a shame they’ll never meet.",
            "WiFi went down for 5 minutes… I met my family. They seem nice.",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Me: I’ll just take a quick nap. Also me: wakes up 3 hours later like Windows Update.",
            "Life is short. Smile while you still have teeth.",
            "I put my phone on airplane mode… but it didn’t fly.",
        ]
        reply = random.choice(jokes) 
        bus.post("speak", reply) 
        speak(reply) # <-- make sure to call speak here 
        return True

    # --- Telugu / Tollywood meme jokes ---
    

    



    


    # Handle smalltalk
    if intent == "smalltalk":
        reply = generate_reply(text)
        speak(reply)
        bus.post("speak", reply)
        return None

    if intent == "set_timer":
        # Example: parse duration from text
        match = re.search(r"(\d+)\s*(minute|hour|second)", text.lower())
        if match:
            value, unit = match.groups()
            reply = f"Setting a timer for {value} {unit}(s)."
            speak(reply)
            bus.post("speak", reply)
            # Start timer thread
            seconds = int(value) * (60 if unit.startswith("minute") else 3600 if unit.startswith("hour") else 1)
            threading.Thread(target=lambda: (time.sleep(seconds), speak("⏰ Timer finished!"))).start()
        return None

    if intent == "open_calendar":
        reply = "Opening Calendar"
        speak(reply)
        bus.post("speak", reply)
        webbrowser.open("https://calendar.google.com/calendar/u/0/r?pli=1")  # Windows Calendar URI
        return None
    if intent == "open_settings":
        reply = "Opening Settings"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start ms-settings:")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "System Preferences"])
        elif platform.system() == "Linux":
            subprocess.Popen(["gnome-control-center"])

        return None
    if intent == "close_settings":
        reply = "Closing Settings"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im SystemSettings.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"System Preferences\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-control-center")
        return None
    if intent == "close_notepad":
        reply = "Closing Notepad"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im notepad.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"TextEdit\"'")
        elif platform.system() == "Linux":
            os.system("pkill gedit")  # assuming gedit is the default text editor
        return None
    if intent == "close_calculator":
        reply = "Closing Calculator"
        speak(reply)
        bus.post("speak", reply)
 
        if platform.system() == "Windows":
            os.system("taskkill /im calc.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Calculator\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-calculator")
        return None
    if intent == "open_spotify":
        reply = "Opening Spotify"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start spotify")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Spotify"])
        elif platform.system() == "Linux":
            subprocess.Popen(["spotify"])
        return None
    if intent == "close_spotify":
        reply = "Closing Spotify"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im spotify.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Spotify\"'")
        elif platform.system() == "Linux":
            os.system("pkill spotify")
        return None
    if intent == "close_youtube":
        reply = "Closing YouTube"
        speak(reply)
        bus.post("speak", reply)

        # Since YouTube runs in the browser, we close the browser process
        if platform.system() == "Windows":
            os.system("taskkill /im chrome.exe /f")   # if opened in Chrome
            os.system("taskkill /im msedge.exe /f")   # if opened in Edge
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Google Chrome\"'")
            os.system("osascript -e 'quit app \"Microsoft Edge\"'")
        elif platform.system() == "Linux":
            os.system("pkill chrome")
            os.system("pkill microsoft-edge")
        return None
    if intent == "close_google":
        reply = "Closing Google"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im chrome.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Google Chrome\"'")
        elif platform.system() == "Linux":
            os.system("pkill chrome")
        return None
    if intent == "close_gmail":
        reply = "Closing Gmail"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
        # Close Chrome or Edge if Gmail is open there
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im msedge.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Google Chrome\"'")
            os.system("osascript -e 'quit app \"Microsoft Edge\"'")
        elif platform.system() == "Linux":
            os.system("pkill chrome")
            os.system("pkill microsoft-edge")
        return None
    if intent == "close_vscode":
        reply = "Closing Visual Studio Code"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im Code.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Visual Studio Code\"'")
        elif platform.system() == "Linux":
            os.system("pkill code")
        return None
    if intent == "close_chrome":
        reply = "Closing Chrome"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im chrome.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Google Chrome\"'")
        elif platform.system() == "Linux":
            os.system("pkill chrome")
        return None
    if intent == "close_edge":
        reply = "Closing Microsoft Edge"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft Edge\"'")
        elif platform.system() == "Linux":
            os.system("pkill microsoft-edge")
        return None
    if intent == "close_word":
        reply = "Closing Microsoft Word"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im WINWORD.EXE /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft Word\"'")
        elif platform.system() == "Linux":
            os.system("pkill libreoffice")  # assuming LibreOffice Writer is the Word equivalent
        return None
    if intent == "close_excel":
        reply = "Closing Microsoft Excel"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im EXCEL.EXE /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft Excel\"'")
        elif platform.system() == "Linux":
            os.system("pkill libreoffice-calc")  # assuming LibreOffice Calc is the Excel equivalent
        return None
    if intent == "close_powerpoint":
        reply = "Closing Microsoft PowerPoint"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im POWERPNT.EXE /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft PowerPoint\"'")
        elif platform.system() == "Linux":
            os.system("pkill libreoffice-impress")  # assuming LibreOffice Impress is the PowerPoint equivalent
        return None
    if intent == "open_edge":
        reply = "Opening Microsoft Edge"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start msedge")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft Edge"])
        elif platform.system() == "Linux":
            subprocess.Popen(["microsoft-edge"])
        return None
    # --- Open Outlook ---
    if intent == "open_outlook":
        reply = "Opening Microsoft Outlook"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start outlook")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft Outlook"])
        elif platform.system() == "Linux":
            subprocess.Popen(["outlook"])  # adjust if you use another mail client
        return None


    # --- Close Outlook ---
    if intent == "close_outlook":
        reply = "Closing Microsoft Outlook"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im OUTLOOK.EXE /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft Outlook\"'")
        elif platform.system() == "Linux":
            os.system("pkill outlook")
        return None
    if intent == "open_word":
        reply = "Opening Microsoft Word"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start winword")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft Word"])
        elif platform.system() == "Linux":
            subprocess.Popen(["libreoffice", "--writer"])  # assuming LibreOffice Writer is the Word equivalent
        return None
    if intent == "open_excel":
        reply = "Opening Microsoft Excel"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start excel")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft Excel"])
        elif platform.system() == "Linux":
            subprocess.Popen(["libreoffice", "--calc"])  # assuming LibreOffice Calc is the Excel equivalent
        return None
    if intent == "open_powerpoint":
        reply = "Opening Microsoft PowerPoint"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start powerpnt")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft PowerPoint"])
        elif platform.system() == "Linux":
            subprocess.Popen(["libreoffice", "--impress"])  # assuming LibreOffice Impress is the PowerPoint equivalent
        return None
    # --- Open File Explorer ---
    if intent == "open_file_explorer":
        reply = "Opening File Explorer"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("explorer")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "."])  # opens Finder at current directory
        elif platform.system() == "Linux":
            subprocess.Popen(["xdg-open", "."])  # opens default file manager
        return None
    # --- Close File Explorer ---
    if intent == "close_file_explorer":
        reply = "Closing File Explorer"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im explorer.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Finder\"'")
        elif platform.system() == "Linux":
            os.system("pkill nautilus")  # adjust if using another file manager (e.g., dolphin, thunar)
        return None
    # --- Open Task Manager ---
    if intent == "open_task_manager":
        reply = "Opening Task Manager"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start taskmgr")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is Activity Monitor
            subprocess.Popen(["open", "-a", "Activity Monitor"])
        elif platform.system() == "Linux":
            # Common Linux task managers: gnome-system-monitor or ksysguard
            subprocess.Popen(["gnome-system-monitor"])  # adjust if using another
        return None
    # --- Close Task Manager ---
    if intent == "close_task_manager":
        reply = "Closing Task Manager"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im Taskmgr.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Activity Monitor\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-system-monitor")  # adjust if using another
        return None
    # --- Open Control Panel ---
    if intent == "open_control_panel":
        reply = "Opening Control Panel"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("control")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is System Preferences (now System Settings)
            subprocess.Popen(["open", "-a", "System Preferences"])
        elif platform.system() == "Linux":
            # Common Linux desktop environments use different settings managers
            subprocess.Popen(["gnome-control-center"])  # adjust if using KDE (systemsettings)
        return None
        # --- Close Control Panel ---
    if intent == "close_control_panel":
        reply = "Closing Control Panel"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im control.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"System Preferences\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-control-center")  # adjust if using KDE (systemsettings)
        return None
    # --- Open Music Player ---
    if intent == "open_music_player":
        reply = "Opening Music Player"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
        # Groove Music or Windows Media Player
            os.system("start wmplayer")  # change to "start mswindowsmusic:" if Groove is default
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Music"])  # Apple Music app
        elif platform.system() == "Linux":
            subprocess.Popen(["rhythmbox"])  # adjust if using another player (vlc, audacious, etc.)
        return None
    # --- Close Music Player ---
    if intent == "close_music_player":
        reply = "Closing Music Player"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im wmplayer.exe /f")
            os.system("taskkill /im GrooveMusic.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Music\"'")
        elif platform.system() == "Linux":
            os.system("pkill rhythmbox")  # adjust if using another player
        return None
    # --- Open Microsoft Teams ---
    if intent == "open_teams":
        reply = "Opening Microsoft Teams"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start teams")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Microsoft Teams"])
        elif platform.system() == "Linux":
            subprocess.Popen(["teams"])  # adjust if installed differently (e.g., teams-for-linux)
        return None
    # --- Close Microsoft Teams ---
    if intent == "close_teams":
        reply = "Closing Microsoft Teams"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im Teams.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Microsoft Teams\"'")
        elif platform.system() == "Linux":
            os.system("pkill teams")
        return None
    # --- Open Zoom ---
    if intent == "open_zoom":
        reply = "Opening Zoom"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start zoom")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "zoom.us"])
        elif platform.system() == "Linux":
            subprocess.Popen(["zoom"])  # adjust if installed differently
        return None
    # --- Close Zoom ---
    if intent == "close_zoom":
        reply = "Closing Zoom"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im Zoom.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"zoom.us\"'")
        elif platform.system() == "Linux":
            os.system("pkill zoom")
        return None
    # --- Open Command Prompt ---
    if intent == "open_command_prompt":
        reply = "Opening Command Prompt"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start cmd")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is Terminal
            subprocess.Popen(["open", "-a", "Terminal"])
        elif platform.system() == "Linux":
            subprocess.Popen(["gnome-terminal"])  # adjust if using another terminal (konsole, xterm, etc.)
        return None
    # --- Close Command Prompt ---
    if intent == "close_command_prompt":
        reply = "Closing Command Prompt"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im cmd.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Terminal\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-terminal")  # adjust if using another terminal
        return None
    # --- Open OneDrive ---
    if intent == "open_onedrive":
        reply = "Opening OneDrive"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start onedrive")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "OneDrive"])
        elif platform.system() == "Linux":
            subprocess.Popen(["onedrive"])  # requires onedrive client installed
        return None
# --- Close OneDrive ---
    if intent == "close_onedrive":
        reply = "Closing OneDrive"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("taskkill /im OneDrive.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"OneDrive\"'")
        elif platform.system() == "Linux":
            os.system("pkill onedrive")
        return None
    # --- Open Dropbox ---
    if intent == "open_dropbox":
        reply = "Opening Dropbox"
        speak(reply)
        bus.post("speak", reply)
        if platform.system() == "Windows":
            os.system("start dropbox")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Dropbox"])
        elif platform.system() == "Linux":
            subprocess.Popen(["dropbox"])  # requires Dropbox client installed
        return None
    # --- Close Dropbox ---
    if intent == "close_dropbox":
        reply = "Closing Dropbox"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im Dropbox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Dropbox\"'")
        elif platform.system() == "Linux":
            os.system("pkill dropbox")

        return None
    if intent == "restart_computer":
        reply = "Restarting the computer"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("shutdown /r /t 0")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'tell app \"System Events\" to restart'")
        elif platform.system() == "Linux":
            os.system("reboot")

        return None
    if intent == "shutdown_computer":
        reply = "Shutting down the computer"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("shutdown /s /t 0")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'tell app \"System Events\" to shut down'")
        elif platform.system() == "Linux":
            os.system("shutdown now")

        return None
    if intent == "create_note":
        reply = "Creating a note"
        speak(reply)
        bus.post("speak", reply)
        # Example: save to a text file
        with open("notes.txt", "a") as f:
            f.write(text + "\n")
        return None

    if intent == "calculate_math":
        reply = "Calculating..."
        speak(reply)
        bus.post("speak", reply)
        try:
            result = eval(text)  # ⚠️ sandbox this for safety
            speak(f"The result is {result}")
            bus.post("speak", f"The result is {result}")
        except Exception:
            speak("Sorry, I couldn't calculate that.")
        return None

    if intent == "get_news":
        reply = "Fetching latest news"
        speak(reply)
        bus.post("speak", reply)
        # Example: open a news site
        webbrowser.open("https://news.google.com")
        return None

    if intent == "lock_screen":
        reply = "Locking the screen"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("rundll32.exe user32.dll,LockWorkStation")
        elif platform.system() == "Darwin":  # macOS
            os.system("/System/Library/CoreServices/Menu\\ Extras/User.menu/Contents/Resources/CGSession -suspend")
        elif platform.system() == "Linux":
            # Common Linux desktop environments
            os.system("gnome-screensaver-command -l")  # GNOME
            # os.system("dm-tool lock")  # LightDM
            # os.system("loginctl lock-session")  # systemd

        return None
    if intent == "log_off":
        reply = "Logging off the current session"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("shutdown /l")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'tell application \"System Events\" to log out'")
        elif platform.system() == "Linux":
            os.system("gnome-session-quit --logout --no-prompt")  # adjust if using KDE or other DE

        return None
    # --- Open Facebook ---
    if intent == "open_facebook":
        reply = "Opening Facebook"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin" or platform.system() == "Linux":
            # Facebook is web-based, so open in default browser
            webbrowser.open("https://www.facebook.com")

        return None
    



    # --- Close Facebook ---
    if intent == "close_facebook":
        reply = "Closing Facebook"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
            os.system("osascript -e 'quit app \"Firefox\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")
            os.system("pkill chromium")
        return None
    # --- Open Twitter ---
    if intent == "open_twitter":
        reply = "Opening Twitter"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin" or platform.system() == "Linux":
            # Twitter (X) is web-based, so open in default browser
            webbrowser.open("https://www.twitter.com")

        return None


    # --- Close Twitter ---
    if intent == "close_twitter":
        reply = "Closing Twitter"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
            os.system("osascript -e 'quit app \"Firefox\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")
            os.system("pkill chromium")

        return None
    # --- Open LinkedIn ---
    if intent == "open_linkedin":
        reply = "Opening LinkedIn"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin" or platform.system() == "Linux":
            # LinkedIn is web-based, so open in default browser
            webbrowser.open("https://www.linkedin.com")

        return None


    # --- Close LinkedIn ---
    if intent == "close_linkedin":
        reply = "Closing LinkedIn"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
            os.system("osascript -e 'quit app \"Firefox\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")
            os.system("pkill chromium")

        return None
    # --- Open WhatsApp ---
    if intent == "open_whatsapp":
        reply = "Opening WhatsApp"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start whatsapp")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "WhatsApp"])
        elif platform.system() == "Linux":
            subprocess.Popen(["whatsapp"])  # adjust if using WhatsApp desktop client
            # Alternatively, open web version:
            # webbrowser.open("https://web.whatsapp.com")

        return None


    # --- Close WhatsApp ---
    if intent == "close_whatsapp":
        reply = "Closing WhatsApp"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im WhatsApp.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"WhatsApp\"'")
        elif platform.system() == "Linux":
            os.system("pkill whatsapp")

        return None
    # --- Open Paint ---
    if intent == "open_paint":
        reply = "Opening Paint"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start mspaint")
        elif platform.system() == "Darwin":  # macOS
            # macOS doesn't have Paint; fallback to Preview or a similar app
            subprocess.Popen(["open", "-a", "Preview"])
        elif platform.system() == "Linux":
            # Common Linux alternatives: Pinta, KolourPaint, GIMP
            subprocess.Popen(["pinta"])  # adjust if using another

        return None


    # --- Close Paint ---
    if intent == "close_paint":
        reply = "Closing Paint"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im mspaint.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Preview\"'")
        elif platform.system() == "Linux":
            os.system("pkill pinta")  # adjust if using another

        return None
    # --- Open Snipping Tool ---
    if intent == "open_snipping_tool":
        reply = "Opening Snipping Tool"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start snippingtool")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is Screenshot utility
            subprocess.Popen(["open", "-a", "Screenshot"])
        elif platform.system() == "Linux":
            # Common Linux alternatives: gnome-screenshot, flameshot
            subprocess.Popen(["gnome-screenshot"])  # adjust if using flameshot

        return None


    # --- Close Snipping Tool ---
    if intent == "close_snipping_tool":
        reply = "Closing Snipping Tool"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im SnippingTool.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Screenshot\"'")
        elif platform.system() == "Linux":
            os.system("pkill gnome-screenshot")  # adjust if using flameshot

        return None
    # --- Open Sticky Notes ---
    if intent == "open_sticky_notes":
        reply = "Opening Sticky Notes"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start stikynot")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is Notes app
            subprocess.Popen(["open", "-a", "Notes"])
        elif platform.system() == "Linux":
            # Common Linux alternatives: xpad, gnote
            subprocess.Popen(["xpad"])  # adjust if using gnote

        return None


    # --- Close Sticky Notes ---
    if intent == "close_sticky_notes":
        reply = "Closing Sticky Notes"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im StikyNot.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Notes\"'")
        elif platform.system() == "Linux":
            os.system("pkill xpad")  # adjust if using gnote

        return None
    # --- Open Steam ---
    if intent == "open_steam":
        reply = "Opening Steam"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start steam")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Steam"])
        elif platform.system() == "Linux":
            subprocess.Popen(["steam"])  # requires Steam client installed

        return None


    # --- Close Steam ---
    if intent == "close_steam":
        reply = "Closing Steam"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im steam.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Steam\"'")
        elif platform.system() == "Linux":
            os.system("pkill steam")

        return None
    # --- Open Adobe Reader ---
    if intent == "open_adobe_reader":
        reply = "Opening Adobe Reader"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start acrord32")  # Adobe Reader executable
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Adobe Acrobat Reader"])
        elif platform.system() == "Linux":
            subprocess.Popen(["acroread"])  # adjust if using evince/okular as alternatives

        return None


    # --- Close Adobe Reader ---
    if intent == "close_adobe_reader":
        reply = "Closing Adobe Reader"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im AcroRd32.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Adobe Acrobat Reader\"'")
        elif platform.system() == "Linux":
            os.system("pkill acroread")

        return None
    # --- Open Photoshop ---
    if intent == "open_photoshop":
        reply = "Opening Adobe Photoshop"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start photoshop")  # assumes Photoshop is in PATH
            # alternatively: subprocess.Popen([r"C:\\Program Files\\Adobe\\Adobe Photoshop\\Photoshop.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Adobe Photoshop"])
        elif platform.system() == "Linux":
            # Photoshop is not native; fallback to GIMP or Wine
            subprocess.Popen(["gimp"])  # adjust if using Wine-installed Photoshop

        return None


    # --- Close Photoshop ---
    if intent == "close_photoshop":
        reply = "Closing Adobe Photoshop"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im Photoshop.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Adobe Photoshop\"'")
        elif platform.system() == "Linux":
            os.system("pkill gimp")  # adjust if using Wine-installed Photoshop

        return None
    # --- Open Skype ---
    if intent == "open_skype":
        reply = "Opening Skype"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start skype")
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Skype"])
        elif platform.system() == "Linux":
            subprocess.Popen(["skypeforlinux"])  # official client
            # alternatively: subprocess.Popen(["skype"]) if installed differently

        return None


    # --- Close Skype ---
    if intent == "close_skype":
        reply = "Closing Skype"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im skype.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Skype\"'")
        elif platform.system() == "Linux":
            os.system("pkill skypeforlinux")
            # alternatively: os.system("pkill skype")

        return None
    


    
    # --- Open Telegram ---
    if intent == "open_telegram":
        reply = "Opening Telegram"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start telegram")
            # alternatively: subprocess.Popen([r"C:\\Users\\<YourUser>\\AppData\\Roaming\\Telegram Desktop\\Telegram.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Telegram"])
        elif platform.system() == "Linux":
            subprocess.Popen(["telegram-desktop"])  # official client

        return None


    # --- Close Telegram ---
    if intent == "close_telegram":
        reply = "Closing Telegram"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im Telegram.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Telegram\"'")
        elif platform.system() == "Linux":
            os.system("pkill telegram-desktop")

        return None
    # --- Open Discord ---
    if intent == "open_discord":
        reply = "Opening Discord"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start discord")
            # alternatively: subprocess.Popen([r"C:\\Users\\<YourUser>\\AppData\\Local\\Discord\\Update.exe", "--processStart", "Discord.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Discord"])
        elif platform.system() == "Linux":
            subprocess.Popen(["discord"])  # official client

        return None


    # --- Close Discord ---
    if intent == "close_discord":
        reply = "Closing Discord"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im Discord.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Discord\"'")
        elif platform.system() == "Linux":
            os.system("pkill discord")

        return None
    # --- Open Slack ---
    if intent == "open_slack":
        reply = "Opening Slack"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start slack")
            # alternatively: subprocess.Popen([r"C:\\Users\\<YourUser>\\AppData\\Local\\slack\\slack.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Slack"])
        elif platform.system() == "Linux":
            subprocess.Popen(["slack"])  # official client

        return None


    # --- Close Slack ---
    if intent == "close_slack":
        reply = "Closing Slack"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im slack.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Slack\"'")
        elif platform.system() == "Linux":
            os.system("pkill slack")

        return None
    # --- Open Device Manager ---
    if intent == "open_device_manager":
        reply = "Opening Device Manager"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("devmgmt.msc")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is System Information
            subprocess.Popen(["open", "-a", "System Information"])
        elif platform.system() == "Linux":
            # Linux doesn't have Device Manager; fallback to lshw or hardinfo
            subprocess.Popen(["hardinfo"])  # adjust if using lshw or another tool

        return None


    # --- Close Device Manager ---
    if intent == "close_device_manager":
        reply = "Closing Device Manager"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im mmc.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"System Information\"'")
        elif platform.system() == "Linux":
            os.system("pkill hardinfo")  # adjust if using lshw or another tool

        return None
    # --- Open Registry Editor ---
    if intent == "open_registry_editor":
        reply = "Opening Registry Editor"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("regedit")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is not available; fallback to defaults command
            subprocess.Popen(["open", "-a", "Terminal"])
            # user can run: defaults read/write for plist configs
        elif platform.system() == "Linux":
            # Linux doesn't have Registry Editor; fallback to dconf-editor or gconf-editor
            subprocess.Popen(["dconf-editor"])  # adjust if using gconf-editor

        return None


    # --- Close Registry Editor ---
    if intent == "close_registry_editor":
        reply = "Closing Registry Editor"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im regedit.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Terminal\"'")
        elif platform.system() == "Linux":
            os.system("pkill dconf-editor")  # adjust if using gconf-editor

        return None
    # --- Open Git Bash ---
    if intent == "open_git_bash":
        reply = "Opening Git Bash"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            # Default Git Bash installation path
            subprocess.Popen([r"C:\\Program Files\\Git\\git-bash.exe"])
        elif platform.system() == "Darwin":  # macOS
            # macOS doesn't have Git Bash; fallback to Terminal
            subprocess.Popen(["open", "-a", "Terminal"])
        elif platform.system() == "Linux":
            # Linux users typically use bash directly
            subprocess.Popen(["gnome-terminal", "--", "bash"])

        return None


    # --- Close Git Bash ---
    if intent == "close_git_bash":
        reply = "Closing Git Bash"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im git-bash.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Terminal\"'")
        elif platform.system() == "Linux":
            os.system("pkill bash")

        return None
    # --- Open Evernote ---
    if intent == "open_evernote":
        reply = "Opening Evernote"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start evernote")
            # alternatively: subprocess.Popen([r"C:\\Program Files (x86)\\Evernote\\Evernote\\Evernote.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Evernote"])
        elif platform.system() == "Linux":
            # Evernote is not native; fallback to web version
            webbrowser.open("https://www.evernote.com")

        return None


    # --- Close Evernote ---
    if intent == "close_evernote":
        reply = "Closing Evernote"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im Evernote.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Evernote\"'")
        elif platform.system() == "Linux":
            # If using web version, closing browser tab is manual
            os.system("pkill evernote")  # adjust if using native client via Wine

        return None
    # --- Open Windows Defender ---
    if intent == "open_windows_defender":
        reply = "Opening Windows Defender"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("start windowsdefender:")
            # alternatively: os.system("start windowsdefender://")
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent is System Preferences > Security
            subprocess.Popen(["open", "-a", "System Preferences"])
        elif platform.system() == "Linux":
            # Linux equivalent: ClamAV or other antivirus frontends
            subprocess.Popen(["clamtk"])  # adjust if using another

        return None


    # --- Close Windows Defender ---
    if intent == "close_windows_defender":
        reply = "Closing Windows Defender"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im MSASCui.exe /f")
            # newer versions use SecurityHealthSystray.exe
            os.system("taskkill /im SecurityHealthSystray.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"System Preferences\"'")
        elif platform.system() == "Linux":
            os.system("pkill clamtk")

        return None
    # --- Open Antivirus ---
    if intent == "open_antivirus":
        reply = "Opening Antivirus"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            # Default to Windows Security (Defender)
            os.system("start windowsdefender:")
            # For third-party antivirus, adjust path:
            # subprocess.Popen([r"C:\\Program Files\\AVAST Software\\Avast\\AvastUI.exe"])
        elif platform.system() == "Darwin":  # macOS
            # macOS equivalent: Security & Privacy in System Preferences
            subprocess.Popen(["open", "-a", "System Preferences"])
        elif platform.system() == "Linux":
            # Common Linux antivirus frontends: ClamTK
            subprocess.Popen(["clamtk"])  # adjust if using another

        return None


    # --- Close Antivirus ---
    if intent == "close_antivirus":
        reply = "Closing Antivirus"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            # Close Windows Defender UI
            os.system("taskkill /im MSASCui.exe /f")
            os.system("taskkill /im SecurityHealthSystray.exe /f")
            # For third-party antivirus, adjust process name:
            # os.system("taskkill /im avastui.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"System Preferences\"'")
        elif platform.system() == "Linux":
            os.system("pkill clamtk")

        return None
    # --- Open Antivirus ---# --- Open Netflix ---
    if intent == "open_netflix":
        reply = "Opening Netflix"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin":  # Windows/macOS
            # Netflix is web-based, so open in default browser
            webbrowser.open("https://www.netflix.com")
        elif platform.system() == "Linux":
            webbrowser.open("https://www.netflix.com")

        return None


    # --- Close Netflix ---
    if intent == "close_netflix":
        reply = "Closing Netflix"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")

        return None
    # --- Open Prime Video ---
    if intent == "open_prime_video":
        reply = "Opening Prime Video"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin":  # Windows/macOS
            # Prime Video is web-based, so open in default browser
            webbrowser.open("https://www.primevideo.com")
        elif platform.system() == "Linux":
            webbrowser.open("https://www.primevideo.com")

        return None


    # --- Close Prime Video ---
    if intent == "close_prime_video":
        reply = "Closing Prime Video"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")

        return None
    # --- Open Hotstar ---
    if intent == "open_hotstar":
        reply = "Opening Hotstar"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows" or platform.system() == "Darwin":  # Windows/macOS
            # Hotstar is web-based, so open in default browser
            webbrowser.open("https://www.hotstar.com")
        elif platform.system() == "Linux":
            webbrowser.open("https://www.hotstar.com")

        return None


    # --- Close Hotstar ---
    if intent == "close_hotstar":
        reply = "Closing Hotstar"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im msedge.exe /f")
            os.system("taskkill /im chrome.exe /f")
            os.system("taskkill /im firefox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"Safari\"'")
            os.system("osascript -e 'quit app \"Google Chrome\"'")
        elif platform.system() == "Linux":
            os.system("pkill firefox")
            os.system("pkill chrome")

        return None
    # --- Open VMware ---
    if intent == "open_vmware":
        reply = "Opening VMware"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            # Default VMware Workstation path
            subprocess.Popen([r"C:\\Program Files (x86)\\VMware\\VMware Workstation\\vmware.exe"])
        elif platform.system() == "Darwin":  # macOS
            # VMware Fusion
            subprocess.Popen(["open", "-a", "VMware Fusion"])
        elif platform.system() == "Linux":
            # VMware Workstation Player
            subprocess.Popen(["vmware"])

        return None


    # --- Close VMware ---
    if intent == "close_vmware":
        reply = "Closing VMware"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im vmware.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"VMware Fusion\"'")
        elif platform.system() == "Linux":
            os.system("pkill vmware")

        return None
    # --- Open VirtualBox ---
    if intent == "open_virtualbox":
        reply = "Opening VirtualBox"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            subprocess.Popen([r"C:\\Program Files\\Oracle\\VirtualBox\\VirtualBox.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "VirtualBox"])
        elif platform.system() == "Linux":
            subprocess.Popen(["virtualbox"])

        return None


# --- Close VirtualBox ---
    if intent == "close_virtualbox":
        reply = "Closing VirtualBox"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im VirtualBox.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"VirtualBox\"'")
        elif platform.system() == "Linux":
            os.system("pkill virtualbox")

        return None
    # --- Open PyCharm ---
    if intent == "open_pycharm":
        reply = "Opening PyCharm"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            subprocess.Popen([r"C:\\Program Files\\JetBrains\\PyCharm\\bin\\pycharm64.exe"])
        elif platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "PyCharm"])
        elif platform.system() == "Linux":
            subprocess.Popen(["pycharm"])  # assumes PyCharm is in PATH

        return None


    # --- Close PyCharm ---
    if intent == "close_pycharm":
        reply = "Closing PyCharm"
        speak(reply)
        bus.post("speak", reply)

        if platform.system() == "Windows":
            os.system("taskkill /im pycharm64.exe /f")
        elif platform.system() == "Darwin":  # macOS
            os.system("osascript -e 'quit app \"PyCharm\"'")
        elif platform.system() == "Linux":
            os.system("pkill pycharm")

        return None
    


    # Normalize and try command handler
    phrase = _normalize_intent_to_phrase(intent)
    result = handle_command(bus=bus, text=phrase)
    if result:
        speak(f"Executing {phrase}")
        return None

    # Soft keyword nudge for common cases
    t = text.lower()
    if "notepad" in t:
        if handle_command(bus=bus, text="open notepad"):
            os.system("notepad")
            speak("Opening Notepad")
            return None

    if "calculator" in t:
        if handle_command(bus=bus, text="open calculator"):
            os.system("calc")
            speak("Opening Calculator")
            return True

    if "youtube" in t:
        if handle_command(bus=bus, text="open youtube"):
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")
            return True

    if "gmail" in t or "email" in t or "mail" in t:
        if handle_command(bus=bus, text="open gmail"):
            speak("Opening Gmail")
            return True
        
    if "settings" in t:
        if handle_command(bus=bus, text="open settings"):
            speak("Opening settings")
            return True
        if intent == "calculate_math": 
            handle_command(bus, text) # pass raw text to your math/conversion handler 
            return
        # Fallback
        msg = f"I didn’t understand '{text}'. Try saying 'open notepad' or 'tell me a joke' or something else."
        speak(msg)
        bus.post("speak", msg)
        return None
