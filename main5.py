import ollama
import requests

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning) # Hides messy warnings

# 1. THE TOOL: Real-world function to fetch weather
def get_weather(city):
    """Fetches real-time weather using Open-Meteo API."""
    try:
        # Add verify=False to both API calls
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_res = requests.get(geo_url, verify=False).json()
        
        if not geo_res.get('results'):
            return f"Error: Could not find coordinates for {city}."
        
        location = geo_res['results'][0]
        lat, lon = location['latitude'], location['longitude']

        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_res = requests.get(weather_url, verify=False).json()
        
        temp = weather_res['current_weather']['temperature']
        condition_code = weather_res['current_weather']['weathercode']
        
        return f"The current temperature in {city} is {temp}°C. (Condition code: {condition_code})"
    except Exception as e:
        return f"Failed to fetch weather: {str(e)}"

# 2. THE AGENT: The loop that manages the "Brain"
def run_weather_agent():
    messages = [
        {
            'role': 'system',
            'content': (
                "You are a weather assistant. If a user asks for weather, "
                "respond ONLY with the tag: [GET_WEATHER:CityName]. "
                "Example: [GET_WEATHER:London]. "
                "Once you get the data back, explain it nicely to the user."
            )
        }
    ]

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit']: break
        
        messages.append({'role': 'user', 'content': user_input})

        # --- STEP 1: AI Decides to use a tool ---
        response = ollama.chat(model='gemma3:12b', messages=messages)
        ai_msg = response['message']['content']

        if "[GET_WEATHER:" in ai_msg:
            # Extract city name from the tag [GET_WEATHER:Paris]
            city = ai_msg.split(":")[1].replace("]", "").strip()
            print(f" (Agent: Fetching live weather for {city}...)")
            
            # --- STEP 2: Python executes the tool ---
            weather_data = get_weather(city)
            
            # Feed the real data back into the conversation
            messages.append({'role': 'assistant', 'content': ai_msg})
            messages.append({'role': 'user', 'content': f"SYSTEM: {weather_data}"})

            # --- STEP 3: AI generates the final friendly answer ---
            final_response = ollama.chat(model='gemma3:12b', messages=messages)
            print(f"AI: {final_response['message']['content']}")
            messages.append(final_response['message'])
        else:
            print(f"AI: {ai_msg}")
            messages.append({'role': 'assistant', 'content': ai_msg})

if __name__ == "__main__":
    run_weather_agent()