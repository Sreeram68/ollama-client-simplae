
import ollama

def list_local_models():
    # Get the list from Ollama
    response = ollama.list()
    
    print(f"{'MODEL NAME':<20} | {'SIZE (GB)':<10} | {'FORMAT'}")
    print("-" * 45)
    
    # Iterate through models
    for model in response.models:
        # Convert bytes to Gigabytes for readability
        size_gb = model.size / (1024**3)
        print(f"{model.model:<20} | {size_gb:>10.2f} | {model.details.format}")

if __name__ == "__main__":
    list_local_models()


#response = ollama.generate(model='gemma3:12b', prompt='Why is the sky blue?')
#print(response['response'])