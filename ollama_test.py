import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import ollama
import time
import os

recognizer = sr.Recognizer()

messages = [
    {
        'role': 'system',
        'content': 'You are a smart voice assistant.'
    }
]

def speak(text):

    print("AI:", text)

    filename = f"reply_{int(time.time())}.mp3"

    tts = gTTS(text=text, lang='en')

    tts.save(filename)

    playsound(filename)

    os.remove(filename)

while True:

    try:

        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(source, duration=2)

            print("Speak now...")

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        user_text = recognizer.recognize_google(audio)

        print("User:", user_text)

        if "exit" in user_text.lower():

            speak("Goodbye")

            break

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

    except sr.UnknownValueError:

        print("Could not understand speech")

    except sr.WaitTimeoutError:

        print("Listening timeout")

    except Exception as e:

        print("Error:", e)