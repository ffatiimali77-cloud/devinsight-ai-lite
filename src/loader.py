"""Input only: read raw records from a JSON file."""
import json


class LoadError(Exception):
    """Raised when the data file cannot be used."""


def load_records(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        raise LoadError(f"File not found: {path}")
    except (OSError, UnicodeDecodeError) as error:
        raise LoadError(f"Cannot read {path}: {error}")
    except json.JSONDecodeError as error:
        raise LoadError(f"Invalid JSON in {path}: {error}")
    if not isinstance(data, list):
        raise LoadError("The file must contain a list of records.")
    return data