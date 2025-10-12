from google.genai import types
from functions.get_files_info import *
from functions.run_python_file import *
from functions.write_file import *

functions = {
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
    "get_file_content": get_file_content,
}


def call_function(function_call_part: types.FunctionCall, verbose=False):
    if not function_call_part:
        return "Error: No function call part provided"
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    if function_call_part.name not in functions:
        if not function_call_part.name:
            return "Error: No function name provided in function call part"
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    result = functions[function_call_part.name](
        "./calculator", **function_call_part.args
    )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name, response={"result": result}
            )
        ],
    )
