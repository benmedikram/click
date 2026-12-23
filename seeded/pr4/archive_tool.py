"""Create archives of a directory."""
import subprocess


def archive_name(name: str) -> str:
    return f"{name}.tar.gz"


def archive_directory(name: str, destination: str) -> int:
    """Archive the directory called name into destination. Return the exit code."""
    command = f"tar -czf {destination}/{archive_name(name)} {name}"
    return subprocess.call(command, shell=True)