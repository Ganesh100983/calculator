from langchain_core.tools import tool
from langchain_experimental.tools.python.tool import PythonREPLTool
import subprocess
from git import Repo

@tool
def run_command(command: str):
    """Run a shell command and return output."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        return f"stdout: {result.stdout}\nstderr: {result.stderr}\nreturncode: {result.returncode}"
    except Exception as e:
        return str(e)

@tool
def edit_file(file_path: str, old_string: str, new_string: str):
    """Edit a file by replacing the first occurrence of old_string with new_string. For new files, use empty old_string."""
    try:
        if old_string == "":
            # Create new file
            with open(file_path, 'w') as f:
                f.write(new_string)
            return "File created successfully."
        else:
            # Edit existing file
            with open(file_path, 'r') as f:
                content = f.read()
            if old_string not in content:
                return "Old string not found in file."
            new_content = content.replace(old_string, new_string, 1)
            with open(file_path, 'w') as f:
                f.write(new_content)
            return "File edited successfully."
    except Exception as e:
        return str(e)

@tool
def read_file(file_path: str):
    """Read the entire content of a file."""
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except Exception as e:
        return str(e)

@tool
def git_commit(message: str):
    """Stage all changes and commit with the given message."""
    try:
        repo = Repo('.')
        repo.git.add('.')
        repo.index.commit(message)
        return "Committed successfully."
    except Exception as e:
        return str(e)

@tool
def git_push(remote: str = 'origin'):
    """Push the current branch to the remote repository."""
    try:
        repo = Repo('.')
        repo.git.push(remote, 'main')
        return "Pushed successfully."
    except Exception as e:
        return str(e)

tools = [
    PythonREPLTool(),
    run_command,
    edit_file,
    read_file,
    git_commit,
    git_push,
]