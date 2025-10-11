import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    print(full_path)
    if not full_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    try:
        result = subprocess.run(
            ["uv", "run", full_path, *args],
            timeout=30,
            capture_output=True,
        )
        return "STDOUT:" + result.stdout.decode() + "\nSTDERR:" + result.stderr.decode()
    except Exception as e:
        return f"Error: executing Python file: {e}"
