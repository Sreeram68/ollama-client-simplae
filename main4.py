import ollama
from datetime import datetime

# 1. Define the actual Python tool
def get_current_time():
    return datetime.now().strftime("%I:%M %p on %B %d, %Y")

def run_agent_chat():
    # Initialize history with the SYSTEM prompt instructions
    messages = [
        {
            'role': 'system',
            'content': (
                "You are a helpful assistant. If the user asks for the current time, "
                "you MUST respond ONLY with the tag: [TIME_NOW]. "
                "Do not say anything else. Once you receive the time back from the system, "
                "you can then give a friendly response to the user."
            )
        }
    ]

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']: break
        
        messages.append({'role': 'user', 'content': user_input})

        # --- FIRST CALL: Ask the Brain what to do ---
        response = ollama.chat(model='gemma3:12b', messages=messages)
        ai_content = response['message']['content']

        # --- DETECTION: Did the Brain ask for the tool? ---
        if "[TIME_NOW]" in ai_content:
            print(" (System: AI is calling get_current_time...)")
            
            # Run the real tool
            real_time = get_current_time()
            
            # Add the TOOL RESULT to the history as if the system answered the AI
            messages.append({'role': 'assistant', 'content': '[TIME_NOW]'})
            messages.append({'role': 'user', 'content': f"SYSTEM NOTIFICATION: The current time is {real_time}"})

            # --- SECOND CALL: Give the real data back to the Brain ---
            final_response = ollama.chat(model='gemma3:12b', messages=messages)
            print(f"AI: {final_response['message']['content']}")
            
            # Save final response to history
            messages.append(final_response['message'])
        else:
            # Normal chat if no tool was needed
            print(f"AI: {ai_content}")
            messages.append({'role': 'assistant', 'content': ai_content})

if __name__ == "__main__":
    run_agent_chat()