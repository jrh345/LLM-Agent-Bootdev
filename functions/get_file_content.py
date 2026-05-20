import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working = os.path.abspath(working_directory)

        abs_path = os.path.abspath(
            os.path.join(abs_working, file_path)
        )

        # Ensure path stays inside working directory
        if not os.path.commonpath([abs_working, abs_path]) == abs_working:
            raise Exception(
                f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            )

        if not os.path.isfile(abs_path):
            raise Exception(
                f'Error: File not found or is not a regular file: "{file_path}"'
            )

        with open(abs_path, "r") as f:
            content = f.read(MAX_CHARS)

            # check if truncated
            if f.read(1):
                content += (
                    f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return content

    except Exception as e:
        return (
            f"Error: {e} was caught with "
            f"{working_directory} and {file_path} as params."
        )
