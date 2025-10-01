import os
import subprocess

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