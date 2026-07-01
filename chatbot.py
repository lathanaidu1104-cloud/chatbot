import re  # optional, used only for a slightly more flexible weather pattern

def simple_chatbot():
    print("Chatbot: Hello! I'm a simple rule-based chatbot.")
    print("   Type 'exit', 'quit', or 'bye' to end the conversation.\n")
    
    while True:
        # Get user input and normalise it
        user_input = input("You: ").strip().lower()
        
        # --- Exit condition ---
        if user_input in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
        
        # --- Greetings ---
        elif "hello" in user_input or "hi" in user_input or "hey" in user_input:
            print("Chatbot: Hello there! How can I help you?")
        
        # --- Goodbye (user says goodbye without quitting) ---
        elif "goodbye" in user_input or "see you" in user_input:
            print("Chatbot: Take care! See you later.")
            # optional: break here if you want goodbye to end chat, but we keep exit for consistency
        
        # --- Thanks / gratitude ---
        elif "thank" in user_input or "thanks" in user_input or "appreciate" in user_input:
            print("Chatbot: You're very welcome!")
        
        # --- Asking bot's name ---
        elif "your name" in user_input or "who are you" in user_input:
            print("Chatbot: I'm a simple rule-based chatbot created for learning.")
        
        # --- Weather intent (simple keyword + optional regex for "weather in <city>") ---
        elif "weather" in user_input:
            # attempt to extract a city name using regex (optional demonstration)
            match = re.search(r"weather in (\w+)", user_input)
            if match:
                city = match.group(1)
                print(f"Chatbot: I don't have live data, but I wish you pleasant weather in {city.title()}!")
            else:
                print("Chatbot: I can't check real weather, but I hope it's sunny where you are!")
        
        # --- Help intent ---
        elif "help" in user_input:
            print("Chatbot: You can ask me: greetings, thanks, my name, weather, or say goodbye.")
        
        # --- Fallback for anything else ---
        else:
            print("Chatbot: I'm not sure how to respond to that. Try saying 'hello' or 'help'.")
        
        print()  # blank line for readability

# Run the chatbot
if __name__ == "__main__":
    simple_chatbot()