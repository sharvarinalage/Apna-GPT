print("Hello! Welcome to Apna GPT!")
print("My first AI project is starting.")

print("\nI am your basic chatbot. Let's talk!")

name = input("\nWhat is your name? ")
print(f"Nice to meet you, {name}!")

while True:
    message = input("\nYou: ").lower().strip()

    if message in ["hi", "hello", "hey"]:
        print("Apna GPT: Hey! How are you?")

    elif "how are you" in message:
        print("Apna GPT: I'm doing great! Thanks for asking.")

    elif "your name" in message:
        print("Apna GPT: I am Apna GPT, your personal chatbot!")

    elif message in ["bye", "exit", "quit"]:
        print("Apna GPT: Goodbye! See you soon!")
        break

    else:
        print("Apna GPT: Interesting! Tell me more.")
