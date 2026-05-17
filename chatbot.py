def college_bot():
    
    print("!!! WELCOME TO COLLEGE CHAT-BOT !!!")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi" or user == "hey":
            print("Bot: Hello!! How may I help you!!")

        elif user == "how are you?" or user == "how are you" or user == "how are you??":
            print("Bot: I am fine!!")

        elif user == "your name" or user == "what is your name" or user == "what is your name?" or user == "your name?":
            print("Bot: My name is College-Bot!!")
        
        elif user == "what is your task?" or user == "your task?" or user == "your task" or user == "what is your task":
            print("Bot: I am a college chatbot, my task is to provide basic answers to user's questions.")
        
        elif user == "bye":
            print("Bot: Okay!! Byee...")
            break

        else:
            print("Bot: Sorry, I don't understand.")

college_bot()