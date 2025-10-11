## utils.py
"""
Utility functions for the QuantDSL Python to Rust translation project.
Provides common I/O operations and command execution capabilities.
"""

import os
import subprocess
import glob
from typing import List, Tuple


def get_file_list(path: str) -> List[str]:
    """
    Recursively retrieves all Python files from a given directory path.

    Args:
        path (str): The directory path to search for Python files.

    Returns:
        List[str]: A list of absolute file paths to Python files.
    """
    try:
        # Use glob to find all .py files recursively
        pattern = os.path.join(path, "**", "*.py")
        file_list = glob.glob(pattern, recursive=True)
        
        # Filter out hidden directories and files
        file_list = [f for f in file_list if not any(part.startswith('.') for part in f.split(os.sep))]
        
        return sorted(file_list)
    except Exception:
        # Return empty list if there's an error
        return []


def execute_command(cmd: str, timeout: int = 30) -> Tuple[int, str, str]:
    """
    Executes a shell command and returns the result.

    Args:
        cmd (str): The command to execute.
        timeout (int): Timeout in seconds for command execution.

    Returns:
        Tuple[int, str, str]: A tuple containing (return_code, stdout, stderr).
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return (result.returncode, result.stdout, result.stderr)
    except subprocess.TimeoutExpired:
        return (-1, "", "Command timed out")
    except Exception as e:
        return (-1, "", str(e))


def write_file(path: str, content: str) -> bool:
    """
    Writes content to a specified file path.

    Args:
        path (str): The file path to write to.
        content (str): The content to write.

    Returns:
        bool: True if successful, False otherwise.
    """
    try:
        # Create parent directories if they don't exist
        os.makedirs(os.path.dirname(path), exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
    except Exception:
        return False


def read_file(path: str) -> str:
    """
    Reads content from a specified file path.

    Args:
        path (str): The file path to read from.

    Returns:
        str: The content of the file, or empty string if file not found.
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return ""
    except Exception:
        return ""
