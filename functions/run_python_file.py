import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="""
        Executes only Python files that are inside the working directory if given a valid file path,
        then captures an output as a CompletedProcess object or returns "No output produced" if it's empty,
        then if no errors caught it returns formatted together stdout, stderr and exit code string
        """,
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file. If it's not found or the path leads to a no python file, throw an error",
            ),
            #"args": types.Schema(
                #type=types.Type.ARRAY,
                #description="Arguments for python functions if provided",
                #items=types.Schema(type=types.Type.OBJECT)
            #)
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    fullpath = os.path.join(working_directory, file_path)
    if os.path.abspath(fullpath).startswith(os.path.abspath(working_directory)) is False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(fullpath) is False:
        return f'Error: File "{file_path}" not found.'
    if fullpath[-3:] != ".py":
         return f'Error: "{file_path}" is not a Python file.'
    try:
        created_file = subprocess.run(
            timeout=30,
            capture_output=True, 
            cwd=os.path.dirname(fullpath),
            args=["python", file_path] + args
            )
        if created_file is None:
            return "No output produced."
        
        stdout = created_file.stdout
        stderr = created_file.stderr
        exit_code = ""
        if (created_file.returncode != 0):
            exit_code = f"Process exited with code {created_file.returncode}"
            
        return (f'STDOUT: {stdout}\n' +
            f'STDERR: {stderr}\n' +
            exit_code
        )
    except Exception as e:
        return (f"Error: executing Python file: {e}")