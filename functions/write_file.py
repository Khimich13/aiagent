import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="""
        If file_path is inside the working_directory,
        creates a directory and a file based on the file_path, if haven't existed before,
        then overwrites the file with the given content parameter,
        and returns the successful overwritten message, if no errors were caught
        """,
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to create in case if it doesn't exist and ovewrite",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to use to overwrite the file with",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    fullpath = os.path.join(working_directory, file_path)
    if os.path.abspath(fullpath).startswith(os.path.abspath(working_directory)) is False:
        return f'\n    Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    try:
        os.makedirs(os.path.dirname(fullpath), exist_ok=True)
        with open(fullpath, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return (f"Error: {e}")