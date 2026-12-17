import csv
from pathlib import Path

from online_store.data import SAMPLE

HEADER = ["product_id", "name", "category", "price", "quantity"]
BAD = [
    ("abc", "Миша", "Техніка", "10", 4),
    ("0", "Миша", "Техніка", "10", 4),
    ("2003", " ", "Техніка", "10", 4),
    ("2004", "Миша", "Інше", "10", 4),
    ("2005", "Миша", "Техніка", "-1", 4),
    ("2006", "Миша", "Техніка", "wrong", 4),
    ("2007", "Миша", "Техніка", "10", -1),
    ("2008", "Миша", "Техніка", "10", "2.5"),
    ("2009", "Миша", "Техніка", "NaN", 4),
    ("2010", "Миша", "Техніка", "10"),
]


def generate(path: Path, count: int, errors: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        for i in range(1, count + 1):
            name, category, price, qty = SAMPLE[(i - 1) % len(SAMPLE)]
            writer.writerow((i, f"{name} {i}", category, price, qty))
            if errors and i % 100 == 0 and i <= 1000:
                writer.writerow(BAD[i // 100 - 1])


if __name__ == "__main__":
    generate(Path("data/products.csv"), 1000, True)
