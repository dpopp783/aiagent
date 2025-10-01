import os
from functions.config import MAX_FILE_CHARS

def get_file_content(working_directory, file_path):

    try:

        full_path = os.path.join(working_directory, file_path)

        if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(full_path) as file:
            text = file.read()

            if len(text) > MAX_FILE_CHARS:
                text = text[:MAX_FILE_CHARS]
                text += f'[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'
            
            return text
    
    except Exception as e:
        return f"Error: {e}"
    
