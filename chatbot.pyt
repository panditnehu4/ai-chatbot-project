import datetime

print("🤖 AI Chatbot Started")
print("Type 'bye' to exit.\n")

name = input("Bot: What is your name? ")
print(f"Bot: Hello {Neha this side}! Nice to meet you.")

while True:
    user = input(f"{name}: ").lower()

    if user == "hello":
        print("Bot: Hi!")

    elif user == "how are you":
        print("Bot: I am fine. How about you?")

    elif user == "i am happy":
        print("Bot: That's great to hear!")

    elif user == "i am sad":
        print("Bot: Don't worry. Better days are coming.")

    elif user == "i am disturbed":
        print("Bot: It's okay. I'm here for you.")

    elif user == "i lack confidence":
        print("Bot: Believe in yourself. You can do it!")

    elif user == "what is my future":
        print("Bot: Your future depends on your actions today.")

    elif user == "what can i do":
        print("Bot: Keep learning and never give up.")

    elif user == "what is your name":
        print("Bot: My name is AI Chatbot.")

    elif user == "time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time =", current_time)

    elif user == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date =", current_date)

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")