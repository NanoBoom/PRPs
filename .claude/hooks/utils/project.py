import os
from pathlib import Path


def get_project_root(cwd: str) -> str:
    """
    Get the project root directory by traversing up from the current working directory.

    Args:
        cwd: Current working directory path

    Returns:
        Absolute path to the project root directory
    """
    current_path = Path(cwd).resolve()
    indicators = [
        ".git",
        "pyproject.toml",
        "setup.py",
        "package.json",
        "Cargo.toml",
        "go.mod",
        "pom.xml",
        "build.gradle",
        "composer.json",
    ]
    for path in [current_path] + list(current_path.parents):
        for indicator in indicators:
            if (path / indicator).exists():
                return str(path)
    return str(current_path)


def get_project_name(cwd: str) -> str:
    """
    Get the project name from the project root directory path.

    Args:
        cwd: Current working directory path

    Returns:
        The project name (basename of the project root directory)
    """
    return os.path.basename(get_project_root(cwd))
