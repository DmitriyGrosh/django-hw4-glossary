import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "terms.csv"


def read_terms():
    with DATA_PATH.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def add_term(term, definition):
    with DATA_PATH.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["term", "definition"], delimiter=";"
        )
        writer.writerow({"term": term, "definition": definition})