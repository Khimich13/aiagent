import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    fullpath = os.path.join(working_directory, directory)
    if os.path.abspath(fullpath).startswith(os.path.abspath(working_directory)) is False:
        return f'\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if os.path.isdir(fullpath) is False:
        return f'\n    Error: "{directory}" is not a directory'
    output = ""
    try:
        content = os.listdir(fullpath)
        for file in content:
            filepath = f"{fullpath}/{file}"
            name = str(file)
            size = os.path.getsize(filepath)
            output += (f"\n - {name}: file_size={size} bytes, is_dir={os.path.isdir(filepath)}")
        return output
    except Exception as e:
        return (f"Error: {e}")
