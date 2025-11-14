import csv
import sqlite3
from pathlib import Path


DB_PATH = Path("ecom.db")
QUERY_PATH = Path("sql/full_report.sql")
OUTPUT_PATH = Path("reports/full_report.csv")


def read_query() -> str:
    return QUERY_PATH.read_text(encoding="utf-8")


def fetch_rows(query: str):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows


def write_csv(rows):
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        OUTPUT_PATH.write_text("", encoding="utf-8")
        return

    fieldnames = rows[0].keys()
    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(dict(row))


def main():
    query = read_query()
    rows = fetch_rows(query)
    write_csv(rows)
    print(f"Exported {len(rows)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

