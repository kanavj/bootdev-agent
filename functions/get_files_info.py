import os
from google.genai import types

CHARACTER_LIMIT = 10_000


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"


def get_file_content(working_directory, file_path):
    abs_working_directory = os.path.abspath(working_directory)
    newpath = os.path.join(abs_working_directory, file_path)
    if os.path.commonpath([newpath, abs_working_directory]) != abs_working_directory:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(newpath):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(newpath, "r", encoding="utf-8") as f:
            content = f.read()
            if len(content) > CHARACTER_LIMIT:
                content = (
                    content[:CHARACTER_LIMIT]
                    + f'[...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'
                )
    except Exception as e:
        return f'Error reading file "{file_path}": {str(e)}'
    return content
