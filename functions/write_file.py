import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    full_work = os.path.abspath(working_directory)
    full_target = os.path.abspath(full_path)
    target_path = os.path.dirname(full_target)

    
    if not full_target.startswith(full_work):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        if not os.path.exists(target_path):
            os.makedirs(target_path, exist_ok=True)
    except Exception as e:
        return f"Error: {e}"

    try:
        with open(full_target, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the data pass via the content parameter to the file at the provided file_path, constrained to the working directory. If the file and directory to not already exist, it will create the file then write the content to it, otherwise it will overwrite whatever is already in the file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The location of the file we are writing the content into, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content intended to be written to the provided file."
            ),
        }, 
        required=["file_path","content"],
    ),
)

