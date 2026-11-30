def chatbot():

    print("==============================")
    print("       WELCOME TO CHATBOT")
    print("==============================")
    print("Type 'bye' to exit.\n")

    while True:

        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input in ["what is your name", "who are you"]:
            print("Bot: I am a simple Python chatbot.")

        elif user_input == "help":
            print("Bot: You can say Hello, ask my name, or say Bye.")

        elif user_input in ["bye", "goodbye"]:
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

        print()


chatbot()