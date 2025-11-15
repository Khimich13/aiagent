import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import *
from functions.get_file_content import *
from functions.run_python_file import *
from functions.write_file import *
from config import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
model_name = "gemini-2.0-flash-001"

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

def main():
    generate_content()

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = function_call_part.args
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    try:
        function_result = None
        working_directory = "./calculator"
        match function_name:
            case "get_files_info":
                function_result = get_files_info(working_directory, **function_args)
            case "get_file_content":
                function_result = get_file_content(working_directory, **function_args)
            case "run_python_file":
                function_result = run_python_file(working_directory, **function_args)
            case "write_file":
                function_result = write_file(working_directory, **function_args)
            case _:
                raise ValueError(f"Unknown function: {function_name}")


        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    except Exception as e:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )


def generate_content():
    if len(sys.argv) == 1:
        print("No prompt was provided")
        exit(1)
    user_prompt = sys.argv[1]

    flags = sys.argv[2:]
    verbose = "--verbose" in flags

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]
    attemtps_left = MAX_LOOP_LIMIT
    while attemtps_left > 0:
        try:
            response = client.models.generate_content(
                model=model_name, 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], system_instruction=system_prompt),
            )
            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)

            tokens_used = response.usage_metadata

            functions_used = response.function_calls

            if functions_used:
                for call in functions_used:
                    result = call_function(call, verbose)
                    try:
                        output = result.parts[0].function_response.response["result"]
                        messages.append(types.Content(role="user", parts=[types.Part(text=output)]))

                        if verbose:
                            print(f"-> {output}")
                    except:
                        raise Exception("Function call has failed")
            attemtps_left -= 1
            if not functions_used and response.text:
                break
        except:
            raise Exception("Something has happened")
        
    
    if response.text:
        print(response.text)
    else:
        print("No text response. Model may have returned only a function call.")


    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {tokens_used.prompt_token_count}")
        print(f"Response tokens: {tokens_used.candidates_token_count}")
    
    return response

if __name__ == "__main__":
    main()
