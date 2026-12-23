import csv
import sqlite3
import sys
from datetime import date
from pathlib import Path


def score(path, as_of):
    if path.suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source)
            columns, rows = reader.fieldnames, list(reader)
    elif path.suffix in {".sqlite", ".db"}:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        try:
            cursor = db.execute("SELECT * FROM assets")
            columns, rows = [c[0] for c in cursor.description], cursor.fetchall()
            rows = [dict(zip(columns, row)) for row in rows]
        finally:
            db.close()
    else:
        raise ValueError("Choose a CSV or SQLite file")
    if not rows or len(set(columns)) != len(columns) or not {"owner", "updated"} <= set(columns):
        raise ValueError("Supply rows with unique columns including owner and updated")
    if any(None in row for row in rows):
        raise ValueError("Unexpected extra CSV fields")

    def present(value):
        return value is not None and bool(str(value).strip())

    def fresh(value):
        return present(value) and 0 <= (as_of - date.fromisoformat(value)).days <= 30

    return {
        "owned_pct": round(100 * sum(present(r["owner"]) for r in rows) / len(rows)),
        "fresh_pct": round(100 * sum(fresh(r["updated"]) for r in rows) / len(rows)),
        "complete_pct": round(100 * sum(present(r[c]) for r in rows for c in columns)
                              / (len(rows) * len(columns))),
        "review_columns": [c for c in columns if c.lower() in {"email", "phone", "ssn"}],
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python app.py FILE YYYY-MM-DD")
    print(score(Path(sys.argv[1]), date.fromisoformat(sys.argv[2])))
