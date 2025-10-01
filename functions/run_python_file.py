import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a python file, constrained to the working directory. Execution has a maximum runtime of 30 seconds. Any nonzero exit codes will be returned. Read the contents of stdout and stderr.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file to be executed, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING, description="An argument to pass to the python file to be executed."),
                description="An optional array of arguments to pass to the executed file."
            )
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        full_path = os.path.join(working_directory, file_path)

        if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'
        
        if not full_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
        try:
            command = ["python", file_path]
            command.extend(args)
            completed_process = subprocess.run(command, timeout=30, capture_output=True, cwd=working_directory)

            ret = ""

            stdout = completed_process.stdout
            stderr = completed_process.stderr

            if completed_process.returncode:
                ret += f"Process exited with code {completed_process.returncode}"
            
            if not (stdout or stderr):
                ret += "No output produced."
            else:
                ret += f"STDOUT: {completed_process.stdout}\n"
                ret += f"STDERR: {completed_process.stderr}"
            
            return ret

        except Exception as e:
            return f"Error: executing Python file: {e}"
    except Exception as e:
        return f"Error: {e}"