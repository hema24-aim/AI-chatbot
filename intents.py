from fuzzywuzzy import fuzz

# ============================================
# INTENT DATABASE
# ============================================

INTENTS = {

    "open_youtube": [
        "youtube",
        "open youtube",
        "start youtube",
        "launch youtube"
    ],

    "open_google": [
        "google",
        "open google",
        "search google"
    ],

    "play_music": [
        "music",
        "play music",
        "play song"
    ],

    "time_query": [
        "time",
        "what time",
        "current time"
    ],

    "greeting": [
        "hello",
        "hi",
        "hey"
    ]
}

# ============================================
# DETECT INTENT
# ============================================

def detect_intent(text):

    text = text.lower()

    best_intent = "unknown"

    best_score = 0

    for intent, phrases in INTENTS.items():

        for phrase in phrases:

            # Exact match
            if phrase in text:

                return intent

            # Fuzzy match
            score = fuzz.ratio(text, phrase)

            if score > best_score:

                best_score = score

                best_intent = intent

    if best_score > 70:

        return best_intent

    return "unknown"