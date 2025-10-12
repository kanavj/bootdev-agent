import os
import sys
from google import genai
from google.genai import types
from schemas import *
from functions.call_function import call_function

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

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
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    
    model_name = "gemini-2.0-flash-001" 

    messages = [
        types.Content(
            role = "user",
            parts = [types.Part(text=message)]
        )
    ]

    for i in range(20):
        resp = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools = [available_functions],
                ),
        )
        if resp.candidates:
            messages += [cand.content for cand in  resp.candidates]
        if verbose and resp.usage_metadata is not None:
            print(f"User prompt: {message}")
            print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}" )
            print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
        if resp.function_calls:
            for fc in resp.function_calls:
                func_call_result = call_function(fc, verbose=verbose)
                if not func_call_result.parts[0].function_response.response:
                    raise Exception("Function call did not return a response")
                if verbose:
                    print(f"-> {func_call_result.parts[0].function_response.response}")
                new_message = types.Content(
                    role = "user",
                    parts = func_call_result.parts
                )
                messages += [new_message]
        elif resp.text:
            print(resp.text)
            break