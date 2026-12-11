import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "resources" / "lockblaze_counter_items.json"


def load_data():
    """Load hero counter data."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Could not find data file: {DATA_FILE}")

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("The JSON file must contain a hero dictionary.")

    return data
