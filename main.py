# main.py
# AI Chatbox - CIS 3260 Group 14
# This is the file we run to start the chatbot.

import responses as responses


def show_welcome():
    # Print the chatbot's name and a random greeting
    print("Welcome to the AI Chatbox!")
    print("Chatbot: " + responses.get_greeting())
    print("Type a message to chat, or type bye or exit to quit.")


def get_user_message():
    # Read what the user types and clean it up
    message = input("You: ")
    return responses.clean_message(message)


def is_exit(message):
    # Return True if the user wants to end the chat
    if message == "bye" or message == "exit" or message == "quit":
        return True
    return False


def chat_loop():
    # Keep chatting until the user types bye, exit, or quit
    while True:
        message = get_user_message()

        if responses.is_empty(message):
            print("Chatbot: Please type something.")
        elif is_exit(message):
            break
        else:
            topic = responses.find_topic(message)

            if topic != "unknown":
                reply = responses.get_response(topic)
            else:
                reply = responses.default_response()

            print("Chatbot: " + reply)


def show_goodbye():
    # Print the goodbye message
    print("Chatbot: Goodbye! Thanks for chatting with me.")


def main():
    # Start the program
    show_welcome()
    chat_loop()
    show_goodbye()


main()