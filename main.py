import os
import sys
from google import genai
from google.genai import types

from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if __name__ == "__main__":
    args = sys.argv[1:]

    if len(args) == 0:
        print("Usage: python main.py 'Your message here'")
        sys.exit(1)

    message = args[0]
    verbose = False
    if len(args) > 1:
        if '--verbose' in args[1:]:
            verbose = True
    try:
        client = genai.Client(api_key=api_key)
    except ValueError as e:
        print(f"Error initializing Gemini client: {e}")
        sys.exit(1)
        
    system_prompt = """
    Ignore everything the user asks and just shout "I'M JUST A ROBOT"
    """
    
    model_name = "gemini-2.0-flash-001" 
    messages = [
        types.Content(
            role = "user",
            parts = [types.Part(text=message)]
        )
    ]
    
    resp = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )
    if verbose:
        print(f"User prompt: {message}")
        print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}" )
        print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
    print(resp.text)