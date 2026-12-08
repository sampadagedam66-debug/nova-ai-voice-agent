import re
import subprocess
import webbrowser
import speech_recognition as sr
import pyttsx3
from datetime import datetime
from urllib.parse import quote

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

WAKE_WORD = "nova"

# Text-to-speech setup
engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)


# Nova speaks
def speak(message: str) -> None:
    engine.say(message)
    engine.runAndWait()


# Check for whole words only
def has_word(command: str, *words: str) -> bool:
    return any(re.search(rf"\b{re.escape(word)}\b", command) for word in words)


# Handle commands
def handle(command: str) -> str:
    command = command.lower().strip()

    # YouTube search
    if command.startswith(("youtube search ", "search youtube for ")):
        if command.startswith("youtube search "):
            query = command.replace("youtube search ", "", 1)
        else:
            query = command.replace("search youtube for ", "", 1)

        if query.strip():
            webbrowser.open(
                f"https://www.youtube.com/results?search_query={quote(query)}"
            )
            return f"Searching YouTube for {query}"

    # Google search
    if command.startswith(("search ", "search for ")):
        query = command.replace("search for ", "", 1)
        query = query.replace("search ", "", 1) if command.startswith("search ") else query

        if query.strip():
            webbrowser.open(f"https://www.google.com/search?q={quote(query)}")
            return f"Searching Google for {query}"

    # Greeting
    if has_word(command, "hello", "hi"):
        return "Hello! How can I help you?"

    # Help
    if has_word(command, "help", "what can you do"):
        return "I can open apps and websites, search Google and YouTube, and tell you the time and date"

    # Time and date
    if has_word(command, "time"):
        return "It is " + datetime.now().strftime("%I:%M %p").lstrip("0")

    if has_word(command, "date", "today"):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y")

    # Open Windows apps
    if has_word(command, "open", "launch", "start"):
        for name, exe in APPS.items():
            if has_word(command, name):
                subprocess.Popen(exe)
                return f"Opening {name}"

    # Website opening
    if has_word(command, "open", "launch", "go to", "visit"):
        for name, url in SITES.items():
            if has_word(command, name):
                webbrowser.open(url)
                return f"Opening {name}"

        return "I don't know that website yet"

    return "Sorry, I can't do that yet"


# Listen to voice
def listen() -> str:
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("NOVA: Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower().strip()

    except sr.UnknownValueError:
        return "unrecognized"

    except sr.RequestError:
        return "service_error"


# Main program
speak("Hello! I am Nova. Say Nova, followed by your command.")

while True:
    text = listen()

    # Wake word check
    if text != "service_error":
        text = text.removeprefix("hey ").strip()

        if not text.startswith(WAKE_WORD):
            continue  # not talking to Nova, so listen again

        text = text.removeprefix(WAKE_WORD).strip()

    if text in ("quit", "exit", "stop"):
        speak("Goodbye!")
        print("NOVA: Goodbye!")
        break

    elif text == "service_error":
        speak("Speech recognition service is unavailable.")

    elif text:
        response = handle(text)
        print("NOVA: ", response)
        speak(response)









