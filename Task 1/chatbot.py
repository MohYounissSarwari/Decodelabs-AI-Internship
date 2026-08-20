# ============================================
# Project 1 - Rule-Based AI Chatbot
# DecodeLabs AI Internship
# ============================================

print("=" * 50)
print("🤖 Welcome to AI Chatbot")
print("Type 'help' to see available commands.")
print("Type 'bye' or 'exit' to quit.")
print("=" * 50)

while True:

    user = input("\nYou : ").lower().strip()

    # Exit
    if user == "bye" or user == "exit":
        print("Bot : Goodbye! Have a nice day.")
        break

    # Greetings
    elif user == "hi" or user == "hello" or user == "hey":
        print("Bot : Hello! Nice to meet you.")

    # Asking name
    elif user == "what is your name":
        print("Bot : My name is AI Chatbot.")

    elif user == "who are you":
        print("Bot : I am a Rule-Based AI Chatbot.")

    # Asking health
    elif user == "how are you":
        print("Bot : I am doing great! Thanks for asking.")

    # Time
    elif user == "what time is it":
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot :", current_time)

    # Date
    elif user == "what is today's date":
        from datetime import date
        print("Bot :", date.today())

    # Help
    elif user == "help":
        print("\nAvailable Commands")
        print("--------------------------")
        print("hi")
        print("hello")
        print("hey")
        print("how are you")
        print("what is your name")
        print("who are you")
        print("what time is it")
        print("what is today's date")
        print("help")
        print("bye")
        print("exit")

    # Thank you
    elif user == "thank you" or user == "thanks":
        print("Bot : You're welcome!")

    # Creator
    elif user == "who created you":
        print("Bot : I was created for Project 1 of the AI Internship.")

    # Favorite language
    elif user == "which programming language do you use":
        print("Bot : I am written in Python.")

    # Unknown command
    else:
        print("Bot : Sorry, I don't understand that. Type 'help' to see available commands.")