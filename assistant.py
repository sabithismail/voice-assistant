#!/usr/bin/env python3

import os
import sys
import datetime
import webbrowser
import random
import time
import threading

# ── PACKAGE CHECKS ────────────────────────────────────────────────────────────
try:
    import speech_recognition as sr
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False

try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

# ── CONFIG ────────────────────────────────────────────────────────────────────
ASSISTANT_NAME = "Jarvis"
WAKE_WORDS     = ["jarvis", "hey jarvis", "ok jarvis"]

SEP  = "=" * 54
LINE = "-" * 54

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the programmer quit his job? Because he didn't get arrays!",
    "How do you comfort a JavaScript bug? You console it!",
    "Why do Java developers wear glasses? Because they don't C sharp!",
    "What is a computer's favourite snack? Microchips!",
    "Why was the computer cold? It left its Windows open!",
    "What do you call a programmer from Finland? Nerdic!",
]

GREETINGS = [
    "Hello! How can I help you?",
    "Hi there! What can I do for you?",
    "Hey! I'm listening.",
    "Good to hear from you! What do you need?",
]

# ── TTS ENGINE ────────────────────────────────────────────────────────────────
engine = None

def init_tts():
    global engine
    if not TTS_AVAILABLE:
        return False
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        voices = engine.getProperty("voices")
        # prefer a female voice if available
        for v in voices:
            if "female" in v.name.lower() or "zira" in v.name.lower():
                engine.setProperty("voice", v.id)
                break
        return True
    except Exception:
        return False

def speak(text):
    """Speak text and also print it."""
    print(f"\n  {ASSISTANT_NAME}: {text}\n")
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass  # silently skip TTS errors

# ── SPEECH RECOGNITION ────────────────────────────────────────────────────────
def listen(timeout=5, phrase_limit=8):
    """Listen from microphone and return text."""
    if not SR_AVAILABLE:
        return None, "SpeechRecognition not installed"

    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True

    try:
        with sr.Microphone() as source:
            print("  🎤 Listening...", end="\r")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_limit
            )

        print("  🔄 Processing...    ", end="\r")
        text = recognizer.recognize_google(audio).lower()
        print(f"  You: {text}          ")
        return text, None

    except sr.WaitTimeoutError:
        return None, "timeout"
    except sr.UnknownValueError:
        return None, "Could not understand audio"
    except sr.RequestError as e:
        return None, f"API error: {e}"
    except Exception as e:
        return None, str(e)

# ── COMMAND HANDLERS ──────────────────────────────────────────────────────────
def handle_time():
    now = datetime.datetime.now()
    time_str = now.strftime("%I:%M %p")
    speak(f"The current time is {time_str}")

def handle_date():
    today = datetime.date.today()
    date_str = today.strftime("%A, %B %d, %Y")
    speak(f"Today is {date_str}")

def handle_joke():
    joke = random.choice(JOKES)
    speak(joke)

def handle_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning! " + random.choice(GREETINGS))
    elif hour < 17:
        speak("Good afternoon! " + random.choice(GREETINGS))
    else:
        speak("Good evening! " + random.choice(GREETINGS))

def handle_search(query):
    speak(f"Searching for {query} on Google")
    webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")

def handle_youtube(query):
    speak(f"Opening YouTube for {query}")
    webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")

def handle_open_website(site):
    sites = {
        "youtube":  "https://youtube.com",
        "google":   "https://google.com",
        "github":   "https://github.com",
        "gmail":    "https://mail.google.com",
        "facebook": "https://facebook.com",
        "twitter":  "https://twitter.com",
        "instagram":"https://instagram.com",
        "wikipedia":"https://wikipedia.org",
    }
    url = sites.get(site)
    if url:
        speak(f"Opening {site}")
        webbrowser.open(url)
    else:
        speak(f"Opening {site} dot com")
        webbrowser.open(f"https://www.{site}.com")

def handle_reminder(text):
    # extract time if mentioned e.g. "remind me in 5 minutes to drink water"
    words = text.split()
    minutes = 1
    task = "your reminder"

    for i, word in enumerate(words):
        if word.isdigit():
            minutes = int(word)
        if word == "to" and i + 1 < len(words):
            task = " ".join(words[i+1:])
            break

    speak(f"I'll remind you to {task} in {minutes} minute{'s' if minutes > 1 else ''}!")

    def reminder_thread():
        time.sleep(minutes * 60)
        speak(f"Reminder: {task}!")

    threading.Thread(target=reminder_thread, daemon=True).start()

def handle_calculator(text):
    speak("Opening calculator")
    if os.name == "nt":
        os.system("calc")
    else:
        speak("Calculator app not available on this system")

