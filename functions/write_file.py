import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(abs_working, file_path))

        # Ensure path stays inside working directory
        if not os.path.commonpath([abs_working, abs_path]) == abs_working:
            return Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')

        if os.path.isdir(abs_path):
            return Exception(f'Error: Cannot write to "{file_path}" as it is a directory')

        os.makedirs(os.path.dirname(abs_path), exist_ok=True)

        with open(abs_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
