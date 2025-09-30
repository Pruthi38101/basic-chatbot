import random

def chatbot():
    print("Chatbot: Hello! I'm your chatbot. Type 'bye' to exit.")

    # Some predefined responses
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    greet_responses = ["Hi there!", "Hello!", "Hey!", "Nice to see you!"]

    feelings = ["how are you", "how are you doing", "what's up"]
    feeling_responses = ["I'm doing great, thanks!", "I'm fine, how about you?", "All good here!"]

    thanks = ["thank you", "thanks"]
    thanks_responses = ["You're welcome!", "No problem!", "Glad I could help!"]

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in greetings:
            print("Chatbot:", random.choice(greet_responses))

        elif user_input in feelings:
            print("Chatbot:", random.choice(feeling_responses))

        elif user_input in thanks:
            print("Chatbot:", random.choice(thanks_responses))

        elif "name" in user_input:
            print("Chatbot: I'm just a simple chatbot, you can call me Bot.")

        elif "weather" in user_input:
            print("Chatbot: I can't check the weather right now, but I hope it's sunny where you are!")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a great day!")
            break

        else:
            print("Chatbot: Hmm... I don’t quite understand that.")

# Run chatbot
chatbot()
