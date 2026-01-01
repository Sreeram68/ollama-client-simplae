#Streaming Chat (Real-time output)

import ollama

stream = ollama.chat(
    model='gemma3:12b',
    #messages=[{'role': 'user', 'content': 'Write a short poem about coding.'}],
    
    # Like a "Conversation"
    messages=[
        {'role': 'user', 'content': 'Who is Steve Jobs?'},
        {'role': 'assistant', 'content': 'He was the co-founder of Apple...'},
        {'role': 'user', 'content': 'When did he die?'} # It knows "he" is Steve Jobs
    ],
    stream=True,
)

for chunk in stream:
  print(chunk['message']['content'], end='', flush=True)