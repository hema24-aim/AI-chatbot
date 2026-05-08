from intents import detect_intent

while True:

    user_text = input("You: ")

    intent = detect_intent(user_text)

    print("Detected Intent:", intent)