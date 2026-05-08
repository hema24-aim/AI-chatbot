from gtts import gTTS
from playsound import playsound

# Text to convert
text = "Hello, I am your AI assistant.Good Morning"

# Convert text to speech
tts = gTTS(text=text, lang='en')

# Save audio file
tts.save("voice.mp3")

# Play audio
playsound("voice.mp3")
from gtts import gTTS
from playsound import playsound

def speak(text):

    tts = gTTS(text=text, lang='en')

    tts.save("reply.mp3")

    playsound("reply.mp3")

speak("Welcome to Coastal Seven Technologies")
from gtts import gTTS
from playsound import playsound

user_text = input("Enter text: ")

tts = gTTS(text=user_text, lang='en')

tts.save("output.mp3")

playsound("output.mp3")
from gtts import gTTS
from playsound import playsound

text = "హలో ఎలా ఉన్నారు"

tts = gTTS(text=text, lang='te')

tts.save("telugu.mp3")

playsound("telugu.mp3")