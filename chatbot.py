# Rule-Based Chatbot with user input saved to a file

def chatbot(user_input):
    user_input = user_input.lower()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif user_input in ["how are you", "how are you?"]:
        return "I'm doing well! Thank you for asking."

    elif user_input in ["what is your name", "your name"]:
        return "I am a rule-based chatbot."

    elif user_input in ["what can you do", "help"]:
        return "I can answer simple questions based on predefined rules."

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day 😊"

    else:
        return "Sorry, I don't understand that. Please try again."


# Open file to save user inputs
with open("output.txt", "a") as file:
    print("Chatbot: Hello! I am a Rule-Based Chatbot.")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        # Save user input to file
        file.write(user_input + "\n")

        response = chatbot(user_input)
        print("Chatbot:", response)

        if user_input.lower() in ["bye", "exit", "quit"]:
            break
