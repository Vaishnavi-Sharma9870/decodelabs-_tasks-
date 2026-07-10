"""DecodeLabs Industrial Training Kit
Project 1: Rule-Based AI Chatbot
Architecture: Deterministic Logic Engine (White Box)"""

print("RULE-BASED AI CHATBOT")
print("====================================================")
print("Instructions: Type your message below. Type 'exit' or 'quit' to exit the loop")

while True:
    raw_input = input("\nYou: ")
    clean_input = raw_input.lower().strip()
    
    if clean_input == "exit" or clean_input == "quit" or clean_input == "bye":
        print("Bot: Terminating")

    elif clean_input == "hello" or clean_input == "hi" or clean_input == "hey":
        print("Bot: Hello! Welcome to the DecodeLabs intelligent interface. How can I assist you today?")
        
    elif clean_input == "how are you" or clean_input == "status":
        print("Bot: My logic skeleton is fully functional, operating with zero hallucination risk.")
        
    elif clean_input == "what is your name" or clean_input == "who are you":
        print("Bot: I am a Rule-Based AI Logic Engine, running on explicit if-else instructions.")
        
    elif "white box" in clean_input or "how do you work" in clean_input:
        print("Bot: I am a 'White Box' system! Every input maps directly to a hard-coded rule for 100% predictability.")
        
    else:
        print("Bot: Command not recognized. As a deterministic filter, I can only respond to predefined rules.")