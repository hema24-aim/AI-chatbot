import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import ollama
import webbrowser
from datetime import datetime
import time
import os

# Import intent detection
from intents import detect_intent

# ============================================
# SPEECH RECOGNIZER
# ============================================

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

# ============================================
# AI MEMORY
# ============================================

messages = [
    {
        'role': 'system',
        'content': 'You are a smart voice assistant.'
    }
]

# ============================================
# TEXT TO SPEECH
# ============================================

def speak(text):

    print("\nAI:", text)

    filename = f"reply_{int(time.time())}.mp3"

    tts = gTTS(text=text, lang='en')

    tts.save(filename)

    playsound(filename)

    os.remove(filename)

# ============================================
# SPEECH TO TEXT
# ============================================

def listen():

    try:

        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=2
            )

            print("Speak now...")

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=8
            )

        text = recognizer.recognize_google(audio)

        text = text.lower()

        print("\nUser:", text)

        return text

    except sr.UnknownValueError:

        print("Could not understand speech")

        return None

    except sr.WaitTimeoutError:

        print("Listening timeout")

        return None

    except Exception as e:

        print("Error:", e)

        return None

# ============================================
# HANDLE INTENTS
# ============================================

def handle_intent(intent, user_text):

    # Greeting
    if intent == "greeting":

        speak("Hello, how can I help you?")

    # Open YouTube
    elif intent == "open_youtube":

        speak("Opening YouTube")

        webbrowser.open("https://youtube.com")

    # Open Google
    elif intent == "open_google":

        speak("Opening Google")

        webbrowser.open("https://google.com")

    # Play Music
    elif intent == "play_music":

        speak("Playing music")

    # Time Query
    elif intent == "time_query":

        current_time = datetime.now().strftime("%I:%M %p")

        speak(f"The time is {current_time}")

    # Unknown Intent → AI
    else:

        messages.append({
            'role': 'user',
            'content': user_text
        })

        response = ollama.chat(
            model='gemma3:1b',
            messages=messages
        )

        answer = response['message']['content']

        speak(answer)

        messages.append({
            'role': 'assistant',
            'content': answer
        })

# ============================================
# MAIN PROGRAM
# ============================================

print("=" * 50)
print("SMART VOICE ASSISTANT STARTED")
print("Say 'exit' to stop")
print("=" * 50)

speak("Hello, I am your smart assistant")

while True:

    user_text = listen()

    if user_text is None:

        continue

    # Exit command
    if "exit" in user_text:

        speak("Goodbye")

        break

    # Detect intent
    intent = detect_intent(user_text)

    print("Detected Intent:", intent)

    # Handle action
    handle_intent(intent, user_text)