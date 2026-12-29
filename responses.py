# responses.py
# AI Chatbox - CIS 3260 Group 14
# Holds the keyword lists, the reply lists, and the functions that pick a reply.

import random


def get_greeting():
    # Pick a random greeting for the welcome message
    greetings = ["Hi there! I'm ChatBox.", "Hello! I'm ChatBox, nice to meet you.", "Hey! ChatBox here, ready to chat."]
    index = random.randint(0, len(greetings) - 1)
    return greetings[index]


def clean_message(message):
    # Remove extra spaces and make it lowercase so keywords always match
    return message.strip().lower()


def is_empty(message):
    # Return True if the user just hit Enter
    if len(message) == 0:
        return True
    return False


def has_keyword(message, keywords):
    # Phrases (with a space) are checked inside the whole message.
    # Single words are checked against the list of words, so "hi" doesn't match "this".
    words = message.split()
    for word in keywords:
        if " " in word:
            if word in message:
                return True
        else:
            if word in words:
                return True
    return False


def find_topic(message):
    # Figure out what the user is talking about
    feeling_words = ["how are you", "how is it going", "how's it going", "how are things"]
    name_words = ["your name", "who are you", "what are you"]
    hobby_words = ["hobby", "hobbies", "for fun", "free time"]
    joke_words = ["joke", "funny", "laugh"]
    help_words = ["help", "what can you do", "commands"]
    greeting_words = ["hello", "hi", "hey", "sup", "yo"]

    if has_keyword(message, feeling_words):
        return "feeling"
    elif has_keyword(message, name_words):
        return "name"
    elif has_keyword(message, hobby_words):
        return "hobby"
    elif has_keyword(message, joke_words):
        return "joke"
    elif has_keyword(message, help_words):
        return "help"
    elif has_keyword(message, greeting_words):
        return "greeting"
    else:
        return "unknown"


def get_response(topic):
    # Pick a random reply from the list for this topic
    if topic == "greeting":
        replies = ["Hello!", "Hi! How can I help you?", "Hey there!"]
    elif topic == "feeling":
        replies = ["I'm doing great, thanks for asking!", "I'm good! How about you?", "Pretty good, just chatting with you."]
    elif topic == "name":
        replies = ["My name is ChatBox.", "I'm ChatBox, a simple Python chatbot.", "People call me ChatBox."]
    elif topic == "hobby":
        replies = ["I like chatting with people!", "My hobby is learning new words.", "I enjoy telling jokes."]
    elif topic == "joke":
        replies = ["Why do programmers prefer dark mode? Because light attracts bugs.",
                   "Why did the computer go to the doctor? It had a virus.",
                   "Why was the math book sad? It had too many problems."]
    else:
        replies = ["You can say hi, ask how I'm doing, ask my name, ask about my hobbies, or ask for a joke. Type bye to leave."]

    index = random.randint(0, len(replies) - 1)
    return replies[index]


def default_response():
    # Reply when the chatbot doesn't understand the message
    return "Sorry, I didn't understand that. Can you rephrase your question?"