from dotenv import load_dotenv
from pprint import pprint
import requests
import os
import json
from google import genai



# Typically being used for loading value from Environment Variable
load_dotenv()

def get_gemini_response(prompt):
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set")  

    client = genai.Client(api_key=gemini_api_key)
    
    # Enable/Disable emojis and minimalist text
    system_prompt = load_system_prompt()
    prompt = f"{system_prompt}\n\n{prompt}"

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents = prompt
    )

    new_response_str = response.text
    new_response_str = new_response_str.replace("\n", "<br>")  # Replace newlines with <br> for HTML rendering
    
    return new_response_str #json.dumps(response.text)



#AI configuration
def load_system_prompt():
    try:
        with open("system_prompt.txt", "r") as f:
            return f.read()
    except FileNotFoundError:
        return None




# if __name__ == "__main__":
#     print('\n***backend.py***\n')

