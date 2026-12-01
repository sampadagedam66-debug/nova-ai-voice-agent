# Nova AI Voice Agent 🎙️

Nova is a Python-based voice assistant that listens to voice commands and performs simple tasks like opening websites, searching Google and finding videos on YouTube. It combines speech recognition with text-to-speech to create a basic hands-free desktop assistant.

## Features

- **Voice Interaction:** Listens to spoken commands through a microphone.
- **Text-to-Speech:** Responds verbally using `pyttsx3`.
- **Website Launcher:** Opens websites like YouTube, GitHub, Spotify, Gmail, Instagram and more.
- **Google Search:** Searches Google using voice commands.
- **YouTube Search:** Finds videos directly through YouTube search.
- **Speech Recognition Error Handling:** Handles unclear speech and speech recognition service errors.
- **Continuous Listening:** Keeps running until the user asks Nova to exit.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SpeechRecognition | Converts speech into text |
| Pyttsx3 | Converts text into speech |
| Webbrowser | Opens websites and search results |
| urllib | Encodes search queries for URLs |

## Project Structure

```text
nova-ai-voice-agent/
│
├── main.py
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sampadagedam66-debug/nova-ai-voice-agent.git
```

### 2. Navigate to the project directory

```bash
cd nova-ai-voice-agent
```

### 3. Install dependencies

```bash
pip install SpeechRecognition pyttsx3 PyAudio
```

### 4. Run Nova

```bash
python main.py
```

## Voice Commands

| Command | Action |
|---|---|
| Open YouTube | Opens YouTube |
| Open GitHub | Opens GitHub |
| Open Spotify | Opens Spotify |
| Search Python tutorials | Searches Google |
| YouTube search Python tutorials | Searches YouTube |
| Search YouTube for DSA | Searches YouTube |
| Exit / Stop / Quit | Stops the assistant |
