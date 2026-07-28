"""
Reads test data from JSON files under /data.
Keeping data separate from test logic is what makes tests data-driven —
add a new row to the JSON file, no code change needed to cover a new case.
"""
import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def load_json(filename: str) -> dict:
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_users():
    return load_json("users.json")
