"""Nova: a simple voice assistant for Windows."""

import logging
import re
import subprocess
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

import psutil
import pyautogui
import pyttsx3
import speech_recognition as sr

WAKE_WORD = "nova"

logging.basicConfig(
    filename="nova.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

SITES = {
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "google": "https://www.google.com",
    "instagram": "https://www.instagram.com",
    "gmail": "https://mail.google.com",
    "spotify": "https://open.spotify.com",
    "linkedin": "https://www.linkedin.com",
    "chatgpt": "https://chatgpt.com",
}

APPS = {
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "file explorer": "explorer",
}

# Longer prefixes come first, so "search for x" is not read as "search" + "for x"
SEARCHES = (
    ("search youtube for ", "YouTube", "https://www.youtube.com/results?search_query="),
    ("youtube search ", "YouTube", "https://www.youtube.com/results?search_query="),
    ("search for ", "Google", "https://www.google.com/search?q="),
    ("search ", "Google", "https://www.google.com/search?q="),
)

# Text-to-speech setup
engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)


def speak(message: str) -> None:
    """Print the message and say it aloud."""
    print(f"NOVA: {message}")
    engine.say(message)
    engine.runAndWait()


def has_word(command: str, *words: str) -> bool:
    """Return True if any of the words or phrases appears as a whole word."""
    return any(re.search(rf"\b{re.escape(word)}\b", command) for word in words)


def system_status() -> str:
    """Report current CPU and RAM usage."""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return f"CPU usage is {cpu} percent and RAM usage is {ram} percent"


def handle(command: str) -> str:
    """Carry out a command and return Nova's reply."""
    command = command.lower().strip()

    # Google and YouTube search
    for prefix, site, url in SEARCHES:
        if command.startswith(prefix):
            query = command.removeprefix(prefix).strip()
            if query:
                webbrowser.open(url + quote_plus(query))
                return f"Searching {site} for {query}"

    # Open apps and websites
    if has_word(command, "open", "launch", "start", "go to", "visit"):
        for name, exe in APPS.items():
            if has_word(command, name):
                try:
                    subprocess.Popen(exe)
                except OSError:
                    logging.exception("Could not open %s", name)
                    return f"Sorry, I couldn't open {name}"
                return f"Opening {name}"

        for name, url in SITES.items():
            if has_word(command, name):
                webbrowser.open(url)
                return f"Opening {name}"

        return "I don't know that app or website yet"

    # Volume control
    if has_word(command, "volume up", "louder"):
        pyautogui.press("volumeup", presses=5)
        return "Volume increased"

    if has_word(command, "volume down", "quieter"):
        pyautogui.press("volumedown", presses=5)
        return "Volume decreased"

    if has_word(command, "mute", "unmute"):
        pyautogui.press("volumemute")
        return "Toggled mute"

    # System status
    if has_word(command, "system status", "cpu", "ram"):
        return system_status()

    # Time and date
    if has_word(command, "time"):
        return "It is " + datetime.now().strftime("%I:%M %p").lstrip("0")

    if has_word(command, "date", "today"):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y")

    # Help
    if has_word(command, "help", "what can you do"):
        return (
            "I can open apps and websites, search Google and YouTube, "
            "control the volume, and tell you the time, date and system status"
        )

    # Greeting
    if has_word(command, "hello", "hi"):
        return "Hello! How can I help you?"

    return "Sorry, I can't do that yet"


def listen(recognizer: sr.Recognizer, source: sr.Microphone) -> str:
    """Listen once and return the text, or an empty string if nothing was understood."""
    print("Listening...")
    try:
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        text = recognizer.recognize_google(audio)
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return ""

    print("You:", text)
    return text.lower().strip()


def main() -> None:
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        # Measure background noise once, at the start
        recognizer.adjust_for_ambient_noise(source, duration=1)
        speak("Hello! I am Nova. Say Nova, followed by your command.")

        while True:
            try:
                text = listen(recognizer, source)
            except sr.RequestError:
                speak("Speech recognition service is unavailable.")
                break

            # Wake word check: "nova ..." or "hey nova ..."
            match = re.match(rf"(?:hey )?{WAKE_WORD}\b(.*)", text)
            if not match:
                continue

            command = match.group(1).strip()
            logging.info("Command received: %s", command)

            if command in ("quit", "exit", "stop"):
                speak("Goodbye!")
                break

            speak(handle(command) if command else "Yes? Say Nova and then your command.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nNOVA: Goodbye!")