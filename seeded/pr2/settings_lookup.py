"""Read settings from a JSON file."""
import json


def load_timeout(path: str, default: int = 30) -> int:
    """Return the network timeout in seconds, or the default."""
    with open(path, encoding="utf-8") as fh:
        config = json.load(fh)
    return int(config["network"]["timeout"])


def load_name(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        config = json.load(fh)
    return str(config.get("name", "unnamed"))