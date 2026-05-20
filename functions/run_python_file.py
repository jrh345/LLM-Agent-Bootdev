import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(abs_working, file_path))

        if not os.path.commonpath([abs_working, abs_path]) == abs_working:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_path]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=abs_working,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output = ""
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"

        if not result.stdout and not result.stderr:
            output += "No output produced"
        else:
            if result.stdout:
                output += f"STDOUT:\n{result.stdout}"
            if result.stderr:
                output += f"STDERR:\n{result.stderr}"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"
