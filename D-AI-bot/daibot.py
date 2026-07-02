import random
import datetime

print("=" * 50)
print("Welcome to D-AI-Bot")
print("I am D-AI-Bot, ready to help you.")
print("Type 'help me' to see available commands")
print("Type 'bye' to exit")
print("=" * 50)

responses = {
    "hello": [
        "Hello! I am D-AI-Bot.",
        "Hi there! How can I help you?",
        "Hey! Nice to meet you."
    ],

    "how are you": [
        "I am doing great!",
        "I'm fine. Thanks for asking.",
        "Everything is running perfectly!"
    ],

    "your name": [
        "My name is D-AI-Bot.",
        "I am D-AI-Bot, your AI assistant."
    ],
    
    "who are you": [
        "My name is D-AI-Bot.",
        "I am D-AI-Bot, your AI assistant."
    ],

    "purpose":[
        "My purpose is to assist, inform, and support users.I can answer questions, provide guidance, share knowledge, and help make tasks easier through conversation."
    ],

    "created":[
        "I was created to help users by providing information, answering questions, solving problems, and assisting with various tasks in a simple and friendly way."
    ],

    "python": [
        "Python is a powerful programming language. Python is widely used in AI, Data Science, and Web Development."
    ],

    "ai": [
        "Artificial Intelligence (AI) is the simulation of human intelligence by computers.",
        "AI enables machines to learn, reason, and solve problems like humans.",
        "AI is used in chatbots, self-driving cars, recommendation systems, and more.",
        "Artificial Intelligence helps computers perform tasks that normally require human intelligence."
    ],

    "thank": [
    "You're welcome!",
    "Glad I could help!",
    "My pleasure! Let me know if you need anything else.",
    "Happy to help!",
    "You're most welcome!",
    "Anytime! Feel free to ask more questions."
    ],

    "bye": [
        "Goodbye! Have a great day.",
        "See you later!",
        "Bye! Take care."
    ]
}


def get_response(user_input):
    user_input = user_input.lower()

    # Help command
    if "help me" in user_input or user_input == "how can uh help me":
        return """
 Available Commands:

• hello
• how are you
• who are you
• your name
• purpose
• time
• date
• python
• ai
• code
• help me
• bye
"""
    if "coding" in user_input or "programming" in user_input:
     return """
I can help with:

• Python


Example:
- Write Python code for calculator
- Write Python program for factorial
- Explain loops in Python
"""
    if "calculator" in user_input:
     return """
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum =", num1 + num2)
"""
    if "factorial" in user_input:
        return """
Python Program for Factorial:

num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)
"""

    if "explain loop" in user_input or "loop theory" in user_input:
        return """
A loop is used to execute a block of code repeatedly until a condition is met.

Types of Loops in Python:

1. For Loop
Used when you know how many times you want to repeat a task.

Example:
for i in range(1, 6):
    print(i)

Output:
1
2
3
4
5

2. While Loop
Used when the number of repetitions is not known beforehand.

Example:
i = 1
while i <= 5:
    print(i)
    i += 1

Output:
1
2
3
4
5

Advantages of Loops:
• Reduce code repetition
• Save time and effort
• Make programs more efficient
"""

    # Time
    if "time" in user_input:
        return f"Current Time: {datetime.datetime.now().strftime('%H:%M:%S')}"

    # Date
    if "date" in user_input:
        return f"Today's Date: {datetime.datetime.now().strftime('%d-%m-%Y')}"

    # Rule matching
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])

    # Unknown input
    return random.choice([
        "Please try asking in a different way. or  Type 'help me' to see available commands."
    ])


while True:
    user = input("\nYou: ")

    reply = get_response(user)

    print("\nD-AI-Bot:", reply)

    if "bye" in user.lower():
        break