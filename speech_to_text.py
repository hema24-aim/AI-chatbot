import speech_recognition as sr

recognizer = sr.Recognizer()

def listen():

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    try:

        text = recognizer.recognize_google(audio)

        return text.lower()

    except:
        return None

while True:

    user_text = listen()

    if user_text:

        print("User:", user_text)

        if "exit" in user_text:
            break