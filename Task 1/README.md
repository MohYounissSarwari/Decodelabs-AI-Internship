# Decodelabs - AI Internship - Project 1

## Rule-Based AI Chatbot

### DecodeLabs AI Internship

**Author:** Mohammad Youniss Sarwari

---

## 1. Project Overview

This project is a simple Rule-Based AI Chatbot developed as part
of the DecodeLabs Artificial Intelligence Internship.

The chatbot responds to predefined user inputs using explicit
if-else decision-making rules.

The project focuses on fundamental AI programming concepts such
as:

- Control flow
- Decision-making logic
- Conditional statements
- Continuous program loops
- Basic human-computer interaction

---

## 2. Project Objective

The objective of this project is to create a simple chatbot that
can understand predefined user commands and provide appropriate
responses.

The chatbot continuously accepts user input and checks the input
against predefined rules.

The basic workflow is:

```text
User Input
    ↓
Convert Input to Lowercase
    ↓
Check Conditions
    ↓
Match Predefined Rule
    ↓
Generate Response
    ↓
Continue Conversation
````

The chatbot continues running until the user enters an exit
command.

---

## 3. Project Requirements

The official Project 1 requirements are:

* Handle greetings and exit commands
* Use if-else logic for responses
* Run in a continuous loop

This implementation satisfies all three requirements.

---

## 4. Rule-Based AI Approach

This chatbot does not use machine learning or a trained model.

Instead, it uses predefined rules written using Python
`if`, `elif`, and `else` statements.

For example:

```python
elif user == "hello":
    print("Bot : Hello! Nice to meet you.")
```

When the user enters `hello`, the corresponding rule is matched
and the chatbot provides the predefined response.

This demonstrates how a machine can be taught to make decisions
using explicit programmatic instructions.

---

## 5. Continuous Conversation Loop

The chatbot uses a Python `while True` loop to continuously accept
user input.

Example:

```python
while True:
    user = input("\nYou : ").lower().strip()
```

The loop continues until the user enters:

```text
bye
```

or:

```text
exit
```

The program then displays a goodbye message and uses `break` to
stop the loop.

---

## 6. Input Processing

User input is processed using:

```python
.lower().strip()
```

### `lower()`

Converts the input to lowercase.

For example:

```text
HELLO
```

becomes:

```text
hello
```

### `strip()`

Removes unnecessary spaces from the beginning and end of the
input.

This makes command matching more reliable.

---

## 7. Available Commands

The chatbot supports the following predefined commands.

### Greetings

```text
hi
hello
hey
```

Example response:

```text
Bot : Hello! Nice to meet you.
```

---

### Identity

```text
what is your name
who are you
```

Example responses:

```text
Bot : My name is AI Chatbot.
```

```text
Bot : I am a Rule-Based AI Chatbot.
```

---

### General Conversation

```text
how are you
thank you
thanks
```

Example responses include:

```text
Bot : I am doing great! Thanks for asking.
```

and:

```text
Bot : You're welcome!
```

---

### Date and Time

The chatbot can provide the current time using Python's
`datetime` functionality.

Command:

```text
what time is it
```

It can also provide the current date using:

```text
what is today's date
```

---

### Help

Command:

```text
help
```

The chatbot displays a list of available commands.

---

### Creator

Command:

```text
who created you
```

The chatbot explains that it was created for Project 1 of the
AI Internship.

---

### Programming Language

Command:

```text
which programming language do you use
```

Response:

```text
Bot : I am written in Python.
```

---

### Exit

The chatbot can be terminated using:

```text
bye
```

or:

```text
exit
```

The chatbot responds with a goodbye message and terminates the
continuous loop.

---

## 8. Unknown Input Handling

If the user enters a command that is not included in the
predefined rules, the chatbot provides a default response.

Example:

```text
You : what is the weather

