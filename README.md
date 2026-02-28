# 🎤 Jarvis — Basic Voice Assistant

A Python voice assistant that listens to your commands and responds with speech!
Supports voice and text mode — works even without a microphone!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Voice recognition** | Google Speech API via SpeechRecognition |
| **Text to speech** | Responds out loud with pyttsx3 |
| **Text mode** | Type commands if no mic available |
| **Time & Date** | "What time is it?" / "What's today's date?" |
| **Jokes** | "Tell me a joke" |
| **Web search** | "Search Python tutorials" |
| **Open websites** | "Open YouTube / GitHub / Gmail" |
| **Reminders** | "Remind me in 5 minutes to drink water" |
| **Smart responses** | Greetings, thank you, how are you |

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

> If pyaudio fails on Windows:
> ```
> pip install pipwin
> pipwin install pyaudio
> ```

---

## 🚀 How to Run

```bash
python assistant.py
```

Choose **voice mode** (mic) or **text mode** (keyboard) at startup!

---

## 🎤 Voice Commands

```
"What time is it"
"What is today's date"
"Tell me a joke"
"Open YouTube"
"Open GitHub"
"Search Python tutorials"
"Remind me in 5 minutes to drink water"
"Hello" / "Good morning"
"Who are you"
"Goodbye"
```

---

## 📁 Project Structure

```
voice-assistant-basic/
├── assistant.py         ← main script
├── requirements.txt     ← pip install -r requirements.txt
└── README.md
```

---

## 🌱 Ideas to Extend

- [ ] Add weather API (OpenWeatherMap)
- [ ] Play Spotify music by voice
- [ ] Send WhatsApp messages
- [ ] Add a GUI with tkinter
- [ ] Wake word detection (always listening)

---

## 📄 License

MIT — free to use, modify, and share.
