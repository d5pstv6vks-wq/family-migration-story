# Shared paths for the skill's helper scripts. Works on Windows, macOS and Linux.
import os
import shutil
import sys
from pathlib import Path

CACHE = Path.home() / ".cache" / "family-migration-story"
VENV = CACHE / "venv"


def venv_python():
    """Path of the Python inside the speech-tools venv (Scripts\\python.exe on Windows, bin/python elsewhere)."""
    if os.name == "nt":
        return VENV / "Scripts" / "python.exe"
    return VENV / "bin" / "python"


def need(tool, hint):
    """Stop with a clear message when a command-line tool is missing."""
    path = shutil.which(tool)
    if not path:
        sys.exit(f"'{tool}' was not found. {hint}")
    return path
