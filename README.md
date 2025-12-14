🤖 Rule-Based Chatbot with File Logging
📌 Project Overview

This project is a Rule-Based Chatbot developed using Python. The chatbot responds to user inputs based on predefined rules implemented using if-elif-else conditions. It also records all user interactions by saving user inputs into a text file (output.txt).

The project is designed to demonstrate basic Natural Language Processing (NLP) concepts, conversation flow handling, and file input/output operations in Python.

🎯 Objectives

To understand how rule-based chatbots work

To implement predefined conversational rules

To handle user input and generate appropriate responses

To log user interactions using file handling

To gain practical exposure to Python programming and basic NLP concepts

🛠️ Technologies Used

Programming Language: Python

Concepts:

Rule-Based Systems

Conditional Statements (if-elif-else)

String Processing

File Handling

Basic NLP (text normalization using lowercase conversion)

⚙️ How the Chatbot Works

The chatbot greets the user when the program starts.

The user enters a message through the console.

The input is converted to lowercase to ensure consistent matching.

The chatbot checks the input against predefined rules.

If a match is found, the corresponding response is displayed.

If no match is found, a default response is shown.

Each user input is saved to a file named output.txt.

The conversation continues until the user types bye, exit, or quit.

🧠 Features

Rule-based response system

Continuous chat interaction

Case-insensitive input handling

Automatic logging of user inputs

Simple and beginner-friendly implementation

Clean exit mechanism

📂 Project Structure
Rule-Based-Chatbot/
│
├── chatbot.py        # Main Python file containing chatbot logic
├── output.txt        # Text file storing user inputs
└── README.md         # Project documentation

▶️ How to Run the Project

Make sure Python is installed on your system.

Open Command Prompt / Terminal.

Navigate to the project directory.

Run the following command:

python chatbot.py


Start chatting with the chatbot.

📄 Sample Interaction
Chatbot: Hello! I am a Rule-Based Chatbot.
Type 'bye' to exit.

You: hi
Chatbot: Hello! How can I help you?

You: who developed you
Chatbot: I am developed by Bushra.

You: bye
Chatbot: Goodbye! Have a great day 😊

📁 Output File (output.txt)

The output.txt file stores all user inputs during the conversation.
Example content:

hi
who developed you
bye

🚀 Future Enhancements

Save both user and chatbot responses

Add timestamps to conversation logs

Implement pattern matching using regular expressions

Expand the rule base for more conversational flexibility

Integrate GUI or web interface

🧑‍💻 Developer

Developed by: Bushra

📌 Conclusion

This project successfully demonstrates the implementation of a simple rule-based chatbot using Python. It provides a foundational understanding of chatbot logic, conversation flow, and file handling, making it suitable for beginners and internship-level projects.
