"""Load documented lesson fixtures, preserving integer keys and tuples."""

import json
from pathlib import Path


def load_example_data(name):
    def decode(value):
        if isinstance(value, dict):
            if "__float__" in value:
                return float(value["__float__"])
            if "__mapping__" in value:
                return {decode(k): decode(v) for k, v in value["__mapping__"]}
            if "__tuple__" in value:
                return tuple(decode(v) for v in value["__tuple__"])
        if isinstance(value, list):
            return [decode(v) for v in value]
        return value

    path = Path(__file__).parent / "data" / name
    return decode(json.loads(path.read_text())["data"])
