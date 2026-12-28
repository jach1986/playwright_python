# utils/data_loader.py
import csv
from collections.abc import Iterator
from pathlib import Path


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