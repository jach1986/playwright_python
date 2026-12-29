# utils/data_loader.py
import csv
import json
import pytest
from collections.abc import Iterator
from pathlib import Path

# Automatically calculates the path to your `data/` folder, 
# regardless of the directory from which you run `pytest`.
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def stream_products_csv(csv_path: Path) -> Iterator[dict[str, object]]:
    """Yield one parsed product record at a time without loading the full CSV."""
    with csv_path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield {
                "name": row["name"].strip(),
                "price": float(row["price"]),
                "featured": row["featured"].strip().lower() == "true",
            }


def load_invalid_login_cases():
    file_path = DATA_DIR / "invalid_login_cases.json"
    with file_path.open(encoding="utf-8") as file:
        cases = json.load(file)

    return [
        pytest.param(
            case["username"],
            case["password"],
            case["expected_error"],
            id=case["id"],
        )
        for case in cases
    ]