Bot : Sorry, I don't understand that. Type 'help' to see
available commands.
```

This is implemented using the final `else` statement.

---

## 9. Technologies Used

* Python
* Python Conditional Statements
* Python `while` Loop
* Python `datetime` Module
* Command Prompt / Terminal

---

## 10. Dataset

This project does **not require a dataset**.

The chatbot uses predefined rules directly written in the Python
program.

No machine learning dataset, training data, or external AI model
is required.

---

## 11. Project Structure

The project can be organized as:

```text
Project 1/
│
├── chatbot.py
└── README.md
```

### `chatbot.py`

Contains the complete Rule-Based AI Chatbot implementation.

### `README.md`

Contains the project documentation, requirements, implementation
details, commands, and instructions.

---

## 12. How to Run

Make sure Python is installed on the computer.

Open Command Prompt and navigate to the Project 1 folder.

Example:

```bash
cd "C:\Users\dell\Desktop\Decodelabs - AI Internship\Project 1"
```

Then run:

```bash
py chatbot.py
```

If your Python file has a different name, replace
`chatbot.py` with the actual filename.

---

## 13. Example Execution

When the program starts, it displays:

```text
==================================================
🤖 Welcome to AI Chatbot
Type 'help' to see available commands.
Type 'bye' or 'exit' to quit.
==================================================
```

Example conversation:

```text
You : hello
Bot : Hello! Nice to meet you.

You : what is your name
Bot : My name is AI Chatbot.

You : how are you
Bot : I am doing great! Thanks for asking.

You : what time is it
Bot : 11:30 AM

You : help

Available Commands
--------------------------
hi
hello
hey
how are you
what is your name
who are you
what time is it
what is today's date
help
bye
exit

You : bye
Bot : Goodbye! Have a nice day.
```

---

## 14. Main Python Concepts Demonstrated

### Conditional Statements

The chatbot uses:

```python
if
elif
else
```

to determine the appropriate response.

### Infinite Loop

The chatbot uses:

```python
while True:
```

to continuously accept user input.

### Loop Termination

The `break` statement stops the chatbot when the user enters
`bye` or `exit`.

### String Processing

The following is used to normalize user input:

```python
.lower().strip()
```

### Modules

Python's built-in `datetime` functionality is used to obtain the
current date and time.

---

## 15. Key AI Concept

This project demonstrates a basic form of intelligent
decision-making through predefined rules.

The chatbot does not learn from conversations. Instead, its
responses are explicitly programmed.

Therefore, the system can be described as:

```text
Rule-Based AI
      ↓
Predefined Conditions
      ↓
User Input Matching
      ↓
Predefined Response
```

---

## 16. Limitations

Because this is a rule-based chatbot, it has some limitations:

* It only understands predefined commands.
* It does not learn from previous conversations.
* It does not use natural language processing.
* It cannot generate new answers dynamically.
* Different wording of the same question may not be recognized.

For example, the program recognizes:

```text
what is your name
```

but a different sentence such as:

```text
can you tell me your name?
```

may not be recognized because it is not included as a predefined
rule.

These limitations are expected for a basic rule-based chatbot.

---

## 17. Possible Future Improvements

The chatbot could be expanded by:

* Adding more commands
* Adding more response rules
* Supporting multiple variations of the same question
* Adding a larger vocabulary
* Adding nested conditions
* Adding a unique chatbot personality
* Using Natural Language Processing
* Connecting the chatbot to an AI or machine learning model

These improvements could make the chatbot more flexible and
interactive.

---

## 18. Conclusion

Project 1 successfully implements a simple Rule-Based AI
Chatbot using Python.

The project demonstrates the fundamental concepts of control flow,
decision-making, conditional logic, and continuous interaction.

The chatbot accepts user input, matches it against predefined
rules, provides an appropriate response, and continues running
until an exit command is entered.

This project provides a foundation for understanding how more
advanced AI systems can be developed from basic programmatic
decision-making.

---

## Author

**Mohammad Youniss Sarwari**

### DecodeLabs AI Internship

**Project 1 - Rule-Based AI Chatbot**