def handle_command(text):
    """Parse and execute a voice command."""

    # greetings
    if any(w in text for w in ["hello", "hi", "hey", "good morning",
                                 "good afternoon", "good evening"]):
        handle_greeting()

    # time & date
    elif "time" in text:
        handle_time()

    elif "date" in text or "today" in text:
        handle_date()

    # jokes
    elif "joke" in text or "funny" in text or "laugh" in text:
        handle_joke()

    # reminders
    elif "remind" in text:
        handle_reminder(text)

    # calculator
    elif "calculator" in text or "calculate" in text:
        handle_calculator(text)

    # youtube
    elif "youtube" in text:
        query = text.replace("youtube", "").replace("play", "").replace(
            "search", "").strip()
        if query:
            handle_youtube(query)
        else:
            handle_open_website("youtube")

    # open website
    elif "open" in text:
        site = text.replace("open", "").strip().split()[0] if text.replace(
            "open", "").strip() else ""
        if site:
            handle_open_website(site)
        else:
            speak("What would you like me to open?")

    # google search
    elif "search" in text or "google" in text:
        query = text.replace("search", "").replace(
            "google", "").replace("for", "").strip()
        if query:
            handle_search(query)
        else:
            speak("What would you like me to search for?")

    # who are you
    elif "your name" in text or "who are you" in text:
        speak(f"I am {ASSISTANT_NAME}, your personal voice assistant built with Python!")

    # how are you
    elif "how are you" in text:
        speak("I'm doing great, thanks for asking! Ready to help you.")

    # thanks
    elif "thank" in text:
        speak("You're welcome! Let me know if you need anything else.")

    # stop / exit
    elif any(w in text for w in ["stop", "exit", "quit", "bye", "goodbye"]):
        speak("Goodbye! Have a great day!")
        return False  # signal to stop

    # weather (placeholder)
    elif "weather" in text:
        speak("I don't have weather access yet, but you can say 'search weather in your city' and I'll Google it!")

    # unknown
    else:
        speak(f"I heard '{text}' but I'm not sure how to help with that. Try saying 'search {text}'!")

    return True  # continue listening

# ── DISPLAY ───────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print(f"        🎤  {ASSISTANT_NAME.upper()} VOICE ASSISTANT  🎤")
    print("   Voice · TTS · Search · Jokes · Reminders")
    print(SEP)
    print()

def print_status():
    print("  Status:")
    print(f"  SpeechRecognition : {'✔ Ready' if SR_AVAILABLE  else '✘ pip install SpeechRecognition'}")
    print(f"  pyttsx3 (TTS)     : {'✔ Ready' if TTS_AVAILABLE else '✘ pip install pyttsx3'}")
    print()

def print_commands():
    print("  Try saying:")
    print("  'What time is it'      'Tell me a joke'")
    print("  'What is today's date' 'Open YouTube'")
    print("  'Search Python tutorials'")
    print("  'Remind me in 5 minutes to drink water'")
    print("  'Goodbye' to exit")
    print()

def print_text_help():
    print("  TEXT COMMANDS (type instead of speak):")
    print("  /voice    -> switch to voice mode")
    print("  /text     -> switch to text mode")
    print("  /quit     -> exit")
    print("  Or just type any command as text!\n")

# ── MAIN LOOP ─────────────────────────────────────────────────────────────────
def main():
    print_banner()
    print_status()

    # init TTS
    tts_ready = init_tts()
    if not tts_ready:
        print("  Note: TTS not available — responses will be text only.\n")

    # decide mode
    if SR_AVAILABLE:
        print_commands()
        mode_choice = input(
            "  Start in (v)oice mode or (t)ext mode? [v]: "
        ).strip().lower() or "v"
        mode = "voice" if mode_choice == "v" else "text"
    else:
        print("  SpeechRecognition not available — starting in text mode.\n")
        print("  Install with: pip install SpeechRecognition pyaudio\n")
        mode = "text"

    print_text_help()
    speak(f"Hello! I am {ASSISTANT_NAME}. How can I help you today?")

    running = True
    while running:
        try:
            if mode == "voice":
                text, err = listen()
                if err == "timeout":
                    continue
                elif err:
                    print(f"  ({err})")
                    continue
                if not text:
                    continue

                # check for mode switch via voice
                if "text mode" in text:
                    mode = "text"
                    speak("Switching to text mode.")
                    continue

                running = handle_command(text)

            else:
                # text mode
                raw = input(f"  You: ").strip().lower()
                if not raw:
                    continue
                if raw == "/voice":
                    if SR_AVAILABLE:
                        mode = "voice"
                        speak("Switching to voice mode!")
                    else:
                        print("  SpeechRecognition not installed.\n")
                    continue
                if raw in ("/quit", "/exit", "quit", "exit"):
                    speak("Goodbye! Have a great day!")
                    break
                running = handle_command(raw)

        except (KeyboardInterrupt, EOFError):
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()