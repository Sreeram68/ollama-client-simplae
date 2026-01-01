#Advanced: Using a Custom Client

from ollama import Client

client = Client(host='http://localhost:11434')
response = client.chat(model='gemma3:12b', messages=[
  {
    'role': 'user',
    'content': 'Who was the first person on the moon?',
  },
])
print(response['message']['content'])