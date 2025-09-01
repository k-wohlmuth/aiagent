import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    full_work = os.path.abspath(working_directory)
    full_target = os.path.abspath(full_path)

    if not full_target.startswith(full_work):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_target):
        return f'Error: "{directory}" is not a directory'

    try:    
        dire = os.listdir(full_target)
        dir_output = []
        for item in sorted(dire):
            item_path = os.path.join(full_target, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            line = f'- {item}: file_size={size} bytes, is_dir={is_dir}'
            dir_output.append(line)
        return "\n".join(dir_output)
    except Exception as e:
        return f"Error: {e}"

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
        
#available_functions = types.Tool(
#    function_declarations=[
#        schema_get_files_info,
#        schema_get_file_content,
#        schema_run_python_file,
#        schema_write_file,
#    ]
#)

