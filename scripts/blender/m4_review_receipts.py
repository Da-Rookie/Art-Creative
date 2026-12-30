"""Crash-safe JSON receipts shared by native review and its supervisor."""
import json
from pathlib import Path

def read_entries(path):
    try:
        value = json.loads(Path(path).read_text())
        return value if isinstance(value, list) else []
    except (OSError, ValueError):
        return []

def atomic_json(path, value):
    path = Path(path)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, indent=2) + '\n')
    temporary.replace(path)
