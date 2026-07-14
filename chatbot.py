print("===================================")
print("      WELCOME TO MY CHATBOT")
print("===================================")

question = input("You: ").lower()

if question == "hi":
    print("Bot: Hello! Nice to meet you.")
elif question == "how are you":
    print("Bot: I am fine. Thank you!")
elif question == "what is your name":
    print("Bot: My name is Simple Chatbot.")
elif question == "who created you":
    print("Bot: I was created by Vijaya Lakshmi.")
elif question == "what can you do":
    print("Bot: I can answer simple questions.")
elif question == "what is python":
    print("Bot: Python is a programming language.")
elif question == "what is ai":
    print("Bot: AI stands for Artificial Intelligence.")
elif question == "good morning":
    print("Bot: Good Morning! Have a great day.")
elif question == "good night":
    print("Bot: Good Night! Sweet dreams.")
elif question == "thank you":
    print("Bot: You are welcome!")
elif question == "bye":
    print("Bot: Goodbye! Have a nice day.")
else:
    print("Bot: Sorry! I don't understand your question.")
