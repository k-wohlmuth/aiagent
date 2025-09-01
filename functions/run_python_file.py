import subprocess
import os
import sys
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    full_work = os.path.abspath(working_directory)
    full_target = os.path.abspath(full_path)

    if not full_target.startswith(full_work):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(full_target):
        return f'Error: File "{file_path}" not found.'

    if not full_target.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        result = subprocess.run(
                [sys.executable, full_target, *args],
                cwd=working_directory,
                capture_output=True,
                text=True,
                check=False,
                timeout=30
                )

        out = (result.stdout or "").strip()
        err = (result.stderr or "").strip()

        if out == "" and err == "":
            return f"No output produced."
        resp = f"STDOUT: {out}\nSTDERR: {err}"
        
        if result.returncode != 0:
            resp += f"\nProcess exited with code {result.returncode}"

        return resp
    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the provided python file with the optional args, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the desired python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The optional list of CLI arguments (excluding the script name) to be passed to the desired python program."
            ),
        },
        required=["file_path"],
    ),
)

