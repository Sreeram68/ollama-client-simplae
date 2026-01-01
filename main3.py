import ollama

def start_chat():
    # 1. Initialize with the SYSTEM role to set the behavior
    messages = [
        {
            'role': 'system', 
            'content': 'You are a helpful assistant. Keep your answers concise.'
        }
    ]

    print("--- AI Chat Started (Type 'quit' to stop) ---")

    while True:
        # 2. Get input from the USER
        user_input = input("\nYou: ")
        if user_input.lower() in ['quit', 'exit', 'bye']:
            break

        # Append USER message to history
        messages.append({'role': 'user', 'content': user_input})

        # 3. Send the whole history to Ollama
        response = ollama.chat(model='gemma3:12b', messages=messages)

        # 4. Extract the ASSISTANT's response
        assistant_message = response['message']['content']
        print(f"\nAI: {assistant_message}")

        # 5. Append ASSISTANT message to history so the AI remembers it later
        messages.append({'role': 'assistant', 'content': assistant_message})

if __name__ == "__main__":
    start_chat()