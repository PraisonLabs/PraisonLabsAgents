"""File system tools for agents."""

import os
from pathlib import Path

def read_file(path: str) -> str:
    return Path(path).read_text()

def write_file(path: str, content: str) -> str:
    Path(path).write_text(content)
    return f'Written to {path}'

def list_files(directory: str, pattern: str = '*') -> list:
    return [str(p) for p in Path(directory).glob(pattern)]
