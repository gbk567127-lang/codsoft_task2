import re
import random

# Predefined responses
responses = {
    "greeting": ["Hello!", "Hi there!", "Hey!", "Hi! How can I help you?"],
    "how_are_you": ["I'm fine!", "Doing great!", "All good 😊"],
    "name": ["I am your chatbot 🤖", "You can call me ChatBot!"],
    "bye": ["Goodbye!", "See you later!", "Bye! Take care!"],
    "thanks": ["You're welcome!", "No problem!", "Glad to help!"],
    "default": ["Sorry, I didn't understand that.", 
                "Can you please rephrase?", 
                "I'm still learning!"]
}

# Function to match user input
def get_response(user_input):
    user_input = user_input.lower()

    # Pattern matching using regex
    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return random.choice(responses["greeting"])
    
    elif re.search(r"\b(how are you)\b", user_input):
        return random.choice(responses["how_are_you"])
    
    elif re.search(r"\b(your name|who are you)\b", user_input):
        return random.choice(responses["name"])
    
    elif re.search(r"\b(thank you|thanks)\b", user_input):
        return random.choice(responses["thanks"])
    
    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        return random.choice(responses["bye"]), True
    
    else:
        return random.choice(responses["default"])

# Chat loop
def chatbot():
    print("🤖 ChatBot: Hello! Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ")
        result = get_response(user_input)
        
        # Handle exit condition
        if isinstance(result, tuple):
            print("🤖 ChatBot:", result[0])
            break
        else:
            print("🤖 ChatBot:", result)

# Run chatbot
if __name__ == "__main__":
    chatbot()