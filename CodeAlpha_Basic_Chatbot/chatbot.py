def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi! How can I help you?"
    elif user_input == "hi":
        return "Hello! Nice to meet you!"
    elif user_input == "hey":
        return "Hey! How can I help you?"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "what is your name":
        return "I am a basic Python chatbot."
    elif user_input == "what can you do":
        return "I can answer simple questions."
    elif user_input == "help":
        return "You can say hello, ask how I am, ask my name, or say bye."
    elif user_input == "what is the weather" or user_input == "what is weather":
        return "I cannot check live weather, but you can use a weather app."
    elif user_input == "thank you":
        return "You're welcome!"
    elif user_input == "thank you so much":
        return "You're very welcome!"
    elif user_input == "thanks":
        return "You're welcome!"
    elif user_input == "good morning":
        return "Good morning! Have a great day!"
    elif user_input == "good night":
        return "Good night! Take care!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


print("================================")
print("     Welcome to My Chatbot")
print("================================")
print("Type 'help' to see what I can do.")
print("Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)

    if user_input.lower().strip() == "bye":
        break
    