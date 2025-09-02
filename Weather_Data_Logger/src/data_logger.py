import csv
import os
from typing import Dict, List

def _ensure_parent_dir(path: str) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

def append_row_csv(csv_path: str, row: Dict, header: List[str]) -> None:
    """Append one row to CSV, writing header if file is new/empty."""
    _ensure_parent_dir(csv_path)
    file_exists = os.path.isfile(csv_path) and os.path.getsize(csv_path) > 0

    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
