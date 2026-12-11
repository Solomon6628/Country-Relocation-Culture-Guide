"""Save and retrieve Country Relocation & Culture Guide data.

The default JSON file is created in the current working directory. You can
change FILE in tests or configure it before calling the functions.
"""
import json
import os
import tempfile
from pathlib import Path

FILE = "saved.json"

# These are the sections used by the group project.
VALID_SECTIONS = ("Favourites", "Guides", "Comparisons", "Checklists")


class StorageError(Exception):
    """Raised when saved data cannot be written safely."""


def _normalise_section(section):
    if not isinstance(section, str) or not section.strip():
        raise ValueError("Section must be a non-empty string.")

    cleaned = section.strip()
    for valid in VALID_SECTIONS:
        if cleaned.casefold() == valid.casefold():
            return valid
    allowed = ", ".join(VALID_SECTIONS)
    raise ValueError(f"Unknown section '{section}'. Use: {allowed}.")


def _storage_path():
    return Path(FILE).expanduser()


def load_all():
    """Return all saved data. A missing or invalid JSON file returns {}."""
    path = _storage_path()
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        # Do not crash the Streamlit app if the file is damaged.
        return {}
    except OSError as error:
        raise StorageError(f"Could not read saved data: {error}") from error

    if not isinstance(data, dict):
        return {}

    # Ignore malformed sections/items rather than allowing later code to crash.
    clean_data = {}
    for section, items in data.items():
        if isinstance(section, str) and isinstance(items, dict):
            clean_data[section] = items
    return clean_data


def load(section=None, name=None):
    """Load everything, one section, or one named item."""
    data = load_all()

    if section is None:
        if name is not None:
            raise ValueError("Provide a section when requesting an item by name.")
        return data

    section = _normalise_section(section)
    items = data.get(section, {})

    if name is None:
        return items

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Item name must be a non-empty string.")
    return items.get(name.strip())


def save(section, name, content):
    """Save or update an item; return True when the write succeeds."""
    section = _normalise_section(section)
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Item name must be a non-empty string.")

    # Validate JSON compatibility before changing the saved file.
    try:
        json.dumps(content, ensure_ascii=False)
    except (TypeError, ValueError) as error:
        raise ValueError("Content must contain JSON-serialisable data.") from error

    data = load_all()
    if not isinstance(data.get(section), dict):
        data[section] = {}
    data[section][name.strip()] = content

    path = _storage_path()
    parent = path.parent
    temporary_path = None

    try:
        parent.mkdir(parents=True, exist_ok=True)
        # Write to a temporary file first so an interrupted write does not
        # leave saved.json half-written.
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=str(parent),
            delete=False, suffix=".tmp"
        ) as file:
            temporary_path = Path(file.name)
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())

        os.replace(temporary_path, path)
        return True
    except OSError as error:
        raise StorageError(f"Could not save data: {error}") from error
    finally:
        if temporary_path is not None and temporary_path.exists():
            try:
                temporary_path.unlink()
            except OSError:
                pass


def delete(section, name):
    """Delete one saved item. Return True if it existed, otherwise False."""
    section = _normalise_section(section)
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Item name must be a non-empty string.")

    data = load_all()
    items = data.get(section, {})
    if not isinstance(items, dict) or name.strip() not in items:
        return False

    del items[name.strip()]
    if not items:
        data.pop(section, None)

    path = _storage_path()
    parent = path.parent
    temporary_path = None
    try:
        parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=str(parent),
            delete=False, suffix=".tmp"
        ) as file:
            temporary_path = Path(file.name)
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary_path, path)
        return True
    except OSError as error:
        raise StorageError(f"Could not update saved data: {error}") from error
    finally:
        if temporary_path is not None and temporary_path.exists():
            try:
                temporary_path.unlink()
            except OSError:
                pass


if __name__ == "__main__":
    print("Storage module is ready.")
    print("Saved data:", load_all())
