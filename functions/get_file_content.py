import os
from config import *
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the specified file content truncated at 10000 characters with according message, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file. If it's not found or the path leads to a irregular file, throw an error",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    fullpath = os.path.join(working_directory, file_path)
    if os.path.abspath(fullpath).startswith(os.path.abspath(working_directory)) is False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(fullpath) is False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(fullpath, 'r') as file:
            content = file.read()
            if (len(content) > MAX_CHARS):
                content = content[:MAX_CHARS]
                content += f'[...File "{file_path}" truncated at 10000 characters]'
            return content
    except Exception as e:
        return (f"Error: {e}")