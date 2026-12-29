# AI ChatBox

A simple command-line chatbot written in Python. It uses keyword-based topic detection and predefined responses to hold a lightweight text conversation.

## Features

- Displays a welcome message with a randomly selected greeting.
- Cleans user input by trimming extra spaces and converting text to lowercase.
- Recognizes topics such as greetings, the chatbot's name, how it is doing, hobbies, jokes, and help.
- Uses keyword matching that distinguishes whole words from phrases (for example, `hi` does not match the word `this`).
- Selects a random response for recognized topics.
- Handles empty messages and exits when the user types `bye`, `exit`, or `quit`.

## Project structure

```text
AI-ChatBox/
├── main.py       # Starts the chatbot and manages the conversation loop
├── responses.py  # Contains greetings, keyword matching, topics, and responses
├── README.md
└── .gitignore
```

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python main.py
   ```

## How it works

`main.py` controls the conversation: it displays the welcome message, reads each message, checks for an exit command, asks the response module to identify a topic, and prints the reply.

`responses.py` contains the chatbot's reusable functions. It normalizes input, checks for empty messages, looks for keywords and phrases, and selects a response for the detected topic.

## Python concepts demonstrated

- Functions and modular program organization
- Importing and using a separate Python module
- `while` loops and conditional statements
- String methods such as `strip()`, `lower()`, `split()`, and membership checks
- Lists and random selection with the `random` module
- Boolean return values and simple input handling

## Current scope and limitations

This is a rule-based, keyword-matching chatbot. It does not use a trained AI model, natural-language understanding service, or external API. Its replies come from predefined response lists, so it may not understand messages that do not match its supported keywords and phrases.
